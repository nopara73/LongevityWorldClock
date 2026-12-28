"""Independent arithmetic checks using only development data and aggregate outputs.

Construct a natural-spline basis by interpolation and fit a single least-squares
model. The comparison range for the short judgments is checked independently too.
"""

import argparse
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

from lwc.files import write_json

from .cohort import Study
from .intake import baseline as samples
from .medical import judgments
from .results import SHARED, fetch, ident


def basis(x, knots):
    """Natural cubic interpolation at knots, with explicit linear extrapolation."""
    k = len(knots)
    if k == 1:
        return np.ones((len(x), 1))
    s = CubicSpline(knots, np.eye(k), bc_type="natural")
    edge = np.clip(x, knots[0], knots[-1])
    return s(edge) + (x - edge)[:, None] * s(edge, 1)


def residual(a, b):
    return b - a @ np.linalg.lstsq(a, b, rcond=None)[0]


def mask(f, t):
    return (~f.delayed & (f.limit >= t)) & (f.died | (f.time >= t - 1e-10))


def direct(f, t):
    people = mask(f, t)
    age = f.age[people]
    grip = f.value[people]
    y = np.where(f.died[people], np.minimum(t, f.time[people]), t)
    a = basis(age, np.unique(np.percentile(age, [0, 25, 50, 75, 100])))
    x = residual(a, grip)
    knots = np.percentile(x, [0.5, 50, 99.5])
    b = basis(x, knots)[:, 1:]
    z = np.column_stack((a, b))
    c = np.linalg.lstsq(z, y, rcond=None)[0]
    base = residual(a, y)
    full = y - z @ c
    straight = residual(np.column_stack((a, x)), y)
    s = base @ base
    out = dict(
        n=int(people.sum()),
        deaths=int((f.died[people] & (f.time[people] <= t + 1e-10)).sum()),
        r2_age=float(1 - s / np.var(y) / len(y)),
        r2=float(1 - (full @ full) / np.var(y) / len(y)),
        partial=float(1 - (full @ full) / s),
        line=float(1 - (straight @ straight) / s),
    )
    # Two-stage aggregation. Use all sampled clusters, including domain
    # zeros. This direct sandwich does not compress paired strata.
    u = residual(a, b) * base[:, None]
    group = np.zeros((len(f.stratum), 2))
    np.add.at(group, f.unit[people], u)
    h = group.sum(axis=0)
    V = group.T @ group
    counts = np.bincount(f.stratum)
    multi = counts > 1
    if multi.any():
        totals = np.zeros((len(counts), 2))
        np.add.at(totals, f.stratum, group)
        for size in np.unique(counts[multi]):
            selection = counts == size
            block = group[selection[f.stratum]]
            q = totals[selection]
            V += (block.T @ block - q.T @ q) / (size - 1)
    direction = np.linalg.solve(V, h)
    endpoints = CubicSpline(knots, np.eye(3)[:, 1:], bc_type="natural")(knots[::2], 1)
    left, right = endpoints @ direction
    if left < 0 < right:
        # Solve in knot-height coordinates, independent of the slopes
        # parameterization used in the search and compiled refits.
        edges = endpoints[:, ::-1] * [-1, 1]
        out["stat"] = max(float((h @ v) ** 2 / (v @ V @ v)) for v in edges)
    else:
        out["stat"] = float(h @ direction)
    return out


def compare(truth, ref, errors):
    for k, v in truth.items():
        error = abs(ref[k] - v) / max(1.0, abs(v))
        if error > 2.0e-6:
            raise ValueError(f"Check {k} at {ref['month']} months. {ref[k]} vs {v}")
        errors[k] = max(errors.get(k, 0.0), error)


def check_reference(f, t, context):
    """Recover the published example range from the actual eligible development records."""
    keep = mask(f, t)
    years = f.age[keep]
    near = min(20, len(years))
    age = 60
    if not min(years) <= age <= max(years) or sum(abs(years - age) <= 5) < near:
        age = max(min(years), min(max(years), round(float(np.quantile(years, 0.5)))))
    radius = max(5, int(np.ceil(np.sort(abs(years - age))[near - 1])))
    readings = f.value[keep][abs(years - age) <= radius]
    assert abs(context["age"] - age) < 1.0e-6 and context["radius"] == radius
    assert context["n"] == len(readings)
    np.testing.assert_allclose(context["bounds"], np.percentile(readings, [0.5, 99.5]), rtol=1e-9)


def checks(path, partial=False):
    d = Study()
    baseline = samples()
    errors = {}
    n = 0
    completed = 0
    contexts = {} if partial else judgments()
    checked = 0
    months = 0
    out = {}
    for r in sorted(d.rows, key=ident):
        k, s = ident(r)
        if partial and not (path / "primary" / f"{k}-{s}.json").exists():
            continue
        a = fetch(path, "primary", k, s)
        f = d.frame(k, s)
        older = baseline[(k, s)]
        assert len(f) == a["n"] == older["n"]
        assert int(f.died.sum()) == a["deaths"] == older["deaths"]
        assert np.isfinite(f.age).all() and min(f.age, default=18) >= 18
        assert (f.time >= 0).all() and np.isfinite(f.value).all()
        completed += 1
        if (k, s) in contexts:
            source = SHARED.get(k, k)
            values, study = (
                (f, a) if source == k else (d.frame(source, s), fetch(path, "primary", source, s))
            )
            check_reference(values, study["winning"]["month"], contexts[k, s]["context"])
            checked += 1
        if a.get("shared"):
            continue
        t = a["winning"]
        if t is None:
            continue
        try:
            compare(direct(f, t["month"]), t, errors)
        except ValueError as exc:
            raise RuntimeError((k, s)) from exc
        n += 1
        if (k, s) == (53, 1):
            for row in a["search"]:
                compare(direct(f, row["month"]), row, errors)
                months += 1
    assert checked == len(contexts)
    out.update(
        examples=checked,
        fits=n,
        entered=completed,
        grip_months=months,
        maximum_scaled_disagreement=errors,
    )
    print(out, flush=True)
    return out


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("cache", type=Path)
    cli.add_argument("--partial", action="store_true")
    cli.add_argument("--out", type=Path)
    args = cli.parse_args()
    if args.partial and args.out:
        raise ValueError("Only the complete set belongs in the published checks")
    report = checks(args.cache, args.partial)
    if args.out:
        write_json(args.out, report)
