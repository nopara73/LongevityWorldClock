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


@pytest.mark.parametrize("side", SIDES)
def test_partial_score_averages_possible_contributions(side):
    model = instrument(side)
    t = model["terms"]
    # A single real test supplies one term. Compute all the others independently
    # of the calculator's conditional solver and its uncertainty simulations.
    grip = next(i for i, term in enumerate(t) if term["metric"] == 53)
    value = example(model)["grip"]
    result = score(model, {"grip": value}, draws=0)
    observed = t[grip]
    assert not observed["log"]
    z = np.clip((value - observed["center"]) / observed["scale"], *observed["robust"])
    nodes, mass = np.polynomial.hermite.hermgauss(13)
    expected = []
    for i, term in enumerate(t):
        if i == grip:
            expected.append(np.interp(value, term["x"], term["y"]))
            continue
        r = model["correlation"][grip][i]
        possible = z * r / 1.05 + nodes * np.sqrt(2 * (1 - r**2 / 1.05))
        raw = term["center"] + term["scale"] * possible
        raw = np.clip(np.exp(raw) if term["log"] else raw, *term["support"])
        expected.append(np.interp(raw, term["x"], term["y"]) @ mass / np.sqrt(np.pi))
    np.testing.assert_allclose(result["contributions"], expected, atol=1e-12)
    assert result["score"] == pytest.approx(sum(expected))
    assert result["score"] == score(model, {"grip": value}, draws=100)["score"]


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
    assert len(set(i for i, _ in METHODS)) == 16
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
