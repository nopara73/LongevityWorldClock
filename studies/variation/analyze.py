"""Translate variation into the same age-adjusted ranks and apparent hazard shifts."""

import argparse
import json
from dataclasses import asdict
from pathlib import Path

import numpy as np
from scipy.special import ndtri

from lwc import measure
from research.cohort import Study
from research.fit import limits
from research.results import SHARED

from .challenges import WAIST, move_waist, options
from .components import DERIVED, propagate
from .curves import SCREEN, calculate
from .evidence import scales
from .files import verify
from .pairs import grip_attempts, pairs, repeated, urine_collection


def contrast_summary(contrast, choice=False):
    points, months, log_hr, clipped = contrast
    # A submitted result can always be the original. Choose on months,
    # separately from the exploratory Cox fit. Include all no-ops in the mean.
    take = (months > 0) if choice else np.ones(len(points), bool)
    result = dict(
        points=float(np.mean(points * take)),
        hazard=None,
        clipped=100 * float(np.mean(clipped)),
        improves=100 * float(np.mean(months > 0)),
        months=float(np.mean(months * take)),
        opposite=None,
    )
    if log_hr is not None:
        if choice:
            result["hazard"] = float(np.mean(-100 * np.expm1(np.where(take, log_hr, 0))))
        else:
            # Symmetric under swapping the order of two measurements.
            result["hazard"] = float(np.mean(-100 * np.expm1(-np.abs(log_hr))))
        result["opposite"] = 100 * float(np.mean((log_hr * months > 0) & take))
    return result


def mean_finite(x):
    valid = np.isfinite(x)
    return float(np.mean(x[valid])) if valid.any() else None


def modeled(c, a, b, *, choice=False):
    delta = c.contrasts(a, b, c.ages, within=True)
    years = c.by_year(a, b, c.ages, within=True)
    result = contrast_summary(delta, choice)
    result["by_year"] = mean_finite(years * (delta[1] > 0) if choice else years)
    return result, delta[1]


def difference(v, scale, z):
    # Two independent normal measurement errors differ by sqrt(2) SD.
    # For proportional error, work on the log scale and preserve positivity.
    half = scale.magnitude * z / np.sqrt(2)
    if scale.unit == "SD":
        return v - half, v + half
    if scale.unit != "CV%":
        raise ValueError(scale)
    log_step = np.sqrt(np.log1p((scale.magnitude / 100) ** 2)) * z / np.sqrt(2)
    return v * np.exp(-log_step), v * np.exp(log_step)


def integral(c, nodes, endpoints):
    """Midpoint quadrature over the absolute difference. No new outcome fit."""
    numbers = []
    for z in ndtri(0.5 + 0.5 * (np.arange(nodes) + 0.5) / nodes):
        a, b = endpoints(z)
        numbers.append(modeled(c, a, b)[0])
    return {
        key: float(np.mean([x[key] for x in numbers])) if numbers[0][key] is not None else None
        for key in ("points", "hazard", "opposite", "clipped", "by_year")
    }


def translate(c, scale, nodes=32, waist=None, ratio=None):
    if scale is None:
        return None

    def pair(z):
        a, b = difference(c.values if waist is None else waist, scale, z)
        if c.row["metric"] == 135:
            a = np.maximum(a, 0)
        if c.row["metric"] == 142:
            a = np.maximum(a, 1)
        if waist is not None:
            k, s = c.row["metric"], c.row["sex"]
            a, b = (move_waist(k, s, c.values, waist, w - waist, ratio) for w in [a, b])
            if k == 36:
                a = np.minimum(a, c.values * 100 / (36 - 12 * (s - 1) + 20 / ratio))
        return a, b

    return dict(**asdict(scale), **integral(c, nodes, pair))


def best(c, waist=None, ratio=None, values=None):
    """Compare separate challenges per person; do not add their effects."""
    k, s = c.row["metric"], c.row["sex"]
    x = c.values
    interventions = []
    best_x = x.copy()
    best_months = np.zeros(len(x))
    for item in options(k, s):
        if item.kind == "waist":
            target = move_waist(k, s, x, waist, item.size, ratio)
        elif item.kind == "calcium":
            calcium, albumin = values[115].to_numpy(float), values[123].to_numpy(float)
            np.testing.assert_allclose(x, calcium + 0.8 * (4 - albumin))
            target = calcium * item.size + 0.8 * (4 - albumin * item.other)
        elif item.kind == "add":
            target = x + item.size
        elif item.kind == "factor":
            target = x * item.size
        else:
            raise ValueError(item)
        invalid = np.zeros(len(x), bool)
        if k == 36:
            invalid = 36 - 12 * (s - 1) + 20 / (ratio * (1 + item.size / waist)) >= 100
            target = np.where(invalid, x, target)
        if k == 83:
            target = np.minimum(1, target)
        if k == 1022:
            target = np.minimum(100, target)
        if k == 142:
            target = np.maximum(1, target)
        if k == 692:
            # Circular direction. Avoid claiming a huge linear displacement
            # from an axis crossing the reporting boundary.
            target = np.minimum(180, target)
        if not np.isfinite(target).all():
            raise ValueError(f"Missing component for {k}, sex {s}")
        result, months = modeled(c, x, target, choice=True)
        unconditional = contrast_summary(c.contrasts(x, target, c.ages, within=True))
        interventions.append(
            dict(
                **asdict(item),
                **result,
                all_points=unconditional["points"],
                all_hazard=unconditional["hazard"],
                invalid=int(invalid.sum()),
            )
        )
        take = months > best_months
        best_x[take] = target[take]
        best_months[take] = months[take]
    if not interventions:
        return None
    return dict(**modeled(c, x, best_x, choice=True)[0], scenarios=interventions)


def same_people(study, c):
    k, s = c.row["metric"], c.row["sex"]
    if k not in DERIVED and k not in WAIST:
        return None
    raw = SHARED.get(k, k)
    frame = study.frame(raw, s)
    records, _ = study.records(raw)
    i = records.index[records.sex.eq(s)][limits(frame)[1] >= c.row["winning"]["month"]]
    np.testing.assert_allclose(study.values.loc[i, raw], c.values)
    return study.values.loc[i]


def paired(c, data):
    if data is None:
        return None
    a, b, ages, days, reference_age, population = data
    low, high = c.ages.min(), c.ages.max()
    keep = (ages >= low) & (ages <= high)
    if not keep.any():
        return None
    a, b, ages, days = (arr[keep] for arr in (a, b, ages, days))
    change = c.contrasts(a, b, ages)
    alternative = c.by_year(a, b, ages)
    if not np.isfinite(alternative).any():
        raise ValueError("No reference years for repeat exams")
    return dict(
        n=len(a),
        all_pairs=len(keep),
        population=population,
        reference_age=reference_age,
        age=float(np.median(ages)),
        days=float(np.median(days)),
        same=100 * float(np.mean(a == b)),
        median_raw=float(np.median(np.abs(a - b))),
        by_year_n=int(np.isfinite(alternative).sum()),
        by_year=float(np.nanmean(alternative)),
        by_year_choice=float(np.nanmean(alternative * (change[1] > 0))),
        median_points=float(np.median(change[0])),
        p90_points=float(np.quantile(change[0], 0.9)),
        repeat=contrast_summary(change),
        choice=contrast_summary(change, choice=True),
    )


def analyze(study, rep, c, nodes):
    r = c.row
    k, s = r["metric"], r["sex"]
    w = r["winning"]
    summary = {key: r[key] for key in ("metric", "sex", "name", "unit", "direction")}
    summary.update({key: w[key] for key in ("n", "month", "deaths")})
    bio, tech, alternates = scales(k, s)
    values = same_people(study, c)
    waist = values[20].to_numpy(float) if k in WAIST else None
    ratio = values[31].to_numpy(float) if k == 36 else None
    partial = None
    if waist is not None and k != 20:
        partial = translate(c, scales(20, s)[1], nodes, waist, ratio)
    attempts = None
    if k in (53, 7074):
        a, b, ages = grip_attempts(study, c)
        delta = c.contrasts(a, b, ages)
        attempts = dict(n=len(ages), kg=float(np.mean(b - a)), **contrast_summary(delta))
    collection = None
    if k in (118, 1239, 1275):
        a, b, ages = urine_collection(study, c)
        collection = dict(
            n=len(ages),
            by_year=mean_finite(c.by_year(a, b, ages)),
            **contrast_summary(c.contrasts(a, b, ages)),
        )
    summary.update(
        by_year_n=sum(len(c.years[y]) for y, (v, _) in c.year_reference.items() if len(v) > 1),
        cox=c.status,
        coefficients=c.coef.tolist() if c.coef is not None else None,
        game=best(c, waist, ratio, values),
        biological=translate(c, bio, nodes) or propagate(c, values, "biological", integral, nodes),
        analytical=translate(c, tech, nodes) or propagate(c, values, "analytical", integral, nodes),
        alternatives={key: translate(c, value, nodes) for key, value in alternates.items()},
        waist_only=partial,
        attempts=attempts,
        collection=collection,
        paired=paired(c, pairs(study, rep, k, s)),
    )
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, help="NHANES III second exam directory")
    parser.add_argument("out", type=Path)
    parser.add_argument("--cache", type=Path, help="Verified measurement cache")
    parser.add_argument("--nodes", type=int, default=64)
    args = parser.parse_args()
    if args.nodes < 1:
        parser.error("The number of quadrature intervals must be positive")
    verify(args.data)
    if args.cache:
        measure.CACHE = args.cache
    study = Study()
    repeat = repeated(args.data, study)
    rows = []
    for c in calculate(study):
        rec = analyze(study, repeat, c, args.nodes)
        rows.append(rec)
        if len(rows) % 20 == 0:
            print("Reconciled", len(rows), flush=True)
    tag = json.loads((SCREEN.parents[1] / "release.json").read_text(encoding="utf-8"))["tag"]
    report = {"screening": tag, "nodes": args.nodes, "rows": rows}
    args.out.write_text(
        json.dumps(report, allow_nan=False, ensure_ascii=False, indent=2) + "\n", encoding="utf8"
    )
    print(
        len(rows),
        "rows",
        {
            key: sum(r[key] is not None for r in rows)
            for key in ("game", "biological", "analytical", "paired")
        },
    )


if __name__ == "__main__":
    main()
