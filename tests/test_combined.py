"""The public calculator uses exactly the panel and scores we evaluated."""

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
    # A single real test supplies one term. Compute all the others independently
    # of the calculator's conditional solver and its uncertainty simulations.
    value = example(model)["grip"]
    result = score(model, {"grip": value})
    assert result["profiles"] > 0 and result["known"] == 1
    assert result["year_range"][0] < result["years"] < result["year_range"][1]
    assert result["score_range"][0] < result["score"] < result["score_range"][1]
    assert result == score(model, {"grip": value}, draws=100)
    assert len(model["reconstruction"]["probability"]) == (3 if side == "men" else 5)
    from lwc.combined import scale
    from lwc.personal import reconstruct
    from studies.reconstruction.age_bias import years

    keys = [t["metric"] for t in model["terms"]]
    profiles, _ = reconstruct(model["reconstruction"], keys, {"grip": value})
    np.testing.assert_allclose(profiles[53], value)
    np.testing.assert_allclose(profiles[118], 100 * profiles[1239] / profiles[1253])
    if side == "men":
        assert np.all(profiles[7191] <= value)
        np.testing.assert_allclose(profiles[7074], value + profiles[7191])
    totals = sum(np.interp(profiles[t["metric"]], t["x"], t["y"]) for t in model["terms"])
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
    assert full["known"] == len(panel["ids"]) and full["sd"] == 0
    assert sum(full["contributions"]) == pytest.approx(full["score"])
    part = score(model, {"grip": row["grip"]}, draws=512)
    assert part["known"] == 1 and part["sd"] > 0
    i = panel["ids"].index(53)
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
    terms[other]["decision"] = "drop"
    with pytest.raises(ValueError, match="Unverified ingredient"):
        projection(approved, sex)


@pytest.mark.parametrize("side", SIDES)
def test_coverage_accounts_for_every_person_and_input(side):
    import pandas as pd

    from lwc.combined import HERE
    from studies.reconstruction.database import STATES
    from studies.reconstruction.unified import ingredients as scope_from_inputs
    from studies.reconstruction.unified import scope

    clock = instrument(side)
    terms = [t["metric"] for t in clock["terms"]]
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


def test_reader_follows_the_same_comparison_as_the_equations():
    from paper.calculator import payload
    from paper.combined_chapters import chapters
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
    assert len(STAGES) == 21
    assert [slug for _, slug in STAGES[18:]] == ["risk-curves", "performance", "years"]
    assert "docs/panel.md" not in pages and "docs/assets/step-22.svg" not in pages
    assert "panel.md" not in doc and all("panel.md" not in page for page in pages.values())
    assert "(risk-curves.md)" in pages["docs/ranking.md"]
    assert "Reading order" not in pages["docs/full-results.md"]
    for c in s.clocks:
        for key in ("audit", "later"):
            assert "short" not in c.perf[key]["estimates"]
            assert "score-short" not in c.perf[key]["deltas"]
    for i, (title, slug) in enumerate(STAGES[14:], 15):
        body = pages[f"docs/{slug}.md"]
        assert body.startswith("# " + title + "\n")
        assert f"assets/step-{i}.svg" in body
        assert f"{i}. [{title}](docs/{slug}.md)\n" in doc
    assert {i for i, _ in METHODS} == {1, 3, 4, 12, 15, 16}
    for name, *values in s.methods():
        assert name in pages["docs/model.md"]
        assert " | ".join(values) in pages["docs/model.md"]
    for clock in s.clocks:
        equation = pages[f"docs/{clock.side}.md"]
        display = equation.split("```math\n")[1].split("\n```")[0]
        assert (
            f"## [{clock.sexes} · {len(clock.fields)} inputs](docs/{clock.side}.md)\n\n```math\n{display}\n```"
            in doc
        )
        assert rf"\sum_{{i=1}}^{{{len(clock.terms)}}}" in display
        rows = re.findall(r"\\text\{([^{}]+)\}&\\enspace\\text\{([^{}]+)\}", display)
        keys = [k for _, group in calculator["groups"] for k in group if k in clock.fields]
        assert sorted(keys) == sorted({k for t in clock.terms for k in t["inputs"]})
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
        assert icons["arm"] == "📏" and icons["triceps"] == "🗜️"
        assert icons["urine_albumin"] == icons["urine_creatinine"] == "🧪"
        assert "Mid-arm muscle circumference" not in display
        assert "Mid-arm muscle circumference" in equation
        for term in clock.terms:
            assert f"| {term['calibration_pairs']:,} | {term['multiplier']:.7g} |" in equation


def test_default_command_scores_a_partial_record(tmp_path):
    path = tmp_path / "profile.json"
    profile = {"grip": 50, "other_grip": 40}
    path.write_text(json.dumps(profile), encoding="utf8")
    output = subprocess.check_output(
        [sys.executable, "-m", "lwc.score", "--sex", "men", "--input", str(path)], text=True
    )
    result = json.loads(output)
    assert result["known"] == 2
    expected = score(instrument("men"), profile)
    assert result["score"] == pytest.approx(expected["score"])
    assert result["years"] == pytest.approx(expected["years"])
