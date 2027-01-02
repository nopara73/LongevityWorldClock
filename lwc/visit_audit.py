"""Estimate repeat-visit movement in the internal test sample, holding fits fixed."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from studies.reconstruction.age_bias import years
from studies.reconstruction.database import read_blocks
from studies.reconstruction.unified import NODES

from .combined import grid
from .combined_study import save
from .files import read_json
from .production import records
from .profile_reference import Reference
from .reference_ci import multipliers
from .source import WAVES
from .years import Scale


def scales(root, p, s, fit, w, names):
    # Construct the same full-information reference for every candidate,
    # changing only how contributions are combined.
    out = root
    curves = [grid(k, s) for k in fit["metrics"]]
    eligible = p.wave.isin(WAVES) & p.age.between(18, 79)
    people = p[eligible].copy()
    eligible = eligible.to_numpy()
    nums = np.cumsum(eligible) - 1
    sig = np.full((len(people), NODES, len(w)), np.nan)
    tracker = np.zeros(len(p), int)
    coefs = np.asarray(fit["base_coefficients"])
    for rows, values in read_blocks(out / f"private-{s}"):
        tracker[rows] += 1
        ix = eligible[rows]
        if not ix.any():
            continue
        profiles = np.stack(
            [
                np.interp(values[k][ix], *curve) * b
                for k, curve, b in zip(fit["metrics"], curves, coefs, strict=True)
            ],
            axis=-1,
        )
        sig[nums[rows[ix]]] = profiles @ w.T
    assert (tracker == 1).all()
    assert np.isfinite(sig).all()
    people["age"] = people.age.astype(int)
    people["w"] = 1.0
    result = {}
    for j, name in enumerate(names):
        draws = np.ascontiguousarray(sig[:, :, j])
        f = people.assign(score=draws.mean(1))
        f = f.sort_values(["age", "score"], kind="stable")
        ref = Reference.fit(f, draws[people.index.get_indexer(f.index)])
        scale = ref.export()
        if name == "Spread":
            expected = Scale(**read_json(out / f"reference-{s}.json")["scale"])
            np.testing.assert_allclose(scale.slope, expected.slope, atol=1e-11)
            pts = np.r_[np.percentile(draws, np.linspace(0, 100, 1001)), 0.0, draws.max() * 1.5]
            np.testing.assert_allclose(years(scale, pts), years(expected, pts), atol=1.0e-6)
        result[name] = scale
        print("reference", s, name, len(f), scale.slope, flush=True)
    return result


def med(x, w):
    ix = np.argsort(x)
    sums = np.cumsum(w[:, ix], axis=1)
    h = sums[:, -1:] / 2
    return 0.5 * (x[ix[(sums >= h - 1.0e-9).argmax(1)]] + x[ix[(sums > h + 1.0e-9).argmax(1)]])


def metrics(x, y, a, b, w):
    d = abs(a - b)
    m = w / w.sum(1, keepdims=True)
    spread = np.sqrt(np.maximum(0, m @ ((x * x + y * y) / 2) - (m @ ((x + y) / 2)) ** 2))
    z = np.sqrt(m @ (x - y) ** 2) / spread
    average = (a + b) / 2
    return dict(
        rms_years=np.sqrt(m @ (d * d)),
        between_years=np.sqrt(np.maximum(0, m @ (average * average) - (m @ average) ** 2)),
        median=med(d, w),
        over10=100 * (m @ (d > 10)),
        standard=z,
        mean=m @ d,
        rms=np.sqrt(m @ (x - y) ** 2),
        spread=spread,
        reliability=1 - 0.5 * z * z,
    )


def interval(v):
    return [float(v[0]), *np.percentile(v[1:], [2.5, 97.5]).tolist()]


def visits(db, root, s, w, names, maps, *, blood_only=False):
    folder = root / (f"blood{s}" if blood_only else f"visits{s}")
    g = pd.read_parquet(folder / "people.parquet")
    d = np.load(folder / "visits.npz")
    index = np.flatnonzero(g.partition.eq("audit").to_numpy())
    g = g.iloc[index].copy()
    if not g.index.is_unique or not g.days.between(1, 48).all():
        raise ValueError("Invalid or missing retest timing")
    means = d["parts"][:, index] @ w.T
    ref = np.empty_like(means)
    for v in (0, 1):
        profiles = np.load(folder / f"profiles-{v}.npy", mmap_mode="r")
        for pos, i in enumerate(index):
            block = profiles[i]
            block = block[np.isfinite(block).all(1)]
            assert len(block) == d["valid"][v, i] and len(block) > 0
            z = block @ w.T
            np.testing.assert_allclose(z.mean(0), means[v, pos], atol=1.0e-10)
            ref[v, pos] = [years(maps[name], z[:, j]).mean() for j, name in enumerate(names)]
    assert np.isfinite(means).all() and np.isfinite(ref).all()

    universe = pd.concat(
        [
            pd.read_parquet(
                db / f"private-{j}" / "people.parquet", columns=["wave", "stratum", "psu"]
            )
            for j in [1, 2]
        ]
    ).query("wave=='III'")
    units, boot = multipliers(universe, 20270101, 4000)
    ids = pd.Series(units, index=universe.index)
    out = {}
    periods = [("all", g.days > 0)]
    if not blood_only:
        periods.extend([("early", g.days <= 16), ("late", g.days > 16)])
    for period, mask in periods:
        weight = boot[:, ids.loc[g[mask].index].values]
        ok = weight.sum(1) > 0
        r = {
            name: metrics(*means[:, mask.to_numpy(), j], *ref[:, mask.to_numpy(), j], weight[ok])
            for j, name in enumerate(names)
        }
        n = int(mask.sum())
        print(s, "visit", period, n, flush=True)
        result = {}
        for name, row in r.items():
            vals = {label: interval(val) for label, val in row.items()}
            diff = {label: interval(val - r["Individual"][label]) for label, val in row.items()}
            vs_score = {label: interval(val - r["C"][label]) for label, val in row.items()}
            vs_years = {label: interval(val - r["Years"][label]) for label, val in row.items()}
            result[name] = dict(
                values=vals, vs_individual=diff, vs_score=vs_score, vs_years=vs_years
            )
            print(
                name, *[round(vals[k][0], 5) for k in ["median", "over10", "standard"]], flush=True
            )
        out[period] = dict(n=n, replicates=int(ok.sum() - 1), methods=result)
    if blood_only:
        return out["all"]
    return dict(
        development=int(
            (pd.read_parquet(folder / "people.parquet").partition == "development").sum()
        ),
        median_days=float(g.days.median()),
        people=len(index),
        min_inputs=int(g.inputs.min()),
        median_inputs=float(g.inputs.median()),
        max_inputs=int(g.inputs.max()),
        min_valid=int(d["valid"][:, index].min()),
        known=d["known"][index].sum(0),
        timing=out,
    )


def run(db, out, s, *, panel=None):
    from .visit_scores import prepare

    fit = read_json(out / f"fit-{s}.json")
    p, v, keys = records(db, s) if panel is None else panel
    names = ["Base", "Individual", "C", "Years", "Spread"]
    w = np.array(
        [
            np.ones(len(keys)),
            np.array(fit["individual_coefficients"]) / fit["base_coefficients"],
            fit["constraint"]["score_weights"],
            fit["stability"],
            fit["spread"]["factors"],
        ]
    )
    assert fit["metrics"] == keys
    maps = scales(out, p, s, fit, w, names)
    summary = visits(db, out, s, w, names, maps)
    prepare(out, s, p, v, keys, fit, blood_only=True)
    summary["blood"] = visits(db, out, s, w, names, maps, blood_only=True)
    save(out / f"visits-{s}.json", dict(metrics=keys, **summary))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("db", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("sex", type=int, choices=[1, 2])
    a = parser.parse_args()
    run(a.db, a.out, a.sex)
