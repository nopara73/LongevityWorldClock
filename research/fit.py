"""Individual time lived to a common month. No pair comparisons or weights."""

from dataclasses import dataclass

import numpy as np
from scipy.linalg import qr

AGE_PROBS = np.arange(5) / 4
MARK_PROBS = np.linspace(0.005, 0.995, 9)


class Unsupported(Exception):
    """A duration cannot support the requested statistic."""


def bend(u, k):
    """Natural cubic with left slope 0 and right slope 1, internal knot k."""
    # z^3_+ - (z-k)^3_+/(1-k) + k(z-1)^3_+/(1-k), divided by 3k.
    # Use reflection on the right to avoid cancellation for outliers.
    if not 0 < k < 1:
        raise ValueError("An interior knot is required")
    out = np.maximum(u - (1 + k) / 3, 0.0)
    low = (u > 0) & (u <= k)
    high = (u > k) & (u < 1)
    out[low] = u[low] ** 3 / (3 * k)
    out[high] = u[high] - (1 + k) / 3 + (1 - u[high]) ** 3 / (3 * (1 - k))
    return out


def spline(v, knots):
    """Natural cubic regression basis with linear tails. No intercept."""
    if len(knots) < 2:
        return np.empty((len(v), 0))
    span = knots[-1] - knots[0]
    z = (np.asarray(v, dtype=float) - knots[0]) / span
    return np.column_stack([z, *(bend(z, (k - knots[0]) / span) for k in knots[1:-1])])


def marker(v, knots):
    """Center the two columns at the age-expected biomarker value."""
    return spline(v, knots) - spline([0.0], knots)


@dataclass
class Design:
    where: np.ndarray
    strata: np.ndarray
    group: np.ndarray
    scale: np.ndarray
    double: np.ndarray
    dim: int

    @classmethod
    def make(cls, frame):
        strata = frame.stratum
        groups = np.bincount(strata)
        n = groups[strata]
        scale = np.sqrt(n / np.maximum(1, n - 1))
        inv = 1 / np.maximum(1, groups)
        inv[groups == 1] = 0
        both = np.flatnonzero(n == 2)
        if len(both):
            both = both[np.argsort(strata[both], kind="stable")].reshape((-1, 2))
        return cls(frame.unit, strata, inv, scale, both, len(strata) - len(both))

    def sum(self, ix, contrib):
        """Linearize at the sampling-unit level, keeping zero domain contributions.

        Compress two-unit strata to one signed contrast. If a and b are
        the unit sums, their two centered, corrected rows are ±(a-b)/√2.
        Their covariance is exactly (a-b)(a-b)'.
        """
        u = self.where[ix]
        n = len(self.strata)
        z = np.column_stack([np.bincount(u, weights=v, minlength=n) for v in contrib.T])
        center = np.column_stack([np.bincount(self.strata, weights=c) for c in z.T])
        z -= (center * self.group[:, None])[self.strata]
        z *= self.scale[:, None]
        if len(self.double):
            z[self.double[:, 0]] *= np.sqrt(2)
            z = np.delete(z, self.double[:, 1], axis=0)
        return z


def projectors(age):
    knots = np.unique(np.quantile(age, AGE_PROBS))
    basis = np.column_stack([np.ones(len(age)), spline(age, knots)])
    q, r, _piv = qr(basis, mode="economic", pivoting=True, check_finite=False)
    rank = int((np.abs(r.diagonal()) > np.max(abs(r)) * np.finfo(float).eps * max(q.shape)).sum())
    if len(age) <= rank + 2:
        raise Unsupported("No residual degrees of freedom")
    return q[:, :rank], basis, knots


def norm2(x):
    return float(x @ x)


def shape_score(h, cov):
    """Maximize a one-sided score over survival directions with no interior trough.

    For w=(a,b) the two endpoint slopes are a and a+b. The admissible
    directions are the union of the half planes a >= 0 and a+b <= 0.
    If the unconstrained maximum is outside both, at least one slope
    must be zero at the maximum. Both signs on each boundary are valid.
    """
    z = np.linalg.solve(cov, h)
    if z[0] >= 0 or z.sum() <= 0:
        return float(h @ z)
    return float(
        max(h[1] ** 2 / cov[1, 1], (h[1] - h[0]) ** 2 / (cov[0, 0] + cov[1, 1] - 2 * cov[0, 1]))
    )


def white(mat):
    """Return standardized unit contributions and original covariance."""
    cov = mat.T @ mat
    if not np.isfinite(cov).all() or cov[0, 0] <= 0 or cov[1, 1] <= 0:
        raise Unsupported("No estimable cluster variance")
    det = cov[0, 0] * cov[1, 1] - cov[0, 1] ** 2
    if det <= 1e-12 * cov[0, 0] * cov[1, 1]:
        raise Unsupported("Singular cluster variance")
    root_cov = np.linalg.cholesky(cov)
    return np.linalg.inv(root_cov).T, cov


def limits(f):
    eligible = np.where(f.delayed, 0, f.limit)
    observed = np.where(
        f.died, eligible, np.minimum(eligible, np.floor(f.time + 1e-10).astype(int))
    )
    return eligible, observed


@dataclass
class Fit:
    row: dict
    details: dict | None


class Set:
    """Reuse a projection only if exactly the same people enter the next month."""

    def __init__(self, f, ix):
        self.ix = ix
        if len(ix) < 4:
            raise Unsupported("Too few observations for a curve")
        age = f.age[ix]
        x = f.value[ix]
        q, a, ak = projectors(age)
        self.age_design = a
        self.age_knots = ak
        self.q = q
        expected = q @ (q.T @ x)
        m = x - expected
        self.m = m
        cuts = np.quantile(m, MARK_PROBS)
        knots = cuts[::4]
        if np.ptp(m) <= 1e-10 * max(1.0e-10, float(np.max(abs(x)))) or np.any(
            np.diff(knots) <= 1.0e-10 * np.ptp(m)
        ):
            raise Unsupported("No distinct measurement knots")
        self.knots = knots
        self.cuts = cuts
        b = marker(m, knots)
        self.b = b
        self.x = b - q @ (q.T @ b)
        g = self.x.T @ self.x
        if np.linalg.det(g) <= 1e-12 * np.prod(g.diagonal()) or min(g.diagonal()) <= 1e-16 * len(
            ix
        ):
            raise Unsupported("Measurement terms cannot be separated")
        self.inv = np.linalg.inv(g)
        self.residual_df = len(ix) - q.shape[1] - 2
        self.x2 = g[0, 0]
        self.expected = expected

    def at(self, f, t, design, *, details=False):
        ix = self.ix
        died = f.died[ix]
        observed = f.time[ix]
        y = np.minimum(observed - t, 0.0)
        if not np.ptp(y) > 0:
            raise Unsupported("No variation in time lived")
        q = self.q
        y0 = y - q @ (q.T @ y)
        sse0 = norm2(y0)
        sst = norm2(y - y.mean())
        if sse0 < 1.0e-12 * sst:
            raise Unsupported("No survival variation beyond age")
        h = self.x.T @ y0
        coef = self.inv @ h
        r2age = 1 - sse0 / sst
        partial = float(coef @ h) / sse0
        linear = float(h[0] ** 2 / (sse0 * self.x2))
        noise = y0 - self.x @ coef
        if partial > 1 - 1.0e-12:
            raise Unsupported("Degenerate residual variation")
        u = design.sum(ix, self.x * y0[:, None])
        _, cov = white(u)
        score = shape_score(h, cov)
        if details:
            z = design.sum(ix, self.x * noise[:, None])
            coeff_cov = self.inv @ (z.T @ z) @ self.inv
        earlier = died & (observed < t - 1.0e-10)
        event_psus = int(np.unique(f.unit[ix][earlier]).size)
        units = int(np.count_nonzero(np.any(u != 0, axis=1)))
        row = dict(
            month=t,
            n=len(ix),
            deaths=int(np.sum(died & (observed <= t + 1.0e-10))),
            earlier=int(np.sum(died & (observed < t - 1.0e-10))),
            stat=score,
            partial=partial,
            line=linear,
            r2_age=r2age,
            r2=r2age + partial * (1 - r2age),
            units=units,
            event_psus=event_psus,
        )
        extra = None
        if details:
            extra = dict(
                knots=self.knots.tolist(),
                cuts=self.cuts.tolist(),
                coef=coef.tolist(),
                covariance=coeff_cov.tolist(),
                straight=float(h[0] / self.x2 / (self.knots[-1] - self.knots[0])),
                sst=sst,
                sse0=sse0,
                sse=norm2(noise),
                age_knots=self.age_knots.tolist(),
                age_marker=np.linalg.lstsq(self.age_design, f.value[ix], rcond=None)[0].tolist(),
                age_time=np.linalg.lstsq(self.age_design, y + t, rcond=None)[0].tolist(),
                cross=h.tolist(),
                variance=cov.tolist(),
                df=int(self.residual_df),
            )
        return Fit(row, extra)
