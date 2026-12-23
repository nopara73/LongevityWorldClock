"""The checks at the edges of the scale are descriptive and use the frozen score."""

import numpy as np
import pandas as pd
import pytest

from lwc import interpretation
from lwc.files import RESULTS, read_json, sha256, write_json
from lwc.reproduce import comparable


def test_bootstrap_skips_zero_weight_neighbors_and_counts_strictly_above_80():
    f = pd.DataFrame(
        {
            "years": [18.0, 35.0, 80.0, 82.0],
            "w": 1.0,
            "complete": True,
            "supported": True,
            "observed": 1.0,
        },
        index=["a", "b", "c", "d"],
    )
    reps = np.array([[1, 1, 1, 1], [2, 0, 0, 2], [0, 1, 1, 0], [0, 0, 3, 1], [0, 0, 0, 4]])
    _, table = interpretation.intervals(f.iloc[::-1], pd.Series(range(4), index=f.index), reps)
    np.testing.assert_allclose(
        table, [[57.5, 0.25], [50.0, 0.5], [57.5, 0], [80.0, 0.25], [82.0, 1.0]]
    )
    with pytest.raises(ValueError, match="Insufficient"):
        interpretation.intervals(f, pd.Series(range(4), index=f.index), np.zeros((2, 4)))


def test_survey_examination_status_is_not_inferred(monkeypatch):
    data = pd.DataFrame(
        dict(
            RIAGENDR=[2, 2, 1, 2, 2, 2, 2],
            RIDAGEYR=[20, 44, 38, 19, 21, 45, 25],
            RIDEXPRG=[1, 2, 2, 1, 3, 1, np.nan],
        )
    )
    monkeypatch.setattr(interpretation, "WAVES", ["III", "A", "J"])
    monkeypatch.setattr(interpretation, "xpt", lambda name: data)
    z = interpretation.exam_status()
    assert z.index.tolist() == [w + "-" + str(i) for w in ("A", "J") for i in (0, 1, 4, 6)]
    assert z["A-0"] == 1 and z["J-1"] == 2 and z["J-4"] == 3 and np.isnan(z["J-6"])
    data.loc[1, "RIDEXPRG"] = 4
    with pytest.raises(ValueError, match="pregnancy coding"):
        interpretation.exam_status()


def test_subgroups_tie_to_frozen_results():
    results = read_json(RESULTS / "interpretation.json")
    assert results["years_lock"] == sha256(RESULTS / "years-lock.json")
    p = results["pregnancy"]
    assert p["examined"] - p["unknown"] == p["contrast"]["n"]
    assert p["contrast"]["upper"] == p["total"]["positive"]["n"]
    for key in ("positive", "negative"):
        assert sum(p[ages][key]["n"] for ages in ("twenties", "older")) == p["total"][key]["n"]
    for ages in ("twenties", "older", "total"):
        row = p[ages]
        assert row["positive"]["median"] - row["negative"]["median"] == pytest.approx(
            row["median_gap"]
        )
        assert np.isfinite(row["median_gap_ci"]).all()
        assert row["median_gap_ci"][0] <= row["median_gap_ci"][1]
    ref = read_json(RESULTS / "reference.json")
    for side in ("men", "women", "pregnancy"):
        sex = "women" if side == "pregnancy" else side
        contrast = p["contrast"] if side == "pregnancy" else results[side]
        formula = read_json(RESULTS / f"formula-primary-{sex}.json")
        terms = contrast["contributions"]
        assert [t["metric"] for t in terms] == [t["metric"] for t in formula["terms"]]
        assert sum(t["gap"] for t in terms) == pytest.approx(contrast["gap"])
        assert sum(t["estimated"] for t in terms) == pytest.approx(contrast["estimated_gap"])
        if side != "pregnancy":
            assert contrast["n"] == ref[sex]["checks"]["young"]["n"]
            assert 10 <= contrast["upper"] <= contrast["n"] - 10


def test_subgroup_lock_checked_even_when_comparing_with_tolerance(tmp_path):
    seal, f = tmp_path / "years-lock.json", tmp_path / "interpretation.json"
    write_json(seal, {"formula": "example"})
    write_json(f, dict(years_lock=sha256(seal), result=0.2))
    assert comparable(f) == dict(result=0.2)
    write_json(seal, {"formula": "unrelated"})
    with pytest.raises(ValueError, match="reference"):
        comparable(f)
