"""Absolute loss and full-mean uncertainty at the selected Step 12 duration.

Reconstruct the exact spline intercept and joint age terms. Recover the
unrestricted pilot's level influence, not a contrast with the mean reading.
Store aggregate norms and coordinates sufficient to evaluate the sampling
error at different ages without releasing per-person or per-cluster data.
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
        for name in ("rms_fit.py", "resolution.py")
    }


def refit(frame, ix, month, fit):
    """Use the selected smoothing penalty, refitting once on the full sample."""
    y = np.minimum(frame.time[ix] - month, 0) / (month / 365.25)
    p, u, _ = subset(frame.age[ix], frame.value[ix], y, np.ones(len(ix), bool))
    p.system(fit["penalty"] * len(ix))
    p.solve()
    g = final_model(p, u)
    eta = p.q.T @ (p.y - p.B @ g.spline.c[: len(p.u)])
    # Check the constrained estimate against the entire public summary.
    x = np.asarray(fit["x"])
    np.testing.assert_allclose(p.norm, fit["scale"], rtol=1e-10)
    np.testing.assert_allclose(
        (g.spline(x / p.norm) - g.spline(0)) * (month / 365.25), fit["y"], rtol=1e-9, atol=1e-8
    )
    return p, g.spline, eta


def influence(p, u, design, ix, scale, ages):
    """Decompose the design-adjusted full Jacobian norm on the age basis.

    J = v + (q-A)(I-q'A)^-1(h'-q'v). For each evaluation point the
    dependence on h is linear. Orthogonal projection of the cluster sums
    yields ||J||² = ||b + R age||² + d², where age includes the intercept.
    All contributions include the pilot residuals in months.
    """
    p.solve()
    q = p.q
    a = p.B @ p.apply(p.rhs[:, 1:])[p.u] if q.shape[1] else q
    inv = np.eye(q.shape[1]) - q.T @ a
    correction = np.linalg.solve(inv.T, (q - a).T).T
    err = (p.y - p.B @ p.sol[p.u] - q @ p.eta) * scale

    def aggregate(j):
        return design.sum(ix, j * err[:, None])

    # The full-mean derivative includes the change in the estimated age term.
    basis = aggregate(correction)
    orth, upper = np.linalg.qr(basis, mode="reduced")
    rot = upper @ p.anc.T
    projected = []
    probe = ages @ p.anc
    max_error = 0.0
    max_norm_error = 0.0
    for i in range(0, len(u), 16):
        z = u[i : i + 16]
        rhs = np.zeros((p.mat.shape[1], len(z)), order="F")
        rhs[p.u] = BSpline.design_matrix(z, p.t, 3).toarray().T
        v = p.B @ p.apply(rhs)[p.u]
        qt = q.T @ v
        base = v - correction @ qt
        unit = aggregate(base)
        b = orth.T @ unit
        d = np.linalg.norm(unit - orth @ b, axis=0)
        projected.append(np.column_stack((d, b.T)))
        # Independently evaluate the stated Jacobian, using the full basis.
        # Alternate ages along the mesh, including both ends of the age range.
        rows = np.arange(i, i + len(z)) % len(probe)
        h = probe[rows].T
        direct = v + (q - a) @ np.linalg.solve(inv, h - qt)
        expected = p.fit(z) + h.T @ p.eta
        y = direct.T @ p.y
        np.testing.assert_allclose(y, expected, rtol=1e-5, atol=2e-5)
        direct_se = np.linalg.norm(aggregate(direct), axis=0)
        compressed = np.sqrt(d * d + np.sum((b + rot @ ages[rows].T) ** 2, axis=0))
        np.testing.assert_allclose(compressed, direct_se, rtol=1e-9, atol=1e-9)
        max_error = max(max_error, float(np.max(abs(y - expected))) * scale)
        max_norm_error = max(max_norm_error, float(np.max(abs(direct_se - compressed))))
    return dict(
        rotation=rot.tolist(),
        influence=np.vstack(projected).tolist(),
        check_mean=max_error,
        check_se=max_norm_error,
    )


def grid(fit):
    """Regular coverage with additional points where observations concentrate."""
    edge = fit["x"]
    x = np.linspace(edge[0], edge[-1], GRID)
    extras = np.asarray(fit["nodes"])
    gap = np.min(abs(extras[:, None] - x[None, :]), axis=1)
    return np.sort(np.r_[x, extras[gap > (edge[-1] - edge[0]) * 1e-9]])


def build(study, frame, r, smooth, context):
    month = r["winning"]["month"]
    use = limits(frame)[1] >= month
    ix = np.flatnonzero(use)
    assert len(ix) == r["winning"]["n"]
    m = r["model"]
    p, g, eta = refit(frame, ix, month, smooth)
    scale = month / 365.25
    # Convert the centered public survival contrast back to an absolute loss.
    coef = p.anc @ eta
    coef[0] += g(0.0)
    loss = -scale * coef
    q, assay = resolution(study, r["metric"], r["sex"], frame, use)
    x = frame.value[ix]
    measured = x[q]
    d = grid(smooth)
    u = np.clip(d / p.norm, p.ux[0], p.ux[-1])
    np.testing.assert_allclose(u * p.norm, d, rtol=1e-9, atol=max(1e-10, p.norm * 1e-10))
    ages = age_mat([m["age_knots"][0], context["age"], m["age_knots"][-1]], m["age_knots"])
    # Age at measurement remains on the research side of the interface.
    np.testing.assert_allclose(
        ages @ loss, -(g(0.0) + ages @ p.anc @ eta) * scale, rtol=1e-9, atol=1e-9
    )
    info = influence(p, u, Design.make(frame), ix, scale, ages)
    near = abs(frame.age[ix] - context["age"]) <= context["radius"]
    # Numerical examples must be supported by a reported result, not a fill.
    local = x[q & near]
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
        origin=loss.tolist(),
        grid=d.tolist(),
        **info,
        assay=assay,
        quantified=int(q.sum()),
        bounds=[float(measured.min()), float(measured.max())],
        local=[float(local.min()), float(local.max())] if len(local) else None,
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
