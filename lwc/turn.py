"""Single-turn prediction of which peer dies first (Step 12 only).

The fitted *screening* curve is separate from the jointly fitted clock.
Its slope is a nonnegative B-spline basis times signed derivative coefficients.
At most one change of sign in that sequence permits at most one turn.
"""

from dataclasses import dataclass
from itertools import combinations

import numpy as np
from scipy.interpolate import BSpline, PPoly
from scipy.optimize import nnls
from scipy.stats import f as f_dist

from .age import quantiles
from .rank import Pairs
from .splits import N_FOLDS

PENALTIES = (1e-5, 0.0003, 0.01, 0.3, 10.0)
KNOTS = np.linspace(0.005, 0.995, 9)
FOLDS = tuple(range(N_FOLDS))


def position(values, curve):
    """Normalized spline coordinate. The tape fat estimate shares the ratio fit."""
    lo, hi = curve["support"]
    bounded = np.clip(np.asarray(values, float), lo, hi)
    u = (bounded - lo) / (hi - lo)
    if "rfm_offset" in curve:
        a = curve["rfm_offset"]
        u *= (a - hi) / (a - bounded)
    return np.clip(u, 0.0, 1.0)


def reading(u, curve):
    lo, hi = curve["support"]
    if "rfm_offset" in curve:
        a = curve["rfm_offset"]
        u = u * (a - lo) / ((a - hi) + u * (hi - lo))
    return float(lo + (hi - lo) * u)


def score(values, result):
    """Apply a frozen univariate curve, with constant tails."""
    curve = result["curve"]
    u = position(values, curve)
    return BSpline(curve["knots"], curve["coefficients"], 3)(u)


def moments(M, p):
    """Compute E[DD'] and E[D] for earlier-minus-later basis differences D."""
    a, b, w = p.earlier, p.later, p.w / p.w.sum()
    G = np.zeros((M.shape[1], M.shape[1]))
    # Limit peak memory on the most densely observed tests.
    for j in range(0, len(w), 16384):
        sl = slice(j, j + 16384)
        D = M[a[sl]] - M[b[sl]]
        G += D.T @ (w[sl, None] * D)
    h = (np.bincount(a, w, minlength=p.n) - np.bincount(b, w, minlength=p.n)) @ M
    return (G + G.T) / 2, h


def one_turn(G, h, penalty):
    """Exact minimum over all single-switch orthants, including monotone fits."""
    n = len(h)
    roughness = np.diff(np.eye(n), axis=0)
    A = G + penalty * roughness.T @ roughness + 1e-9 * np.eye(n)
    R = np.linalg.cholesky(A).T
    target = np.linalg.solve(R.T, h)
    beta = np.linalg.solve(R, target)
    nonzero = np.sign(beta[np.abs(beta) > 1e-9])
    if np.count_nonzero(np.diff(nonzero)) > 1:
        best = np.inf
        # A switch before coefficient zero covers both monotone directions.
        pattern = np.where(np.arange(n)[None, :] < np.arange(n)[:, None], -1.0, 1.0)
        for signs in np.vstack((pattern, -pattern)):
            values, residual = nnls(R * signs, target, maxiter=150)
            if residual < best:
                best, beta = residual, values * signs
    beta[np.abs(beta) <= 1e-9] = 0
    return beta


@dataclass
class Curves:
    lo: float
    hi: float
    knots: np.ndarray
    slopes: np.ndarray
    rank: int

    @property
    def coefficients(self):
        # The coefficients of the first derivative of a cubic spline are
        # 3 (c[i+1] - c[i]) / (t[i+4] - t[i+1]).
        widths = (self.knots[4:-1] - self.knots[1:-4]) / 3
        return np.vstack(
            (np.zeros(len(PENALTIES)), np.cumsum(widths[:, None] * self.slopes, axis=0))
        )

    def evaluate(self, values):
        u = np.clip((values - self.lo) / (self.hi - self.lo), 0.0, 1.0)
        return BSpline(self.knots, self.coefficients, 3)(u)

    def freeze(self, selected):
        return dict(
            support=[float(self.lo), float(self.hi)],
            knots=self.knots.tolist(),
            coefficients=self.coefficients[:, selected].tolist(),
            penalty=PENALTIES[selected],
        )


def fit(y, w, p):
    """Use only the supplied training sample to place knots and fit curves."""
    x = quantiles(y, w, KNOTS)
    lo, hi = x[0], x[-1]
    if lo == hi:
        lo, hi = y.min(), y.max()
    if lo == hi:
        return None
    ends = np.unique(np.r_[0.0, np.clip((x[1:-1] - lo) / (hi - lo), 0, 1), 1.0])
    knots = np.r_[[0.0] * 3, ends, [1.0] * 3]
    n = len(knots) - 4
    basis = BSpline(knots, np.tri(n, n - 1, -1), 3)
    M = basis(np.clip((y - lo) / (hi - lo), 0.0, 1.0)) * ((knots[4:-1] - knots[1:-4]) / 3)
    G, h = moments(M, p)
    # Numerical rank on coefficient scale, independent of the slopes'
    # parameterization or the spacing of adjacent knots.
    span = (knots[4:-1] - knots[1:-4]) / 3
    rank = int(np.linalg.matrix_rank(G / np.outer(span, span), hermitian=True))
    if rank == 0:
        return None
    return Curves(lo, hi, knots, np.column_stack([one_turn(G, h, v) for v in PENALTIES]), rank)


def describe(curve):
    """Recover an actual extremum, using the midpoint of an interior flat interval."""
    lo, hi = curve["support"]
    spline = BSpline(curve["knots"], curve["coefficients"], 3)
    der = spline.derivative()
    knots = np.unique(spline.t)
    roots = PPoly.from_spline(der).roots(extrapolate=False)
    bounds = np.unique(np.r_[knots, roots[(roots > 0.0) & (roots < 1.0)]])
    a, b = bounds[:-1], bounds[1:]
    delta = spline(b) - spline(a)
    active = np.flatnonzero(np.abs(delta) > max(1e-13, np.abs(delta).max() * 1e-10))
    if not len(active):
        return dict(direction="flat", bend=None, plateaus=[float(lo), float(hi)])
    flips = np.flatnonzero(np.diff(np.sign(delta[active])))
    positive = delta[active[0]] > 0
    bend = None
    if len(flips) > 1:
        raise ArithmeticError("Derivative changes direction more than once")
    if len(flips):
        j = flips[0]
        bend = reading((b[active[j]] + a[active[j + 1]]) / 2, curve)
        direction = "middle" if positive else "tails"
    else:
        direction = "high" if positive else "low"
    return dict(
        direction=direction,
        bend=bend,
        plateaus=[reading(a[active[0]], curve), reading(b[active[-1]], curve)],
    )


def normalized(w, wave, select):
    """Independently scale the sampling weights of each wave in this partition."""
    part = wave[select]
    ww = w[select]
    return ww * (np.bincount(part)[part] / np.bincount(part, ww)[part])


def nested(y, w, wave, fd, p):
    """Leave one participant fold out. Tune on pairs inside the remaining folds.

    The three-fold training sets are shared between the two possible choices
    of inner and outer test folds. Their validation weights use no outer data.
    """
    i, j = p.earlier, p.later
    a, b = fd[i], fd[j]
    valid = {}
    for g in FOLDS:
        use = (a == g) & (b == g)
        if not use.any():
            continue
        held = fd == g
        loc = np.cumsum(held) - 1
        ii, jj = loc[i[use]], loc[j[use]]
        # Treat a validation fold as a survey domain of its own.
        wt = normalized(w, wave, held)
        valid[g] = (y[held], ii, jj, wt[ii] * wt[jj])
    if not valid:
        return None
    losses, models = {}, {}
    for size in (N_FOLDS - 2, N_FOLDS - 1, N_FOLDS):
        for group in combinations(FOLDS, size):
            left = [g for g in valid if g not in group]
            if not left and size < N_FOLDS:
                continue
            take = np.isin(fd, group)
            use = take[i] & take[j]
            if not use.any():
                continue
            wt = normalized(w, wave, take)
            loc = np.cumsum(take) - 1
            ii, jj = loc[i[use]], loc[j[use]]
            subset = Pairs(ii, jj, wt[ii] * wt[jj], len(wt))
            model = fit(y[take], wt, subset)
            if model is None:
                continue
            if size >= N_FOLDS - 1:
                models[group] = model
            for g in left:
                v, left_idx, right_idx, pw = valid[g]
                z = model.evaluate(v)
                losses[group, g] = (pw @ ((1 - (z[left_idx] - z[right_idx])) ** 2), pw.sum())

    def tune(group):
        total, denom = np.zeros(len(PENALTIES)), 0.0
        for g in group:
            key = tuple(j for j in group if j != g)
            if (key, g) in losses:
                value, mass = losses[key, g]
                total += value
                denom += mass
        if not denom:
            return None
        return (total / denom).tolist()

    if FOLDS not in models or (loss := tune(FOLDS)) is None:
        return None
    full = models[FOLDS]
    final = full.freeze(int(np.argmin(loss)))
    z, info = np.zeros(len(y)), []
    for g in valid:
        group = tuple(k for k in FOLDS if k != g)
        if group not in models or (inner := tune(group)) is None:
            continue
        k = int(np.argmin(inner))
        fitted = models[group].freeze(k)
        pred = score(valid[g][0], dict(curve=fitted))
        z[fd == g] = pred
        one = p.selected((a == g) & (b == g))
        info.append(
            dict(
                fold=g,
                penalty=PENALTIES[k],
                curve=fitted,
                loss=inner,
                pairs=len(one.w),
                c=one.c(z),
                **describe(fitted),
            )
        )
    test = p.selected((a == b) & np.isin(a, [v["fold"] for v in info]))
    if test is None:
        return None
    return dict(curve=final, rank=full.rank, loss=loss, folds=info, **describe(final)), z, test


def design_rank(x, curve, p, design):
    # Check estimability in the space of all allowable score differences.
    # A constant cancels, so drop one coefficient. Gaps in the observation
    # pattern can lower the dimension further (especially ordinal tests).
    u = position(x, curve)
    d = len(curve["coefficients"])
    basis = BSpline(curve["knots"], np.eye(d)[:, 1:], 3)(u)
    cols = []
    for v in basis.T:
        _, influence = p.linearize(v[p.earlier] - v[p.later])
        cols.append(design.design_vector(influence))
    return int(np.linalg.matrix_rank(np.column_stack(cols)))


def margin_test(p, design, x, report):
    """Simultaneous upper bound for any fitted direction in the cubic space.

    For any coefficients b, (b'h)^2/(b'Vb) <= h'V^+h, where h is the
    weighted mean contrast of the basis and V its Taylor design covariance.
    Compare the selected direction to the adjusted Wald reference for the
    entire estimable space. This covers tuning as well as the shape search.
    The reference distribution is a large-sample survey approximation.
    """
    values = score(x, report)
    rank = report["rank"]
    diff = values[p.earlier] - values[p.later]
    mean, influence = p.linearize(diff)
    se = design.se(influence)
    nu = design.df
    residual = nu - rank + 1
    out = dict(margin=mean, margin_se=se, dimension=rank, design_df=nu, p=None)
    if residual > 0 and rank > 0 and se > 1e-12:
        out["variance_rank"] = design_rank(x, report["curve"], p, design)
        if out["variance_rank"] != rank:
            return out
        statistic = (max(mean, 0.0) / se) ** 2 * residual / (nu * rank)
        out.update(p=float(f_dist.sf(statistic, rank, residual)), statistic=statistic)
    return out
