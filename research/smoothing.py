"""Age-adjusted cubic smoothing splines for the duration selected by Step 12.

Use every distinct reading in the original units as a knot. The final derivative
is a quadratic B-spline. Its coefficients switch sign at most once, from positive
to negative, so fitted survival cannot have an interior minimum. Derivative
magnitudes can still vary. Fit the age terms jointly with the smooth.
"""

from dataclasses import dataclass

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.linalg.lapack import dgbtrf, dgbtrs
from scipy.optimize import brentq

from .fit import AGE_PROBS, spline

PENALTIES = 10.0 ** np.arange(-6, 4.1, 0.5)
FOLD_SEED = 4637


def age_mat(a, knots):
    return np.column_stack((np.ones(len(a)), spline(a, knots)))


def difference(n):
    return sparse.diags([-1.0, 1.0], [0, 1], shape=(n - 1, n), format="csr")


class Problem:
    """Mixed banded system in coefficients, derivatives and equation multipliers.

    Keep the first AND second derivatives as separate unknowns. Directly
    forming a curvature penalty loses precision on closely spaced knots
    when the data select heavy smoothing. The mixed equations contain no
    reciprocal knot separations and preserve the linear null space.
    Eliminate the age block by a small Schur complement.
    """

    def __init__(self, x, y, a):
        # x standardized. A separate intercept is included by the smooth.
        # The curve supplies the intercept. Drop only redundant age columns.
        centered = a[:, 1:] - a[:, 1:].mean(axis=0)
        basis, s, _ = np.linalg.svd(centered, full_matrices=False)
        rank = int(np.sum(s > np.max(s, initial=0) * np.finfo(float).eps * max(centered.shape)))
        self.q = q = basis[:, :rank]
        self.y = y
        rounded = np.round(x, 11)
        self.ux = z = np.unique(rounded)
        if len(z) < 2:
            raise ValueError("Constant measurement in training split")
        self.t = t = np.r_[np.repeat(z[0], 3), z, np.repeat(z[-1], 3)]
        # Full cubic basis, first derivative in a quadratic basis.
        B = self.B = BSpline.design_matrix(rounded, t, 3).tocsr()
        n = B.shape[1]
        m = n - 1
        self.w = w = (t[4:-1] - t[1:-4]) / 3
        # Integral squared curvature, exactly integrated using the mass matrix for piecewise linears
        h = np.diff(z)
        M = sparse.diags([h / 6, (np.r_[h, 0] + np.r_[0, h]) / 3, h / 6], [-1, 0, 1], format="csr")
        # u is the coefficient, d the slope and c = sqrt(lambda) times
        # the curvature. v and b enforce their exact divided differences.
        self.width = 10  # each row at a knot has at most three adjacent nonzeros
        self.u = u = np.arange(n) * 5
        u[-1] -= 2
        self.d = d = u[:-1] + 1
        v = d + 1
        b = v[:-1] + 1
        self.c = c = b + 1
        self.mat = np.zeros((2 * self.width + 1, u[-1] + 1), order="F")

        def place(rows, cols, X):
            T = X.tocoo(copy=True)
            T.eliminate_zeros()
            offset = rows[T.row] - cols[T.col]
            assert np.max(abs(offset)) <= self.width
            self.mat[self.width + offset, cols[T.col]] = T.data

        place(u, u, B.T @ B)
        place(c, c, M)
        for left, right, V in [
            (v, u, difference(n)),
            (v, d, -sparse.diags(w)),
            (b, d, difference(m)),
        ]:
            place(left, right, V)
            place(right, left, V.T)
        self.widths = (t[4:-2] - t[2:-4]) / 2
        self.rhs = np.zeros((u[-1] + 1, q.shape[1] + 1), order="F")
        self.rhs[u] = B.T @ np.column_stack((y, q))
        self.qty = q.T @ y
        self.g = self.rhs[u, 1:]
        self.M = M

    def system(self, lam):
        if not lam > 0:
            raise ValueError("Expected a positive penalty")
        self.lam = lam
        self.mat[self.width - 1, self.c] = -self.widths / np.sqrt(lam)
        self.mat[self.width + 1, self.c - 1] = -self.widths / np.sqrt(lam)
        self.lu = None

    def factor(self, diag):
        width = self.width
        # Predictor and corrector share a matrix. The pilot uses the same
        # factorization for every column of the influence calculation.
        if self.lu is not None and diag is self.diagonal:
            return
        buf = np.empty((3 * width + 1, self.mat.shape[1]), order="F")
        buf[width:] = self.mat
        if diag is not None:
            buf[2 * width, self.d] += diag
        self.lu, self.piv, info = dgbtrf(buf, width, width, overwrite_ab=True)
        if info != 0:
            raise np.linalg.LinAlgError(f"Spline factorization failed ({info})")
        self.diagonal = diag

    def apply(self, rhs):
        answer, info = dgbtrs(self.lu, self.width, self.width, rhs, self.piv)
        if info != 0:
            raise np.linalg.LinAlgError(f"Spline solve failed ({info})")
        return answer

    def solve(self, diag=None, r=None):
        self.factor(diag)
        self.rhs[self.d, 0] = 0 if diag is None else r
        sol = self.apply(self.rhs)
        a, b = sol[:, 0], sol[:, 1:]
        qa = self.g.T @ a[self.u]
        qb = self.g.T @ b[self.u]
        self.eta = np.linalg.solve(np.eye(len(qa)) - qb, self.qty - qa)
        self.sol = ans = a - b @ self.eta
        self.slope = ans[self.d]
        self.fit = BSpline(self.t, ans[self.u], 3)
        return self.slope

    def cost(self):
        r = self.y - self.q @ self.eta - self.B @ self.sol[self.u]
        c = self.sol[self.c]
        return r @ r + c @ (self.M @ c)

    def predict(self, x):
        z = np.clip(x, self.ux[0], self.ux[-1])
        return self.fit(z) + (x - z) * self.fit(z, 1)


def subset(age, x, y, train):
    a = age_mat(age, np.unique(np.quantile(age[train], AGE_PROBS)))
    # One origin for the whole sample, independent of each participant's age.
    # The second, age-only smooth enters the joint fit through Problem.q.
    center = float(np.median(x[train]))
    xx = x - center
    norm = np.ptp(np.quantile(xx[train], [0.25, 0.75]))
    if norm < 1.0e-10 * np.ptp(xx[train]):
        norm = np.std(xx[train])
    if norm <= 0:
        raise ValueError("No biomarker variation in the training data")
    xx /= norm
    fit = Problem(xx[train], y[train], a[train])
    fit.anc = np.linalg.lstsq(a[train], fit.q, rcond=None)[0]
    fit.norm = norm
    fit.center = center
    return fit, xx, a


def tune(age, x, y, unit):
    """Choose curvature in the unrestricted pilot. Entire sampling units stay together."""
    groups, inv = np.unique(unit, return_inverse=True)
    folds = min(5, len(groups))
    if folds < 2:
        raise ValueError("Need held-out sampling units")
    fold = np.random.default_rng(FOLD_SEED).permutation(len(groups))[inv] % folds
    ss = np.zeros(len(PENALTIES))
    for h in range(folds):
        test = fold == h
        fit, xx, a = subset(age, x, y, ~test)
        for j, p in enumerate(PENALTIES):
            fit.system(p * sum(~test))
            fit.solve()
            pred = fit.predict(xx[test]) + a[test] @ fit.anc @ fit.eta
            ss[j] += np.sum((pred - y[test]) ** 2)
    if not np.isfinite(ss).all():
        raise ValueError("Nonfinite training error")
    return folds, ss / len(age)


def prefix_loss(v):
    # minimum squared error of increasing isotonic regression on every prefix
    result = [0.0]
    prev = []
    s = 0.0
    for val in v:
        a = val
        n = 1
        while prev and prev[-1][0] > a:
            b, m = prev.pop()
            s += (a - b) ** 2 * n * m / (n + m)
            a = (a * n + b * m) / (n + m)
            n += m
        prev.append((a, n))
        result.append(s)
    return np.array(result)


def splits(f, xx):
    """Find a peak candidate by isotonic projection of the pilot, also test each endpoint."""
    pred = (f.B @ f.sol[f.u])[np.argsort(xx)]
    xsort = np.sort(xx)
    ds = f.t[2:-3] + np.diff(f.t[2:-2]) * 0.5
    assert len(ds) == len(f.d)
    errors = prefix_loss(pred) + prefix_loss(pred[::-1])[::-1]
    i = np.argmin(errors)
    split = (
        0
        if i == 0
        else len(ds)
        if i == len(xx)
        else np.searchsorted(ds, 0.5 * (xsort[i] + xsort[i - 1]))
    )
    return list(dict.fromkeys([int(split), 0, len(ds)]))


def constrained(f, sign, *, predictor_steps=70):
    # Primal-dual path following on the derivative coefficients.
    d = f.solve()
    if np.min(d * sign) > -1e-9:
        return 0
    s = np.maximum(0.05, d * sign)
    z = np.full_like(s, 0.03)

    def step(v, w):
        return 1.0 / max(1.0, np.max(-w / v))

    def newton(corr, diag):
        new = f.solve(diag, sign * (z + corr / s)) * sign
        return new - s, (corr - z * new) / s

    for i in range(predictor_steps + 180):
        gap = s @ z
        diag = z / s
        if i < predictor_steps:
            ds, dz = newton(0, diag)
            centering = max(0, ((s + step(s, ds) * ds) @ (z + step(z, dz) * dz)) / gap) ** 3
            ds, dz = newton(centering * gap / len(s) - ds * dz, diag)
            a = min(1.0, 0.998 * step(s, ds))
            b = min(1.0, 0.998 * step(z, dz))
        else:
            # On highly uneven knots, predictor-corrector steps can cycle.
            # Take a centered Newton step with a shared, shorter stride.
            ds, dz = newton(0.2 * gap / len(s), diag)
            a = b = 0.95 * min(step(s, ds), step(z, dz))
        s += a * ds
        z += b * dz
        if gap < 1.0e-5 and min(f.slope * sign) > -1.0e-6:
            assert np.max(abs(np.diff(f.sol[f.u]) - f.w * f.slope)) < 1e-5
            return i + 1
    else:
        raise ValueError(("Failed to converge", gap, min(f.slope * sign)))


@dataclass
class Curve:
    spline: BSpline
    turn: float | None
    sse: float
    loss: float
    split: int
    feasible_error: float


def final_model(f, xx):
    """Fit a penalized survival peak or either monotone limit."""
    best = None
    for split in splits(f, xx):
        sign = np.where(np.arange(len(f.d)) < split, 1.0, -1.0)
        steps = constrained(f, sign)
        loss = f.cost()
        if best is None or loss < best.loss:
            # Integrate feasible derivatives. Clipping is solely for solver roundoff.
            d = f.slope.copy()
            d[d * sign < 0] = 0.0
            d[np.abs(d) < 1e-7] = 0.0
            der = BSpline(f.t[1:-1], d, 2)
            curve = der.antiderivative()
            shift = f.sol[f.u][0] - curve.c[0]
            curve.c[: len(f.u)] += shift
            check = np.max(np.abs(curve.c[: len(f.u)] - f.sol[f.u]))
            if check > 1.0e-4:
                raise ValueError(f"Constraint residual {check}")
            turn = None
            if d.max() > 0 and d.min() < 0:
                # Derivative control points of like sign with an intervening flat
                # interval allow a whole plateau of maxima. Keep its middle.
                i, j = np.flatnonzero(d > 0)[-1], np.flatnonzero(d < 0)[0]
                assert i < j
                left, right = der.t[i + 3], der.t[j]
                if left <= right:
                    turn = 0.5 * (left + right)
                else:
                    knots = np.unique(der.t)
                    values = der(knots)
                    a = knots[np.flatnonzero(values > 0)[-1]]
                    b = knots[np.flatnonzero(values < 0)[0]]
                    turn = brentq(der, a, b)
            residual = f.y - f.q @ f.eta - f.B @ curve.c[: len(f.u)]
            best = Curve(curve, turn, float(residual @ residual), float(loss), split, float(check))
        if steps == 0:
            break
    return best


def solve(age, x, y, unit):
    folds, scores = tune(age, x, y, unit)
    penalty = PENALTIES[scores.argmin()]
    f, xx, _ = subset(age, x, y, np.ones(len(age), bool))
    f.system(penalty * len(x))
    f.solve()
    out = final_model(f, xx)
    return out, f, folds, scores
