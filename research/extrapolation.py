"""Variance of a cubic smoothing spline beyond its measured range.

An integrated Wiener process adds independent curvature to the tangent.
Estimate the slope diffusion by restricted maximum likelihood (REML), using
the same age terms and an unpenalized intercept and linear measurement term.
This working covariance supplies only the extra variance outside the data.
It never replaces the sampling-design covariance or feeds the monthly test.
"""

import numpy as np
from scipy.optimize import minimize_scalar


def _noise_limit(within, means, counts, spacing, df):
    """Return the profiled cost and the unit-span diffusion at zero noise.

    A duplicated reading can have exactly the same outcome every time. In
    sparse samples the restricted likelihood can then diverge as the noise
    vanishes, even though the product of ratio and noise has a finite limit.
    Separate the noise-only contrasts (and the fixed origin of the process)
    from the innovations that still have variance at that boundary.
    """
    exact = np.vstack((within, np.sqrt(counts[0]) * means[0]))
    x, y = exact[:, :-1], exact[:, -1]
    left, s, right = np.linalg.svd(x, full_matrices=False)
    tol = np.finfo(float).eps * (df + x.shape[1])
    k = int(np.sum(s > tol))
    coef = right[:k].T @ ((left[:, :k].T @ y) / s[:k])
    if np.linalg.norm(y - x @ coef) > tol * max(np.linalg.norm(means), np.linalg.norm(exact)):
        return np.inf, None

    # Whiten positive locations with unit diffusion, observing every level
    # exactly. Only the slope has conditional variance after an observation.
    level = np.zeros(means.shape[1])
    slope = np.zeros_like(level)
    c = 0.0
    logdet = 2 * np.log(s[:k]).sum()
    rows = []
    for dt, count, row in zip(spacing[1:], counts[1:], means[1:], strict=True):
        a = dt**2 * (c + dt / 3)
        b = dt * (c + dt / 2)
        delta = row - level - dt * slope
        rows.append(delta / np.sqrt(a))
        logdet += np.log(a * count)
        level = row
        slope += (b / a) * delta
        c += dt - b * (b / a)
    z = np.asarray(rows)
    free = z[:, :-1] @ right[k:].T
    residual = z[:, -1] - z[:, :-1] @ coef
    factor = np.linalg.qr(np.column_stack((free, residual)), mode="r")
    if len(factor) < free.shape[1] + 1:
        raise ArithmeticError("No independent contrasts for curvature")
    scale = float(factor[-1, -1] ** 2 / df)
    if len(z) - free.shape[1] < df:
        return -np.inf, scale
    logdet += 2 * np.log(np.abs(factor.diagonal()[:-1])).sum()
    return float(logdet + df * np.log(scale)), scale


def profile(x, age_terms, lost):
    """Return the restricted likelihood for a variance ratio on a unit span.

    Whiten the grouped observations by the two-state innovations recursion.
    Duplicate readings have a common latent value. Their independent within-
    group contrasts contribute to the quadratic form at every variance ratio.
    The result equals using the dense covariance I + ratio * K, where
    K(s,t) = min(s,t)^2 * (3 max(s,t) - min(s,t))/6.
    """
    x = np.asarray(x, dtype=float)
    span = float(np.ptp(x))
    if not span > 0:
        raise ValueError("A range of measurements is required")
    z = (x - x.min()) / span
    design = np.column_stack((np.ones(len(x)), z, age_terms))
    u, s, _ = np.linalg.svd(design, full_matrices=False)
    rank = int((s > np.finfo(float).eps * max(design.shape) * s[0]).sum())
    df = len(x) - rank
    if df < 1:
        raise ValueError("No residual degrees of freedom for curvature")
    fixed = u[:, :rank]
    series = np.column_stack((fixed, lost - fixed @ (fixed.T @ lost)))
    pts, group, counts = np.unique(z, return_inverse=True, return_counts=True)
    means = np.zeros((len(pts), series.shape[1]))
    np.add.at(means, group, series)
    means /= counts[:, None]
    deviations = series - means[group]
    # Compress the within-reading contrasts once. Keep the square-root form
    # throughout. At large variance ratios the linear trend can nearly vanish
    # on whitening, making the normal equations numerically singular.
    within = np.linalg.qr(deviations, mode="r")
    mass = (1.0 / counts).tolist()
    spacing = np.diff(pts, prepend=0.0).tolist()
    steps = list(zip(spacing, mass, means, strict=True))

    def evaluate(ratio):
        if ratio == np.inf:
            return _noise_limit(within, means, counts, spacing, df)
        # Conditional on the preceding point, only level and slope matter.
        a = b = c = 0.0
        level = np.zeros(series.shape[1])
        slope = np.zeros_like(level)
        innovations = np.empty_like(means)
        variance = np.empty(len(pts))
        for i, (dt, noise, row) in enumerate(steps):
            w = dt * ratio
            a += dt * (2 * b + dt * (c + w / 3))
            b += dt * (c + w / 2)
            c += w
            var = variance[i] = a + noise
            level += dt * slope
            delta = row - level
            innovations[i] = delta
            slope += (b / var) * delta
            level += (a / var) * delta
            # Avoid subtracting two almost identical levels.
            a, b, c = noise * (a / var), noise * (b / var), c - b * (b / var)
        whitened = innovations / np.sqrt(variance[:, None])
        factor = np.linalg.qr(np.vstack((within, whitened)), mode="r")
        diagonal = np.abs(factor.diagonal())
        rss = float(diagonal[-1] ** 2)
        if not np.all(np.isfinite(diagonal) & (diagonal > 0)) or not rss > 0:
            raise ArithmeticError("Degenerate restricted likelihood")
        logdet = 2 * np.log(diagonal[:-1]).sum()
        sigma2 = rss / df
        cost = float(np.log(variance * counts).sum() + logdet + df * np.log(sigma2))
        return cost, sigma2

    return evaluate, df, span


def diffusion(x, age_terms, lost):
    """Profile the noise variance and include exactly zero curvature as a candidate."""
    objective, df, span = profile(x, age_terms, lost)
    base, sigma2 = objective(0.0)
    best = base, 0.0, sigma2

    def cost(log_ratio):
        return objective(float(np.exp(log_ratio)))[0]

    # Search on a dimensionless log scale. Bracket all coarse minima, extending
    # the upper end if necessary. The search bounds are numerical, not a prior.
    grid = list(range(-24, 37, 4))
    values = [cost(k) for k in grid]
    limit, scale = np.inf, None
    if values[-1] < values[-2]:
        limit, scale = objective(np.inf)
    while values[-1] < values[-2] and limit > values[-1]:
        if grid[-1] >= 80:
            raise ArithmeticError("No finite bracket for curvature variance")
        grid.append(grid[-1] + 4)
        values.append(cost(grid[-1]))
    for i in range(1, len(grid) - 1):
        if values[i] <= min(values[i - 1], values[i + 1]) and values[i] < base:
            opt = minimize_scalar(
                cost, bounds=(grid[i - 1], grid[i + 1]), method="bounded", options={"xatol": 1e-7}
            )
            if not opt.success:
                raise ArithmeticError("REML profile did not converge")
            ratio = float(np.exp(opt.x))
            value, noise = objective(ratio)
            best = min(best, (value, ratio, noise))
    if limit < best[0]:
        return dict(
            tau2=scale / span**3,
            noise=0.0,
            df=df,
            gain=base - limit if np.isfinite(limit) else None,
            boundary="zero noise" if np.isfinite(limit) else "unbounded likelihood",
        )
    value, ratio, noise = best
    return dict(tau2=ratio * noise / span**3, noise=noise, df=df, gain=base - value)
