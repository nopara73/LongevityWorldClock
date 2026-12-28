"""Decision scores for individual biomarker associations.

The input is the full estimated mean months lost, not a difference from a
reference reading. The normal distribution is a scoring convention. Nothing
here estimates a p-value or alters the fitted survival differences.
"""

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import isotonic_regression

from .smoothing import prefix_loss

# Legendre quadrature on a unit interval. Integrate on either side of the
# density maximum within the support. A log-density drop of 50 makes the
# remaining relative tail smaller than double precision for moments 0..2.
_ABSCISSA, _WEIGHT = np.polynomial.legendre.leggauss(48)
_NODE = (_ABSCISSA + 1) * 0.5
_WEIGHT = _WEIGHT * 0.5


def bounded_rms(loss, se, months):
    """sqrt(E(X² | 0 <= X <= T)) for X ~ N(loss, se²).

    Work relative to the maximum density on [0,T], including when both
    endpoints are far out in a normal tail. A tiny normalizing probability
    cancels. Never replace the mean of a positive-width distribution by a
    boundary value. The zero-width case uses the limit as se tends to zero.
    """
    loc, sd = np.broadcast_arrays(np.asarray(loss, float), np.asarray(se, float))
    t = float(months)
    if not (np.isfinite(loc).all() and np.isfinite(sd).all() and np.isfinite(t)):
        raise ValueError("Expected finite loss, sampling error and duration")
    if np.any(sd < 0) or t <= 0:
        raise ValueError("Negative sampling error or nonpositive follow-up")
    out = np.empty(loc.size)
    m, s = loc.ravel(), sd.ravel()
    fixed = s == 0
    out[fixed] = np.clip(m[fixed], 0, t)
    for start in range(0, len(out), 4096):
        idx = start + np.flatnonzero(~fixed[start : start + 4096])
        if not len(idx):
            continue
        mu, sigma = m[idx], s[idx]
        center = np.where(mu < 0, 0, np.where(mu > t, t, mu))
        # At distance r from the mode within the interval the exponent
        # drops by r * |mu-center| / sigma² + r² / (2*sigma²).
        d = np.abs(mu - center)
        with np.errstate(over="ignore", under="ignore"):
            ratio = d / sigma
            radius = (100.0 / (ratio + np.hypot(ratio, 10.0))) * sigma
        left, right = np.minimum(center, radius), np.minimum(t - center, radius)
        width = np.maximum(left, right)
        useful = width > 0
        out[idx] = center
        if not useful.any():
            continue
        idx = idx[useful]
        c, z, w, a = (v[useful, None] for v in (center, sigma, width, ratio))
        norm, second = 0.0, 0.0
        # Scale x as well as the density, to protect small positive moments.
        scale = np.maximum(c, w)
        for distance in (-left, right):
            length = distance[useful, None]
            r = length * _NODE
            u = np.abs(r / z)
            mass = np.abs(length / w) * _WEIGHT * np.exp(-u * (a + 0.5 * u))
            norm = norm + mass.sum(axis=1)
            second = second + (mass * ((c + r) / scale) ** 2).sum(axis=1)
        out[idx] = scale[:, 0] * np.sqrt(second / norm)
    if not np.isfinite(out).all() or out.min(initial=t) < 0 or out.max(initial=0) > t * (1 + 1e-12):
        raise ArithmeticError("Invalid bounded moment")
    return out.reshape(loc.shape)


def one_valley(scores):
    """Least-squares projection on a fall followed by a rise, including either alone.

    Each split partitions the grid into two disjoint pieces. The jump
    across the join points in one of the two permitted directions.
    Prefix costs evaluate exactly the same loss as fitting each split.
    """
    raw = np.asarray(scores, float)
    if raw.ndim != 1 or not len(raw) or not np.isfinite(raw).all():
        raise ValueError("A finite, nonempty grid is required")
    loss = prefix_loss(-raw) + prefix_loss(-raw[::-1])[::-1]
    split = int(np.argmin(loss))
    y = raw.copy()
    if split:
        y[:split] = isotonic_regression(raw[:split], increasing=False).x
    if split < len(raw):
        y[split:] = isotonic_regression(raw[split:], increasing=True).x
    np.testing.assert_allclose((y - raw) @ (y - raw), loss[split], rtol=1e-9, atol=1e-15)
    return y, split


def interpolate(x, y):
    """Build the scored curve and check its derivative over each whole interval."""
    x, y = np.asarray(x), np.asarray(y)
    mid = int(np.argmin(y))
    if (np.diff(y[: mid + 1]) > 0).any() or (np.diff(y[mid:]) < 0).any():
        raise ValueError("The loss curve has more than one valley")
    f = PchipInterpolator(x, y, extrapolate=False)
    # A quadratic derivative attains its extreme at an endpoint or its vertex.
    a, b, c = f.derivative().c
    dx = np.diff(x)
    v = np.divide(-b, 2 * a, out=np.zeros_like(b), where=a != 0)
    vertex = np.clip(v, 0, dx)
    sign = np.sign(np.diff(y))
    for u in (0, dx, vertex):
        d = ((a * u + b) * u + c) * dx
        if np.any((d * sign < -1e-10) | ((sign == 0) & (abs(d) > 1e-10))):
            raise ArithmeticError("Interpolation reversed an interval")
    return f
