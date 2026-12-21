"""Post-lock, sex-specific reference years. Run only after the mortality audit.

Participants at ages 18–79 define a cross-sectional reference population.
Exact ages in the 80s supply a separate check. They never set the slope.
No survival time, death status or personal age enters the score.
"""

from dataclasses import asdict, dataclass

import numpy as np
import pandas as pd

from .age import quantiles
from .audit import Model
from .files import RESULTS, write_json
from .lock import reference_hashes, verify, verify_reference
from .measure import measure
from .rank import compare
from .source import WAVES, linked_wave
from .splits import partition, sample
from .years import FLOOR, PROJECT_FROM, Scale

AGES = np.arange(FLOOR, PROJECT_FROM)
FIT_START = 55
ANCHOR_START = 70
RESAMPLES = 2000
TICKS = 2000


def extra_ages(keys):
    """Read boundary ages directly. Never write them into the development cache."""
    blocks = []
    for wave in WAVES:
        # Exclude the privacy bins entirely. Later waves code everyone 80+ as 80.
        last = 89 if wave == "III" else 84 if wave in "ABCD" else 79
        raw = linked_wave(wave, FLOOR, last)
        outside = raw.age.lt(20) | (raw.age.ge(79) & (last >= PROJECT_FROM))
        edge = raw[exact_older_ages(raw, outside, last)]
        frame, x, _, _ = measure(edge, keys, ages=(FLOOR, last))
        # Do not add anyone who turned 20 between screening and examination.
        keep = ~frame.age.between(20, 79) & frame.months.notna() & frame.dead.notna()
        blocks.append((frame.loc[keep], x.loc[keep]))
    f = pd.concat([t[0] for t in blocks])
    x = pd.concat([t[1] for t in blocks]).reindex(columns=keys)
    if not f.index.equals(x.index) or f.index.has_duplicates:
        raise ValueError("Nonunique or misaligned boundary participants")
    return f, x


def exact_older_ages(raw, eligible, last):
    """For the ≥80 check require individual exam months below the published cap."""
    if last < PROJECT_FROM:
        return eligible
    months = raw.MXPAXTMR if "MXPAXTMR" in raw else raw.RIDAGEEX
    return eligible & (raw.age.lt(20) | months.between(12 * PROJECT_FROM, 12 * (last + 1) - 1))


def scored_frame(sex, model, people, x):
    if not people.index.equals(x.index) or people.index.has_duplicates:
        raise ValueError("Score rows do not identify the same participants")
    allowed = people.sex.eq(sex) & x[model.shape.keys].notna().any(axis=1)
    f = people[allowed].copy()
    t = model.shape.transform(x.loc[f.index])
    ix = model.index("small")
    f["score"] = model.scores(t)["smooth"]
    f["complete"] = t.observed[:, ix].all(axis=1)
    f["observed"] = t.observed[:, ix].mean(axis=1)
    f["supported"] = ~t.outside[:, ix].any(axis=1)
    f["age"] = f.age.astype(int)
    # Match the original score profiles. Adding younger and older participants
    # must not change the existing within-wave normalization at ages 20–79.
    divisor = f[f.age.between(20, 79)].groupby("wave").weight.mean()
    f["w"] = f.weight / f.wave.map(divisor)
    if not np.isfinite(f[["score", "w"]]).all().all() or not (f.w > 0).all():
        raise ValueError("Invalid survey weight or score")
    return f.sort_values(["age", "score"], kind="stable")


def annual_weights(f):
    if not np.array_equal(np.sort(f.age.unique()), AGES) or f.sex.nunique() != 1:
        raise ValueError("One sex and every reference age required")
    return (f.w / f.groupby("age").w.transform("sum")).to_numpy()


def trend(medians, start=FIT_START):
    """Ordinary slope across annual medians, one vote per year of age."""
    eligible = AGES >= start
    x = AGES[eligible]
    x = x - x.mean()
    b = (medians[..., eligible] @ x) / (x @ x)
    if not np.all(np.isfinite(b) & (b > 0)):
        raise ValueError("A rising older-age trend is required for extrapolation")
    return b


def positive_part(x, w, scores):
    """Weighted sum of max(score - x, 0) with one sort for many scores."""
    order = np.argsort(x, kind="stable")
    k = np.searchsorted(x[order], scores, side="left")
    mass = np.r_[0.0, np.cumsum(w[order])]
    moment = np.r_[0.0, np.cumsum((x * w)[order])]
    return np.maximum(scores * mass[k] - moment[k], 0.0)


@dataclass
class Reference:
    """In-memory empirical distributions. Only aggregates leave the study."""

    scores: np.ndarray
    mass: np.ndarray
    projected: np.ndarray
    projected_mass: np.ndarray
    slope: float

    @classmethod
    def fit(cls, f, start=FIT_START, factor=1.0):
        w = annual_weights(f)
        values = np.array(
            [quantiles(g.score.values, g.w.values, [0.5])[0] for _, g in f.groupby("age")]
        )
        b = float(trend(values, start) * factor)
        if not np.isfinite(b) or b <= 0:
            raise ValueError("Cannot extrapolate without a positive slope")
        x = f.score.to_numpy()
        a = f.age.to_numpy()
        anchor = a >= ANCHOR_START
        # Each age represents [a, a+1). Shift the last decade from its
        # annual midpoints to 80, keeping the spread of individual scores.
        at80 = x[anchor] + (PROJECT_FROM - 0.5 - a[anchor]) * b
        return cls(x, w, at80, w[anchor] / (PROJECT_FROM - ANCHOR_START), b)

    def evaluate(self, scores):
        x = np.asarray(scores)
        i = np.argsort(self.scores, kind="stable")
        counts = np.r_[0.0, np.cumsum(self.mass[i])]
        measured = counts[np.searchsorted(self.scores[i], x, side="left")]
        # Integrate P(X80 + b*(t-80) < s) from t=80 to infinity analytically.
        extra = positive_part(self.projected, self.projected_mass, x) / self.slope
        return FLOOR + measured + extra

    def export(self):
        # Aggregate on regular score ticks. Include a point strictly above
        # every empirical knot, where the continuation is exactly linear.
        start = int(np.floor(min(self.scores.min(), self.projected.min()) * TICKS)) - 1
        last = int(np.ceil(max(self.scores.max(), self.projected.max()) * TICKS)) + 1
        ticks = np.arange(start, last + 1) / TICKS
        values = self.evaluate(ticks).round(7).tolist()
        return Scale(start, TICKS, self.slope, tuple(values))


def resample_weights(f, seed):
    """Rao–Wu survey bootstrap. Draw n_h−1 PSUs within each masked stratum."""
    rng = np.random.default_rng(seed)
    units = f.groupby(["wave", "stratum", "psu"]).ngroup()
    strata = f.groupby(["wave", "stratum"]).ngroup()
    ids = pd.DataFrame({"unit": units, "stratum": strata}).drop_duplicates().sort_values("unit")
    draws = np.zeros((len(ids), RESAMPLES))
    for _, g in ids.groupby("stratum"):
        n = len(g)
        if n < 2:
            raise ValueError("Insufficient survey units to resample this stratum")
        draws[g.unit.values] = rng.multinomial(n - 1, [1 / n] * n, size=RESAMPLES).T * n / (n - 1)
    for start in range(0, RESAMPLES, 40):
        yield draws[:, start : start + 40].T[:, units.values] * f.w.to_numpy()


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


def sampling_intervals(f, seed):
    """Pointwise median intervals, refitting the reference but fixing the equations."""
    f = f.sort_values(["age", "score"], kind="stable")
    x = f.score.to_numpy()
    a = f.age.to_numpy()
    ix = np.argsort(x, kind="stable")
    anchor = a >= ANCHOR_START
    estimates, slopes = [], []
    for weights in resample_weights(f, seed):
        medians = reweight_years(x, a, weights)
        beta = trend(medians)
        slopes.extend(beta)
        cumulative = np.column_stack([np.zeros(len(weights)), np.cumsum(weights[:, ix], axis=1)])
        measured = cumulative[np.arange(len(weights))[:, None], np.searchsorted(x[ix], medians)]
        x80 = x[anchor] + (PROJECT_FROM - 0.5 - a[anchor]) * beta[:, None]
        mass = weights[:, anchor] / (PROJECT_FROM - ANCHOR_START)
        projected = np.stack(
            [positive_part(v, m, s) for v, m, s in zip(x80, mass, medians, strict=True)]
        )
        estimates.append(FLOOR + measured + projected / beta[:, None])
    return (
        np.percentile(np.vstack(estimates), [2.5, 97.5], axis=0).T,
        np.percentile(slopes, [2.5, 97.5]).tolist(),
    )


def distribution(g):
    w = g.w.to_numpy()
    q1, mid, q3 = quantiles(g.years.to_numpy(), w, [0.25, 0.5, 0.75])
    return dict(
        n=len(g),
        complete=int(g.complete.sum()),
        complete_in_range=int((g.complete & g.supported).sum()),
        missing_term_fraction=float(np.average(1 - g.observed, weights=w)),
        q25=float(q1),
        median=float(mid),
        q75=float(q3),
        over_80=float(np.average(g.years > PROJECT_FROM, weights=w)),
        below_20=float(np.average(g.years < 20, weights=w)),
    )


def check_survival(g, people):
    return compare(
        g,
        people,
        {"score": g.score.to_numpy(), "years": g.years.to_numpy()},
        contrasts=[("years", "score")],
    )


def describe(f, people, seed):
    """Fit on ages 18–79, then apply the identical map to the older check."""
    use = f.age.lt(PROJECT_FROM)
    ref = Reference.fit(f[use])
    scale = ref.export()
    f = f.copy()
    f["years"] = f.score.map(scale)
    measured = f[use]
    error = np.abs(ref.evaluate(f.score.to_numpy()) - f.years.to_numpy())
    if error.max() >= 0.05:
        raise ArithmeticError("Review rounding error in the published conversion")
    ci, trend_ci = sampling_intervals(measured, seed)
    annual = [
        dict(age=int(a), **distribution(g), lo=float(low), hi=float(high))
        for (a, g), (low, high) in zip(measured.groupby("age"), ci, strict=True)
    ]
    # The age projection cannot use 80+ people to learn how to extrapolate.
    checks = {}
    for label, low, high in [
        ("young", 18, 19),
        ("older", 80, 89),
        ("early80s", 80, 84),
        ("late80s", 85, 89),
    ]:
        g = f[f.age.between(low, high)]
        supported = g[g.complete & g.supported]
        checks[label] = dict(
            **distribution(g),
            survival=check_survival(g, people),
            supported_survival=check_survival(supported, people),
            supported_distribution=distribution(supported) if len(supported) else None,
        )
    original = f[f.age.between(20, 79)]
    for label, g in original.groupby(partition(original)):
        checks[label] = check_survival(g, people)

    # Vary the projected distribution from the same 70–79 scores.
    probes = np.array([-0.22, 0.0, 0.85, 1.0, 1.2, 1.5, 2.0])
    alternatives = {
        "half_slope": Reference.fit(measured, factor=0.5),
        "one_and_half_slope": Reference.fit(measured, factor=1.5),
        "start_at_50": Reference.fit(measured, start=50),
        "start_at_65": Reference.fit(measured, start=65),
    }
    sensitivity = {
        key: {"slope": r.slope, "years": r.evaluate(probes).tolist()}
        for key, r in alternatives.items()
    }
    sensitivity.update(
        scores=probes.tolist(),
        published=[scale(float(x)) for x in probes],
        empirical=ref.evaluate(probes).tolist(),
    )
    report = dict(
        n=len(measured),
        complete=int(measured.complete.sum()),
        missing_term_fraction=float(np.average(1 - measured.observed, weights=measured.w)),
        slope=ref.slope,
        slope_interval=trend_ci,
        max_lookup_error=float(error.max()),
        mean_lookup_error=float(error.mean()),
        annual=annual,
        checks=checks,
        sensitivity=sensitivity,
    )
    return scale, report


def build():
    verify()
    models = {sex: Model.frozen(sex, "primary") for sex in (1, 2)}
    keys = sorted(set(models[1].shape.keys) | set(models[2].shape.keys))
    main, values, _ = sample("coverage", joint=True)
    extra, edge_values = extra_ages(keys)
    people = pd.concat([main, extra], verify_integrity=True)
    x = pd.concat([values[keys], edge_values], verify_integrity=True)
    reports = {
        "reference_ages": [FLOOR, PROJECT_FROM - 1],
        "fit_start": FIT_START,
        "anchor_start": ANCHOR_START,
        "resamples": RESAMPLES,
    }
    for sex, side, seed in ((1, "men", 447891), (2, "women", 104913)):
        frame = scored_frame(sex, models[sex], people, x)
        scale, reports[side] = describe(frame, people, seed)
        write_json(RESULTS / f"years-{side}.json", dict(sex=side, **asdict(scale)))
        print(side, reports[side]["n"], "reference participants, slope", scale.slope, flush=True)
    write_json(RESULTS / "reference.json", reports)
    write_json(RESULTS / "years-lock.json", reference_hashes())
    verify_reference()


if __name__ == "__main__":
    build()
