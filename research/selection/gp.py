"""Restricted likelihood for a stationary Matérn 3/2 slope, integrated over the reading.
The dense implementation provides an independent check of the linear-time solver.
"""

import ctypes as ct
import os
from functools import lru_cache

import numpy as np
from scipy.linalg import cho_factor, cho_solve, solve_triangular
from scipy.optimize import minimize, minimize_scalar


# Matérn-3/2 covariance of local slopes (1+|d|/b)exp(-|d|/b).
# Scale K so a unit change in x has variance 1. Handles constant slope and white-noise slope limits.
def primitives(b):
    if b == 0.0:
        return (lambda h: 0.5 * h), None, None
    if np.isinf(b):
        return (lambda h: 0.5 * h * h), (lambda h: h), 1.0

    def ff(u):
        return 3 * u + (u + 3) * np.expm1(-u)

    den = 2 * ff(1 / b)

    def F(h):
        return ff(h / b) / den

    def D(h):
        u = h / b
        return (-u - (2 + u) * np.expm1(-u)) / (b * den)

    return F, D, 1 / (b * b * den)


class BoundaryFit(ValueError):
    """The variance-ratio profile reached its numerical limit."""


class Sample:
    def __init__(self, x, A, y):
        self.n = n = len(x)
        # Orthogonalize the fixed age effects including unrestricted intercept.
        self.A = AA = np.linalg.qr(A, mode="reduced")[0]
        self.Y = Y = np.column_stack([AA, y])
        self.z, j, c = np.unique(x, return_inverse=True, return_counts=True)
        self.j = j
        self.c = c
        self.m = len(c)
        self.delta = abs(self.z[:, None] - self.z[None, :])
        self.avg = np.zeros((self.m, Y.shape[1]))
        np.add.at(self.avg, j, Y)
        self.avg /= c[:, None]
        self.within = Y - self.avg[j]
        self.small = self.within.T @ self.within
        self.df = n - A.shape[1]
        self.var = None

    def model(self, b, ratio, store=False):
        F, _D, _unit = primitives(b)
        half = F(self.z)
        K = half[:, None] + half - F(self.delta)
        V = K * ratio
        V.flat[:: self.m + 1] += 1 / self.c
        try:
            C = cho_factor(V, lower=True, check_finite=False)
            W = solve_triangular(C[0], self.avg, lower=True, check_finite=False)
            G = W.T @ W + self.small
            H = np.linalg.cholesky(G)
        except np.linalg.LinAlgError:
            if store:
                raise
            return 1.0e30
        noise = H[-1, -1] ** 2 / self.df
        cost = (
            np.log(self.c).sum()
            + 2 * (np.log(C[0].diagonal()).sum() + np.log(H.diagonal()[:-1]).sum())
            + self.df * np.log(noise)
        )
        if store:
            self.b = b
            self.ratio = ratio
            self.noise = noise
            self.K = K * ratio
            self.C = C
            self.G = G[:-1, :-1]
            self.effects = np.linalg.solve(self.G, G[:-1, -1])
            self.M = cho_solve(C, self.avg, check_finite=False)
            self.coef = self.M[:, -1] - self.M[:, :-1] @ self.effects
            self.resid = self.Y[:, -1] - self.A @ self.effects - (self.K @ self.coef)[self.j]
        return cost

    def optimize(self):
        base = self.model(1.0, 0.0)
        scores = [(base, 1.0, 0.0)]

        def prof(b):
            key = minimize_scalar(
                lambda a: self.model(b, np.exp(a)),
                method="bounded",
                bounds=(-22, 18),
                options={"xatol": 0.001},
            )
            return key.fun, b, np.exp(key.x)

        scores += [prof(0.0), prof(np.inf)]

        def target(ab):
            return self.model(np.exp(ab[0]), np.exp(ab[1]))

        # Coarse profile + independent refinement of local minima; compare to exact limits too.
        cand = [prof(np.exp(e)) for e in np.arange(-10, 6, 1.5)]
        for j, (cost, b, r) in enumerate(cand):
            if j > 0 and cost > cand[j - 1][0]:
                continue
            if j < len(cand) - 1 and cost > cand[j + 1][0]:
                continue
            if cost > min(v[0] for v in cand) + 1:
                continue
            best = minimize(
                target,
                np.log([b, r]),
                method="Nelder-Mead",
                bounds=((-15.0, 8.0), (-22.0, 18.0)),
                options={"fatol": 1e-7, "xatol": 2e-5},
            )
            scores.append((best.fun, *np.exp(best.x)))
        self.profile = cand
        win = min(scores, key=lambda row: round(row[0], 7))
        if win[2] != 0 and not np.exp(-21.99) < win[2] < np.exp(17.99):
            if win[2] > np.exp(17.99):
                raise BoundaryFit("No interior residual-variance estimate")
            raise ValueError("Variance ratio at lower limit")
        self.model(win[1], win[2], True)
        return dict(
            b=win[1],
            ratio=win[2],
            noise=self.noise,
            cost=win[0],
            null=base - win[0],
            white=scores[1][0] - win[0],
            linear=scores[2][0] - win[0],
            grid=[[float(b), float(q - win[0])] for q, b, r in cand],
        )


@lru_cache
def library():
    fn = ct.CDLL(os.environ["LWC_GP"])
    pt = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    fn.factor.argtypes = [ct.c_int, pt, pt, ct.c_double, ct.c_double, pt]
    fn.factor.restype = ct.c_double
    fn.solve.argtypes = [ct.c_int, ct.c_int, pt, pt, pt]
    fn.solve.restype = None
    return fn


class Fast(Sample):
    def __init__(self, x, A, y):
        self.n = n = len(x)
        self.A = AA = np.linalg.qr(A, mode="reduced")[0]
        self.Y = Y = np.column_stack([AA, y])
        self.z, j, c = np.unique(x, return_inverse=True, return_counts=True)
        self.j = j
        self.c = c.astype(float)
        self.m = len(c)
        self.avg = np.zeros((self.m, Y.shape[1]))
        np.add.at(self.avg, j, Y)
        self.avg /= c[:, None]
        self.within = Y - self.avg[j]
        self.small = self.within.T @ self.within
        self.df = n - A.shape[1]
        self.C = np.empty((len(c), 10))
        self.lc = np.log(c).sum()

    def solve(self, data):
        b = np.array(data, order="C", dtype=float, copy=True)
        library().solve(
            self.m,
            b.shape[1] if b.ndim == 2 else 1,
            self.C,
            b,
            np.empty(3 * (b.shape[1] if b.ndim == 2 else 1)),
        )
        return b

    def model(self, b, ratio, store=False):
        det = library().factor(self.m, self.z, self.c, b, ratio, self.C)
        M = self.solve(self.avg)
        G = self.avg.T @ M + self.small
        try:
            H = np.linalg.cholesky((G + G.T) * 0.5)
        except np.linalg.LinAlgError:
            return 1e30
        noise = H[-1, -1] ** 2 / self.df
        cost = self.lc + det + 2 * np.log(H.diagonal()[:-1]).sum() + self.df * np.log(noise)
        if store:
            self.b = b
            self.ratio = ratio
            self.noise = noise
            self.G = G[:-1, :-1]
            self.effects = np.linalg.solve(self.G, G[:-1, -1])
            self.M = M
            self.coef = M[:, -1] - M[:, :-1] @ self.effects
            self.resid = (
                self.within[:, -1]
                - self.within[:, :-1] @ self.effects
                + (self.coef / self.c)[self.j]
            )
        return cost if np.isfinite(cost) else 1e30


def verify():
    rng = np.random.default_rng(33)
    x = np.r_[0, np.round(rng.random(235), 3), 1]
    A = np.c_[np.ones(len(x)), rng.normal(size=(len(x), 3))]
    y = rng.normal(size=len(x))
    s = Fast(x, A, y)
    ss = Sample(x, A, y)
    for b in [0.0, 0.001, 0.2, 1.0, 3.0, 100.0, np.inf]:
        a = s.model(b, 10.0, True)
        d = ss.model(b, 10.0, True)
        np.testing.assert_allclose(a, d, atol=1e-7)
        np.testing.assert_allclose(s.resid, ss.resid, atol=1e-7)
        np.testing.assert_allclose(s.solve(ss.avg), ss.M, atol=1e-7)
    print("Dense covariance likelihood and residuals verified", flush=True)
