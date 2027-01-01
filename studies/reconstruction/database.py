"""Private, participant-level storage. Publish aggregate diagnostics only."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

from .inputs import bases, label
from .paired import AdjustedPairing
from .unified import (
    COMPOSITES,
    NODES,
    Transfer,
    batches,
    derive,
    ingredients,
    load_records,
    scope,
)

STATES = ("missing", "observed", "individual", "age_only", "calculated")


def methods(p, keys, model):
    sources = []
    for w, s in sorted(p.groupby(["wave", "source"]).groups):
        for k in scope(keys):
            parts = bases("A", k)
            names = [model.method(w, s, b) for b in parts]
            sources.append(
                dict(
                    wave=w,
                    source=s,
                    metric=k,
                    observed_protocol=label(w, s, k)[1],
                    ingredients=list(parts),
                    missing_protocols=names,
                    alternate=any(
                        name != label(w, s, b)[1] for name, b in zip(names, parts, strict=True)
                    ),
                )
            )
    return sources


def save_block(writer, buf, fields):
    rows = np.concatenate([i for i, _ in buf])
    data = np.concatenate([x for _, x in buf])
    table = pa.table(
        {
            "row": rows,
            **{
                str(k): pa.FixedSizeListArray.from_arrays(pa.array(data[:, j, :].ravel()), NODES)
                for j, k in enumerate(fields)
            },
        }
    )
    if writer is None:
        raise ValueError("Missing output writer")
    writer.write_table(table)


def materialize(p, v, keys, out, *, adjusted=True):
    """Preserve original IDs, native readings and actual protocol metadata."""
    tr = p.partition.eq("development")
    model = Transfer.fit(p.loc[tr], v.loc[tr], keys)
    pairing = AdjustedPairing(model, p.loc[tr], v.loc[tr], p) if adjusted else None
    fields = scope(keys)
    matrix = v[fields].to_numpy()
    out.mkdir(exist_ok=False, parents=True)
    p.to_parquet(out / "people.parquet")
    v.rename(columns=str).to_parquet(out / "recorded.parquet")
    meta = dict(
        keys=keys,
        fields=fields,
        states=STATES,
        nodes=NODES,
        pairing="adjusted_empirical" if adjusted else "original",
        methods=methods(p, keys, model),
        alternate_inputs={"KOMPAS": ["transferrin"], "J": ["uibc"]},
    )
    (out / "layout.json").write_text(json.dumps(meta, indent=2), encoding="utf8")
    status = np.zeros(matrix.shape, dtype=np.uint8)
    waves = p.wave.to_numpy()
    schema = pa.schema(
        [("row", pa.int64()), *((str(k), pa.list_(pa.float64(), NODES)) for k in fields)]
    )
    with pq.ParquetWriter(
        out / "profiles.parquet", schema, compression="zstd", compression_level=1
    ) as writer:
        buf = []
        done = 0
        for ix, draws, linked in batches(model, p, v, keys, pairing=pairing):
            block = np.stack([draws[k] for k in fields], axis=1)
            state = np.where(
                np.isfinite(block).any(axis=2),
                np.array([2 if k in linked else 3 for k in fields]),
                0,
            )
            raw = np.isfinite(matrix[ix])
            for j, k in enumerate(fields):
                if k in COMPOSITES:
                    observed = raw[:, [fields.index(b) for b in bases("A", k)]].all(axis=1)
                    if k == 972 and 1022 not in keys:
                        observed |= matrix[ix, fields.index(108)] == 0
                    state[observed & (state[:, j] > 0), j] = 4
                if k == 1022 and 972 in fields:
                    # Wuhan's two counts imply a percentage only for positive totals.
                    calc = (waves[ix] == "Wuhan") & (matrix[ix, fields.index(108)] > 0)
                    state[calc & raw[:, fields.index(972)], j] = 4
            state[raw] = 1
            status[ix] = state
            buf.append((ix, block))
            done += len(ix)
            if sum(len(batch) for batch, _ in buf) >= 1024:
                save_block(writer, buf, fields)
                buf = []
                print("stored", len(p), done, flush=True)
        if buf:
            save_block(writer, buf, fields)
    pd.DataFrame(status, columns=list(map(str, fields)), index=p.index).to_parquet(
        out / "status.parquet"
    )
    if adjusted:
        pairing.audit(p).to_parquet(out / "pairing.parquet")
    return verify(out)


def read_blocks(out):
    layout = json.loads((out / "layout.json").read_text(encoding="utf8"))
    file = pq.ParquetFile(out / "profiles.parquet")
    for block in file.iter_batches(batch_size=512):
        yield (
            block.column("row").to_numpy(),
            {
                k: block.column(str(k)).values.to_numpy().reshape(len(block), layout["nodes"])
                for k in layout["fields"]
            },
        )


def available_nodes(keys, data, k):
    """A fraction without a denominator is unnecessary for an absolute zero."""
    available = np.isfinite(data[k])
    if k == 1022 and 972 in keys and k not in keys:
        available |= data[108] == 0
    return available


def verify(out):
    layout = json.loads((out / "layout.json").read_text(encoding="utf8"))
    keys, fields = layout["keys"], layout["fields"]
    p = pd.read_parquet(out / "people.parquet")
    v = pd.read_parquet(out / "recorded.parquet")
    state = pd.read_parquet(out / "status.parquet")
    if p.index.has_duplicates or not p.index.equals(v.index) or not p.index.equals(state.index):
        raise ValueError("Missing database linkage")
    raw = v[list(map(str, fields))].to_numpy()
    flags = state.to_numpy()
    if layout.get("pairing") == "adjusted_empirical":
        log = pd.read_parquet(out / "pairing.parquet")
        missing = ~state[list(map(str, ingredients(keys)))].isin([1, 4])
        if 972 in keys and 1022 not in keys:
            missing.loc[v["108"].eq(0), "1022"] = False
        if (
            not p.index.equals(log.index)
            or not log.missing_inputs.eq(missing.sum(axis=1)).all()
            or not log.method.eq("unnecessary").equals(log.missing_inputs.lt(2))
            or not log.method.eq("adjusted").equals(log.joint_donors.ge(2))
        ):
            raise ValueError("Inconsistent pairing record")
    if not set(np.unique(flags)).issubset(range(len(STATES))):
        raise ValueError("Unknown state")
    if "128" in v:
        for wave, field in [("J", "uibc"), ("KOMPAS", "transferrin")]:
            use = p.wave.eq(wave) & v["128"].notna()
            if not use.any():
                continue
            ingredient = v.loc[use, field].to_numpy()
            observed = (
                v.loc[use, "127"].to_numpy() + ingredient
                if wave == "J"
                else np.round(25.2 * ingredient) * 5.5845
            )
            np.testing.assert_allclose(observed, v.loc[use, "128"], rtol=0, atol=1e-6)
    if not np.array_equal(np.isfinite(raw), flags == 1):
        raise ValueError("Changed observation flags")
    checks = np.zeros(len(p), int)
    partial = np.zeros_like(flags, dtype=bool)
    valid_rows = np.zeros(len(p), int)
    waves = p.wave.to_numpy()
    for ix, data in read_blocks(out):
        np.add.at(checks, ix, 1)
        inputs = {k: data[k] for k in ingredients(keys)}
        expected = derive("A", inputs, keys)
        if 972 in fields:
            legacy = waves[ix] == "II-1976"
            expected[972][legacy] = inputs[108][legacy] * inputs[1022][legacy] / 100
        complete = np.ones((len(ix), NODES), bool)
        for j, k in enumerate(fields):
            values = data[k]
            cells = np.isfinite(values)
            complete &= available_nodes(keys, data, k)
            valid = cells.any(axis=1)
            partial[ix, j] = valid & ~cells.all(axis=1)
            measured = flags[ix, j] == 1
            if not np.array_equal(valid, flags[ix, j] > 0) or np.any(
                values[measured] != raw[ix, j][measured, None]
            ):
                raise ValueError(f"Invalid profile value for {k}")
            if k in COMPOSITES and not np.array_equal(
                expected[k][~measured], values[~measured], equal_nan=True
            ):
                raise ValueError(f"Incorrect calculation for {k}")
        valid_rows[ix] = complete.sum(axis=1)
    if not (checks == 1).all():
        raise ValueError("Missing or repeated participant")
    summary = []
    coverage = []
    for (study, w, s), ix in p.groupby(["study", "wave", "source"]).indices.items():
        a = flags[ix]
        routes = {}
        if layout.get("pairing") == "adjusted_empirical":
            method = log.method.iloc[ix]
            routes = dict(
                adjusted=int(method.eq("adjusted").sum()),
                unnecessary=int(method.eq("unnecessary").sum()),
                fallback=int((~method.isin(["adjusted", "unnecessary"])).sum()),
            )
        summary.append(
            dict(
                study=study,
                wave=w,
                source=s,
                people=len(ix),
                complete=int((valid_rows[ix] > 0).sum()),
                all_nodes=int((valid_rows[ix] == NODES).sum()),
                complete_nodes=int(valid_rows[ix].sum()),
                individualized=int(((valid_rows[ix] > 0) & (a != 3).all(axis=1)).sum()),
                all_individual=int(((valid_rows[ix] == NODES) & (a != 3).all(axis=1)).sum()),
                markers_complete=int((a[:, : len(keys)] > 0).all(axis=1).sum()),
                age_only_people=int((a == 3).any(axis=1).sum()),
                **routes,
            )
        )
        for j, k in enumerate(fields):
            coverage.append(
                dict(
                    study=study,
                    wave=w,
                    source=s,
                    metric=k,
                    role="marker" if k in keys else "input",
                    partial=int(partial[ix, j].sum()),
                    **dict(zip(STATES, np.bincount(a[:, j], minlength=len(STATES)), strict=True)),
                )
            )
    protocol = pd.DataFrame(layout["methods"])
    protocol["ingredients"] = protocol.ingredients.map(lambda parts: "|".join(map(str, parts)))
    protocol["missing_protocols"] = protocol.missing_protocols.map(
        lambda parts: "|".join(str(t) if t else "unsupported" for t in parts)
    )
    grid = pd.DataFrame(coverage).merge(
        protocol, on=["wave", "source", "metric"], validate="one_to_one"
    )
    if len(grid) != len(coverage):
        raise ValueError("Missing procedure metadata")
    return pd.DataFrame(summary), grid


def check_pairing(original, adjusted):
    """Read back the two builds of the same records, including every fallback."""
    for file in ("people.parquet", "recorded.parquet", "status.parquet"):
        if not pd.read_parquet(original / file).equals(pd.read_parquet(adjusted / file)):
            raise ValueError(f"Changed original data or coverage flags in {file}")
    before, after = [
        json.loads((path / "layout.json").read_text(encoding="utf8"))
        for path in (original, adjusted)
    ]
    if any(before[k] != after[k] for k in ("keys", "fields", "nodes", "methods")):
        raise ValueError("Incompatible database layouts")
    paired = pd.read_parquet(adjusted / "pairing.parquet").method.eq("adjusted").to_numpy()
    changed = np.zeros(len(paired), bool)
    combined = np.zeros(len(paired), bool)
    checks = np.zeros(len(paired), int)
    for (ix, a), (iy, b) in zip(read_blocks(original), read_blocks(adjusted), strict=True):
        if not np.array_equal(ix, iy):
            raise ValueError("Unaligned database blocks")
        np.add.at(checks, ix, 1)
        for k in a:
            same = (a[k] == b[k]) | (np.isnan(a[k]) & np.isnan(b[k]))
            changed[ix] |= ~same.all(axis=1)
            if same.all():
                continue
            x, y = np.sort(a[k], axis=1), np.sort(b[k], axis=1)
            if k in COMPOSITES:
                combined[ix] |= ~((x == y) | (np.isnan(x) & np.isnan(y))).all(axis=1)
            elif not np.array_equal(x, y, equal_nan=True):
                raise ValueError(f"Changed distribution of input {k}")
    if (checks != 1).any() or (changed & ~paired).any():
        raise ValueError("Missing participant or changed fallback")
    return dict(
        people=len(paired),
        adjusted=paired.sum(),
        reordered=changed.sum(),
        changed_composites=combined.sum(),
    )


def write_audit(out, sex, tables):
    out.mkdir(exist_ok=True, parents=True)
    for name, x in zip(["people", "coverage"], tables, strict=True):
        x.to_csv(out / f"{name}-{sex}.csv", index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("store", type=Path)
    parser.add_argument("extras", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--original", action="store_true", help="Replay the original transfer study"
    )
    parser.add_argument(
        "--released", action="store_true", help="Replay the pre-screen adjusted database"
    )
    args = parser.parse_args()
    from .transfer_check import audit

    records = load_records(args.store, args.extras, released=args.released or args.original)
    for sex, (p, v, keys) in enumerate(records, 1):
        private = args.output / f"private-{sex}"
        tables = materialize(p, v, keys, private, adjusted=not args.original)
        write_audit(args.output, sex, tables)
        audit(p, v, keys, args.output, adjusted=not args.original)
