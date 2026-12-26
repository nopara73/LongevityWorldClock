"""Proposed Step 14. Exclude measurements with poor short-term repeatability."""

import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.stats import false_discovery_control, rankdata, t

from lwc.measure import measure
from lwc.screen import FDR
from lwc.source import fixed, linked_wave
from lwc.splits import partition
from research.context import names
from research.fit import AGE_PROBS, spline
from research.results import SHARED

from .curves import SCREEN, survivors
from .files import verify
from .pairs import linked, repeated

TESTS = ("rank", "raw", "centered")


def development():
    """Rebuild just NHANES III. Drop survey design and follow-up before pairing."""
    keys = {SHARED.get(r["metric"], r["metric"]) for r in survivors()}
    people, values, _, _ = measure(linked_wave("III", 18, 79), keys)
    people = people.loc[partition(people).eq("development"), ["wave", "exam_age", "sex"]].copy()
    groups = fixed("III_lab", "DMARETHN").DMARETHN
    groups.index = "III-" + groups.index.astype(int).astype(str)
    people["category"] = groups.loc[people.index]
    if people.category.isna().any():
        raise ValueError("Incomplete comparison of returning participants")
    return SimpleNamespace(people=people, values=values.loc[people.index])


def components(a, b, age, sex=None):
    """Paired ranks and raw readings. No outcomes or survival-model inputs."""
    n = len(a)
    if not (n == len(b) == len(age) and np.isfinite([a, b, age]).all()):
        raise ValueError("Invalid exam pairs")
    knots = np.unique(np.quantile(age, AGE_PROBS))
    x = np.column_stack([np.ones(n), spline(age, knots)])
    if sex is not None:
        if len(sex) != n or not np.isfinite(sex).all():
            raise ValueError("Invalid sex covariate")
        if np.ptp(sex):
            x = np.column_stack([x, sex])
    ranks = (rankdata(np.column_stack([a, b])).reshape(n, 2) - 0.5) * 50 / n
    first = np.column_stack([ranks[:, 0], a])
    second = np.column_stack([ranks[:, 1], b])
    midpoint = (first + second) / 2
    half = (second - first) / 2
    beta, _, df, _ = np.linalg.lstsq(x, midpoint, rcond=None)
    if df >= n:
        return None
    m = ((midpoint - x @ beta) ** 2).sum(axis=0) / (n - df)
    v = half.var(axis=0, ddof=1)
    bias = half.mean(axis=0)
    signal = m - v
    within = 2 * (v + bias**2)
    stable = signal[[0, 1, 0]]
    noise = np.r_[within, 2 * v[0]]
    denom = stable + noise
    reliability = np.divide(stable, denom, out=np.full(3, np.nan), where=denom > 0)
    return dict(
        agreement=reliability,
        stable=stable,
        within=noise,
        shift=2 * bias,
        df=int(df),
        change=np.abs(half[:, 0]) * 2,
    )


def ordering(a, b, age):
    """Same completed age. Ties at either exam cannot count as reversals."""
    i, j = np.triu_indices(len(a), k=1)
    eligible = np.floor(age[i]) == np.floor(age[j])
    i, j = i[eligible], j[eligible]
    direction = np.sign(a[i] - a[j]) * np.sign(b[i] - b[j])
    return dict(
        reversed=int((direction < 0).sum()),
        unchanged=int((direction > 0).sum()),
        tied=int((direction == 0).sum()),
    )


def inference(estimate, replicates, *, greater=False):
    x = np.r_[estimate, replicates]
    n = len(replicates)
    if n < 2 or not np.isfinite(x).all() or np.any(abs(x) >= 1):
        return None
    z = np.arctanh(x)
    se = float(np.sqrt((n - 1) / n * np.sum((z[1:] - z[1:].mean()) ** 2)))
    if not se > 0:
        return None
    df = n - 1
    quantile = t.ppf(0.975, df)
    statistic = (z[0] - np.arctanh(0.5)) / se
    p = t.sf(statistic, df) if greater else t.cdf(statistic, df)
    lo, hi = np.tanh(z[0] + np.array([-1, 1]) * se * quantile)
    return dict(p=float(p), lo=float(lo), hi=float(hi), se_z=se)


def analysis(a, b, age, days):
    arrays = (a, b, age)
    if len(days) != len(a) or not np.isfinite(days).all() or not (days > 0).all():
        raise ValueError("Missing dates")
    point = components(*arrays)
    if point is None:
        return None
    estimates = []
    for i in range(len(a)):
        alt = components(*(np.delete(v, i) for v in arrays)) if len(a) > 2 else None
        estimates.append(alt["agreement"] if alt else np.full(3, np.nan))
    half = float(np.median(days))

    def timing(which):
        sub = components(*(v[which] for v in arrays)) if which.sum() > 1 else None
        result = sub["agreement"][0] if sub else None
        return dict(
            n=int(which.sum()),
            agreement=float(result) if result is not None and np.isfinite(result) else None,
        )

    out = dict(
        n=len(a),
        order=ordering(a, b, age),
        age_terms=point["df"],
        days=half,
        first_day=int(days.min()),
        last_day=int(days.max()),
        age=float(np.median(age)),
        same=100 * float(np.mean(a == b)),
        rank_shift=float(point["shift"][0]),
        raw_shift=float(point["shift"][1]),
        movement=float(point["change"].mean()),
        near=timing(days <= half),
        later=timing(days > half),
    )
    for i, name in enumerate(TESTS):
        value = point["agreement"][i]
        test = inference(value, np.asarray(estimates)[:, i])
        if not np.isfinite(value):
            out[name] = None
            continue
        out[name] = dict(
            agreement=float(value),
            stable=float(point["stable"][i]),
            within=float(point["within"][i]),
            **(test or dict(p=None)),
        )
    return out


def select(rows):
    """Within sex, one hypothesis per distinct quantity. Missing p enters as 1."""
    for sex in (1, 2):
        family = [r for r in rows if r["sex"] == sex]
        if not family:
            continue
        unique = {r["key"]: r for r in family}
        for name in TESTS:

            def value(r, name=name):
                return (r.get(name) or {}).get("p")

            probabilities = [value(r) if value(r) is not None else 1.0 for r in unique.values()]
            adjusted = dict(
                zip(unique, false_discovery_control(probabilities, method="bh"), strict=True)
            )
            for r in family:
                r["family"] = len(unique)
                if value(r) is not None:
                    result = r[name]
                    q = float(adjusted[r["key"]])
                    result["q"] = q
                    result["exclude"] = bool(q <= FDR and result["within"] > result["stable"])
        for r in family:
            main = r.get("rank") or {}
            r["decision"] = (
                "untested" if main.get("p") is None else "exclude" if main["exclude"] else "retain"
            )


def evaluate(study, rep, k, sex):
    second, days = rep
    key = linked(study, second, k, sex)
    if key is None:
        return {}
    eligible, i = key
    people = study.people
    f = people.loc[i]
    a = study.values.loc[i, k].to_numpy(float)
    b = second.loc[i, k].to_numpy(float)
    result = analysis(
        a,
        b,
        f.exam_age.to_numpy(float),
        days.loc[i].to_numpy(float),
    )
    if result is None:
        return {}
    # Look at who returned. Never extrapolate to the whole survey.
    pre = study.values.loc[eligible, k]
    rank = 100 * (pre.rank(method="average") - 0.5) / len(pre)
    original = people.loc[eligible, "category"].value_counts(normalize=True)
    current = f.category.value_counts(normalize=True).reindex(original.index, fill_value=0)
    result.update(
        first_n=len(pre),
        first_age=float(people.loc[eligible, "exam_age"].median()),
        return_rank=float(rank.loc[i].mean()),
        return_sd=float(rank.loc[i].std()),
        first_sd=float(rank.std()),
        composition_gap=100 * float((current - original).abs().max()),
    )
    return result


def run(study, rep):
    info = names()
    estimates = {}
    rows = []
    for item in survivors():
        k, sex = item["metric"], item["sex"]
        raw = SHARED.get(k, k)
        if (raw, sex) not in estimates:
            estimates[raw, sex] = evaluate(study, rep, raw, sex)
        rows.append(
            dict(
                metric=k,
                key=raw,
                sex=sex,
                name=info[k][0],
                unit=info[raw][1],
                **estimates[raw, sex],
            )
        )
        if len(rows) % 40 == 0:
            print(len(rows), "decisions checked", flush=True)
    select(rows)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    verify(args.data)
    study = development()
    rep = repeated(args.data, study)
    rows = run(study, rep)
    days = rep[1].loc[rep[0].index]
    tag = json.loads((SCREEN.parents[1] / "release.json").read_text(encoding="utf8"))["tag"]
    meta = dict(
        screening=tag,
        available=len(days),
        first_day=int(days.min()),
        last_day=int(days.max()),
        median_days=float(days.median()),
        rows=rows,
    )
    args.out.write_text(
        json.dumps(meta, ensure_ascii=False, allow_nan=False, indent=2) + "\n", encoding="utf8"
    )
    for sex in [1, 2]:
        block = [r for r in rows if r["sex"] == sex]
        print(sex, len(block), sum(r["decision"] == "untested" for r in block), "untested")
        print(
            [
                (r["metric"], r["name"], round(r["rank"]["agreement"], 3), round(r["rank"]["q"], 5))
                for r in block
                if r["decision"] == "exclude"
            ]
        )


if __name__ == "__main__":
    main()
