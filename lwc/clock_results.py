"""Reproduce the annual reference, the two mortality tests and the panel reveal."""

import argparse
from pathlib import Path

import numpy as np

from studies.reconstruction.age_bias import conceal, years
from studies.reconstruction.database import read_blocks
from studies.reconstruction.unified import NODES

from .balance import AgeBalance
from .combined import grid
from .combined_study import save
from .files import read_json
from .measure import load
from .production import linked, records
from .profile_reference import finish
from .rank import compare
from .source import WAVES
from .years import Scale


def reference(db, out, sex):
    p, v, keys = records(db, sex)
    reference_panel(p, v, keys, out, sex)


def reference_panel(p, v, keys, out, sex):
    fit = read_json(out / f"fit-{sex}.json")
    assert keys == fit["metrics"]
    curves = [(k, *grid(k, sex), b) for k, b in zip(keys, fit["coefficients"], strict=True)]
    eligible = p.wave.isin(WAVES) & p.age.between(18, 79)
    draws = np.full((len(p), NODES), np.nan)
    seen = np.zeros(len(p), int)
    for rows, values in read_blocks(out / f"private-{sex}"):
        seen[rows] += 1
        draws[rows] = sum(np.interp(values[k], x, y) * b for k, x, y, b in curves)
    np.testing.assert_array_equal(seen, 1)
    valid = np.isfinite(draws).sum(1)
    f = p[eligible & (valid > 0)].copy()
    f["age"] = f.age.astype(int)
    f["observed"] = v.loc[f.index, keys].notna().mean(axis=1)
    f["score"] = np.nanmean(draws[p.index.get_indexer(f.index)], axis=1)
    f["w"] = 1.0
    f = f.sort_values(["age", "score"], kind="stable")
    print("Reference", len(f), eligible.sum(), flush=True)
    draws = draws[p.index.get_indexer(f.index)]
    scale, rep = finish(sex, f, draws)
    age = np.nanmean(years(Scale(**scale), draws), axis=1)
    rep.update(
        eligible=int(eligible.sum()),
        partial=int(((valid < NODES) & (valid > 0) & eligible).sum()),
        age_only=int((f.observed == 0).sum()),
        nodes=NODES,
        checks={"young": {"median": np.median(age[f.age < 20])}},
    )
    save(out / f"reference-{sex}.json", dict(scale=scale, reference=rep))


def collect(out, sex, stage, n, coef):
    chunks = []
    for path in sorted((out / f"{stage}-{sex}").glob("*.npz")):
        with np.load(path) as src:
            np.testing.assert_array_equal(src["coefficients"], coef)
            chunks.append({k: src[k] for k in src.files if k != "coefficients"})
    rows = np.concatenate([d["rows"] for d in chunks])
    order = rows.argsort()
    np.testing.assert_array_equal(rows[order], np.arange(n))
    data = {k: np.concatenate([d[k] for d in chunks])[order] for k in chunks[0] if k != "rows"}
    ok = np.isfinite(data["scores"]).any(axis=1)
    np.testing.assert_allclose(
        data["estimated"][ok].sum(1), np.nanmean(data["scores"][ok], axis=1), atol=1e-9
    )
    return data, ok


def validate(db, out, sex, stages=("later", "audit")):
    p, v, keys = records(db, sex)
    validate_panel(p, v, keys, out, sex, stages)


def coverage(observed, coef):
    """Distinguish fully observed equations from the larger Step 14 pool."""
    active = observed.iloc[:, np.asarray(coef) > 0]
    if not len(active.columns):
        raise ValueError("No active terms")
    return dict(
        complete=int(active.all(axis=1).sum()),
        pool_complete=int(observed.all(axis=1).sum()),
        direct_observed=float(active.mean().mean()),
    )


def validate_panel(p, v, keys, out, sex, stages=("later", "audit"), *, deployed=False):
    from studies.reconstruction.frozen import instrument
    from studies.reconstruction.validation import published

    from .combined import SIDES

    selection = read_json(out / f"calibration-{sex}.json")
    fit = read_json(out / f"fit-{sex}.json") if deployed else selection
    assert keys == fit["metrics"]
    coef = np.asarray(fit["coefficients"])
    f = linked(p, v, keys)
    train = f[f.partition.eq("development")]
    if not deployed:
        assert fit["training"] == len(train)
    adjust = AgeBalance.fit(train)
    report = dict(waves=selection["waves"], **coverage(v.loc[train.index, keys].notna(), coef))
    if deployed:
        report.update(adjustment_n=len(train), metrics=keys)
    for stage in stages:
        g = f[f.partition.eq(stage)]
        assert g.index.equals(p[p.index.isin(g.index)].index)
        data, ok = collect(out, sex, stage, len(g), coef)
        q = data["unscaled"][ok]
        np.testing.assert_allclose(q * coef, data["estimated"][ok], atol=1e-10)
        g = g[ok]
        visible = v.loc[g.index, keys]
        discount = fit["discount"] if deployed else 1 / (np.array(fit["overlap"]) ** 2).sum(1)
        scores = dict(
            score=np.nanmean(data["scores"][ok], axis=1),
            mean=q.mean(1),
            calibrated=q @ fit["multipliers"],
            age=g.exam_age.to_numpy(),
            observed=np.nanmean(np.where(visible.notna(), q, np.nan), axis=1),
            rms=np.sqrt((q * q).mean(1)),
            discount=q @ discount,
            individual=q @ fit["individual_coefficients"],
            year_stability=(q * fit["base_coefficients"]) @ fit["stability"],
            overlap=q @ fit["base_coefficients"],
        )
        if not deployed:
            previous = instrument(SIDES[sex - 1])
            previous_keys = [t["metric"] for t in previous["terms"]]
            scores["baseline"] = published(
                previous, v.reindex(index=g.index, columns=previous_keys).to_numpy()
            )
        assert all(np.isfinite(x).all() for x in scores.values())
        contrasts = [
            (k, "mean")
            for k in ("score", "rms", "observed", "discount", "calibrated", "baseline")
            if k in scores
        ]
        test = compare(
            g,
            load()[0],
            scores,
            [
                *contrasts,
                ("score", "calibrated"),
                *([("score", "baseline")] if not deployed else []),
                ("score", "individual"),
                ("score", "year_stability"),
                ("year_stability", "mean"),
                ("score", "overlap"),
                ("overlap", "mean"),
                ("individual", "mean"),
            ],
            weighted=False,
            adjustment=adjust,
        )
        observed = v.loc[g.index, keys].notna()
        complete = observed.iloc[:, coef > 0].all(axis=1).to_numpy()
        if complete.any():
            np.testing.assert_allclose(
                np.nanstd(data["scores"][ok][complete], axis=1), 0, atol=1e-10
            )
        test.update(
            **coverage(observed, coef),
            observed=float(observed.mean().mean()),
            attempted=len(ok),
            unscored=int((~ok).sum()),
        )
        report[stage] = test
        print(sex, stage, test["n"], test["unscored"], test["estimates"]["score"], flush=True)
    filename = "performance" if len(stages) == 2 else stages[0]
    save(out / f"{filename}-{sex}.json", report)


def accuracy(pred, truth, low, high):
    shift = truth - pred
    return dict(
        mae=np.mean(abs(shift)),
        shift=np.mean(shift),
        width=np.mean(high - low),
        coverage=np.mean((low <= truth) & (truth <= high)),
    )


def reveal(db, out, sex, stage="masked"):
    p, v, keys = records(db, sex)
    reveal_panel(p, v, keys, out, sex, stage)


def reveal_panel(p, v, keys, out, sex, stage):
    fit = read_json(out / f"fit-{sex}.json")
    coef = np.asarray(fit["coefficients"])
    scale = Scale(**read_json(out / f"reference-{sex}.json")["scale"])
    x = v.loc[p.partition.eq("later")]
    masked, n = conceal(x, keys, 38580 + sex)
    x = x.loc[n >= 2]
    data, ok = collect(out, sex, stage, len(x), coef)
    ok &= np.isfinite(data["richer"]).any(axis=1)
    hidden = data["hidden"]
    np.testing.assert_array_equal(
        hidden, (x[keys].notna() & masked.loc[x.index, keys].isna()).to_numpy()
    )
    assert hidden.any(axis=1).all()
    actual = np.zeros(len(x))
    for k, b, h in zip(keys, coef, hidden.T, strict=True):
        actual[h] += np.interp(x.loc[h, k], *grid(k, sex)) * b
    raw = data["costs"][ok]
    lo, hi = np.nanpercentile(raw, [2.5, 97.5], axis=1, method="hazen")
    result = accuracy(np.nanmean(raw, axis=1), actual[ok], lo, hi)
    score = data["scores"][ok]
    after = data["richer"][ok]
    full = years(scale, after)
    partial = years(scale, score)
    pred = np.nanmean(partial, axis=1)
    other = years(scale, np.nanmean(score, axis=1))
    target = np.nanmean(full, axis=1)
    a, b = np.nanpercentile(partial, [5, 95], axis=1, method="hazen")
    lo, hi = np.quantile(pred, [0.1, 0.9])
    groups = {
        "all": np.ones(len(pred), bool),
        "lowest": pred <= lo,
        "highest": pred >= hi,
        "middle": (pred >= 35) & (pred < 45),
    }
    subset = {
        name: dict(
            n=int(ix.sum()),
            before=pred[ix].mean(),
            after=target[ix].mean(),
            **accuracy(pred[ix], target[ix], a[ix], b[ix]),
            other_mae=np.mean(abs(other[ix] - target[ix])),
            other_shift=np.mean(target[ix] - other[ix]),
        )
        for name, ix in groups.items()
    }
    report = dict(
        sample="combined",
        sex=sex,
        mask="Random half",
        attempted=len(ok),
        n=int(ok.sum()),
        hidden=int(hidden[ok].sum()),
        **coverage(x[keys].notna(), coef),
        coverage_95_pct=100 * result["coverage"],
        sd=np.nanstd(raw, axis=1).mean(),
        **result,
        years=subset,
    )
    save(out / f"{stage}-{sex}.json", report)
    print(report, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("db", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("sex", type=int)
    parser.add_argument("stage", choices=["reference", "validate", "reveal", "offline"])
    args = parser.parse_args()
    if args.stage == "offline":
        reveal(args.db, args.out, args.sex, "offline")
    else:
        globals()[args.stage](args.db, args.out, args.sex)
