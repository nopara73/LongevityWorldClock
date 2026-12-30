"""The public calculator uses exactly the panel and scores we evaluated."""

import json
import subprocess
import sys

import numpy as np
import pytest

from lwc.combined import SEL, SIDES, instrument, score
from lwc.files import read_json
from paper.combined_lock import projection
from paper.composition import METHODS, STAGES, example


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
    from paper.combined_chapters import chapters
    from paper.composition import Study
    from paper.text import readme
    from research.selection.guide import SITE

    s = Study()
    pages = chapters(s)
    doc = readme({"version": "v2026-12-31.1"}, s, guide_site=SITE, steps_list=STAGES)
    for i, (title, slug) in enumerate(STAGES[14:], 15):
        body = pages[f"docs/{slug}.md"]
        assert body.startswith("# " + title + "\n")
        assert f"assets/step-{i}.svg" in body
        assert f"{i}. [{title}](docs/{slug}.md)\n" in doc
    assert len(set(i for i, _ in METHODS)) == 16
    for name, *values in s.methods():
        assert name in pages["docs/model.md"]
        assert " | ".join(values) in pages["docs/model.md"]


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
