"""The public calculator uses exactly the panel and scores we evaluated."""

import hashlib
import json
import re
import subprocess
import sys

import numpy as np
import pytest

from lwc.combined import SEL, SIDES, instrument, score
from lwc.combined_calibration import measured_calibration
from lwc.files import read_json
from lwc.rank import Pairs
from paper.combined_lock import projection
from paper.composition import METHODS, STAGES, example


def test_individual_agreement_is_the_unconstrained_symmetric_slope():
    from lwc.repeatability import reliability

    a = np.array([0.0, 1.0, 3.0, 12.0])
    b = np.array([2.0, 1.0, 3.0, 5.0])
    x, y = np.r_[a, b], np.r_[b, a]
    slope = np.polyfit(x, y, 1)[0]
    assert reliability(a, b) == pytest.approx(slope)
    assert reliability(b * 8 + 2, a * 8 + 2) == pytest.approx(slope)
    assert reliability(a, a) == 1
    assert reliability([2, 2], [2, 2]) is None
    assert reliability([1, 0], [0, 1]) == -1


def test_retest_weights_exclude_fold_and_keep_uncertainty_explicit():
    from lwc.repeatability import adjust

    x = np.array([0.0, 1.0, 0.0, 1.0])
    days = np.array([1, 16, 17, 48])
    folds = np.array([0, 0, 1, 1])
    pairs = {
        1: (x, x, days, folds),
        2: (x, 1 - x, days, folds),
        3: (x, np.array([1.0, 0.0, 0.0, 1.0]), days, folds),
        4: (x[:0], x[:0], days[:0], folds[:0]),
    }
    fit = dict(coefficients=[1.0] * 4)
    adjust(fit, pairs, 0)
    assert fit["retests"][2]["early"]["n"] == 0
    assert fit["retests"][2]["late"] == dict(n=2, r=1.0)
    assert fit["retests"][3]["all"]["r"] is None
    np.testing.assert_allclose(fit["repeatability"], [1.0, 0.0, 1.0, 1.0])
    np.testing.assert_allclose(fit["coefficients"], [4 / 3, 0.0, 4 / 3, 4 / 3])
    with pytest.raises(ValueError, match="already applied"):
        adjust(fit, pairs)


def test_whole_clock_instability_uses_joint_changes_and_applies_once():
    from lwc.stability import apply, matrices

    a = np.array([[1.0, 4.0], [2.0, 2.0], [3.0, 3.0]])
    b = a + np.array([[1.0, -1.0], [-1.0, 1.0], [2.0, -2.0]])
    v, n = matrices(a, b)
    w = np.ones(2)
    assert w @ n @ w == 0
    assert w @ v @ w > 0
    fit = dict(
        metrics=[1, 2],
        overlap=np.eye(2),
        base_coefficients=[1.0, 2.0],
        multipliers=[2.0, 4.0],
        coefficients=[0.5, 3.0],
        repeatability=[0.25, 0.75],
        scale_r=0.5,
    )
    with pytest.raises(ValueError, match="constraint"):
        apply(fit, [1.0, 1.0], dict(achieved=0.6, target=0.61))
    apply(fit, [0.0, 2.0], dict(achieved=0.61, target=0.61))
    assert fit["coefficients"] == [0.0, 4.0]
    with pytest.raises(ValueError, match="panel"):
        apply(fit, [0.0, 2.0], dict(achieved=0.61, target=0.61))


def test_influence_gaps_include_unlinked_development_readings_and_ties(monkeypatch):
    import pandas as pd

    from lwc import spread

    p = pd.DataFrame(
        {"sex": [1] * 6, "partition": ["development"] * 5 + ["audit"], "linked": [1, 1, 0, 0, 0, 1]}
    )
    readings = pd.DataFrame({10: [6.0, 2.0, 2.0, 4.0, np.nan, 50.0]})
    monkeypatch.setattr(spread, "grid", lambda *_: ([0, 100], [0, 100]))
    g, n = spread.measured_gaps(
        p, readings, 1, dict(metrics=[10], base_coefficients=[0.5], measured=[2])
    )
    assert n == [4]
    assert g[0] == pytest.approx((2 + 2 + 1 + 0 + 1 + 1) / 6)
    with pytest.raises(ValueError):
        spread.gini_difference([1.0])


def test_distribute_uses_signed_gaps_and_replaces_stability_weights():
    from types import SimpleNamespace

    from lwc.spread import apply_spread, fit_spread, moments

    ps = SimpleNamespace(
        n=3,
        earlier=np.array([0, 1]),
        later=np.array([2, 2]),
        w=np.array([1.0, 3.0]),
        c=lambda z: float(np.mean(z[:2] > z[2])),
    )
    q = np.array([[1.0, 0.0, 8.0], [0.0, 1.0, 5.0], [0.0, 0.0, 2.0]])
    first, second = moments(ps, q[:, :2])
    np.testing.assert_allclose(first, [0.25, 0.75])
    np.testing.assert_allclose(second, np.diag([0.25, 0.75]))
    b = np.array([2.0, 1.0, 0.0])

    # Deliberately make less movement in years compatible with *more* movement
    # in the mortality score. The latter must not veto a feasible improvement.
    def years(w):
        means = 45 + np.array([-1.0, 1.0]) * (8 + w[1])
        return means[None, :] + np.array([[-0.5], [0.5]]) * (4 + w[0])

    ages = SimpleNamespace(
        verify=years,
        evaluate=lambda w: (years(w), None, np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]])),
    )
    fit = dict(
        stability=b.tolist(),
        base_coefficients=[4.0, 5.0, 6.0],
        constraint={"achieved": 1.0, "optimized": 6.0, "spread": 9.0},
    )
    info = fit_spread(ps, q, np.eye(3), np.diag([0.01, 0.15, 0.01]), np.ones(3), b, ages)
    assert info["after"]["rms_years"] < info["before"]["rms_years"]
    assert info["after"]["between_years"] > info["before"]["between_years"]
    assert info["after"]["movement"] > info["before"]["movement"]
    for key, value in (("rms_years", 6.001), ("between_years", 8.999), ("signed_gap", 0.0)):
        with pytest.raises(ValueError, match=key):
            apply_spread(fit, dict(info, after={**info["after"], key: value}))
    assert info["after"]["objective"] < info["before"]["objective"]
    assert info["factors"][2] == 0
    with pytest.raises(ValueError):
        apply_spread(fit, dict(info, factors=[1.0, 1.0, 1.0]))
    apply_spread(fit, info)
    np.testing.assert_allclose(fit["coefficients"], np.array([4.0, 5.0, 6.0]) * info["factors"])
    with pytest.raises(ValueError):
        apply_spread(fit, info)


def test_years_fit_rebuilds_the_age_reference_for_each_candidate():
    import pandas as pd

    from lwc.year_stability import AgeObjective, canonical, statistics, training_population

    age = np.repeat(np.arange(18, 80), 1 + np.arange(62) % 3)
    p = pd.DataFrame(
        dict(
            age=age,
            sex=1,
            wave="III",
            w=37.0,
            partition=np.where(age < 20, "reference", "development"),
        )
    )
    audit = p.assign(partition="audit")
    later = p.assign(wave="I", partition="later")
    pop = training_population(pd.concat([p, audit, later], ignore_index=True))
    np.testing.assert_array_equal(pop.index, p.index)
    assert pop.w.eq(1).all()

    rng = np.random.default_rng(9332)
    reference = rng.uniform(0, 0.07, (len(p), 16, 2)) + age[:, None, None] * [0.003, 0.005]
    visits = rng.uniform(0.01, 0.55, (2, 10, 24, 2))
    target = AgeObjective(pop, reference, visits)
    results = []
    for w in ([1.0, 1.0], [1.8, 0.2]):
        yy, _, grad = target.evaluate(np.array(w))
        assert np.isfinite(grad).all()
        np.testing.assert_allclose(yy, target.verify(w), atol=1e-6, rtol=0)
        rms, spread = statistics(yy)
        assert rms == pytest.approx(np.sqrt(np.mean((yy[0] - yy[1]) ** 2)))
        assert spread == pytest.approx(np.std((yy[0] + yy[1]) / 2))
        np.testing.assert_array_equal(statistics(yy), statistics(yy[::-1]))
        results.append(yy)
    assert not np.allclose(*results)
    w = canonical([np.finfo(float).eps, 1.0e-8, 2.0])
    assert w[0] == 0 and w[1] > 0 and w.mean() == pytest.approx(1)


def test_years_fit_requires_both_benchmark_floors_and_direct_coverage():
    import pandas as pd

    from lwc.clock_results import coverage
    from lwc.stability import apply

    info = dict(
        original=9,
        optimized=8,
        target=0.64,
        achieved=0.65,
        score_constraint=dict(achieved=0.64),
        spread=30,
        spread_target=30,
    )
    for change, cause in [
        ({"spread": 29}, "spread"),
        ({"target": 0.63}, "floor"),
        ({"optimized": 9.1}, "deteriorated"),
        ({"achieved": 0.63}, "Mortality"),
    ]:
        with pytest.raises(ValueError, match=cause):
            apply(dict(metrics=[1, 2]), [0.0, 2.0], info | change)
    seen = pd.DataFrame([[True, False], [True, True], [False, True]])
    assert coverage(seen, [1.0, 0.0]) == dict(complete=2, pool_complete=1, direct_observed=2 / 3)


def test_calibration_needs_two_real_readings():
    # For the observed unit gap, the weighted odds are 3:1. No choice of
    # imputation for the third person may influence that slope.
    p = Pairs(np.array([0, 1, 0, 2]), np.array([1, 0, 2, 1]), np.array([3, 1, 90, 90]), 3)
    for hidden in (1.0e12, -1.0e12, np.nan):
        slope, count = measured_calibration(p, [1, 0, hidden], [True, True, False])
        assert count == 2
        assert slope == pytest.approx(np.log(3))
    with pytest.raises(ValueError, match="No comparable pair"):
        measured_calibration(p, [1, 0, 3], [True, False, False])


def test_partial_reference_preserves_participant_mass_and_exact_half():
    from lwc.profile_reference import ParticipantDistribution, ResampledAge

    scores = np.array([[1.0, np.nan, np.nan], [2.0, 3.0, 4.0]])
    weights = np.ones(2)
    ref = ParticipantDistribution.fit(scores, weights, True)
    assert ref.median() == 1.5
    assert ref.below(2.0) == pytest.approx(0.5)
    boot = ResampledAge(scores, np.arange(2), weights, np.ones((1, 2)), block=1)
    assert boot.medians()[0] == ref.median()
    for n in (6, 10, 132, 616):
        assert (
            ParticipantDistribution.fit(np.arange(n)[:, None], np.ones(n), False).median()
            == (n - 1) / 2
        )
    with pytest.raises(ValueError, match="Missing"):
        ParticipantDistribution.fit(np.array([[np.nan]]), np.ones(1), False)


@pytest.mark.parametrize("side", SIDES)
def test_partial_score_averages_possible_contributions(side):
    model = instrument(side)
    row = {"urine_albumin": 15.0}
    result = score(model, row)
    assert result["profiles"] > 0 and result["known"] == 1
    assert result["year_range"][0] < result["years"] < result["year_range"][1]
    assert result["score_range"][0] < result["score"] < result["score_range"][1]
    assert result == score(model, row, draws=100)
    assert len(model["reconstruction"]["probability"]) == (3 if side == "men" else 5)
    from lwc.combined import scale
    from lwc.personal import reconstruct
    from studies.reconstruction.age_bias import years

    terms = [t for t in model["terms"] if t["final_coefficient"] > 0]
    keys = [t["metric"] for t in terms]
    profiles, _ = reconstruct(model["reconstruction"], keys, row)
    np.testing.assert_allclose(profiles[1239], 15.0)
    np.testing.assert_allclose(profiles[118], 100 * profiles[1239] / profiles[1253])
    if side == "men":
        assert not {53, 7191, 7074}.intersection(profiles)
    totals = sum(np.interp(profiles[t["metric"]], t["x"], t["y"]) for t in terms)
    actual = years(scale(model), totals[np.isfinite(totals)])
    assert result["years"] == pytest.approx(actual.mean())
    np.testing.assert_allclose(
        result["year_range"], np.quantile(actual, [0.05, 0.95], method="hazen")
    )
    assert abs(result["years"] - scale(model)(result["score"])) > 1e-6


@pytest.mark.parametrize("sex,side", list(enumerate(SIDES, 1)))
def test_single_formula_for_partial_and_full_records(sex, side):
    approved = read_json(SEL / "results.json")
    panel = projection(approved, sex)
    model = instrument(side)
    row = example(model)
    assert set(row) == set(panel["fields"]) == set(model["fields"])
    assert panel["ids"] == [t["metric"] for t in model["terms"]]
    full = score(model, row)
    assert full["known"] == len(panel["scored"]) and full["sd"] == 0
    assert len(panel["score_fields"]) == (36 if sex == 1 else 42)
    direct = score(model, {k: row[k] for k in panel["score_fields"]})
    assert direct["years"] == full["years"] and direct["sd"] == 0
    assert direct["score"] == full["score"]
    assert panel["scored"] == [t["metric"] for t in model["terms"] if t["final_coefficient"] > 0]
    assert sum(full["contributions"]) == pytest.approx(full["score"])
    part = score(model, {"fev1": row["fev1"]}, draws=512)
    assert part["known"] == 1 and part["sd"] > 0
    i = panel["ids"].index(81)
    assert part["contributions"][i] == full["contributions"][i]
    t = model["terms"][i]
    plateau = t["minimum"][0]
    for value in [plateau + 1, t["x"][-1] + 1]:
        assert np.interp(value, t["x"], t["y"]) == pytest.approx(
            np.interp(plateau, t["x"], t["y"]), abs=1e-8
        )
    for invalid in ({"age": 45, **row}, {}, {"grip": 31, "other_grip": 50}, {"grip": float("nan")}):
        with pytest.raises(ValueError):
            score(model, invalid)
    # An ingredient that fails its own repeatability test must stop the release.
    terms = {v["metric"]: v for v in approved["tests"]["rows"] + approved["tests"]["auxiliary"]}
    other = 1253  # Urine creatinine, an ingredient for both sexes.
    assert 118 in panel["ids"] and other in terms[118]["inputs"]
    terms[other]["available"] = False
    with pytest.raises(ValueError, match="Unverified ingredient"):
        projection(approved, sex)


@pytest.mark.parametrize("side", SIDES)
def test_excluded_readings_cannot_affect_scoring_or_eligibility(side):
    model = instrument(side)
    active = [t for t in model["terms"] if t["final_coefficient"] > 0]
    allowed = {k for t in active for k in t["inputs"]}
    excluded = {k for t in model["terms"] for k in t["inputs"]} - allowed
    assert allowed == set(model["fields"]) == set(model["score_fields"])
    assert excluded == set(model["ignored_fields"])
    assert not excluded.intersection(model["reconstruction"]["fields"])
    assert len(excluded) == (10 if side == "men" else 7)
    for reading in ({"sodium": 140}, example(model)):
        expected = score(model, reading)
        for value in (1, 40, -1, float("nan")):
            assert score(model, {**reading, **dict.fromkeys(excluded, value)}) == expected
    for key in excluded:
        with pytest.raises(ValueError, match="No complete"):
            score(model, {key: 40})
    if side == "women":
        assert "tibc" in allowed and 128 not in {t["metric"] for t in active}
        assert score(model, {"iron": 100, "tibc": 350})["known"] == 2
        with pytest.raises(ValueError, match="No complete"):
            score(model, {"tibc": 350})


@pytest.mark.parametrize("side", SIDES)
def test_reconstruction_projects_inputs_before_eligibility(side):
    import pandas as pd

    from lwc.deployment import restrict
    from studies.reconstruction.unified import scope
    from studies.variation.step14 import INPUT_IDS

    model = instrument(side)
    fit = dict(
        metrics=[t["metric"] for t in model["terms"]],
        coefficients=[t["final_coefficient"] for t in model["terms"]],
    )
    v = pd.DataFrame(np.nan, index=[5, 7, 10], columns=[*scope(fit["metrics"]), 27, 884])
    p = pd.DataFrame({"sex": side}, index=v.index)
    v.loc[5, INPUT_IDS["sodium"]] = 140
    v.loc[7, INPUT_IDS["tibc"]] = 350
    expected_p, expected_v, terms = restrict(p, v, fit)
    assert list(expected_p.index) == [5, 7]
    assert list(expected_v) == scope(
        [t["metric"] for t in model["terms"] if t["final_coefficient"]]
    )
    for k in set(v) - set(expected_v):
        v[k] = [12, -1, 44]
    actual_p, actual_v, keys = restrict(p, v, fit)
    assert keys == terms
    pd.testing.assert_frame_equal(actual_p, expected_p)
    pd.testing.assert_frame_equal(actual_v, expected_v)


@pytest.mark.parametrize("side", SIDES)
def test_coverage_accounts_for_every_person_and_input(side):
    import pandas as pd

    from lwc.combined import HERE
    from studies.reconstruction.database import STATES
    from studies.reconstruction.unified import ingredients as scope_from_inputs
    from studies.reconstruction.unified import scope

    clock = instrument(side)
    terms = [t["metric"] for t in clock["terms"] if t["final_coefficient"] > 0]
    public = clock["reconstruction"]
    assert public["columns"] == scope_from_inputs(terms)
    people = pd.read_csv(HERE / f"people-{side}.csv", keep_default_na=False)
    grid = pd.read_csv(HERE / f"grid-{side}.csv", keep_default_na=False)
    unit = ["study", "wave", "source"]
    expected = people.set_index(unit)["people"]
    assert expected.index.is_unique
    assert not grid.duplicated(unit + ["metric"]).any()
    counts = grid.assign(total=grid[list(STATES)].sum(axis=1)).pivot(
        index=unit, columns="metric", values="total"
    )
    assert set(counts) == set(scope(terms))
    assert set(grid.loc[grid.role == "marker", "metric"]) == set(terms)
    assert counts.eq(expected, axis=0).all().all()
    assert (people.complete <= people.people).all()
    assert (people.adjusted + people.fallback + people.unnecessary == people.people).all()


def test_curve_pages_keep_every_term_and_balance_final_rows():
    from paper.active_paper import curve_pages

    for total in range(1, 100):
        batches = list(curve_pages(total))
        assert [i for start, end in batches for i in range(start, end)] == list(range(total))
        heights = [(end - start + 1) // 2 for start, end in batches]
        assert max(heights) <= 5 and max(heights) - min(heights) <= 1
        assert all(start % 2 == 0 for start, _ in batches)


def test_reader_follows_the_same_comparison_as_the_equations():
    from paper.calculator import payload
    from paper.combined_chapters import chapters
    from paper.combined_details import gallery
    from paper.composition import Study
    from paper.labels import FIELDS
    from paper.text import readme
    from research.selection.guide import SITE

    s = Study()
    calculator = payload(s)
    pages = chapters(s)
    doc = readme({"version": "v2026-12-31.1"}, s, guide_site=SITE, steps_list=STAGES)
    assert all(2719 not in c.terms_by_id and "tg" not in c.fields for c in s.clocks)
    assert "serum_tg" in s.w.fields
    assert sum(np.sum(np.triu(c.overlap_counts == 0, 1)) for c in s.clocks) == 14
    assert len(STAGES) == 24
    assert [slug for _, slug in STAGES[20:]] == ["influence", "risk-curves", "performance", "years"]
    assert "docs/panel.md" not in pages and "docs/assets/step-24.svg" in pages
    assert "panel.md" not in doc and all("panel.md" not in page for page in pages.values())
    assert "(stability.md)" in pages["docs/ranking.md"]
    assert "(influence.md)" in pages["docs/stability.md"]
    assert "(risk-curves.md)" in pages["docs/influence.md"]
    chapter = pages["docs/finalists.md"]
    assert "(stability.md)" in chapter and "## Painful losses" in chapter
    assert "## The finalists" not in chapter and "\n|" not in chapter
    assert f"[{s.step15['count'][2]} biomarkers]({SITE}#step-15/kept) remain" in chapter
    for i, side in enumerate(SIDES):
        entered = s.selection["steps"]["14"]["count"][i]
        kept = s.step15["count"][i]
        assert (
            f"[{entered - kept} of {entered} in {side}]({SITE}#step-15/lost?sex={side})" in chapter
        )
        assert f"[{kept} for {side}]({SITE}#step-15/kept?sex={side})" in chapter
    exits = {k for k, _ in s.step15["zero"]} - {k for k, _ in s.step15["pairs"]}
    assert exits and all(f"#m{k})" in chapter.split("## Painful losses")[1] for k in exits)
    assert (
        "15. [Eliminate biomarkers that undermine clock repeatability](docs/finalists.md)<br>If your health hasn’t changed, your biological age shouldn’t either. [54 biomarkers]("
        in doc
    )
    assert "#step-15/kept) remain." in doc
    assert doc.count("If your health hasn’t changed, your biological age shouldn’t either.") == 1
    assert "the same test twice. [103 biomarkers](" in doc
    assert s.step15["count"] == [36, 43, 54]
    assert s.finalists["count"] == [36, 43, 54]
    assert s.finalists["spread_zero"] == []
    assert 0 < s.m.terms_by_id[131]["influence_after"] < 1e-6
    assert "0 to 0.00000<" not in gallery(s.m)
    assert "Vitamin B12 in men" in pages["docs/influence.md"]
    assert "RMS change in biological years" in pages["docs/assets/step-20.svg"]
    assert sorted(s.finalists["pairs"] + s.finalists["spread_zero"]) == s.step15["pairs"]
    assert (
        "21. [Distribute influence across biomarkers](docs/influence.md)<br>We want the clock to reflect your overall health without any single measurement having disproportionate influence. [54 biomarkers]("
        in doc
    )
    assert "#step-21/kept) remain." in doc
    for side, c in zip(SIDES, s.clocks, strict=True):
        target = f"{SITE}#step-21/kept?sex={side}"
        assert f"[{len(c.direct)} for {side}]({target})" in pages["docs/influence.md"]
    for c in s.clocks:
        for metric in ("original", "optimized"):
            assert f"{c.constraint[metric]:.2f} yr" in pages["docs/assets/step-20.svg"]
        for key in ("before", "after"):
            assert (
                f"{c.terms_by_id[132]['influence_' + key]:.3f}" in pages["docs/assets/step-21.svg"]
            )
    assert "%" not in pages["docs/assets/step-20.svg"]
    assert "50%" in pages["docs/assets/step-16.svg"]
    assert "Reading order" not in pages["docs/full-results.md"]
    for c in s.clocks:
        for key in ("audit", "later"):
            assert "short" not in c.perf[key]["estimates"]
            assert "score-short" not in c.perf[key]["deltas"]
    for i, (title, slug) in enumerate(STAGES[15:], 16):
        body = pages[f"docs/{slug}.md"]
        assert body.startswith("# " + title + "\n")
        assert f"assets/step-{i}.svg" in body
        suffix = "<br>" if i == 21 else "\n"
        assert f"{i}. [{title}](docs/{slug}.md){suffix}" in doc
    assert {i for i, _ in METHODS} == {1, 3, 4, 12, 15, 16, 17, 18, 19}
    for name, *values in s.methods():
        assert name in pages["docs/model.md"]
        assert " | ".join(values) in pages["docs/model.md"]
    for clock in s.clocks:
        equation = pages[f"docs/{clock.side}.md"]
        display = equation.split("```math\n")[1].split("\n```")[0]
        assert (
            f"## [{clock.sexes} · {len(clock.direct_fields)} inputs](docs/{clock.side}.md)\n\n```math\n{display}\n```"
            in doc
        )
        assert rf"\sum_{{i=1}}^{{{len(clock.direct)}}}" in display
        rows = re.findall(r"\\text\{([^{}]+)\}&\\enspace\\text\{([^{}]+)\}", display)
        keys = [k for _, group in calculator["groups"] for k in group if k in clock.direct_fields]
        assert sorted(keys) == sorted({k for t in clock.direct for k in t["inputs"]})
        names = [FIELDS[k][0] for k in keys]
        assert [name for _, name in rows] == names
        assert (
            re.findall(r"^\| ([^|]+) \|", equation.split("## Calculated values")[0], re.M)[2:]
            == names
        )
        order = ("🩺", "⌚", "📈", "📏", "🗜️", "⚖️", "✊", "💨", "👁️", "💤", "🩸", "🧪")
        tools = [icon for icon, _ in rows]
        assert tools == sorted(tools, key=order.index)
        icons = dict(zip(keys, tools, strict=True))
        assert icons["hip"] == "📏" and icons["triceps"] == "🗜️"
        assert ("arm" in icons) == (clock.side == "women")
        assert icons["urine_albumin"] == icons["urine_creatinine"] == "🧪"
        assert "Mid-arm muscle circumference" not in display
        assert ("skinfold-corrected" in equation) == (clock.side == "women")
        # Distinguish the starting score benchmark, the restored years fit and the final weights.
        annual = hashlib.sha256(
            np.asarray([t["stability_factor"] for t in clock.terms], dtype="<f8").tobytes()
        ).hexdigest()
        assert (
            annual
            == {
                "men": "11003b59a323a3c6c7fe5ba050be1148e8e773ccbe390714a6eb1644eefce565",
                "women": "68d838e338477f353dc7554cd54b89c3a147933e16a7debbd4a0decf963b8e01",
            }[clock.side]
        )
        digest = hashlib.sha256(
            np.asarray(clock.constraint["score_weights"], dtype="<f8").tobytes()
        ).hexdigest()
        assert (
            digest
            == {
                "men": "f7d89dad889239e611d767d5702e3f7ddc6271a6838f809a5d2f1cf08830b2ad",
                "women": "6d727b26aa3bad7252913c8834b21f8e3120901094e6a3796bd568d0663d7627",
            }[clock.side]
        )
        current = hashlib.sha256(
            np.asarray([t["spread_factor"] for t in clock.terms], dtype="<f8").tobytes()
        ).hexdigest()
        assert (
            current
            == {
                "men": "af7c52c4682e3d0dec477887e7114be435a4c4664b4cb1b829778e88e0f36527",
                "women": "6e134be40189e62f194eac8f7b7d639e44d899c41a63769251f48236362ef66d",
            }[clock.side]
        )
        limits = clock.constraint
        assert limits["achieved"] >= limits["target"]
        start, end = clock.spread["before"], clock.spread["after"]
        assert start["c_index"] == limits["achieved"]
        assert end["objective"] < start["objective"]
        assert start["rms_years"] == limits["optimized"]
        assert end["rms_years"] <= start["rms_years"]
        assert start["between_years"] == limits["spread"]
        assert end["between_years"] >= start["between_years"]
        assert end["signed_gap"] >= start["signed_gap"]
        assert limits["target"] == limits["score_constraint"]["achieved"]
        assert limits["spread"] >= limits["spread_target"]
        assert "RMS change in years" in pages["docs/influence.md"]
        for period in [*clock.visits["timing"].values(), clock.visits["blood"]]:
            methods = period["methods"]
            for key in ("rms_years", "median", "over10"):
                assert methods["Spread"]["vs_years"][key][0] == pytest.approx(
                    methods["Spread"]["values"][key][0] - methods["Years"]["values"][key][0]
                )
        assert end["c_index"] < start["c_index"]
        assert limits["optimized"] < limits["original"]
        assert clock.perf["audit"]["complete"] == (35 if clock.side == "men" else 0)
        assert clock.visits["blood"]["n"] == (175 if clock.side == "men" else 209)
        assert (
            clock.visits["timing"]["early"]["n"] + clock.visits["timing"]["late"]["n"]
            == clock.visits["people"]
        )
        for term in clock.direct:
            assert f"| {term['calibration_pairs']:,} | {term['multiplier']:.7g} |" in equation


def test_default_command_scores_a_partial_record(tmp_path):
    path = tmp_path / "profile.json"
    profile = {"sodium": 140, "grip": 50, "other_grip": 40}
    path.write_text(json.dumps(profile), encoding="utf8")
    output = subprocess.check_output(
        [sys.executable, "-m", "lwc.score", "--sex", "men", "--input", str(path)], text=True
    )
    result = json.loads(output)
    assert result["known"] == 1 and result["sd"] > 0
    expected = score(instrument("men"), {"sodium": 140})
    assert result["score"] == pytest.approx(expected["score"])
    assert result["years"] == pytest.approx(expected["years"])
