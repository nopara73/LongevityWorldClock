"""Paired, stratified survey bootstrap of the reference and the change in years.

Each PSU gets one multiplier shared by all of its participants and draws.
Keep scores, fitted trends for missing measurements and simulated profiles
fixed. Rebuild age distributions and the upper projection in each replicate.
"""

import numpy as np

from .reference_map import AGES, ANCHOR_START, ANCHOR_YEARS, FIT_START, TICKS, trend
from .years import FLOOR, PROJECT_FROM

RESAMPLES = 2000


def multipliers(f, seed, count=RESAMPLES):
    """Rao–Wu rescaling, with an extra leading row for the original weights."""
    rng = np.random.default_rng(seed)
    units = f.groupby(["wave", "stratum", "psu"]).ngroup().to_numpy()
    strata = f.groupby(["wave", "stratum"]).ngroup().to_numpy()
    _, first = np.unique(units, return_index=True)
    groups = strata[first]
    reps = np.ones((count + 1, len(groups)))
    for group in np.unique(groups):
        cols = np.flatnonzero(groups == group)
        n = len(cols)
        if n < 2:
            raise ValueError("Insufficient survey units to resample this stratum")
        reps[1:, cols] = rng.multinomial(n - 1, [1 / n] * n, size=count) * n / (n - 1)
    return units, reps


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
        idx = (cw >= halfway[:, None]).argmax(1)
        v = scores[idx + left].copy()
        tie = np.abs(cw[np.arange(len(idx)), idx] - halfway) < 2e-10 * halfway
        for row in np.flatnonzero(tie):
            nxt = np.flatnonzero(cw[row] > cw[row, idx[row]])
            if len(nxt):
                v[row] = (v[row] + scores[left + nxt[0]]) / 2
        medians.append(v)
    return np.column_stack(medians)


class ResampledAge:
    """Query exact weighted ranks without allocating draws × 2,001 weights.

    Sort one age once. Each block of draws has fixed mass per PSU. Multiply
    these small summaries by the replicate multipliers, then examine only
    the interior of the block containing a cutoff or median.
    """

    def __init__(self, scores, units, w, reps, block=128):
        self.block = block
        unique, local = np.unique(units, return_inverse=True)
        self.reps = reps[:, unique]
        order = np.argsort(scores.ravel(), kind="stable")
        rows = order // scores.shape[1]
        self.x = scores.ravel()[order]
        self.unit = local[rows]
        self.weight = w[rows] / scores.shape[1]
        self.cumulative = self.prefix(self.weight)
        self.total = self.cumulative[:, -1]
        if not np.all(self.total > 0):
            raise ValueError("A resampled age has zero weight")

    def prefix(self, weights):
        blocks = (len(self.x) + self.block - 1) // self.block
        slot = self.unit * blocks + np.arange(len(self.x)) // self.block
        sums = np.bincount(slot, weights=weights, minlength=self.reps.shape[1] * blocks)
        totals = self.reps @ sums.reshape(-1, blocks)
        np.cumsum(totals, axis=1, out=totals)
        return np.column_stack((np.zeros(len(totals)), totals))

    def medians(self):
        half = self.total / 2
        row = np.arange(len(half))
        block = np.argmax(self.cumulative >= half[:, None], axis=1) - 1
        loc = block[:, None] * self.block + np.arange(self.block)
        pos = np.minimum(loc, len(self.x) - 1)
        within = (loc < len(self.x)) * self.reps[row[:, None], self.unit[pos]] * self.weight[pos]
        end = np.cumsum(within, axis=1) + self.cumulative[row, block, None]
        hit = end >= half[:, None] - 1.0e-12 * self.total[:, None]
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

    def query(self, thresholds, *, excess=False):
        """For each replicate return P(X < s) or E[max(s − X, 0)]."""
        t = np.broadcast_to(thresholds, (len(self.reps), thresholds.shape[-1]))
        end = np.searchsorted(self.x, t)
        boundary = end // self.block
        row = np.arange(len(t))[:, None]
        out = self.cumulative[row, boundary]
        if excess:
            out = out * t - self.prefix(self.weight * self.x)[row, boundary]
        flat = out.ravel()
        for start in range(0, out.size, 5000):
            loc = np.arange(start, min(start + 5000, out.size))
            r = (loc // t.shape[1])[:, None]
            left = boundary.ravel()[loc, None] * self.block + np.arange(self.block)
            ix = np.minimum(left, len(self.x) - 1)
            terms = self.reps[r, self.unit[ix]] * self.weight[ix]
            if excess:
                terms *= t.ravel()[loc, None] - self.x[ix]
            flat[loc] += np.sum(terms * (left < end.ravel()[loc, None]), axis=1)
        return np.maximum(0, flat.reshape(out.shape) / self.total[:, None])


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
