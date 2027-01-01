"""Equal-participant reference for possible profiles with unequal numbers of valid nodes.

The survey-weighted reference used by the historical comparator stays frozen.
Only the shared age map, resampling design and CDF queries are inherited.
"""

from dataclasses import asdict

import numpy as np

from .reference_ci import RESAMPLES, multipliers
from .reference_ci import ResampledAge as SamplingBlocks
from .reference_map import (
    AGES,
    ANCHOR_START,
    ANCHOR_YEARS,
    FIT_START,
    TICKS,
    Distribution,
    trend,
)
from .reference_map import Reference as AnnualReference
from .years import FLOOR, PROJECT_FROM


def expand(values, weights):
    valid = np.isfinite(values)
    if np.isinf(values).any() or not valid.any(axis=1).all():
        raise ValueError("Missing reference participant")
    rows = np.nonzero(valid)[0]
    mass = weights[rows] / valid.sum(axis=1)[rows]
    return values[valid, None], mass, rows


class ParticipantDistribution(Distribution):
    @classmethod
    def fit(cls, scores, weights, anchor):
        x, mass, _ = expand(scores, weights)
        return super().fit(x, mass, anchor)

    def median(self):
        half = self.cumulative[-1] / 2
        # Accumulating 1/n repeatedly can land a few ulps below an exact half.
        i = np.searchsorted(self.cumulative, half - 1e-10 * self.cumulative[-1])
        if abs(self.cumulative[i] - half) < 1e-10 and i < len(self.x):
            return (self.x[i - 1] + self.x[i]) / 2
        return self.x[i - 1]


class Reference(AnnualReference):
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
            int(age): ParticipantDistribution.fit(draws[ix], w[ix], age >= ANCHOR_START)
            for age, ix in f.groupby("age", sort=True).indices.items()
        }
        slope = float(trend([g.median() for g in rooms.values()]))
        return cls(rooms, slope)


def reweight_years(scores, ages, weights):
    """Rows sorted by age then score. Normalize in-place for the reference sum."""
    boundaries = np.searchsorted(ages, np.arange(FLOOR, PROJECT_FROM + 1))
    medians = []
    for left, right in zip(boundaries[:-1], boundaries[1:], strict=True):
        cw = np.cumsum(weights[:, left:right], axis=1)
        if np.any(cw[:, -1] <= 0):
            raise ValueError("A resampled age has zero weight")
        weights[:, left:right] /= cw[:, [-1]]
        halfway = cw[:, -1] / 2
        idx = (cw >= halfway[:, None] * (1 - 2e-10)).argmax(1)
        v = scores[idx + left].copy()
        tie = np.abs(cw[np.arange(len(idx)), idx] - halfway) < 2e-10 * halfway
        for row in np.flatnonzero(tie):
            nxt = np.flatnonzero(cw[row] > cw[row, idx[row]])
            if len(nxt):
                v[row] = (v[row] + scores[left + nxt[0]]) / 2
        medians.append(v)
    return np.column_stack(medians)


class ResampledAge(SamplingBlocks):
    def __init__(self, scores, units, w, reps, block=128):
        x, mass, idx = expand(scores, w)
        super().__init__(x, units[idx], mass, reps, block)

    def medians(self):
        half = self.total / 2
        row = np.arange(len(half))
        block = np.argmax(self.cumulative >= half[:, None] * (1 - 2e-10), axis=1) - 1
        loc = block[:, None] * self.block + np.arange(self.block)
        pos = np.minimum(loc, len(self.x) - 1)
        within = (loc < len(self.x)) * self.reps[row[:, None], self.unit[pos]] * self.weight[pos]
        end = np.cumsum(within, axis=1) + self.cumulative[row, block, None]
        hit = end >= half[:, None] - 1e-10 * self.total[:, None]
        if not hit.any(axis=1).all():
            raise ArithmeticError("Median outside the selected block")
        first = hit.argmax(axis=1)
        pick = pos[row, first]
        y = self.x[pick].copy()
        for r in np.flatnonzero(abs(end[row, first] - half) < 1e-10 * self.total):
            i = pick[r] + 1
            while i < len(self.x) and self.reps[r, self.unit[i]] == 0:
                i += 1
            if i < len(self.x):
                y[r] = (y[r] + self.x[i]) / 2
        return y


def sampling_intervals(f, draws, seed, probes, before, after, *, count=RESAMPLES):
    """Annual medians of fixed research scores, plus paired changes at fixed probes."""
    age, x, w = (f[k].to_numpy() for k in ("age", "score", "w"))
    if not f.equals(f.sort_values(["age", "score"], kind="stable")):
        raise ValueError("Bootstrap requires sorting by examination age then score")
    units, reps = multipliers(f, seed, count)
    bounds = np.searchsorted(age, np.arange(FLOOR, PROJECT_FROM + 1))

    def group(a, data):
        lo, hi = bounds[a - FLOOR : a - FLOOR + 2]
        return ResampledAge(data[lo:hi], units[lo:hi], w[lo:hi], reps)

    # One age-free score per respondent for the check plotted by survey age.
    medians = np.vstack(
        [
            reweight_years(x, age, block[:, units] * w)
            for block in np.array_split(reps, 1 + len(reps) // 40)
        ]
    )
    baseline = trend(medians)
    beta = trend(
        np.column_stack([group(a, draws).medians() for a in range(FIT_START, PROJECT_FROM)])
    )
    np.testing.assert_allclose(
        [baseline[0], beta[0]], [before.slope, after.slope], atol=1e-10, rtol=0
    )

    # The published map interpolates adjacent ticks. Bootstrap that same
    # interpolation at each fixed comparison score, including its projection.
    lower = np.floor(probes * TICKS)
    ticks = np.r_[lower, lower + 1] / TICKS
    fraction = probes * TICKS - lower
    query = np.column_stack((medians, np.broadcast_to(ticks, (len(reps), len(ticks)))))
    updated = np.full_like(query, float(FLOOR))
    old = np.full((len(reps), len(ticks)), float(FLOOR))
    for a in AGES:
        new_group = group(a, draws)
        point = group(a, x[:, None])
        updated += new_group.query(query)
        old += point.query(ticks)
        if a >= ANCHOR_START:
            shift = PROJECT_FROM - 0.5 - a
            for dist, y, s, b in ((new_group, updated, query, beta), (point, old, ticks, baseline)):
                y += dist.query(s - shift * b[:, None], excess=True) / (ANCHOR_YEARS * b[:, None])
        del new_group

    left, right = np.hsplit(updated[:, len(AGES) :] - old, 2)
    delta = left * (1 - fraction) + right * fraction
    expected = [after(float(q)) - before(float(q)) for q in probes]
    np.testing.assert_allclose(delta[0], expected, atol=2e-7, rtol=0)

    def interval(values):
        return np.percentile(values[1:], [2.5, 97.5], axis=0).T.tolist()

    return interval(updated[:, : len(AGES)]), interval(beta), interval(delta)


def finish(sex, f, draws):
    measured = f[f.age < 80]
    ref = Reference.fit(measured, draws)
    scale = ref.export()
    points = Reference.fit(measured)
    baseline = points.export()
    f = f.copy()
    f["years"] = f.score.map(scale)
    err = np.abs(ref.evaluate(f.score.to_numpy()) - f.years.to_numpy())
    print("Max error", err.max(), "slope", ref.slope, flush=True)
    assert err.max() < 0.05
    probes = np.percentile(measured.score, [10, 50, 90])
    ci, slope_ci, delta = sampling_intervals(
        measured, draws, [447891, 104913][sex - 1], probes, baseline, scale
    )
    median = ref.medians()
    annual = [
        dict(
            age=int(a),
            n=len(g),
            median=m,
            lo=low,
            hi=h,
            typical=scale(float(points.rooms[a].median())),
        )
        for (a, g), m, (low, h) in zip(measured.groupby("age"), median, ci, strict=True)
    ]
    worked = []
    for v in probes:
        fr = [float(g.below(v)) for g in ref.rooms.values()]
        worked.append(
            dict(score=v, fractions=fr, tail=float(ref.project(v)), years=scale(float(v)))
        )
    rep = dict(
        n=len(measured),
        annual=annual,
        interval=slope_ci,
        point_delta=delta,
        worked=worked,
        max_error=err.max(),
        missing=np.average(1 - measured.observed, weights=measured.w),
        sensitivity={
            str(a): ref.evaluate(probes, slope=trend(median, a)).tolist() for a in (50, 65)
        },
    )
    return asdict(scale), rep
