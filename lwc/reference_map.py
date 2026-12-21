"""Integrate annual survey distributions efficiently, including the unbounded tail."""

from dataclasses import dataclass

import numpy as np

from .years import FLOOR, PROJECT_FROM, Scale

AGES = np.arange(FLOOR, PROJECT_FROM)
FIT_START = 55
ANCHOR_START = 70
ANCHOR_YEARS = PROJECT_FROM - ANCHOR_START
TICKS = 2000


def annual_weights(f):
    if not np.array_equal(np.sort(f.age.unique()), AGES) or f.sex.nunique() != 1:
        raise ValueError("One sex and every reference age required")
    return (f.w / f.groupby("age").w.transform("sum")).to_numpy()


def trend(medians, start=FIT_START):
    """One vote per age. Accept the full age span or just its last years."""
    if not FLOOR <= start < PROJECT_FROM - 1:
        raise ValueError("At least two reference ages are required")
    x = np.arange(start, PROJECT_FROM)
    x = x - x.mean()
    b = (np.asarray(medians)[..., -len(x) :] @ x) / (x @ x)
    if not np.all(np.isfinite(b) & (b > 0)):
        raise ValueError("A rising older-age trend is required for extrapolation")
    return b


@dataclass
class Distribution:
    """Strictly-below queries at arbitrary scores, with mass shared across draws."""

    x: np.ndarray
    cumulative: np.ndarray
    moment: np.ndarray | None

    @classmethod
    def fit(cls, scores, weights, anchor):
        n, draws = scores.shape
        if len(weights) != n or draws == 0 or not np.isfinite(scores).all():
            raise ValueError("Invalid reference profiles")
        if not np.all(np.isfinite(weights) & (weights > 0)):
            raise ValueError("Invalid examination weight")
        order = np.argsort(scores.ravel(), kind="stable")
        x = scores.ravel()[order]
        mass = weights[order // draws] / (weights.sum() * draws)
        cumulative = np.r_[0.0, np.cumsum(mass)]
        moment = np.r_[0.0, np.cumsum(mass * x)] if anchor else None
        return cls(x, cumulative, moment)

    def median(self):
        half = self.cumulative[-1] / 2
        i = np.searchsorted(self.cumulative, half)
        if abs(self.cumulative[i] - half) < 1e-10 and i < len(self.x):
            return (self.x[i - 1] + self.x[i]) / 2
        return self.x[i - 1]

    def below(self, s):
        return self.cumulative[np.searchsorted(self.x, s, side="left")]

    def excess(self, s):
        """Mean of max(s − X, 0) over a projected age distribution."""
        i = np.searchsorted(self.x, s, side="left")
        return np.maximum(s * self.cumulative[i] - self.moment[i], 0.0)


@dataclass
class Reference:
    """An annual mixture with an open continuation at constant slope."""

    rooms: dict[int, Distribution]
    slope: float

    @classmethod
    def fit(cls, f, draws=None, *, first=FLOOR):
        if f.sex.nunique() != 1 or not np.array_equal(
            np.sort(f.age.unique()), np.arange(first, PROJECT_FROM)
        ):
            raise ValueError("One sex and every reference age required")
        if draws is None:
            draws = f.score.to_numpy()[:, None]
        if len(draws) != len(f) or draws.ndim != 2 or first > FIT_START:
            raise ValueError("Missing or misaligned profiles")
        w = f.w.to_numpy()
        rooms = {
            int(age): Distribution.fit(draws[ix], w[ix], age >= ANCHOR_START)
            for age, ix in f.groupby("age", sort=True).indices.items()
        }
        slope = float(trend([g.median() for g in rooms.values()]))
        return cls(rooms, slope)

    def medians(self):
        return np.array([r.median() for r in self.rooms.values()])

    def project(self, s, *, at=None, slope=None):
        """With an age midpoint, return its CDF. Otherwise integrate from 80."""
        b = self.slope if slope is None else slope
        if not np.isfinite(b) or b <= 0:
            raise ValueError("Invalid projection slope")
        total = 0.0
        for a in range(ANCHOR_START, PROJECT_FROM):
            g = self.rooms[a]
            if at is None:
                total += g.excess(s - (PROJECT_FROM - 0.5 - a) * b) / b
            else:
                total += g.below(s - (at - a - 0.5) * b)
        return total / ANCHOR_YEARS

    def evaluate(self, scores, *, slope=None):
        x = np.asarray(scores)
        return FLOOR + sum(g.below(x) for g in self.rooms.values()) + self.project(x, slope=slope)

    def export(self):
        if min(self.rooms) != FLOOR:
            raise ValueError("Only a complete reference can be exported")
        # Pad both ends past every knot, including all translated anchor scores.
        first = int(np.floor(min(g.x[0] for g in self.rooms.values()) * TICKS)) - 2
        last = int(np.ceil(max(g.x[-1] for g in self.rooms.values()) * TICKS)) + 2
        last += int(np.ceil(self.slope * TICKS * ANCHOR_YEARS))
        ticks = np.arange(first, last + 1) / TICKS
        years = self.evaluate(ticks).round(7).tolist()
        return Scale(first, TICKS, self.slope, tuple(years))


def scores_at(scale, readings):
    """Invert the earlier lookup, using the upper endpoint of flat sections."""
    y = np.asarray(scale.years)
    x = (scale.first_tick + np.arange(len(y))) / scale.ticks_per_score
    return np.interp(readings, y, x) + np.maximum(0, np.asarray(readings) - y[-1]) * scale.slope
