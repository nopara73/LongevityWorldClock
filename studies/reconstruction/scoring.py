"""Score the two existing test partitions with the single development reconstruction."""

import argparse
from pathlib import Path

import numpy as np

from lwc.combined import grid
from lwc.files import read_json
from lwc.production import linked, records

from .age_bias import conceal
from .alternatives import simulate
from .clock import Reconstruction
from .consistency import STEPS
from .unified import AUX, NODES


def offline_law(engine, people, raw, sex):
    """Unlabelled submissions get the documented development procedures."""
    from dataclasses import replace

    laws = {
        (k, "reference"): engine.model.laws[k, method]
        for k, method in engine.model.reference.items()
    }
    engine.model = replace(engine.model, laws=engine.model.laws | laws)
    if sex == 1 and 972 in engine.model.keys:
        # Men's public form supplies absolute lymphocytes and percentage, no WBC.
        raw = raw.copy()
        raw[108] = 100 * raw[972] / raw[1022].where(raw[1022] > 0)
    return people.assign(wave="reference", source="reference"), raw


def collect(engine, p, visible, raw, sex, coefficients, hidden=None, *, local=True, unscaled=None):
    """Return scores before conversion. Only observed panels and protocol labels enter."""
    keys = engine.model.keys
    curves = []
    for k, weight in zip(keys, coefficients, strict=True):
        x, y = grid(k, sex)
        curves.append(dict(metric=k, x=x, y=y if unscaled is not None else y * weight))
    clock = dict(terms=curves)
    if not p.index.equals(visible.index) or not p.index.equals(raw.index):
        raise ValueError("Participant order changed")
    scores = np.full((len(raw), STEPS * NODES), np.nan)
    expected = np.full((len(raw), len(keys)), np.nan)
    costs_hidden = np.full_like(scores, np.nan) if hidden is not None else None
    seen = np.zeros(len(raw), int)

    def capture(rows, score, costs):
        seen[rows] += 1
        if costs is not None:
            ok = np.isfinite(score)
            means = np.einsum("ij,ijk->ik", ok / np.maximum(1, ok.sum(1, keepdims=True)), costs)
            if unscaled is not None:
                # Preserve comparisons on the full eligible panel, even for
                # curves assigned exactly zero by the whole-score optimizer.
                unscaled[rows] = means
                means *= coefficients
                costs *= coefficients
                score = np.where(ok, costs.sum(2), np.nan)
            expected[rows] = means
            if hidden is not None:
                costs_hidden[rows] = np.where(
                    ok, np.einsum("ik,ijk->ij", hidden[rows], costs), np.nan
                )
        scores[rows] = score

    simulate(
        engine.model,
        engine.train,
        engine.donors,
        p,
        visible,
        raw,
        clock,
        None,
        None,
        engine.sizes,
        engine.mixture,
        None,
        tilt=False,
        use_local=local,
        capture=capture,
    )
    if not (seen == 1).all():
        raise ValueError("Unaccounted profiles")
    return scores, expected, costs_hidden


def test_records(db, out, sex, stage):
    p, v, keys = records(db, sex)
    predict_panel(p, v, keys, out, sex, stage)


def predict_panel(p, v, keys, out, sex, stage, *, shard=0, shards=1):
    engine = Reconstruction.fit(p, v, keys, out / f"mixture-{sex}.npz", reuse=True)
    fit = read_json(out / f"fit-{sex}.json")
    assert fit["metrics"] == keys
    coef = np.asarray(fit["coefficients"])
    if not np.isfinite(coef).all() or (coef < 0).any() or not coef.any():
        raise ValueError("Degenerate term")
    part = "audit" if stage == "audit" else "later"
    people = p[p.partition.eq(part)]
    values = v.loc[people.index].copy()
    values[list(AUX)] = np.nan
    masking = stage in ("masked", "offline")
    if masking:
        masked, n = conceal(values, keys, 38580 + sex)
        keep = n >= 2
    else:
        keep = people.index.isin(linked(people, values, keys).index)
    people = people[keep]
    values = values.loc[people.index]
    results = out / f"{stage}-{sex}"
    results.mkdir(exist_ok=True)
    for j, ((wave, _source), rows) in enumerate(people.groupby(["wave", "source"]).indices.items()):
        if j % shards != shard:
            continue
        dest = results / f"{j}.npz"
        if dest.exists():
            with np.load(dest) as file:
                np.testing.assert_array_equal(rows, file["rows"])
                np.testing.assert_array_equal(coef, file["coefficients"])
            continue
        sub = people.iloc[rows]
        raw = values.iloc[rows]
        x = raw if not masking else masked.loc[sub.index]
        hidden = None if not masking else (raw[keys].notna() & x[keys].isna()).to_numpy()
        if stage == "offline":
            sub, x = offline_law(engine, sub, x, sex)
            _, raw = offline_law(engine, sub, raw, sex)
        print(stage, sex, j, wave, len(sub), flush=True)
        unscaled = np.full((len(x), len(keys)), np.nan)
        scores, estimated, costs = collect(
            engine, sub, x, x, sex, coef, hidden, local=stage != "offline", unscaled=unscaled
        )
        data = dict(
            rows=rows, coefficients=coef, scores=scores, estimated=estimated, unscaled=unscaled
        )
        if hidden is not None:
            richer, _, _ = collect(engine, sub, x, raw, sex, coef, local=stage != "offline")
            data.update(hidden=hidden, costs=costs, richer=richer)
        np.savez(dest, **data)
    print("Finished", stage, sex, len(people), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("db", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("sex", type=int)
    args = parser.parse_args()
    for stage in ["later", "masked", "audit", "offline"]:
        test_records(args.db, args.out, args.sex, stage)
