"""Reconstruct the enrolled participants. Kept separate from the published clocks."""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.special import log_ndtr, ndtr, ndtri, ndtri_exp
from scipy.stats import qmc

from lwc.age import quantiles
from lwc.reconstruct import complete, detrend, pairwise
from lwc.reference_draws import age_parameters, conditional, implied_ingredients
from lwc.splits import partition


@dataclass
class Marginal:
    """Every measured participant contributes one observation, including ties."""

    values: np.ndarray
    z: np.ndarray
    edges: np.ndarray
    limits: np.ndarray

    @classmethod
    def fit(cls, readings):
        x = readings[np.isfinite(readings)]
        values, count = np.unique(x, return_counts=True)
        if len(values) < 2:
            raise ValueError("Need variation in each development measurement")
        cumulative = count.cumsum()
        z = ndtri((cumulative - 0.5 * count) / len(x))
        edges = ndtri(cumulative[:-1] / len(x))
        limits = np.interp(quantiles(x, np.ones(len(x)), [0.005, 0.995]), values, z)
        return cls(values, z, edges, limits)

    def normal(self, values):
        return np.clip(np.interp(values, self.values, self.z), *self.limits)

    def readings(self, z):
        return self.values[np.searchsorted(self.edges, z)]

    def bounds(self, lo, hi):
        boundaries = np.r_[-np.inf, self.edges, np.inf]
        return boundaries[self.values.searchsorted(lo)], boundaries[
            self.values.searchsorted(hi, "right")
        ]


def calibrate(marginals, target, support, *, completion=complete):
    """Invert correlations after transforming paired normal ranks to empirical readings."""
    coefficients = []
    for marginal in marginals:
        z = marginal.edges
        delta = np.diff(marginal.values) * np.exp(-z * z / 2) / np.sqrt(2 * np.pi)
        mass = np.diff(np.r_[0, ndtr(z), 1])
        sd = np.sqrt(mass @ ((marginal.values - mass @ marginal.values) ** 2))
        previous, current = np.zeros_like(z), np.ones_like(z)
        row = []
        # Orthonormal Hermite recurrence for the empirical inverse distribution.
        for k in range(1, 97):
            row.append(delta @ current / (np.sqrt(k) * sd))
            previous, current = current, (z * current - np.sqrt(k - 1) * previous) / np.sqrt(k)
        coefficients.append(row)
    left, right = -np.ones_like(target), np.ones_like(target)
    for _ in range(33):
        latent = (left + right) * 0.5
        value = np.zeros_like(target)
        for col in np.asarray(coefficients).T[::-1]:
            value = (value + np.outer(col, col)) * latent
        left = np.where(value < target, latent, left)
        right = np.where(value >= target, latent, right)
    result = np.where(np.isfinite(target), latent, np.nan)
    np.fill_diagonal(result, 1)
    return completion(result, support)


@lru_cache(maxsize=4)
def grid(dimensions, count):
    """The same deterministic integration grid for every participant."""
    if count < 4 or count & (count - 1):
        raise ValueError("Expected a power of two of at least four")
    bits = 28
    q = qmc.Sobol(d=dimensions, scramble=False, bits=bits)
    u = q.random_base2(count.bit_length() - 1)
    primes = [a for a in range(2, 400) if not any(a % b == 0 for b in range(2, int(a**0.5) + 1))]
    shift = ((np.sqrt(primes[:dimensions]) % 1) * 2**bits).astype(np.uint32)
    nodes = (((u * 2**bits).astype(np.uint32) ^ shift) + 0.5) / 2**bits
    return nodes, np.ascontiguousarray(ndtri(nodes))


@dataclass
class Reconstruction:
    sex: int
    keys: tuple
    marginals: list
    means: np.ndarray
    spread: np.ndarray
    prediction: np.ndarray
    coupling: np.ndarray
    shared: np.ndarray
    urine_limits: tuple | None

    @classmethod
    def fit(cls, frame, values):
        """Use one row per development participant. Never read source weights."""
        if not frame.index.equals(values.index) or not partition(frame).eq("development").all():
            raise ValueError("Expected aligned development participants only")
        if not values.columns.is_unique or frame.sex.nunique() != 1 or frame.empty:
            raise ValueError("Expected one sex and unique measurements")
        keys = tuple(values.columns)
        x = values.to_numpy(float)
        # Keep source sampling weights available for independent analyses.
        unit = np.ones(len(frame), dtype=float)
        marginals = [Marginal.fit(v) for v in x.T]
        z = np.column_stack([m.normal(v) for m, v in zip(marginals, x.T, strict=True)])
        means, sd = age_parameters(z, frame, unit)
        raw, _, shared = pairwise(detrend(x, frame, unit, True), unit)
        residual = detrend(z, frame, unit, True)
        rank, support, _ = pairwise(residual, unit)
        # Calibration uses the standardized residuals of the same enrolled people.
        _, effective, _ = pairwise(residual / sd, unit)
        limits = implied_ingredients(values).get((1239, 118))
        return cls(
            int(frame.sex.iloc[0]),
            keys,
            marginals,
            means,
            sd,
            complete(rank, support),
            calibrate(marginals, raw, effective),
            shared,
            limits,
        )

    def conditional_parameters(self, readings, age):
        """Conditional means and a joint residual factor, in missing-column order."""
        seen = np.isfinite(readings)
        observed = np.flatnonzero(seen)
        lost = np.flatnonzero(~seen)
        level = np.clip(age, 20, 79) - 20
        base = int(level)
        mix = level - base
        mu = (1 - mix) * self.means[base] + mix * self.means[min(base + 1, 59)]
        z = np.array([self.marginals[i].normal(readings[i]) for i in observed])
        beta, _, sd = conditional(self.prediction, seen, lost)
        _, factor, coupled_sd = conditional(self.coupling, seen, lost)
        factor *= (sd / coupled_sd)[None, :]
        mean = mu[lost] + ((z - mu[observed]) / self.spread[observed] @ beta) * self.spread[lost]
        return mean, factor * self.spread[lost], sd * self.spread[lost]

    def profiles(self, row, age, *, height_cm=None):
        """Return possible complete rows and their masses in the fitted column order.

        Keep an observed reading fixed in every row. Each participant contributes
        a total of one regardless of how many of the proposed rows are feasible.
        """
        if tuple(row.index) != self.keys or not np.isfinite(age):
            raise ValueError("Expected the fitted measurement order and examination age")
        x = row.to_numpy(dtype=float)
        if np.isinf(x).any():
            raise ValueError("Use missing values for unavailable readings")
        if np.isfinite(x).all():
            return x[None, :].copy(), np.ones(1)
        missing = np.flatnonzero(np.isnan(x))
        mean, factor, sd = self.conditional_parameters(x, age)
        idx = {k: j for j, k in enumerate(self.keys)}
        grip = None
        if 7074 in idx and np.isnan(x[idx[7074]]) and np.isfinite(x[idx[53]]):
            # Restrict the combined grip to the feasible interval given the maximum.
            j = idx[7074]
            hand = x[idx[53]]
            lo, hi = self.marginals[j].bounds(hand, 2 * hand)
            if lo < hi:
                col = int(np.searchsorted(missing, j))
                cdf = log_ndtr((np.array([lo, hi]) - mean[col]) / sd[col])
                transport = factor.T @ factor[:, col] / sd[col] ** 2
                grip = col, cdf, transport
        # Keep the original proposal grid and its nested quarter-grid check.
        size = 2048
        while size <= 2048 * 32:
            u, normal = grid(len(x) + 1, size)
            latent = np.ascontiguousarray(factor.T @ normal[:, : len(missing)].T)
            latent += mean[:, None]
            if grip is not None:
                col, cdf, transport = grip
                p = u[:, -1]
                v = mean[col] + sd[col] * ndtri_exp(
                    np.logaddexp(np.log1p(-p) + cdf[0], np.log(p) + cdf[1])
                )
                latent += transport[:, None] * (v - latent[col])[None, :]
            drawn = np.broadcast_to(x[:, None], (len(x), size)).copy()
            for j, z in zip(missing, latent, strict=True):
                drawn[j] = self.marginals[j].readings(z)
            keep = self._valid(x, drawn, idx, height_cm, grip is None)
            if keep[: size // 4].any():
                return drawn[:, keep].T, np.full(keep.sum(), 1 / keep.sum())
            size *= 2
        raise ValueError("No feasible support on the nested proposal grid")

    def _valid(self, x, drawn, idx, height, unrestricted_grip):
        """Apply the coupled benchmark's physical constraints to proposed rows."""
        missing = {k for k, j in idx.items() if np.isnan(x[j])}
        values = {k: drawn[j] for k, j in idx.items()}
        limits = {k: self.marginals[j].values[[0, -1]] for k, j in idx.items()}
        valid = np.ones(drawn.shape[1], dtype=bool)
        if 7074 in missing:
            hand = values[53]
            if unrestricted_grip and 53 not in missing:
                values[7074][:] = np.clip(values[7074], hand, 2 * hand)
            valid &= (values[7074] >= hand) & (values[7074] <= 2 * hand)
        for low, high, strict in [
            (81, 82, False),
            (8, 7, True),
            (123, 124, True),
            (972, 108, False),
        ]:
            if low in idx and high in idx and (low in missing or high in missing):
                valid &= values[low] < values[high] if strict else values[low] <= values[high]
        if self.urine_limits is not None and missing.intersection((1239, 118)):
            ratio, low, high = self.urine_limits
            creatinine = ratio * values[1239] / values[118]
            valid &= (creatinine >= low - 1e-8) & (creatinine <= high + 1e-8)

        def derived(key, v, possible=None):
            # When a fixed ingredient makes the empirical range impossible,
            # preserve the exact identity and require a positive derived value.
            values[key][:] = v
            lo, hi = limits[key]
            if possible is not None and max(lo, possible[0]) >= min(hi, possible[1]):
                return v > 0
            return (v >= lo) & (v <= hi)

        if 129 in missing:
            possible = None
            if 127 in missing and 128 not in missing:
                possible = 100 * limits[127] / x[idx[128]]
            elif 128 in missing and 127 not in missing:
                possible = 100 * x[idx[127]] / limits[128][::-1]
            valid &= derived(129, 100 * values[127] / values[128], possible)
        if 6628 in missing:
            possible = None
            if 28 in missing and 474 not in missing:
                possible = limits[28] - np.pi * x[idx[474]] / 10
            elif 474 in missing and 28 not in missing:
                possible = x[idx[28]] - np.pi * limits[474][::-1] / 10
            valid &= derived(6628, values[28] - np.pi * values[474] / 10, possible)
        if 7088 in missing and height is not None and np.isfinite(height) and height > 0:
            scale = (height / 100) ** 1.5
            valid &= derived(7088, values[21] / scale - 18, limits[21] / scale - 18)
        return valid
