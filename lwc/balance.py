"""Train the age-only comparison weights. Never called by the calculator.

For two participants under observation just before the first death, p is
the conditional probability the first person dies given that one dies.
With proportional hazards p = logistic(eta_i - eta_j). A pair in which i
dies first gets weight 2(1-p), the opposite ordering gets weight 2p.
Thus their expected masses are equal, 2p(1-p), if calibrated. This is
overlap weighting. A score driven only by age then has expected C = 1/2.
"""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import minimize

from .files import RESULTS, read_json
from .incidence import AGE, GRID, Followup


@dataclass
class Risk:
    """Weighted stratified Cox partial likelihood with Breslow ties."""

    index: np.ndarray
    weight: np.ndarray
    events: np.ndarray
    entry: np.ndarray
    leave: np.ndarray

    @classmethod
    def make(cls, ix, follow, w):
        events = follow.dead[ix]
        time = np.unique(follow.time[ix][events])
        return cls(
            ix,
            w[ix] / w[ix].mean(),
            np.searchsorted(time, follow.time[ix][events]),
            np.searchsorted(time, follow.start[ix], side="right"),
            np.searchsorted(time, follow.time[ix], side="right"),
        )

    def terms(self, event):
        return np.bincount(self.events, self.weight[event[self.index]])

    def loss(self, eta, deaths, observed):
        m = len(deaths)
        mass = self.weight * np.exp(eta)
        # Sum remaining exits backwards. A forward running balance can
        # subtract away the last event during the optimizer's trial steps.
        exits = np.bincount(self.leave, mass, minlength=m + 1)
        pool = np.cumsum(exits[::-1])[::-1][1:]
        if np.any(self.entry):
            entries = np.bincount(self.entry, mass, minlength=m + 1)
            future = np.cumsum(entries[::-1])[::-1][1:]
            small = np.flatnonzero(pool - future < 1e-7 * pool)
            pool = pool - future
            for k in small:
                pool[k] = mass[(self.entry <= k) & (self.leave > k)].sum()
        if np.any(pool <= 0):
            raise ArithmeticError("Cox risk set lost all support")
        slope = np.r_[0.0, np.cumsum(deaths / pool)]
        return (
            deaths @ np.log(pool) - observed @ eta,
            mass * (slope[self.leave] - slope[self.entry]) - observed,
        )


K = len(GRID)
# A shared smooth age curve plus shrunk smooth departures within each wave.
# Penalize bending on the fixed five-year grid. Tiny groups borrow an age
# slope, never an outcome, baseline hazard or pair from another wave.
D2 = np.diff(np.eye(K), n=2, axis=0)
ROUGH = D2.T @ D2
COMMON = 8 * ROUGH + 1e-4 * np.eye(K)
DEVIATION = 16 * ROUGH + 2 * np.eye(K)


@dataclass
class AgeBalance:
    sex: int
    shared: list
    coefficients: dict

    @classmethod
    def flat(cls, sex):
        return cls(int(sex), [0.0] * K, {})

    @classmethod
    def fit(cls, frame):
        """Only the training people supplied here can affect the curves."""
        rec = Followup.read(frame)
        w = frame.weight.to_numpy(float)
        if not np.isfinite(w).all() or (w <= 0).any():
            raise ValueError("Invalid design weights")
        groups = [g for g in rec.groups() if len(g) > 1 and rec.dead[g].any()]
        sex = int(frame.sex.iloc[0])
        if not groups:
            return cls.flat(sex)
        folds = [Risk.make(ix, rec, w) for ix in groups]
        design = [
            (r, AGE(rec.age[r.index]), r.terms(rec.dead), r.weight * rec.dead[r.index])
            for r in folds
        ]
        n = len(folds)

        def objective(theta):
            b = theta.reshape(n + 1, K)
            slope = b @ DEVIATION
            slope[0] = b[0] @ COMMON
            value = 0.5 * np.sum(slope * b)
            for j, (r, x, d, o) in enumerate(design, 1):
                loss, grad = r.loss(x @ (b[0] + b[j]), d, o)
                value += loss
                update = x.T @ grad
                slope[j] += update
                slope[0] += update
            return value, slope.ravel()

        ans = minimize(
            objective,
            np.zeros((n + 1) * K),
            jac=True,
            method="L-BFGS-B",
            bounds=[(-8.0, 8.0)] * ((n + 1) * K),
            options=dict(maxiter=650, ftol=1e-13, gtol=1e-6, maxcor=16),
        )
        if not ans.success or not np.isfinite(ans.x).all():
            raise ArithmeticError(ans.message)
        b = ans.x.reshape(n + 1, K)
        return cls(
            sex,
            b[0].tolist(),
            {str(rec.wave[g[0]]): (b[0] + b[i]).tolist() for i, g in enumerate(groups, 1)},
        )

    def evaluate(self, rec, sex):
        if int(sex) != self.sex:
            raise ValueError("Mismatched sex in age adjustment")
        # Natural linear continuation for age-boundary diagnostics only.
        bounded = np.clip(rec.age, GRID[0], GRID[-1])
        z = AGE(bounded) + (rec.age - bounded)[:, None] * AGE(bounded, 1)
        value = z @ self.shared
        for ix in rec.groups():
            if len(ix) and (b := self.coefficients.get(str(rec.wave[ix[0]]))) is not None:
                value[ix] = z[ix] @ b
        return value

    @classmethod
    def frozen(cls, sex):
        return cls(**read_json(RESULTS / "age-adjustment.json")[str(int(sex))])
