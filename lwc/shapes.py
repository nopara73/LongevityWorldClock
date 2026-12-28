"""Natural cubic biomarker effects with diminishing, nonrewarding tails.

A function is fixed to zero at the middle knot. Two coefficients are the
outward endpoint slopes. The others are interior heights. Derivative control
values must be nonpositive then nonnegative, allowing zero or one minimum.
"""

from dataclasses import dataclass
from functools import cached_property

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.interpolate import CubicSpline

from .age import quantiles
from .rank import weights
from .reconstruct import Geometry, predict

# Positive, right-skewed measures. The log transforms precede study scaling.
LOG = {
    85,
    87,
    97,
    98,
    106,
    117,
    118,
    1276,
    135,
    570,
    911,
    966,
    2235,
    2489,
    958,
    960,
    999,
    1125,
    7153,
    1512,
    2125,
    6603,
    6640,
    7076,
    7079,
    7080,
}
TAPER = 1.0
GRID, QUAD = hermgauss(13)
GRID *= np.sqrt(2.0)
QUAD /= np.sqrt(np.pi)


def knot_vector(z, w):
    q = quantiles(z, w, [0.05, 0.25, 0.50, 0.75, 0.95])
    if q[-1] - q[0] < 0.4:
        q[[0, -1]] = quantiles(z, w, [0.01, 0.99])
    low, high = q[0], q[-1]
    if high - low < 0.4:
        raise ValueError("An input has no usable central variation")
    out = [low]
    for v in q[1:-1]:
        if v - out[-1] > 0.15 and high - v > 0.15:
            out.append(v)
    if len(out) == 1:
        out.append((low + high) / 2)
    out.append(high)
    return np.array(out)


@dataclass
class Basis:
    knots: np.ndarray
    matrix: np.ndarray
    anchor: int
    spline: CubicSpline
    curve_penalty: np.ndarray

    @classmethod
    def build(cls, knots):
        k = np.asarray(knots, float)
        n = len(k)
        if n < 3 or not np.all(np.diff(k) > 0):
            raise ValueError("Require three or more strictly ordered knots")
        anchor = np.argmin(abs(k[1:-1])) + 1
        unit = CubicSpline(k, np.eye(n), bc_type="natural")
        # Convert outward slopes, interior heights and the zero anchor to ordinates.
        transform = np.eye(n)
        transform[0] = -unit(k[0], 1)
        transform[-1] = unit(k[-1], 1)
        matrix = np.delete(np.linalg.inv(transform), anchor, axis=1)
        spline = CubicSpline(k, matrix, bc_type="natural")
        curv = spline(k, 2)
        # The second derivative is piecewise linear. Integrate its square exactly.
        rough = np.zeros((n - 1, n - 1))
        for p, q, dx in zip(curv[:-1], curv[1:], np.diff(k), strict=True):
            rough += (
                dx / 6 * (2 * np.outer(p, p) + 2 * np.outer(q, q) + np.outer(p, q) + np.outer(q, p))
            )
        return cls(k, matrix, int(anchor), spline, rough / (k[-1] - k[0]))

    @property
    def size(self):
        return self.matrix.shape[1]

    @cached_property
    def rates(self):
        """Middle Bernstein coefficient of the quadratic derivative on each span.

        The first and last rates are the endpoint derivatives by naturality.
        At a join the derivative is a convex combination of the adjacent rates
        by C2 continuity. Thus one sign switch in the rates, from minus to
        plus, permits at most one switch in the whole derivative (including
        the tapered tails). The controls have the same dimension as beta.
        """
        x = self.knots[:-1]
        rate = self.spline(x, 1) + 0.5 * np.diff(self.knots)[:, None] * self.spline(x, 2)
        rate[[0, -1]] = 0
        rate[0, 0], rate[-1, -1] = -1, 1
        inv = np.linalg.inv(rate)
        inv[[0, -1]] = rate[[0, -1]]
        return rate, inv

    def cone(self, pilot):
        """Locate the sign split with least squared violation over knot widths."""
        rate, inv = self.rates
        d = rate @ pilot
        if pilot[0] < 0 or pilot[-1] < 0 or not np.isfinite(d).all():
            raise ValueError("Invalid outward-constrained pilot")
        weights = np.diff(self.knots) * d**2
        left = np.cumsum(np.where(d > 0, weights, 0))
        right = np.cumsum(np.where(d < 0, weights, 0)[::-1])[::-1]
        j = 1 + int(np.argmin(left[:-1] + right[1:]))
        d[:j] *= -1
        transform = inv.copy()
        transform[:, :j] *= -1
        return transform, d

    def certify(self, beta):
        """Validate the entire derivative, including the unbounded tails."""
        rates = self.rates[0] @ beta
        if beta[0] < 0 or beta[-1] < 0 or not np.isfinite(rates).all():
            raise ArithmeticError("Invalid tail slopes")
        tol = 1e-11 * max(1.0, np.max(np.abs(rates)))
        signs = np.sign(rates[np.abs(rates) > tol])
        if (np.diff(signs) < 0).any():
            raise ArithmeticError("Clock term reverses away from a single minimum")

    def at(self, z):
        a, b = self.knots[[0, -1]]
        core = np.clip(z, a, b)
        distance = TAPER * np.tanh((z - core) / TAPER)
        ans = self.spline(core)
        ans[..., 0] += np.maximum(0.0, -distance)
        ans[..., -1] += np.maximum(0.0, distance)
        return ans

    def integrate(self, mu, sd):
        # Integrate the curve, since in general E[f(Z)] differs from f(E[Z]).
        grid = mu[:, None] + sd[:, None] * GRID
        return np.einsum("ijk,j->ik", self.at(grid), QUAD, optimize=True)


@dataclass
class Feature:
    key: int
    log: bool
    center: float
    scale: float
    limits: np.ndarray
    robust: np.ndarray
    basis: Basis
    moment: np.ndarray
    projection: np.ndarray

    @classmethod
    def fit(cls, k, x, w):
        ok = np.isfinite(x)
        raw = x[ok]
        w = w[ok] / w[ok].sum()
        if k in LOG and (raw <= 0).any():
            raise ValueError(f"Invalid log input for {k}")
        v = np.log(raw) if k in LOG else raw
        limits = np.array([raw.min(), raw.max()])
        trimmed = quantiles(v, w, [0.005, 0.995])
        capped = np.clip(v, *trimmed)
        center = float(w @ capped)
        scale = float(np.sqrt(w @ (capped - center) ** 2))
        if scale < 1.0e-8:
            raise ValueError(f"No training variation for metric {k}")
        z = (v - center) / scale
        b = Basis.build(knot_vector(z, w))
        H = b.at(z)
        f = H - w @ H
        moment = (f.T * w) @ f
        proj = (w * ((capped - center) / scale)) @ f
        return cls(k, k in LOG, center, scale, limits, (trimmed - center) / scale, b, moment, proj)

    def raw(self, x):
        if self.log and np.any(x <= 0):
            raise ValueError(f"Non-positive measurement for {self.key}")
        return ((np.log(x) if self.log else x) - self.center) / self.scale

    def reported(self, z):
        """Give a missing Gen 5 result the same resolution as an observed one."""
        if self.key != 570:
            return z
        return self.raw(np.maximum(6, np.floor(np.exp(z * self.scale + self.center) + 0.5)))

    def cloud(self, mu, sd):
        grid = self.reported(mu[:, None] + sd[:, None] * GRID)
        return self.basis.at(grid)

    def expected_basis(self, mu, sd):
        return np.einsum("ijk,j->ik", self.cloud(mu, sd), QUAD, optimize=True)

    def export(self, beta):
        b = self.basis
        return dict(
            metric=self.key,
            log=self.log,
            center=self.center,
            scale=self.scale,
            support=self.limits.tolist(),
            knots=b.knots.tolist(),
            anchor=b.anchor,
            heights=(b.matrix @ beta).tolist(),
            taper=TAPER,
            pieces=(b.spline.c @ beta).T.tolist(),
            outward=[float(beta[0]), float(beta[-1])],
        )


@dataclass
class Design:
    observed: np.ndarray
    raw_z: np.ndarray
    mean: np.ndarray
    sd: np.ndarray
    smooth: np.ndarray
    linear: np.ndarray
    plain: np.ndarray
    outside: np.ndarray
    second: list


@dataclass
class Training:
    keys: list
    features: list
    geometry: Geometry
    columns: list

    @classmethod
    def fit(cls, frame, values, keys):
        array = values[keys].to_numpy(float)
        if not values.index.equals(frame.index):
            raise ValueError("Survey rows misaligned")
        w = weights(frame)
        features = [Feature.fit(k, x, w) for k, x in zip(keys, array.T, strict=True)]
        z = np.column_stack(
            [np.clip(f.raw(x), *f.robust) for f, x in zip(features, array.T, strict=True)]
        )
        geometry = Geometry.learn(z, frame, w)
        offsets = np.cumsum([0] + [f.basis.size for f in features])
        columns = [np.arange(i, j) for i, j in zip(offsets[:-1], offsets[1:], strict=True)]
        return cls(keys, features, geometry, columns)

    def indices(self, q):
        return np.concatenate([self.columns[i] for i in q])

    def transform(self, values, mode="conditional", drop=(), mass=None):
        # The API deliberately takes no demographics, ages, outcomes or follow-up.
        x = values[self.keys].to_numpy(float, copy=True)
        if len(drop):
            x[:, drop] = np.nan
        observed = np.isfinite(x)
        out = np.zeros_like(observed)
        raw = np.column_stack([f.raw(v) for f, v in zip(self.features, x.T, strict=True)])
        z = np.column_stack(
            [np.clip(col, *f.robust) for col, f in zip(raw.T, self.features, strict=True)]
        )
        if mode == "mean":
            mu = np.nan_to_num(z, nan=0.0)
            sd = (~observed).astype(float)
        elif mode in ("conditional", "adjusted"):
            r = self.geometry.raw if mode == "conditional" else self.geometry.adjusted
            mu, sd = predict(z, r)
        else:
            raise ValueError(mode)
        smooth = []
        second = []
        linear = np.where(observed, raw, mu)
        plain = linear.copy()
        for j, f in enumerate(self.features):
            obs = observed[:, j]
            missed = ~obs
            H = np.empty((len(x), f.basis.size))
            H[obs] = f.basis.at(raw[obs, j])
            if missed.any():
                if mass is None:
                    H[missed] = f.expected_basis(mu[missed, j], sd[missed, j])
                else:
                    cloud = f.cloud(mu[missed, j], sd[missed, j])
                    H[missed] = np.einsum("ijk,j->ik", cloud, QUAD, optimize=True)
                    dev = cloud - H[missed, None, :]
                    v = (mass[missed, None] * QUAD).reshape(-1)
                    D = dev.reshape(-1, H.shape[1])
                    second.append((D.T * v) @ D)
            elif mass is not None:
                second.append(np.zeros((H.shape[1], H.shape[1])))
            smooth.append(H)
            if f.log:
                # Raw-unit linear control, scaled by the local log transformation slope.
                plain[obs, j] = np.expm1(f.scale * raw[obs, j]) / f.scale
                plain[missed, j] = (
                    np.expm1(f.scale * mu[missed, j] + 0.5 * (sd[missed, j] * f.scale) ** 2)
                    / f.scale
                )
            if f.key == 570 and missed.any():
                grid = f.reported(mu[missed, j, None] + sd[missed, j, None] * GRID)
                linear[missed, j] = grid @ QUAD
                plain[missed, j] = np.expm1(f.scale * grid) @ QUAD / f.scale
            out[:, j] = (x[:, j] < f.limits[0]) | (x[:, j] > f.limits[1])
        return Design(observed, raw, mu, sd, np.column_stack(smooth), linear, plain, out, second)

    def penalties(self):
        # Penalize the component coefficients of the linear part, shrinking
        # low-variance directions more. Retain every direction in the fit.
        g = self.geometry
        inverse = np.linalg.inv(g.axes)
        spectral = (inverse.T * (1 + 0.5 / (g.eigen + 0.2))) @ inverse
        size = sum(f.basis.size for f in self.features)
        effects = np.zeros((len(self.keys), size))
        amplitude = np.zeros((size, size))
        curvature = np.zeros((size, size))
        for j, (f, ix) in enumerate(zip(self.features, self.columns, strict=True)):
            effects[j, ix] = f.projection
            block = np.ix_(ix, ix)
            # Subtract the part already represented in the linear projection.
            rest = f.moment - np.outer(f.projection, f.projection)
            amplitude[block] = (rest + 0.01 * np.eye(len(ix))) / g.scale[j] ** 2
            curvature[block] = f.basis.curve_penalty / g.scale[j] ** 2
        return amplitude + effects.T @ spectral @ effects, curvature, spectral
