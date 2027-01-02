"""Collect development mortality contributions and matched short-term visits.

Run after calibrating, reconstructing and exporting the portable reconstruction.
The audit visits are stored separately and evaluated only after freezing the fit.
"""

import argparse
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from studies.reconstruction.scoring import AUX, Reconstruction, collect
from studies.variation.pairs import repeated

from .combined import SIDES, grid, observations
from .files import read_json
from .inputs import bill, ingredients
from .personal import reconstruct
from .production import linked, records
from .profiles.retests import qualified
from .repeatability import vitamin_d
from .stability import fit_files


def mortality(folder, s, p, v, keys, fit):
    engine = Reconstruction.fit(p, v, keys, folder / f"mixture-{s}.npz", reuse=True)
    p = p[p.partition.eq("development")]
    v = v.loc[p.index].copy()
    v[list(AUX)] = np.nan
    f = linked(p, v, keys)
    assert f.index.equals(p[p.index.isin(f.index)].index)
    p = p.loc[f.index]
    v = v.loc[p.index]
    expected = np.full((len(f), len(keys)), np.nan)
    for (wave, _), rows in p.groupby(["wave", "source"]).indices.items():
        print("Development", wave, len(rows), flush=True)
        sub = p.iloc[rows]
        x = v.iloc[rows]
        try:
            a, b, _ = collect(engine, sub, x, x, s, np.array(fit["base_coefficients"]))
        except ValueError as exc:
            if "confined to one held-out unit" not in str(exc):
                raise
            print("development laws, no local comparison", wave, len(rows), flush=True)
            a, b, _ = collect(engine, sub, x, x, s, np.array(fit["base_coefficients"]), local=False)
        valid = np.isfinite(a).any(1)
        np.testing.assert_allclose(b[valid].sum(1), np.nanmean(a[valid], axis=1), atol=1e-9)
        expected[rows[valid]] = b[valid]
    return f, expected


def prepare(folder, sex, p, v, keys, f, *, blood_only=False):
    if "stability" in f and not blood_only:
        raise ValueError("Rebuild from the calibration before joint fitting")
    assert f["metrics"] == keys
    portable = read_json(folder / f"portable-{sex}.json")
    fields = bill(keys)
    model = dict(
        side=SIDES[sex - 1],
        fields=fields,
        terms=[dict(metric=k, inputs=ingredients(k), name=str(k)) for k in keys],
    )
    pop = p[p.wave.eq("III")].copy()
    if blood_only:
        from paper.explorer import input_groups

        blood = input_groups(fields)["blood"]
        fields = [k for k in fields if k in blood]
    raw, days = repeated(Path(".artifacts/variation"), SimpleNamespace(people=pop))
    b = qualified(raw)
    if 130 in keys:
        b[130] = vitamin_d(raw[130])
    people = pop.loc[b.index].copy()
    people["days"] = days.loc[people.index]
    cols = dict(zip(portable["fields"], portable["columns"], strict=True))
    cols["lymphocytes"] = 972
    use = [cols[field] for field in fields]
    first = v.reindex(index=people.index, columns=use)
    second = b.reindex(columns=use)
    shared = first.notna() & second.notna()
    use = shared.any(axis=1)
    if blood_only:
        use &= people.partition.eq("audit")
    inputs = [df.where(shared).loc[use].set_axis(fields, axis=1) for df in (first, second)]
    print(sex, len(pop), len(b), int(use.sum()), int((~use).sum()))
    people = people.loc[use].copy()
    people["inputs"] = shared.loc[use].sum(1)
    n = len(people)
    size = portable["steps"] * portable["nodes"]
    means = np.zeros((2, n, len(keys)))
    valid = np.zeros((2, n), int)
    known = np.zeros_like(means, bool)
    curves = [grid(k, sex) for k in keys]
    out = folder / (f"blood{sex}" if blood_only else f"visits{sex}")
    out.mkdir(exist_ok=True)
    for v, frame in enumerate(inputs):
        store = np.lib.format.open_memmap(
            out / f"profiles-{v}.npy", "w+", float, shape=(n, size, len(keys))
        )
        for i, row in enumerate(frame.to_dict("records")):
            rec = {k: float(val) for k, val in row.items() if np.isfinite(val)}
            vals = observations(model, rec)
            known[v, i] = np.isfinite(vals)
            if known[v, i].all():
                sim = {}
            else:
                sim, _ = reconstruct(portable, keys, rec)
            block = np.column_stack(
                [
                    np.interp(np.full(size, x) if ok else sim[k].ravel(), *curve) * coef
                    for k, x, ok, curve, coef in zip(
                        keys, vals, known[v, i], curves, f["base_coefficients"], strict=True
                    )
                ]
            )
            ok = np.isfinite(block).all(1)
            valid[v, i] = ok.sum()
            if ok.any():
                means[v, i] = block[ok].mean(0)
            store[i] = block
            if not i % 150:
                print(v, i, flush=True)
        store.flush()
        del store
    assert np.array_equal(*known) and known.any(2).all()
    assert (valid > 0).all()
    people.to_parquet(out / "people.parquet")
    np.savez(out / "visits.npz", parts=means, keys=keys, known=known[0], valid=valid)

    return people, dict(parts=means, keys=np.array(keys), valid=valid)


def run(db, out, sex):
    p, v, keys = records(db, sex)
    data = read_json(out / f"fit-{sex}.json")
    people, visits = prepare(out, sex, p, v, keys, data)
    frame, q = mortality(out, sex, p, v, keys, data)
    fit_files(out, sex, frame, q, people, visits, p, v)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("db", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("sex", type=int, choices=[1, 2])
    a = parser.parse_args()
    run(a.db, a.out, a.sex)
