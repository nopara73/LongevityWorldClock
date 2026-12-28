"""Common-scale expected months lost through the selected Step 12 duration.

Average the complete fitted mean over the same development ages at every
reading. The pilot supplies sampling uncertainty for that mean and the
endpoint tangent. Export only aggregates, never unit contributions.
"""

import argparse
import hashlib
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline

from lwc.files import read_json, write_json

from .cohort import Study
from .estimate import result
from .extrapolation import diffusion
from .fit import Design, limits
from .resolution import resolution
from .run import checkpoint, output_path
from .smoothing import age_mat, final_model, subset

GRID = 257


def source():
    return {
        name: hashlib.sha256(
            Path(__file__).with_name(name).read_bytes().replace(b"\r\n", b"\n")
        ).hexdigest()
        for name in ("rms_fit.py", "extrapolation.py", "resolution.py")
    }


def refit(frame, ix, month, fit, solution=None):
    """Reuse the constrained model in memory or restore it from its penalty."""
    if solution is None:
        y = np.minimum(frame.time[ix] - month, 0) / (month / 365.25)
        p, u, _ = subset(frame.age[ix], frame.value[ix], y, np.ones(len(ix), bool))
        p.system(fit["penalty"] * len(ix))
        p.solve()
        g = final_model(p, u)
    else:
        g, p, _, _ = solution
    eta = p.q.T @ (p.y - p.B @ g.spline.c[: len(p.u)])
    z = (np.asarray(fit["x"]) - p.center) / p.norm
    assert p.center == fit["reference"]
    np.testing.assert_allclose(p.norm, fit["scale"], rtol=1e-10)
    np.testing.assert_allclose(
        (g.spline(z) - g.spline(0)) * (month / 365.25), fit["y"], rtol=1e-9, atol=1e-8
    )
    return p, g.spline, eta


def influence(p, u, design, ix, scale, h):
    """Pilot influence of the complete standardized mean and its endpoint slopes.

    For each basis row v before including age, the full derivative is
    J = v + (q-A)(I-q'A)^-1(h'-q'v). The age derivative for a slope is zero.
    Compute the sampling covariance of level and slope at both boundaries
    so that continuation along either tangent includes their covariance.
    """
    p.solve()
    q = p.q
    a = p.B @ p.apply(p.rhs[:, 1:])[p.u] if q.shape[1] else q
    inv = np.eye(q.shape[1]) - q.T @ a
    err = (p.y - p.B @ p.sol[p.u] - q @ p.eta) * scale
    check_mean = 0.0

    def units(rows, age, target):
        nonlocal check_mean
        rhs = np.zeros((p.mat.shape[1], len(rows)), order="F")
        rhs[p.u] = rows.T
        v = p.B @ p.apply(rhs)[p.u]
        j = v + (q - a) @ np.linalg.solve(inv, age[:, None] - q.T @ v)
        fitted = j.T @ p.y
        np.testing.assert_allclose(fitted, target, rtol=1e-5, atol=2e-5)
        check_mean = max(check_mean, float(np.max(abs(fitted - target))) * scale)
        return design.sum(ix, j * err[:, None])

    se = []
    for i in range(0, len(u), 16):
        z = u[i : i + 16]
        rows = BSpline.design_matrix(z, p.t, 3).toarray()
        group = units(rows, h, p.fit(z) + h @ p.eta)
        se.extend(np.linalg.norm(group, axis=0).tolist())

    edge = u[[0, -1]]
    b = BSpline.design_matrix(edge, p.t[1:-1], 2).toarray() / p.w
    slope_rows = np.diff(np.pad(-b, ((0, 0), (1, 1))), axis=1)
    level = units(BSpline.design_matrix(edge, p.t, 3).toarray(), h, p.fit(edge) + h @ p.eta)
    slope = units(slope_rows, np.zeros_like(h), p.fit(edge, 1)) / p.norm
    cov = []
    for j in range(2):
        pair = np.column_stack((level[:, j], slope[:, j]))
        cov.append((pair.T @ pair).tolist())
    check_se = float(np.max(abs(np.linalg.norm(level, axis=0) - np.array(se)[[0, -1]])))
    return dict(se=se, covariance=cov, check_mean=check_mean, check_se=check_se)


def grid(fit, bounds):
    """Full quantifiable range with additional resolution in the center."""
    lo, hi = bounds
    x = np.linspace(lo, hi, GRID)
    extras = np.asarray(fit["nodes"])
    extras = extras[(lo < extras) & (extras < hi)]
    gap = np.min(abs(extras[:, None] - x[None, :]), axis=1)
    return np.sort(np.r_[x, extras[gap > (hi - lo) * 1e-9]])


def build(study, frame, r, smooth, context, *, solution=None):
    month = r["winning"]["month"]
    use = limits(frame)[1] >= month
    ix = np.flatnonzero(use)
    assert len(ix) == r["winning"]["n"]
    m = r["model"]
    p, g, eta = refit(frame, ix, month, smooth, solution)
    scale = month / 365.25
    q, assay = resolution(study, r["metric"], r["sex"], frame, use)
    x = frame.value[ix]
    measured = x[q]
    bounds = [float(measured.min()), float(measured.max())]
    if not bounds[0] < bounds[1]:
        raise ValueError("No quantifiable interval")
    d = grid(smooth, bounds)
    u = np.clip((d - p.center) / p.norm, p.ux[0], p.ux[-1])
    np.testing.assert_allclose(u * p.norm + p.center, d, rtol=1e-9, atol=max(1e-10, p.norm * 1e-10))
    # Average the basis itself. A spline evaluated at mean age is different.
    ages = age_mat(frame.age[ix], m["age_knots"])
    h = ages.mean(axis=0) @ p.anc
    np.testing.assert_allclose(h, p.q.mean(axis=0), atol=1e-9)
    origin = -scale * (g(0.0) + h @ eta)
    np.testing.assert_allclose(origin, -scale * np.mean(g(0.0) + p.q @ eta), atol=1e-8)
    info = influence(p, u, Design.make(frame), ix, scale, h)
    low = {}
    if r["metric"] in (106, 1125):
        died = frame.died[ix] & (frame.time[ix] <= month + 1e-10)
        for pct in (1, 10):
            end = np.percentile(measured, pct, method="inverted_cdf")
            subset_ = q & (x <= end)
            low[str(pct)] = dict(
                value=float(end), n=int(subset_.sum()), deaths=int((died & subset_).sum())
            )
    return dict(
        month=month,
        origin=float(origin),
        age_basis_mean=ages.mean(axis=0).tolist(),
        grid=d.tolist(),
        slopes=(-scale * g(u[[0, -1]], 1) / p.norm).tolist(),
        diffusion=diffusion(x, ages, -scale * p.y),
        **info,
        assay=assay,
        quantified=int(q.sum()),
        bounds=bounds,
        low_end=low,
        illustration=context,
    )


def binding(root, k, s):
    return {
        folder: hashlib.sha256((root / folder / f"{k}-{s}.json").read_bytes()).hexdigest()
        for folder in ("estimates", "illustrations")
    }


def load(root, k, s):
    row = read_json(root / "rms" / f"{k}-{s}.json")
    if row["code"] != source() or row["binding"] != binding(root, k, s):
        raise ValueError(f"Outdated RMS evidence {k}/{s}")
    return row["data"]


def run(root, metrics=None, shard=0, shards=1):
    if not 0 <= shard < shards:
        raise ValueError("Invalid shard")
    root = checkpoint(root)
    dest = root / "rms"
    dest.mkdir(exist_ok=True)
    sig = source()
    study = Study()

    def priority(r):
        return (r["metric"] not in (106, 1125, 53, 109, 87, 31), r["metric"], r["sex"])

    rows = sorted(study.rows, key=priority)[shard::shards]
    for r in rows:
        k, s = r["metric"], r["sex"]
        if metrics and k not in metrics:
            continue
        obs = read_json(output_path(root, "primary", k, s))
        if not obs.get("model"):
            continue
        tic = time.monotonic()
        c = result(root, k, s, obs)
        path = dest / f"{k}-{s}.json"
        if path.exists():
            load(root, k, s)
            continue
        ctx = read_json(root / "illustrations" / path.name)
        try:
            data = build(study, study.frame(k, s), obs, c, ctx)
        except Exception as exc:
            raise RuntimeError(f"Full mean fit failed for {k}/{s}") from exc
        if sig != source():
            raise ValueError("Program changed during estimation")
        tmp = path.with_suffix(".part")
        write_json(tmp, dict(binding=binding(root, k, s), code=sig, data=data))
        tmp.replace(path)
        print(k, s, data["quantified"], round(time.monotonic() - tic, 2), flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("work", type=Path)
    cli.add_argument("--metrics", type=int, nargs="+")
    cli.add_argument("--shard", type=int, default=0)
    cli.add_argument("--shards", type=int, default=1)
    args = cli.parse_args()
    run(args.work, args.metrics, args.shard, args.shards)
