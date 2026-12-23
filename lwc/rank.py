"""Concordance within exact sex, wave and baseline-age strata.

A pair contributes only if its shorter observed interval ends in death.
The denominator and risk ties are identical for each model in a comparison.
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.special import expit, logit
from scipy.stats import t


def weights(frame):
    w = frame.weight.to_numpy(float)
    if (w <= 0).any() or not np.isfinite(w).all():
        raise ValueError("Nonpositive or missing sampling weight")
    return w / frame.groupby("wave", sort=False).weight.transform("mean").to_numpy()


def risk_sets(frame):
    if frame.index.has_duplicates or frame.sex.nunique() != 1 or frame.sex.isna().any():
        raise ValueError("Require one sex and unique participants")
    age = frame.age.to_numpy()
    time = frame.months.to_numpy(float)
    event = frame.dead.to_numpy(float)
    entry = frame.entry_months.fillna(0).to_numpy(float) if "entry_months" in frame else None
    if entry is not None and (
        not np.isfinite(entry).all() or (entry < 0).any() or (entry > time).any()
    ):
        raise ValueError("Invalid delayed entry")
    wave = pd.factorize(frame.wave)[0]
    if (
        (age % 1 != 0).any()
        or (wave < 0).any()
        or not np.isfinite(time).all()
        or (time < 0).any()
        or not np.isin(event, [0, 1]).all()
    ):
        raise ValueError("Invalid matching or follow-up data")
    order = np.lexsort((time, age, wave))
    cut = np.flatnonzero((np.diff(age[order]) != 0) | (np.diff(wave[order]) != 0)) + 1
    for group in np.split(order, cut):
        if len(group) < 2:
            continue
        where = np.flatnonzero(event[group])
        if not len(where):
            continue
        times = time[group]
        after = np.searchsorted(times, times[where], side="right")
        sizes = len(group) - after
        npairs = sizes.sum()
        if not npairs:
            continue
        i = np.repeat(group[where], sizes)
        j = group[np.arange(npairs) + np.repeat(after - np.cumsum(sizes) + sizes, sizes)]
        # A person sampled after the measurement is only at risk after
        # entering the substudy. Death on a tied entry day is ambiguous.
        if entry is not None and entry[group].any():
            ok = ((entry[j] == 0) | (entry[j] < time[i])) & ((entry[i] == 0) | (entry[i] < time[i]))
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

    def selected(self, mask):
        if not np.any(mask):
            return None
        return Pairs(self.earlier[mask], self.later[mask], self.w[mask], self.n)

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


def pairs(frame, weighted=True):
    blocks = list(risk_sets(frame))
    if not blocks:
        return None
    i, j = map(np.concatenate, zip(*blocks, strict=True))
    w = weights(frame) if weighted else np.ones(len(frame))
    return Pairs(i, j, w[i] * w[j], len(frame))


class Cluster:
    """Build the PSU index from the source design, including zero-contribution units."""

    def __init__(self, frame, universe, p):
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
        self.event_units = len(np.unique(self.which[p.earlier]))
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


def compare(frame, universe, scores, contrasts=(), *, weighted=True, condition=None):
    p = pairs(frame, weighted) if len(frame) else None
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
