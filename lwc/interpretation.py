"""Descriptive checks of unusually high readings after the score and years were locked.

Use only public labels and actual linked exams. This module never changes a
screening decision, a coefficient or a reference distribution.
"""

import numpy as np
import pandas as pd

from .audit import Model
from .files import RESULTS, read_json, sha256, write_json
from .lock import verify, verify_reference
from .reference import distribution, extra_ages, scored_frame
from .reference_ci import RESAMPLES, multipliers
from .reference_draws import MASS, THIGH
from .source import WAVES, xpt
from .splits import sample
from .years import PROJECT_FROM, scale_for


def contributions(model, frame, x):
    """Allocate the exact score to its fitted terms and label each observed term."""
    z = model.shape.transform(x.loc[frame.index])
    ix = model.index("small")
    beta = model.panels["small"]["beta"]
    widths = [len(model.shape.columns[j]) for j in ix]
    weighted = z.smooth[:, model.shape.indices(ix)] * beta
    parts = np.column_stack(
        [a.sum(axis=1) for a in np.split(weighted, np.cumsum(widths)[:-1], axis=1)]
    )
    np.testing.assert_allclose(parts.sum(axis=1), frame.score, rtol=0, atol=1e-10)
    return parts, z.observed[:, ix]


def score_gap(model, frame, x, upper):
    """Decompose two group means. These contrasts condition on the score itself."""
    mask = np.asarray(upper, dtype=bool)
    if min(mask.sum(), (~mask).sum()) < 10:
        raise ValueError("Cannot publish a breakdown for a small group")
    parts, measured = contributions(model, frame, x)
    w = frame.w.to_numpy()

    def gap(a):
        return np.average(a, axis=0, weights=w * mask) - np.average(a, axis=0, weights=w * ~mask)

    total = gap(parts)
    imputed = gap(parts * ~measured)
    diff = float(gap(frame.score.to_numpy()))
    np.testing.assert_allclose(diff, total.sum(), rtol=0, atol=1e-10)
    ids = model.panels["small"]["ids"]
    return dict(
        n=len(frame),
        upper=int(mask.sum()),
        gap=diff,
        estimated_gap=float(imputed.sum()),
        contributions=[
            dict(metric=k, gap=float(g), estimated=float(e))
            for k, g, e in zip(ids, total, imputed, strict=True)
        ],
    )


def exam_status():
    """Pregnancy at the same examination, public 1999–2018 demographic files."""
    pieces = []
    for wave in WAVES:
        if wave == "III":
            continue
        data = xpt("DEMO" + ("" if wave == "A" else "_" + wave))
        d = data.loc[data.RIAGENDR.eq(2) & data.RIDAGEYR.between(20, 44), "RIDEXPRG"].copy()
        if not d.dropna().isin([1, 2, 3]).all():
            raise ValueError("Check pregnancy coding for " + wave)
        d.index = wave + "-" + d.index.astype(str)
        pieces.append(d)
    return pd.concat(pieces, verify_integrity=True)


def intervals(frame, survey_units, reps):
    """PSU bootstrap of fixed weighted medians and fractions, in blocks."""
    f = frame.sort_values("years", kind="stable")
    labels = survey_units.loc[f.index].to_numpy()
    weights = f.w.to_numpy()
    years = f.years.to_numpy()
    start = np.searchsorted(years, PROJECT_FROM, side="right")
    out = []
    for j in range(0, len(reps), 64):
        cdf = np.cumsum(reps[j : j + 64, labels] * weights[None, :], axis=1)
        mass = cdf[:, -1]
        if (mass <= 0).any():
            raise ValueError("Insufficient observations to bootstrap a domain")
        half = mass / 2
        idx = (cdf >= half[:, None]).argmax(axis=1)
        m = years[idx].copy()
        tied = abs(cdf[np.arange(len(idx)), idx] - half) < 1e-10 * mass
        if np.any(tied):
            # Zero-weight participants cannot supply the next distinct rank.
            nxt = (cdf[tied] > cdf[np.arange(len(idx)), idx][tied, None]).argmax(axis=1)
            m[tied] = 0.5 * (m[tied] + years[nxt])
        p = 1.0 - cdf[:, start - 1] / mass if start else np.ones(len(idx))
        out.append(np.column_stack([m, p]))
    table = np.vstack(out)
    summ = distribution(f)
    np.testing.assert_allclose(table[0], [summ["median"], summ["over_80"]], atol=1e-10, rtol=0)
    for j, k in enumerate(["median", "over_80"]):
        summ[k + "_ci"] = np.quantile(table[1:, j], [0.025, 0.975]).tolist()
    return summ, table


def pregnancy(model, frame, x):
    """Adult women's descriptive comparison in the continuous surveys only."""
    population = frame[frame.wave.ne("III") & frame.age.between(20, 79)]
    units, reps = multipliers(population, seed=229137)
    units = pd.Series(units, index=population.index)
    cohort = population[population.age.between(20, 44)].copy()
    cohort["state"] = exam_status().reindex(cohort.index)
    eligible = cohort.loc[cohort.state.isin([1, 2])]
    report = dict(
        examined=len(cohort), unknown=int(len(cohort) - len(eligible)), resamples=RESAMPLES
    )
    for tag, lo, hi in (("total", 20, 44), ("twenties", 20, 29), ("older", 30, 44)):
        g = eligible[eligible.age.between(lo, hi)]
        a, yes = intervals(g[g.state.eq(1)], units, reps)
        b, no = intervals(g[g.state.eq(2)], units, reps)
        gap = yes - no
        report[tag] = dict(
            positive=a,
            negative=b,
            median_gap=float(gap[0, 0]),
            median_gap_ci=np.quantile(gap[1:, 0], [0.025, 0.975]).tolist(),
        )
    report["contrast"] = score_gap(model, eligible, x, eligible.state.eq(1))
    return report


def run(keep=None):
    verify()
    verify_reference()
    models = {s: Model.frozen(s, "primary") for s in (1, 2)}
    keys = sorted({MASS, THIGH} | set(models[1].shape.keys) | set(models[2].shape.keys))
    linked, values, _ = sample("coverage", joint=True)
    main = linked.wave.isin(WAVES)
    extra, edges, _ = extra_ages(keys)
    people = pd.concat([linked.loc[main], extra], verify_integrity=True)
    x = pd.concat([values.loc[main, keys], edges], verify_integrity=True)
    report = dict(keep or {}, years_lock=sha256(RESULTS / "years-lock.json"))
    for sex, side in enumerate(("men", "women"), 1):
        if side in report:
            continue
        model = models[sex]
        f = scored_frame(sex, model, people, x)
        f["years"] = f.score.map(scale_for(side))
        young = f.loc[f.age.between(18, 19)]
        ref = read_json(RESULTS / "reference.json")[side]["checks"]["young"]
        for k, v in distribution(young).items():
            np.testing.assert_allclose(v, ref[k], atol=1e-10, rtol=0)
        report[side] = score_gap(model, young, x, young.years.gt(PROJECT_FROM))
        if sex == 2:
            report["pregnancy"] = pregnancy(model, f, x)
    write_json(RESULTS / "interpretation.json", report)


if __name__ == "__main__":
    run()
