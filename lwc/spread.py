"""Spread influence over the score-stable panel, using development data alone."""

import numpy as np
from scipy.optimize import minimize

from .combined import grid


def gini_difference(values):
    """Mean absolute difference over all distinct unordered pairs, including ties."""
    u = np.sort(np.asarray(values, float))
    n = len(u)
    if n < 2 or not np.isfinite(u).all():
        raise ValueError("Missing measured differences")
    return float((2 * np.arange(n) - n + 1) @ (u - u[0]) * (2 / (n * (n - 1))))


def measured_gaps(population, readings, sex, fit):
    """All recorded development terms, before requiring mortality linkage."""
    p = population[population.partition.eq("development")]
    if not p.index.is_unique or not p.sex.eq(sex).all():
        raise ValueError("Invalid development sample")
    gaps, counts = [], []
    for k, coef in zip(fit["metrics"], fit["base_coefficients"], strict=True):
        observed = readings.loc[p.index, k].dropna().to_numpy(float)
        counts.append(len(observed))
        gaps.append(gini_difference(coef * np.interp(observed, *grid(k, sex))))
    if np.any(np.asarray(counts) < fit["measured"]):
        raise ValueError("Different measured development panel")
    return np.array(gaps), counts


def moments(ps, q):
    """First and uncentered second moments of the signed comparison vectors."""
    if q.shape[0] != ps.n or not np.isfinite(q).all() or np.any(ps.w < 0):
        raise ValueError("Invalid comparisons")
    l1 = np.zeros(q.shape[1])
    m = np.zeros((len(l1), len(l1)))
    mass = ps.w.sum()
    if not np.isfinite(mass) or mass <= 0:
        raise ValueError("Empty mortality comparisons")
    for start in range(0, len(ps.w), 32768):
        idx = slice(start, start + 32768)
        delta = q[ps.earlier[idx]] - q[ps.later[idx]]
        weights = ps.w[idx] / mass
        l1 += weights @ delta
        m += delta.T @ (weights[:, None] * delta)
    return l1, (m + m.T) / 2


def describe(w, g, l1, m, v, n):
    if w @ m @ w <= 0 or w @ v @ w <= 0:
        raise ValueError("Zero score variation")
    scaled = w / np.sqrt(w @ m @ w)
    effects = scaled * g
    return dict(
        signed_gap=float(l1 @ scaled),
        movement=float(np.sqrt(2 * (w @ n @ w) / (w @ v @ w))),
        influence=effects.tolist(),
        objective=float(effects @ effects),
    )


def minimize_influence(g, l1, m, v, n, b):
    """Only positive Step 20 terms enter. Scale coordinates by each term's RMS gap."""
    scale = np.sqrt(np.diag(m))
    if min(scale) <= 0 or np.any(b <= 0) or np.any(g <= 0):
        raise ValueError("Undefined scaling or measured variation")
    initial = b / np.sqrt(b @ m @ b)
    limit = l1 @ initial
    radius = np.outer(scale, scale)
    A = m / radius
    L = l1 / scale
    P = (n - (b @ n @ b) / (b @ v @ b) * v) / radius
    diag = (g / scale) ** 2
    res = minimize(
        lambda x: (diag * x) @ x,
        initial * scale,
        jac=lambda x: 2 * diag * x,
        method="SLSQP",
        bounds=[(0, None)] * len(b),
        constraints=[
            dict(type="eq", fun=lambda x: x @ A @ x - 1, jac=lambda x: 2 * A @ x),
            dict(type="ineq", fun=lambda x: L @ x - limit, jac=lambda x: L),
            dict(type="ineq", fun=lambda x: -x @ P @ x, jac=lambda x: -2 * P @ x),
        ],
        options=dict(ftol=1e-11, maxiter=1100),
    )
    if not res.success or not np.isfinite(res.x).all():
        raise ValueError(res.message)
    x = res.x.copy()
    if abs(x @ A @ x - 1) > 1e-9 or x.min() < 0:
        raise ValueError("Invalid comparison scale")
    # SLSQP's active lower bounds can retain machine precision residue.
    tiny = x <= np.finfo(float).eps * len(x) * x.max()
    residue = float(x[tiny].max(initial=0.0))
    x[tiny] = 0.0
    if abs(x @ A @ x - 1) > 1e-9:
        raise ValueError("Invalid comparison scale after clearing numerical residue")
    w = x / scale
    before = describe(b, g, l1, m, v, n)
    after = describe(w, g, l1, m, v, n)
    if (
        after["signed_gap"] < before["signed_gap"] - 1.0e-9
        or after["movement"] > before["movement"] + 1.0e-9
        or after["objective"] > before["objective"] + 1.0e-9
    ):
        raise ValueError("Spread violates a benchmark after clearing numerical residue")
    return w, dict(before=before, after=after, iterations=int(res.nit), bound_residue=residue)


def fit_spread(ps, q, v, n, g, benchmark):
    b = np.asarray(benchmark, float)
    if not np.isfinite(b).all() or np.any(b < 0) or not np.any(b > 0):
        raise ValueError("Invalid repeatability benchmark")
    use = b > 0
    l1, m = moments(ps, q[:, use])
    subset = np.ix_(use, use)
    w = np.zeros_like(b)
    w[use], info = minimize_influence(g[use], l1, m, v[subset], n[subset], b[use])
    w /= w.mean()
    # Recheck with actual pairs after zero handling and normalization.
    for tag, vector in (("before", b), ("after", w)):
        z = q @ vector
        d = z[ps.earlier] - z[ps.later]
        norm = np.sqrt(ps.w @ (d * d) / ps.w.sum())
        stats = info[tag]
        np.testing.assert_allclose(
            stats["signed_gap"], ps.w @ d / ps.w.sum() / norm, atol=1e-11, rtol=0
        )
        np.testing.assert_allclose(
            stats["movement"],
            np.sqrt(2 * (vector @ n @ vector) / (vector @ v @ vector)),
            atol=1e-11,
            rtol=0,
        )
        np.testing.assert_allclose(stats["influence"], (g * vector / norm)[use], atol=1e-11, rtol=0)
        stats.update(c_index=ps.c(z), influence=(g * vector / norm).tolist(), rms_gap=float(norm))
    info.update(measured_gaps=g.tolist(), factors=w.tolist())
    return info


def apply_spread(fit, info):
    if "spread" in fit:
        raise ValueError("Spread already applied")
    b = np.asarray(fit["stability"])
    w = np.asarray(info["factors"])
    if (
        w.shape != b.shape
        or not np.isfinite(w).all()
        or min(w) < 0
        or np.any(w[b == 0])
        or abs(w.mean() - 1) > 1.0e-12
    ):
        raise ValueError("Invalid Step 21 panel")
    np.testing.assert_allclose(
        info["before"]["c_index"], fit["constraint"]["achieved"], rtol=0, atol=1.0e-11
    )
    fit.update(spread=info, coefficients=(np.asarray(fit["base_coefficients"]) * w).tolist())
