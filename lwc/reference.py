"""Post-lock, sex-specific reference years. Run only after the mortality audit.

Participants at ages 18–79 define a cross-sectional reference population.
Exact ages in the 80s supply a separate check. They never set the slope.
No survival time, death status or personal age enters the score.
"""

from dataclasses import asdict

import numpy as np
import pandas as pd

from .age import quantiles
from .audit import Model
from .curvature import BASELINE
from .files import RESULTS, ROOT, read_json, write_json
from .lock import reference_hashes, verify, verify_reference
from .measure import measure, survey_height
from .rank import compare, pairs
from .reference_checks import check_recovery
from .reference_ci import RESAMPLES, sampling_intervals
from .reference_draws import DRAWS, HEIGHT, MASS, SEED, THIGH, SurveySampler
from .reference_map import ANCHOR_START, FIT_START, Reference, annual_weights, scores_at, trend
from .score import score
from .source import WAVES, linked_wave
from .splits import partition, sample
from .years import FLOOR, PROJECT_FROM

READINGS = np.array(
    [
        18,
        18.01,
        18.05,
        18.1,
        18.25,
        18.5,
        19,
        20,
        22,
        25,
        30,
        35,
        40,
        45,
        50,
        55,
        60,
        65,
        70,
        75,
        79,
        80,
        85,
        90,
        95,
        100,
        110,
        120,
        125,
        150,
        175,
        200,
    ]
)


def extra_ages(keys):
    """Read boundary ages directly. Never write them into the development cache."""
    blocks, heights = [], []
    for wave in WAVES:
        # Exclude the privacy bins entirely. Later waves code everyone 80+ as 80.
        last = 89 if wave == "III" else 84 if wave in "ABCD" else 79
        raw = linked_wave(wave, FLOOR, last)
        h = survey_height(raw)
        h.index = wave + "-" + raw.index.astype(int).astype(str)
        heights.append(h)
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
    return f, x, pd.concat(heights, verify_integrity=True)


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
    f["shared"] = model.scores(t, "shared")["smooth"]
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


def compare_scales(f, old, scale, probes, intervals):
    """Every person keeps exactly the same mortality score on both scales."""
    before = f.score.map(old).to_numpy()
    change = f.score.map(scale).to_numpy() - before
    w = annual_weights(f)
    ranges = {}
    for name, lo, hi in [("lowest_5", 0, 0.05), ("highest_5", 0.95, 1), ("highest_1", 0.99, 1)]:
        a, b = quantiles(before, w, [lo, hi])
        take = (before >= a) & (before <= b)
        ranges[name] = dict(
            n=int(take.sum()), median_change=float(quantiles(change[take], w[take], [0.5])[0])
        )
    return dict(
        slope=old.slope,
        median_absolute_change=float(quantiles(abs(change), w, [0.5])[0]),
        tails=ranges,
        readings=[
            dict(before=float(y), score=float(q), after=scale(float(q)), change_interval=interval)
            for y, q, interval in zip(READINGS, probes, intervals, strict=True)
        ],
    )


def worked_profile(side, ref, scale):
    # Show every annual contribution for the same fictional person as the calculator.
    # The examples do not enter any fit, distribution or interpolation table.
    example = score(side, read_json(ROOT / "examples" / f"{side}.json"))
    fractions = {age: float(room.below(example)) for age, room in ref.rooms.items()}
    synthetic = {
        "score": example,
        "observed_years": sum(fractions.values()),
        "projected_years": float(ref.project(np.asarray(example))),
        "total": float(ref.evaluate(example)),
        "published": scale(example),
    }
    return fractions, synthetic


def survival_checks(f, people):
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
    return checks


def describe(f, people, seed, sampler, x):
    """Build the reference from draws, then map the age-free study scores."""
    measured = f[f.age.lt(PROJECT_FROM)]
    old = Reference.fit(measured).export()
    probes = scores_at(old, READINGS)
    inputs = x.loc[measured.index]
    draws = sampler.draw(
        inputs, measured.get("exam_age", measured.age), n=DRAWS, seed=SEED + sampler.sex
    )
    # Verify the conditional estimator against the locked mortality fit.
    np.testing.assert_allclose(
        sampler.point_scores(inputs, sampler.ids), measured.score, atol=1e-10, rtol=0
    )
    complete = measured.complete.to_numpy()
    if complete.any():
        actual = measured.score.to_numpy()[complete, None]
        if not np.allclose(draws[complete], actual, atol=1e-10, rtol=0):
            raise ArithmeticError("A fully measured reference score changed")
    ref = Reference.fit(measured, draws)
    scale = ref.export()
    f = f.copy()
    f["years"] = f.score.map(scale)
    error = np.abs(ref.evaluate(f.score.to_numpy()) - f.years.to_numpy())
    if error.max() >= 0.05:
        raise ArithmeticError("Review rounding error in the published conversion")

    # Vary only the projected trend, keeping the same annual mixtures throughout.
    points = np.array([-0.22, 0.0, 0.85, 1.0, 1.2, 1.5, 2.0])
    medians = ref.medians()
    fractions, synthetic = worked_profile("men" if sampler.sex == 1 else "women", ref, scale)
    example_scores = np.array([0.0, 0.5, 1.0])
    worked = [
        dict(
            score=float(q),
            observed_years=float(sum(g.below(q) for g in ref.rooms.values())),
            projected_years=float(ref.project(np.asarray(q))),
            total=float(ref.evaluate(q)),
        )
        for q in example_scores
    ]
    slopes = {
        "half_slope": ref.slope * 0.5,
        "one_and_half_slope": ref.slope * 1.5,
        "start_at_50": float(trend(medians, start=50)),
        "start_at_65": float(trend(medians, start=65)),
    }
    sensitivity = {
        key: {"slope": b, "years": ref.evaluate(points, slope=b).tolist()}
        for key, b in slopes.items()
    }
    sensitivity.update(
        scores=points.tolist(),
        published=[scale(float(x)) for x in points],
        empirical=ref.evaluate(points).tolist(),
    )
    del ref
    print("Resampling reference and point-estimate sensitivity", flush=True)
    ci, trend_ci, delta = sampling_intervals(measured, draws, seed, probes, old, scale)
    annual = [
        dict(
            age=int(a),
            **distribution(g),
            lo=float(low),
            hi=float(high),
            mixture_median_score=float(median),
            synthetic_fraction=fractions[int(a)],
        )
        for (a, g), (low, high), median in zip(
            f[f.age.lt(PROJECT_FROM)].groupby("age"), ci, medians, strict=True
        )
    ]
    checks = survival_checks(f, people)

    print("Checking the scale with hidden observations", flush=True)
    report = dict(
        forced_index_tails={str(k): v for k, v in sampler.forced.items()},
        n=len(measured),
        worked_examples=worked,
        synthetic=synthetic,
        complete=int(measured.complete.sum()),
        missing_term_fraction=float(np.average(1 - measured.observed, weights=measured.w)),
        slope=scale.slope,
        slope_interval=trend_ci,
        max_lookup_error=float(error.max()),
        mean_lookup_error=float(error.mean()),
        annual=annual,
        checks=checks,
        sensitivity=sensitivity,
        point_reference=compare_scales(measured, old, scale, probes, delta),
        recovery=check_recovery(f, x, sampler, draws, old),
    )
    return scale, report


def smoothing_comparison(side, model, participants, x, scale, training_values):
    """Rebuild the reference for a shared penalty on this same measurement panel.

    Survey weights and participants stay fixed. Each equation uses its own
    matching years table. Pair by respondent, even if the score order changes.
    """
    frame = participants[participants.age.lt(PROJECT_FROM)].copy()
    # Restore the survey order for exact ties before sorting by the comparator.
    frame = frame.loc[x.index.intersection(frame.index, sort=False)]
    frame["revised"] = frame.score.map(scale)
    frame["score"] = frame.shared
    frame = frame.sort_values(["age", "score"], kind="stable")
    terms = read_json(RESULTS / f"formula-shared-{side}.json")["terms"]
    sampler = SurveySampler(model, training_values, terms=terms)
    obs = x.loc[frame.index]
    np.testing.assert_allclose(
        sampler.point_scores(obs, sampler.ids), frame.score, atol=1e-10, rtol=0
    )
    draws = sampler.draw(obs, frame.get("exam_age", frame.age), n=DRAWS, seed=SEED + model.sex)
    shared = Reference.fit(frame, draws).export()
    write_json(RESULTS / f"years-shared-{side}.json", dict(sex=side, **asdict(shared)))
    old = frame.score.map(shared).to_numpy()
    change = frame.revised.to_numpy() - old
    w = annual_weights(frame)
    lower, upper = quantiles(old, w, [0.05, 0.95])
    out = {}
    for label, take in [
        ("all", np.ones(len(frame), dtype=bool)),
        ("lowest_5", old <= lower),
        ("highest_5", old >= upper),
        ("measured", (frame.complete & frame.supported).to_numpy()),
    ]:
        if not take.any():
            out[label] = dict(n=0)
            continue
        delta = change[take]
        wt = w[take]
        q05, med, q95 = quantiles(delta, wt, [0.05, 0.5, 0.95])
        out[label] = dict(
            n=int(take.sum()),
            change_q05=float(q05),
            median_change=float(med),
            change_q95=float(q95),
            median_absolute_change=float(quantiles(abs(delta), wt, [0.5])[0]),
        )
    return out


def check_all_pairs(model, records, values, scale):
    """Apply an already frozen conversion to every joint test population.

    This is separate from defining the reference. No pair or survival outcome
    contributes to the scale, including in the two US evaluation waves.
    """
    side = {1: "men", 2: "women"}[model.sex]
    audit = read_json(RESULTS / f"audit-{side}.json")
    keys = model.shape.keys
    eligible = records.sex.eq(model.sex) & values[keys].notna().any(axis=1)
    labels = partition(records)
    out = {}
    for split in ("audit", "later"):
        g = records[eligible & labels.eq(split)]
        t = model.shape.transform(values.loc[g.index, keys])
        scores = model.scores(t)["smooth"]
        years = np.array([scale(float(v)) for v in scores])
        p = pairs(g)
        target = audit[split]["all"]
        if (
            len(g) != target["n"]
            or len(p.w) != target["pairs"]
            or abs(p.c(scores) - target["estimates"]["small"]["c"]) > 1e-10
        ):
            raise ValueError("Ranking check does not reproduce the locked test")
        credit = p.credits(scores)
        mapped = p.credits(years)
        if ((credit == 1) & (mapped == 0) | (credit == 0) & (mapped == 1)).any():
            raise ArithmeticError("The conversion reversed a survival ranking")
        # Rank credits round each quantity to 12 decimals. Rescaling can
        # resolve a numerical tie even when the map is strictly increasing.
        a, b = p.earlier, p.later
        if ((scores[a] - scores[b]) * (years[a] - years[b]) < 0).any():
            raise ArithmeticError("Year map reversed a pair at full precision")
        resolved = (credit == 0.5) & (mapped != 0.5)
        displayed = p.credits(years.round(1))
        out[split] = dict(
            n=len(g),
            pairs=len(p.w),
            score_c=p.c(scores),
            years_c=p.c(years),
            changed=int((mapped != credit).sum()),
            resolved_ties=int(resolved.sum()),
            max_resolved_gap=float(
                np.abs(scores[a[resolved]] - scores[b[resolved]]).max(initial=0)
            ),
            display_c=p.c(years.round(1)),
            display_changed=int((displayed != credit).sum()),
            rounded_ties=int(((mapped != 0.5) & (displayed == 0.5)).sum()),
        )
    return out


def study():
    models = {sex: Model.frozen(sex, "primary") for sex in (1, 2)}
    keys = sorted({MASS, THIGH} | set(models[1].shape.keys) | set(models[2].shape.keys))
    linked, observations, _ = sample("coverage", joint=True)
    # Keep the published US reference population fixed across editions. Its
    # membership has no bearing on which records can train a mortality model.
    training_values = observations.loc[partition(linked).eq("development"), keys]
    baseline = linked.wave.isin(WAVES)
    main, values = linked.loc[baseline], observations.loc[baseline]
    extra, edge_values, height = extra_ages(keys)
    people = pd.concat([main, extra], verify_integrity=True)
    x = pd.concat([values[keys], edge_values], verify_integrity=True)
    # Keep recorded height when mass and/or waist are absent. Only the
    # reference sampler uses this column, and only to enforce identities.
    x[HEIGHT] = height.loc[x.index]
    if 31 in x:
        rows = x[31].notna()
        np.testing.assert_allclose(x.loc[rows, 20] / x.loc[rows, HEIGHT], x.loc[rows, 31])
    return models, linked, observations, training_values, people, x


def refresh(side, model, linked, observations, training, people, x, report, *, example, survival):
    """Recheck survival or one worked profile without re-estimating the age conversion."""
    from .years import Scale

    stored = read_json(RESULTS / f"years-{side}.json")
    if stored.pop("sex") != side:
        raise ValueError("Wrong reference")
    stored["years"] = tuple(stored["years"])
    scale = Scale(**stored)
    frame = scored_frame(model.sex, model, people, x)
    if survival:
        frame["years"] = frame.score.map(scale)
        report["checks"] = survival_checks(frame, people)
        report["all_pairs"] = check_all_pairs(model, linked, observations, scale)
    if example:
        sampler = SurveySampler(model, training)
        measured = frame[frame.age.lt(PROJECT_FROM)]
        draws = sampler.draw(
            x.loc[measured.index],
            measured.get("exam_age", measured.age),
            n=DRAWS,
            seed=SEED + model.sex,
        )
        # Annual mixtures contain private scores and are deliberately not cached.
        ref = Reference.fit(measured, draws)
        if ref.export() != scale:
            raise ValueError("Example does not reproduce the frozen reference")
        fractions, report["synthetic"] = worked_profile(side, ref, scale)
        for row in report["annual"]:
            row["synthetic_fraction"] = fractions[row["age"]]


def build(keep=None, *, examples=(), checks=()):
    verify()
    models, linked, observations, training_values, people, x = study()
    reports = {
        "comparator": BASELINE,
        "draws_per_person": DRAWS,
        "reference_ages": [FLOOR, PROJECT_FROM - 1],
        "fit_start": FIT_START,
        "anchor_start": ANCHOR_START,
        "resamples": RESAMPLES,
    }
    for sex, side, seed in ((1, "men", 447891), (2, "women", 104913)):
        if keep and side in keep:
            reports[side] = keep[side]
            if sex in examples or sex in checks:
                refresh(
                    side,
                    models[sex],
                    linked,
                    observations,
                    training_values,
                    people,
                    x,
                    reports[side],
                    example=sex in examples,
                    survival=sex in checks,
                )
            continue
        frame = scored_frame(sex, models[sex], people, x)
        xx = x.loc[frame.index]
        sampler = SurveySampler(models[sex], training_values)
        print(side, "building age-informed distributions", flush=True)
        scale, reports[side] = describe(frame, people, seed, sampler, xx)
        reports[side]["all_pairs"] = check_all_pairs(models[sex], linked, observations, scale)
        write_json(RESULTS / f"years-{side}.json", dict(sex=side, **asdict(scale)))
        print(side, "fitting shared-smoothing reference", flush=True)
        reports[side]["smoothing_change"] = smoothing_comparison(
            side, models[sex], frame, x, scale, training_values
        )
        print(side, reports[side]["n"], "reference participants, slope", scale.slope, flush=True)
    write_json(RESULTS / "reference.json", reports)
    write_json(RESULTS / "years-lock.json", reference_hashes())
    verify_reference()


if __name__ == "__main__":
    build()
