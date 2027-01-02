"""Spread influence over the years-based repeatability panel, using development data alone."""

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


def minimize_influence(g, l1, m, b, ages):
    """Minimize measured influence at fixed mortality separation and retest quality.

    Work in coordinates scaled by each term's RMS mortality gap. Normalize the
    signed gap and influence by the actual RMS gap at every trial. A linear
    normalization keeps the irrelevant global scale fixed. Convert back to the
    production normalization before constructing the reference, including zeros.
    """
    from .year_stability import statistics

    use = b > 0
    scale = np.sqrt(np.diag(m))
    if min(scale) <= 0 or np.any(g <= 0):
        raise ValueError("Undefined scaling or measured variation")
    initial = b[use] * scale
    initial /= initial.sum()
    A = m / np.outer(scale, scale)
    L = l1 / scale
    diag = (g / scale) ** 2

    def loss(x):
        v = A @ x
        value = (diag * x) @ x / (x @ v)
        return value, 2 * (diag * x - value * v) / (x @ v)

    def gap(x):
        v = A @ x
        norm = np.sqrt(x @ v)
        value = L @ x / norm
        return value, L / norm - value * v / (norm * norm)

    target = gap(initial)[0]
    original = statistics(ages.verify(b))
    cache = {}

    def retest(x):
        key = x.tobytes()
        if key not in cache:
            # Resolve active bounds in optimization coordinates, before scoring.
            tiny = x <= np.finfo(float).eps * len(x) * x.max()
            residue = float(x[tiny].max(initial=0.0))
            w = np.zeros_like(b)
            w[use] = np.where(tiny, 0.0, x) / scale
            rate = w.mean()
            w /= rate
            y, _, deriv = ages.evaluate(w)
            jac = (deriv[:, use] - (deriv @ w)[:, None] / len(b)) / (scale * rate)
            cache[key] = statistics(y), jac, w, residue
            if len(cache) % 10 == 0:
                print("Influence search", len(cache), cache[key][0], flush=True)
        return cache[key]

    np.testing.assert_allclose(retest(initial)[0], original, atol=1e-6, rtol=0)
    # Minimize with local models of the two empirical year statistics. Reduce
    # step size whenever a linear prediction fails the actual years check.
    sign = np.array([-1.0, 1.0])
    center = initial.copy()
    curvature = 100.0
    status = "Proposal budget reached"

    def propose(center, curvature):
        value, jac = retest(center)[:2]

        def limits(x):
            dx = x - center
            return sign * (value - original + jac @ dx) - curvature * (dx @ dx)

        def gradient(x):
            return sign[:, None] * jac - 2 * curvature * (x - center)

        return minimize(
            loss,
            center,
            jac=True,
            method="SLSQP",
            bounds=[(0, None)] * len(initial),
            constraints=[
                dict(type="eq", fun=lambda x: x.sum() - 1, jac=lambda x: np.ones_like(x)),
                dict(
                    type="ineq", fun=lambda x: gap(x)[0] - target - 1e-10, jac=lambda x: gap(x)[1]
                ),
                dict(type="ineq", fun=limits, jac=gradient),
            ],
            options=dict(ftol=1e-11, maxiter=250),
        )

    for attempt in range(60):
        res = propose(center, curvature)
        if not np.isfinite(res.x).all() or res.x.min() < 0 or abs(res.x.sum() - 1) > 1e-8:
            raise ValueError("Invalid influence proposal")
        if np.linalg.norm(res.x - center) < 1e-7:
            status = "Local step tolerance reached"
            break
        stats, _, trial, _ = retest(res.x)
        x = trial[use] * scale
        if (
            gap(x)[0] >= target
            and loss(x)[0] < loss(center)[0]
            and np.all(sign * (stats - original) >= 0)
        ):
            center = res.x.copy()
            curvature *= 0.75
        else:
            curvature *= 2
        if attempt % 5 == 0:
            print("Influence", attempt + 1, loss(center)[0], stats, curvature, flush=True)

    best = b.copy()
    best_loss = loss(initial)[0]
    residue = 0.0
    for estimate, _, candidate, dust in sorted(
        cache.values(), key=lambda t: loss(t[2][use] * scale)[0]
    ):
        x = candidate[use] * scale
        if loss(x)[0] >= best_loss:
            break
        if gap(x)[0] < target or np.any(sign * (estimate - original) < -1e-6):
            continue
        checked = statistics(ages.verify(candidate))
        np.testing.assert_allclose(checked, estimate, atol=1e-6, rtol=0)
        if np.all(sign * (checked - original) >= 0):
            best, residue = candidate, dust
            break
    return best, dict(
        iterations=attempt + 1, calls=len(cache), status=status, bound_residue=residue
    )


def fit_spread(ps, q, v, n, g, benchmark, ages):
    from .year_stability import statistics

    b = np.asarray(benchmark, float)
    if not np.isfinite(b).all() or np.any(b < 0) or not np.any(b > 0) or abs(b.mean() - 1) > 1e-12:
        raise ValueError("Invalid repeatability benchmark")
    use = b > 0
    l1, m = moments(ps, q[:, use])
    subset = np.ix_(use, use)
    w, info = minimize_influence(g[use], l1, m, b, ages)
    # Independently recheck the normalized factors with the production years
    # lookup and all original pairs. Score movement is a diagnostic only.
    for tag, vector in (("before", b), ("after", w)):
        stats = describe(vector[use], g[use], l1, m, v[subset], n[subset])
        info[tag] = stats
        stats["rms_years"], stats["between_years"] = statistics(ages.verify(vector))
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
    check_limits(info)
    info.update(measured_gaps=g.tolist(), factors=w.tolist())
    return info


def check_limits(info):
    before, after = info["before"], info["after"]
    for field, direction in (
        ("signed_gap", 1),
        ("objective", -1),
        ("between_years", 1),
        ("rms_years", -1),
    ):
        if not direction * after[field] >= direction * before[field]:
            raise ValueError(f"Step 21 violates the Step 20 benchmark for {field}")


def apply_spread(fit, info):
    check_limits(info)
    for key, target in (("rms_years", "optimized"), ("between_years", "spread")):
        np.testing.assert_allclose(
            info["before"][key], fit["constraint"][target], rtol=0, atol=1e-8
        )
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
