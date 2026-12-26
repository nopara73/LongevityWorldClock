"""Sufficient statistics for every eligible pair without a quadratic matrix.

A death at t may be compared with later exits whose entry precedes t.
For restricted durations the two observation intervals must overlap.
Ordering the entries and exits separately gives both sums by subtraction.
"""

from dataclasses import dataclass

import numpy as np
from scipy.interpolate import CubicSpline


def exam_age(frame):
    """Use released examination months or fractional ages where available."""
    age = frame.get("exam_age", frame.age).to_numpy(float)
    if not np.isfinite(age).all():
        raise ValueError("Missing age at measurement")
    return age


@dataclass
class Followup:
    wave: np.ndarray
    age: np.ndarray
    time: np.ndarray
    dead: np.ndarray
    start: np.ndarray

    @classmethod
    def read(cls, frame):
        if frame.index.has_duplicates or frame.sex.nunique() != 1 or frame.sex.isna().any():
            raise ValueError("Require one sex and unique participants")
        time = frame.months.to_numpy(float)
        event = frame.dead.to_numpy(float)
        start = np.zeros(len(frame))
        if "entry_months" in frame:
            start = frame.entry_months.fillna(0).to_numpy(float)
        if not np.isfinite(start).all() or (start < 0).any() or (start > time).any():
            raise ValueError("Invalid delayed entry")
        if (
            frame.wave.isna().any()
            or not np.isfinite(time).all()
            or (time < 0).any()
            or not np.isin(event, [0, 1]).all()
        ):
            raise ValueError("Invalid follow-up data")
        return cls(
            frame.wave.to_numpy(),
            exam_age(frame),
            time,
            event.astype(bool),
            np.where(start == 0, -np.inf, start),
        )

    def groups(self):
        order = np.argsort(self.wave, kind="stable")
        cut = np.flatnonzero(self.wave[order[1:]] != self.wave[order[:-1]]) + 1
        for rows in np.split(order, cut):
            yield rows[self.start[rows] < self.time[rows]]


class Intervals:
    """Adjacency and signed incidence products for a single wave."""

    def __init__(self, start, time, weight, event=None):
        if not np.all(start < time):
            raise ValueError("An interval must have positive observation after entry")
        self.weight = weight
        self.entry = np.argsort(start, kind="stable")
        self.exit = np.argsort(time, kind="stable")
        self.entered = np.searchsorted(start[self.entry], time, side="left")
        self.exited = np.searchsorted(time[self.exit], time, side="right")
        self.event = event
        self.first = np.searchsorted(time[self.exit], start, side="right")
        if event is not None:
            self.last = np.searchsorted(time[self.exit], time, side="left")
        self.degree, self.sign = self.apply(np.ones((len(time), 1)))
        self.mass = self.degree.sum() / 2
        if event is not None:
            self.pairs = int((self.entered - self.exited)[event].sum())
        else:
            self.pairs = int(self.count().sum() // 2)

    def count(self, members=None):
        """Numbers of partners in a subset, independent of the analysis weights."""
        if members is None:
            members = np.ones(len(self.weight), dtype=int)
        before = np.cumsum(np.r_[0, members[self.entry]])[self.entered]
        if self.event is not None:
            later = before - np.cumsum(np.r_[0, members[self.exit]])[self.exited]
            d = np.cumsum(np.r_[0, (members * self.event)[self.exit]])
            return self.event * later + d[self.last] - d[self.first]
        return before - np.cumsum(np.r_[0, members[self.exit]])[self.first] - members

    def apply(self, x):
        """Return (W + W') x and (W − W') x, using product weights."""
        w = self.weight[:, None]
        z = w * x
        zero = np.zeros((1, x.shape[1]))
        entries = np.cumsum(np.vstack((zero, z[self.entry])), axis=0)
        exits = np.cumsum(np.vstack((zero, z[self.exit])), axis=0)
        if self.event is None:
            return w * (entries[self.entered] - exits[self.first] - z), 0
        d = np.cumsum(np.vstack((zero, (z * self.event[:, None])[self.exit])), axis=0)
        after = self.event[:, None] * (entries[self.entered] - exits[self.exited])
        before = d[self.last] - d[self.first]
        return w * (after + before), w * (after - before)

    def laplace(self, x):
        return self.degree * x - self.apply(x)[0]

    def product(self, x, y, ordered=False):
        """Case log-weight derivatives of Σ wᵢwⱼ Δx (Δy + ordered)."""
        adj, directed = self.apply(x)
        value = x * self.laplace(y) - y * adj + self.apply(x * y)[0]
        if ordered:
            value += self.sign * x - directed
        return value


# Natural cubic age curves with a five-year grid. No knots are placed
# by inspecting deaths, individual biomarker results or test participants.
GRID = np.arange(20, 81, 5)
AGE = CubicSpline(GRID, np.eye(len(GRID)), bc_type="natural")
D2 = np.diff(np.eye(len(GRID)), n=2, axis=0)[:, 1:]
PENALTY = 4.0 * D2.T @ D2 + np.eye(len(GRID) - 1) * 1e-4


def features(ages):
    # One reference column removes the unidentified additive constant.
    return AGE(ages)[:, 1:]


class Partial:
    """Fit two smooth age trends on training contrasts within one wave.

    The first trend has one column per biomarker basis function. Any
    linear combination (including a selected curve) uses those same
    coefficients. The second describes the age component of death order
    or of negative restricted lifetime. Neither enters personal scoring.
    """

    def __init__(self, graph, age, x, y=None):
        self.graph, self.age = graph, age
        self.ordered = y is None
        self.scale = 2 / len(x)
        self.penalty = PENALTY * self.scale
        self.inverse = np.linalg.inv(age.T @ graph.laplace(age) + graph.mass * self.penalty)
        self.b = self.inverse @ (age.T @ graph.laplace(x))
        self.d = self.inverse @ (age.T @ (graph.sign if y is None else graph.laplace(y)))
        self.x, self.y = self.predict(age, x, y)

    def predict(self, age, x, y=None):
        return x - age @ self.b, (0 if y is None else y) - age @ self.d

    def derivative(self, ax, ay, *, x=None, y=None, b=None, d=None, ordered=None):
        """Training contribution of estimating both trends to a cross-product.

        ax = Σ w Δage Δx and ay = Σ w Δage Δy on the evaluation sample.
        The roughness penalty uses mean endpoint mass, also differentiated.
        """
        if x is None:
            x, y, b, d, ordered = self.x, self.y, self.b, self.d, self.ordered
        u = self.inverse @ ax
        v = self.inverse @ ay
        g = self.graph
        val = -g.product(x, self.age @ v) - g.product(self.age @ u, y, ordered)
        val += g.degree * (
            np.sum(b * (self.penalty @ v), axis=0) + np.sum(d * (self.penalty @ u), axis=0)
        )
        return val
