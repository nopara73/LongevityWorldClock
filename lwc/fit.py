"""Penalized logistic loss on comparable survival pairs and sparse panel search."""

from dataclasses import dataclass
from itertools import combinations

import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import minimize
from scipy.special import expit, log_expit

from .inputs import bill, ingredients

# Fixed search grid. The final choice is made on cross-fitted development pairs.
STRENGTHS = (0.002, 0.01, 0.05, 0.25, 1.25, 6.25, 31.25)
ROUGHNESS = (0.1, 1.0, 10.0, 50.0, 250.0)
GRID = [(a, b) for a in STRENGTHS for b in ROUGHNESS]
BUDGET_TARGET = 0.95


def bounds(shape, q):
    nonnegative = []
    for i in q:
        n = shape.features[i].basis.size
        nonnegative.extend([True] + [False] * (n - 2) + [True])
    return np.array(nonnegative)


def conditional_loss(beta, X, p, w, penalty):
    score = X @ beta
    contrast = score[p.earlier] - score[p.later]
    slope = -w * expit(-contrast)
    v = np.bincount(p.earlier, slope, minlength=p.n) - np.bincount(p.later, slope, minlength=p.n)
    penalty_grad = penalty @ beta
    loss = -w @ log_expit(contrast) + 0.5 * beta @ penalty_grad
    return loss, X.T @ v + penalty_grad


def solve(X, p, penalty, limit, init=None):
    # A positive diagonal re-scaling preserves signs and improves numerical conditioning.
    w = p.w / p.w.sum()
    d = 1 / np.sqrt(np.maximum(1.0e-7, np.var(X, axis=0) * 0.25 + np.diag(penalty)))
    Z = np.ascontiguousarray(X * d)
    bounds = np.column_stack([np.where(limit, 0.0, -np.inf), np.full(len(d), np.inf)])
    v = np.zeros(len(d)) if init is None else init / d
    ans = minimize(
        conditional_loss,
        v,
        args=(Z, p, w, penalty * np.outer(d, d)),
        jac=True,
        method="L-BFGS-B",
        bounds=bounds,
        options={"maxiter": 650, "ftol": 2.0e-11, "gtol": 1.0e-6, "maxcor": 18},
    )
    if not ans.success or not np.isfinite(ans.x).all():
        raise ArithmeticError(ans.message)
    return ans.x * d


def contrasts(z, p):
    """Second moment of matched differences, evaluated in bounded memory."""
    gram = np.zeros((z.shape[1], z.shape[1]))
    for i in range(0, len(p.w), 4096):
        sl = slice(i, i + 4096)
        block = z[p.earlier[sl]] - z[p.later[sl]]
        gram += (block.T * p.w[sl]) @ block
    return gram / p.w.sum()


@dataclass
class Learner:
    shape: object
    data: object
    pairs: object
    mag: np.ndarray
    curv: np.ndarray
    spectral: np.ndarray
    gram: np.ndarray
    uncertainty: np.ndarray
    linear_noise: np.ndarray
    plain_noise: np.ndarray

    @classmethod
    def build(cls, shape, values, p, guard=True):
        # Pair incidence is the sum of both endpoint weights. It sums to two.
        w = p.w / p.w.sum()
        incidence = np.bincount(p.earlier, w, minlength=p.n) + np.bincount(
            p.later, w, minlength=p.n
        )
        data = shape.transform(values, mass=incidence)
        uncertainty = block_diag(*data.second) * float(guard)
        linear_noise = incidence @ (data.sd**2) * float(guard)
        plain_noise = linear_noise.copy()
        for j, f in enumerate(shape.features):
            if f.log:
                v = (f.scale * data.sd[:, j]) ** 2
                plain_noise[j] = (
                    (incidence @ (np.expm1(v) * np.exp(2 * f.scale * data.mean[:, j] + v)))
                    / f.scale**2
                    * float(guard)
                )
        return cls(
            shape,
            data,
            p,
            *shape.penalties(),
            contrasts(data.smooth, p) + uncertainty,
            uncertainty,
            linear_noise,
            plain_noise,
        )

    def smooth(self, q, param, init=None):
        idx = self.shape.indices(q)
        strength, rough = param
        # Curvature is block diagonal. Each block belongs to exactly one
        # selected term, while the amplitude penalty still couples the terms.
        rough = np.asarray(rough, dtype=float)
        if not np.isfinite(rough).all() or (rough < 0).any():
            raise ValueError("Invalid curvature penalty")
        if rough.ndim == 1 and rough.size == len(q):
            rough = np.repeat(rough, [self.shape.features[j].basis.size for j in q])
        elif rough.ndim != 0:
            raise ValueError("Expected one smoothing setting per selected term")
        block = np.ix_(idx, idx)
        P = strength * (self.mag[block] + rough * self.curv[block]) + 0.25 * self.uncertainty[block]
        return solve(self.data.smooth[:, idx], self.pairs, P, bounds(self.shape, q), init)

    def linear(self, q, strength, kind="linear"):
        noise = self.plain_noise if kind == "plain" else self.linear_noise
        penalty = strength * self.spectral + 0.25 * np.diag(noise)
        return solve(
            getattr(self.data, kind)[:, q],
            self.pairs,
            penalty[np.ix_(q, q)],
            np.zeros(len(q), dtype=bool),
        )

    def search(self, teacher, param, eligible=None, beam=10):
        """Approximate nonlinear teacher contrasts under a distinct ingredient budget.

        Search is a forward beam, followed by swaps. Score a menu by an analytic
        ridge projection on pair differences. Refit the actual constrained survival
        model separately for each selected menu. No deployment-time auxiliary tests.
        """
        shape = self.shape
        keys = shape.keys
        allowed = tuple(range(len(keys))) if eligible is None else tuple(eligible)
        id_to_field = [frozenset(ingredients(k)) for k in keys]
        parts = sorted({id_to_field[i] for i in allowed}, key=lambda s: (len(s), sorted(s)))
        whole = frozenset().union(*parts)
        rhs = self.gram @ teacher
        target = teacher @ rhs
        # Numerical ridge only for the projection, separate from the final score fit.
        P = self.gram + 0.01 * (self.mag + param[1] * self.curv)
        cache = {}

        def terms(menu):
            return tuple(i for i in allowed if id_to_field[i] <= menu)

        def evaluate(menu):
            if menu in cache:
                return cache[menu]
            q = terms(menu)
            if not q:
                return -np.inf
            cols = shape.indices(q)
            g = rhs[cols]
            score = float(g @ np.linalg.solve(P[np.ix_(cols, cols)], g) / target)
            cache[menu] = score
            return score

        def sort_key(menu):
            return -round(evaluate(menu), 13), len(menu), sorted(menu)

        # Explore all one- and two-quantity starts. Never require a larger menu
        # to contain the best smaller menu.
        buckets = [set() for _ in range(len(whole) + 1)]

        def add(menu):
            buckets[len(menu)].add(menu)

        for part in parts:
            add(part)
        singleton = [b for b in parts if len(b) == 1]
        for u, v in combinations(singleton, 2):
            add(u | v)
        prior = None
        path = []
        for budget, choices in enumerate(buckets[1:], 1):
            if prior:
                choices.add(prior)
            if not choices:
                continue
            initial = sorted(choices, key=sort_key)[:beam]
            top = initial[0]
            for _ in range(3):
                # Trade one selected term for any alternative, also dropping
                # ingredients that could no longer enter a complete equation.
                swaps = set()
                for old in sorted(top):
                    for proposal in parts:
                        raw = (top - {old}) | proposal
                        if len(raw) > budget:
                            continue
                        reduced = frozenset().union(*(id_to_field[i] for i in terms(raw)))
                        if reduced:
                            swaps.add(reduced)
                better = min(swaps | {top}, key=sort_key)
                if better == top:
                    break
                top = better
            prev = prior
            prior = top
            path.append(
                dict(
                    budget=budget,
                    subset=terms(top),
                    projection=evaluate(top),
                    cost=len(top),
                    repeated=top == prev,
                )
            )
            for base in set(initial) | {top}:
                for new in parts:
                    cand = base | new
                    if len(cand) > budget:
                        add(cand)
        if not path or path[-1]["subset"] != allowed:
            raise ArithmeticError("Incomplete budget search")
        for row in path:
            if len(bill([keys[i] for i in row["subset"]])) != row["cost"]:
                raise ArithmeticError("Incorrect ingredient charge")
        return path, len(cache)
