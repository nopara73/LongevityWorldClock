"""Public summary of the selected constrained fit. No participant knots leave the fit.

Confidence limits use the unconstrained pilot. A shape constraint must not
give a perfectly flat segment a fictitious standard error of zero. Keep the
hull of the pilot interval and the constrained estimate. For the approximate
band compare all pairs on an aggregate grid with the same cluster draw.
"""

import numpy as np
from scipy.interpolate import BSpline, CubicHermiteSpline

from .fit import Design, limits
from .smoothing import PENALTIES, solve

SIMULATIONS = 4999
SEED = 28122026


def pilot_influence(problem, points):
    """Jacobian of a pilot contrast to zero, including the joint age fit.

    S = B K^-1 B' denotes smoothing without age terms. The age coefficient
    is (I-Q'SQ)^-1 Q'(I-S)y. Apply its correction to each evaluation row.
    Solve in batches so memory remains linear in the number of observations.
    """
    f = problem
    f.solve()
    reference = BSpline.design_matrix([0.0], f.t, 3).toarray()
    q = f.q
    a = f.B @ f.apply(f.rhs[:, 1:])[f.u] if q.shape[1] else q
    adjustment = np.eye(q.shape[1]) - q.T @ a
    out = []
    for grid in np.array_split(points, max(1, (len(points) + 7) // 8)):
        rhs = np.zeros((f.mat.shape[1], len(grid)), order="F")
        rhs[f.u] = (BSpline.design_matrix(grid, f.t, 3).toarray() - reference).T
        v = f.B @ f.apply(rhs)[f.u]
        z = v + (a - q) @ np.linalg.solve(adjustment, q.T @ v)
        out.append(z)
    return np.column_stack(out)


def band(f, problem, ix, nodes, months, seed):
    """Approximate simultaneous intervals conditional on chosen month and penalty."""
    jac = pilot_influence(problem, nodes / problem.norm)
    errors = problem.y - problem.B @ problem.sol[problem.u] - problem.q @ problem.eta
    value = jac.T @ problem.y
    np.testing.assert_allclose(
        value, problem.fit(nodes / problem.norm) - problem.fit(0.0), rtol=1e-5, atol=2.0e-5
    )
    u = Design.make(f).sum(ix, jac * (errors * months)[:, None])
    eig, vec = np.linalg.eigh(u.T @ u)
    kept = eig > 1e-12 * eig.max()
    if not kept.any():
        raise ValueError("No estimable pilot variance")
    factor = vec[:, kept] * np.sqrt(eig[kept])
    # The first k retained columns need no particular sign. Canonicalize
    # eigenvectors for consistent aggregate output between builds.
    factor *= np.sign(factor[np.argmax(abs(factor), axis=0), np.arange(factor.shape[1])])
    factor[nodes == 0] = 0.0
    order = np.triu_indices(len(nodes), 1)
    gap = factor[order[0]] - factor[order[1]]
    scale = np.linalg.norm(gap, axis=1)
    use = scale > scale.max() * 1e-9
    normalized = gap[use] / scale[use, None]
    rng = np.random.default_rng(seed)
    normals = rng.standard_normal((SIMULATIONS, factor.shape[1]))
    maxima = np.concatenate(
        [np.abs(s @ normalized.T).max(axis=1) for s in np.array_split(normals, 20)]
    )
    crit = float(np.quantile(maxima, 0.95, method="higher"))
    return dict(
        nodes=nodes.tolist(),
        pilot=(value * months).tolist(),
        factor=np.round(factor, 11).tolist(),
        multiplier=crit,
        multiplier_mc=np.quantile(maxima, [0.943, 0.957]).tolist(),
        simulations=SIMULATIONS,
        seed=seed,
    )


def mesh(curve, scale, duration, nodes):
    """Shape-preserving interpolation on a refined aggregate grid in measurement units."""

    def evaluate(x):
        return duration * (curve.spline(x / scale) - curve.spline(0.0))

    def refine(x):
        return np.ravel(x[:-1, None] + np.diff(x)[:, None] * np.array([0.25, 0.5, 0.75]))

    # Probe every occupied polynomial segment as well as the published mesh.
    raw = np.unique(curve.spline.t * scale)
    probes = np.r_[raw, refine(raw)]
    probes = probes[(nodes[0] < probes) & (probes < nodes[-1])]
    for _ in range(20):
        h = evaluate(nodes)
        # Sufficient monotonicity condition on every cubic segment. Using
        # derivatives from the fit avoids a change propagating through the
        # grid when one interval is subdivided.
        d = duration * curve.spline(nodes / scale, 1) / scale
        chord = np.diff(h) / np.diff(nodes)
        for view in (d[:-1], d[1:]):
            view[:] = np.where(
                view * chord <= 0, 0.0, np.sign(view) * np.minimum(abs(view), 3 * abs(chord))
            )
        pred = CubicHermiteSpline(nodes, h, d)
        test = np.r_[probes, refine(nodes)]
        errors = np.abs(pred(test) - evaluate(test))
        bad = errors > 5e-5
        if not bad.any():
            return dict(
                x=nodes.tolist(), y=h.tolist(), slope=d.tolist(), max_error=float(errors.max())
            )
        j = np.unique(np.searchsorted(nodes, test[bad], side="right") - 1)
        nodes = np.unique(np.r_[nodes, 0.5 * (nodes[j] + nodes[j + 1])])
    raise ValueError("Insufficient precision for public curve")


def summary(f, r):
    t = r["winning"]["month"]
    ix = np.flatnonzero(limits(f)[1] >= t)
    m = r["model"]
    # Fit in days per follow-up year for consistent numerical tolerances.
    months = t / 365.25
    y = np.minimum(f.time[ix] - t, 0) / months
    curve, problem, folds, scores = solve(f.age[ix], f.value[ix], y, f.unit[ix])
    lo, _, hi = m["knots"]
    lo, hi = min(lo, 0.0), max(hi, 0.0)
    peak = None if curve.turn is None else float(curve.turn * problem.norm)
    inside = peak is not None and lo < peak < hi
    # Equally spaced nodes cover the tails. More are needed where the
    # measurements concentrate, especially for right-skewed tests.
    xx = f.value[ix]
    from .fit import spline

    expected = (
        np.column_stack((np.ones(len(ix)), spline(f.age[ix], m["age_knots"]))) @ m["age_marker"]
    )
    residual = xx - expected
    assert np.allclose(np.quantile(residual, [0.005, 0.5, 0.995]), m["knots"], atol=1e-8)
    grid = np.unique(
        np.r_[
            np.linspace(lo, hi, 33),
            np.clip(np.quantile(residual, np.linspace(0.005, 0.995, 33)), lo, hi),
            peak if inside else 0.0,
            0.0,
        ]
    )
    # Collapse grid neighbors closer than the numerical input precision.
    important = np.unique([lo, hi, 0.0] + ([peak] if inside else []))
    grid = grid[(np.min(abs(grid[:, None] - important), axis=1) > 1.0e-10 * (hi - lo))]
    grid = np.unique(np.r_[important, grid[np.diff(grid, prepend=-np.inf) > 1e-10 * (hi - lo)]])
    release = mesh(curve, problem.norm, months, grid)
    errors = band(f, problem, ix, grid, months, SEED + r["seed"])
    sse = curve.sse * months**2
    return dict(
        distinct=len(problem.ux),
        knots=len(problem.ux),
        fold_count=folds,
        penalty=float(PENALTIES[scores.argmin()]),
        mse=(scores * months**2).tolist(),
        scale=float(problem.norm),
        split=int(curve.split),
        feasibility=curve.feasible_error,
        turn=peak if inside else None,
        partial=float(1 - sse / m["sse0"]),
        r2=float(1 - sse / m["sst"]),
        sse=float(sse),
        **release,
        **errors,
    )


def predictions(fit, points, reference=0.0, multiplier=None):
    """Estimate and approximate limits for time lived relative to a fixed reading."""
    v = np.asarray(points, dtype=float)
    x = np.asarray(fit["x"])
    if np.any(v < x[0] - 1e-8) or np.any(v > x[-1] + 1e-8) or not x[0] <= reference <= x[-1]:
        raise ValueError("Outside the published range")
    g = CubicHermiteSpline(x, fit["y"], fit["slope"])
    m = g(v) - g(reference)
    z = fit["nodes"]

    # Interpolate the (unconstrained) influence vectors before differencing.
    # This preserves covariance for neighboring readings and a zero contrast.
    def gap(column):
        return np.interp(v, z, column) - np.interp(reference, z, column)

    pilot = gap(fit["pilot"])
    scale = np.sqrt(np.sum([gap(col) ** 2 for col in np.asarray(fit["factor"]).T], axis=0))
    margin = scale * (fit["multiplier"] if multiplier is None else multiplier)
    return m, np.minimum(m, pilot - margin), np.maximum(m, pilot + margin)
