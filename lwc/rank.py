"""Age-adjusted concordance within sex and study wave.

A pair contributes only if its shorter observed interval ends in death.
The denominator and risk ties are identical for each model in a comparison.
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.special import expit, logit
from scipy.stats import t

from .balance import AgeBalance
from .incidence import Followup


def weights(frame):
    w = frame.weight.to_numpy(float)
    if (w <= 0).any() or not np.isfinite(w).all():
        raise ValueError("Nonpositive or missing sampling weight")
    return w / frame.groupby("wave", sort=False).weight.transform("mean").to_numpy()


def risk_sets(rec, *, matched=None):
    """All orderable deaths with overlapping observation, within waves.

    The historical comparison alone supplies completed years for matching.
    """
    time = rec.time
    for ids in rec.groups():
        groups = [ids]
        if matched is not None:
            groups = [ids[matched[ids] == age] for age in np.unique(matched[ids])]
        for group in groups:
            if len(group) < 2:
                continue
            group = group[np.argsort(time[group], kind="stable")]
            where = np.flatnonzero(rec.dead[group])
            if not len(where):
                continue
            times = time[group]
            after = np.searchsorted(times, times[where], side="right")
            sizes = len(group) - after
            npairs = sizes.sum()
            if not npairs:
                continue
            i = np.repeat(group[where].astype(np.int32), sizes)
            j = group.astype(np.int32)[
                np.arange(npairs) + np.repeat(after - np.cumsum(sizes) + sizes, sizes)
            ]
            if np.isfinite(rec.start[group]).any():
                ok = rec.start[j] < time[i]
                if not ok.any():
                    continue
                i, j = i[ok], j[ok]
            yield i, j


@dataclass(frozen=True)
class Pairs:
    earlier: np.ndarray
    later: np.ndarray
    w: np.ndarray
    n: int
    adjustment: AgeBalance | None = None

    def __post_init__(self):
        # Check once, before reusing these indices in native loss calls.
        if self.w.ndim != 1 or self.n < 0:
            raise ValueError("Invalid pair dimensions")
        for index in (self.earlier, self.later):
            if (
                index.shape != self.w.shape
                or index.dtype.kind not in "iu"
                or (len(index) and (index.min() < 0 or index.max() >= self.n))
            ):
                raise ValueError("Invalid participant index")
            index.flags.writeable = False

    def selected(self, mask):
        if not np.any(mask):
            return None
        return Pairs(self.earlier[mask], self.later[mask], self.w[mask], self.n, self.adjustment)

    def credits(self, score):
        score = np.round(np.asarray(score, dtype=float), 12)
        if score.shape != (self.n,) or not np.isfinite(score).all():
            raise ValueError("Need one finite score for every included person")
        a, b = score[self.earlier], score[self.later]
        return (a > b).astype(float) + 0.5 * (a == b)

    def c(self, score):
        return float(self.w @ self.credits(score) / self.w.sum())

    def linearize(self, credit):
        prob = self.w / self.w.sum()
        c = float(prob @ credit)
        z = (credit - c) * prob
        influence = np.bincount(self.earlier, z, minlength=self.n) + np.bincount(
            self.later, z, minlength=self.n
        )
        if abs(influence.sum()) > 1.0e-8:
            raise ArithmeticError("Influence sum differs from zero")
        return c, influence

    def stats(self, frame):
        if self.n != len(frame):
            raise ValueError("Wrong population")
        return dict(
            n=len(frame),
            deaths=int(frame.dead.sum()),
            pairs=len(self.w),
            earlier_deaths=len(np.unique(self.earlier)),
            contributors=len(np.union1d(self.earlier, self.later)),
            followup_years=float(frame.months.sum() / 12),
            median_followup=float(frame.months.median() / 12),
            age=[int(frame.age.min()), int(frame.age.max())],
        )


def pairs(frame, weighted=True, *, adjustment="frozen"):
    if not len(frame):
        return None
    rec = Followup.read(frame)
    matched = frame.age.to_numpy() if adjustment == "historical" else None
    blocks = list(risk_sets(rec, matched=matched))
    if not blocks:
        return None
    if adjustment == "train":
        adjustment = AgeBalance.fit(frame)
    elif adjustment == "frozen":
        if np.ptp(rec.age) == 0:
            adjustment = AgeBalance.flat(frame.sex.iloc[0])
        else:
            adjustment = AgeBalance.frozen(frame.sex.iloc[0])
    w = weights(frame) if weighted else np.ones(len(frame))
    if matched is None:
        if not isinstance(adjustment, AgeBalance):
            raise ValueError("A training-only age model is required")
        eta = adjustment.evaluate(rec, frame.sex.iloc[0])
    else:
        adjustment = None
    parts = []
    for i, j in blocks:
        mass = w[i] * w[j]
        if adjustment is not None:
            mass *= 2 * expit(eta[j] - eta[i])
        parts.append(mass)
    i, j = map(np.concatenate, zip(*blocks, strict=True))
    return Pairs(i, j, np.concatenate(parts), len(frame), adjustment)


class Cluster:
    """Build the PSU index from the source design, including zero-contribution units."""

    def __init__(self, frame, universe, p=None, *, events=None):
        ids = ["wave", "stratum", "psu"]
        units = universe.loc[universe.wave.isin(frame.wave.unique()), ids].drop_duplicates()
        if units.isna().any().any():
            raise ValueError("Incomplete public design")
        index = pd.MultiIndex.from_frame(units)
        self.which = index.get_indexer(pd.MultiIndex.from_frame(frame[ids]))
        if min(self.which) < 0:
            raise ValueError("Domain unit is outside sample frame")
        self.strata = units.groupby(["wave", "stratum"], sort=False).ngroup().to_numpy()
        self.count = np.bincount(self.strata)
        self.event_units = len(np.unique(self.which[p.earlier if events is None else events]))
        self.single = int((self.count == 1).sum())
        self.df = int(min(self.event_units - 1, len(units) - len(self.count) + self.single))

    def _components(self, influence):
        z = np.bincount(self.which, weights=influence, minlength=len(self.strata))
        center = np.bincount(self.strata, weights=z) / self.count
        n = self.count[self.strata]
        dev = z - np.where(n > 1, center[self.strata], 0.0)
        return dev, n

    def design_vector(self, influence):
        dev, n = self._components(influence)
        return dev * np.sqrt(n / np.maximum(1, n - 1))

    def se(self, influence):
        dev, n = self._components(influence)
        return float(np.sqrt(np.sum(dev**2 * n / np.maximum(1, n - 1))))

    def estimate(self, p, score, *, family=1):
        credit = p.credits(score)
        c, v = p.linearize(credit)
        stderr = self.se(v)
        out = dict(
            c=c,
            ties=float(p.w[credit == 0.5].sum() / p.w.sum()),
            se=stderr,
            dof=max(0, self.df),
            event_psus=self.event_units,
            singleton_strata=self.single,
            lo=None,
            hi=None,
            p=None,
        )
        if self.df > 0 and 0 < c < 1 and stderr > 1.0e-12:
            logse = stderr / (c * (1 - c))
            location = logit(c)
            lo, hi = expit(
                location + np.array([-1.0, 1.0]) * t.ppf(1 - 0.025 / family, self.df) * logse
            )
            out.update(
                lo=float(lo), hi=float(hi), p=float(2 * t.sf(abs(location / logse), self.df))
            )
        return out

    def diff(self, p, a, b):
        delta, v = p.linearize(p.credits(a) - p.credits(b))
        se = self.se(v)
        if self.df < 1:
            return dict(diff=delta, se=se, lo=None, hi=None)
        half = float(t.ppf(0.975, self.df) * se)
        return dict(diff=delta, se=se, lo=delta - half, hi=delta + half)


def compare(
    frame, universe, scores, contrasts=(), *, weighted=True, condition=None, adjustment="frozen"
):
    p = pairs(frame, weighted, adjustment=adjustment) if len(frame) else None
    if p is not None and condition is not None:
        p = p.selected(condition(p))
    if p is None:
        return dict(n=len(frame), deaths=int(frame.dead.sum()), pairs=0, estimates={}, deltas={})
    design = Cluster(frame, universe, p)
    return dict(
        **p.stats(frame),
        estimates={k: design.estimate(p, v) for k, v in scores.items()},
        deltas={f"{a}-{b}": design.diff(p, scores[a], scores[b]) for a, b in contrasts},
    )
