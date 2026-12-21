"""Check the release boundary and every link from a selected term to a raw field."""

import numpy as np
import pytest

from lwc.catalogue import lookup, replay
from lwc.files import EVIDENCE, RESULTS, read_json
from lwc.inputs import bill, panel_ids
from lwc.lock import verify
from lwc.phases import counts
from lwc.reproduce import difference
from lwc.score import formula


def test_release_boundary_and_access():
    verify()
    _, stages, details = replay()
    assert details["rounds"] == read_json(RESULTS / "screen.json")["rounds"]
    assert sorted(stages[-1]) == read_json(RESULTS / "screen.json")["ids"]
    assert {52, 53, 81, 84, 117, 6693} <= stages[5]
    assert not {37, 570, 6476, 6692} & stages[5]
    assert {37, 570, 6476, 6692} <= stages[4]
    assert all(not lookup("access")[k]["allow"] for k in (37, 570, 6476, 6692))
    assert {r["metric"] for r in read_json(RESULTS / "availability.json")} == stages[7]
    assert len(read_json(EVIDENCE / "files.json")) == 276
    r = read_json(RESULTS / "phases.json")
    for stage in ("r8", "r9", "r10"):
        assert counts(r["rows"], lambda d, k=stage: d[k]) == r["summary"][stage]
    screened = read_json(RESULTS / "screening.json")
    assert {(r["metric"], r["sex"]) for r in r["rows"] if r["r10"]} == {
        (k["metric"], k["sex"]) for k in screened["tests"]
    }
    assert all(
        d["pass"] == (d["q"] <= 0.05 and d["c"] is not None and d["c"] > 0.5)
        for d in screened["tests"]
    )


@pytest.mark.parametrize("side,sex", [("men", 1), ("women", 2)])
def test_search_and_evidence(side, sex):
    results = read_json(RESULTS / f"audit-{side}.json")
    path = read_json(RESULTS / f"path-primary-{side}.json")
    ids = panel_ids(read_json(RESULTS / "screening.json")["tests"], sex)
    assert ids == path["panels"]["full"]["ids"]
    chosen = next(i for i in path["curve"] if i["retained"] >= 0.95)["budget"]
    assert path["chosen_budget"] == chosen == path["thresholds"]["95"]
    f = formula(side)
    assert [v["metric"] for v in f["terms"]] == path["panels"]["small"]["ids"]
    assert len(f["fields"]) <= chosen
    for i, r in enumerate(path["development_path"]):
        assert r["fields"] == bill(r["ids"])
        assert len(r["fields"]) <= r["budget"]
        for audit in results.values():
            j = audit["budgets"][i]
            assert j["budget"] == r["budget"]
            assert j["all"]["pairs"] == audit["all"]["pairs"]
            assert j["all"]["n"] == audit["all"]["n"]
            assert 0 <= j["n_supported"] <= j["measured"]["n"] <= j["all"]["n"]
            if r["budget"] == chosen:
                a = j["all"]["estimates"]["small"]["c"]
                assert abs(a - audit["all"]["estimates"]["shared"]["c"]) < 1e-10
                assert j["measured"]["n"] == audit["verified"]["complete"]
    for audit in results.values():
        for key in ("measured", "in_support", "all", "common", "common_small", "both_measured"):
            rr = audit[key]
            for v in rr["estimates"].values():
                assert 0 <= v["c"] <= 1 and (v["lo"] is None or v["lo"] <= v["c"] <= v["hi"])
            for k, v in rr["deltas"].items():
                assert v["diff"] == pytest.approx(
                    rr["estimates"]["small"]["c"] - rr["estimates"][k]["c"]
                )
    g = read_json(RESULTS / f"factors-{side}.json")
    assert sorted(k for row in g["groups"] for k in row) == ids
    for r in (g["completed"], g["age_adjusted"]):
        assert np.linalg.eigvalsh(r)[0] > 0
        assert np.allclose(np.diag(r), 1)
    assert (
        max(
            r["absolute_error"] for r in read_json(RESULTS / "supplement.json")["enumeration"][side]
        )
        < 1e-10
    )


def test_reproduction_detects_changed_decisions_and_coefficients():
    data = dict(passed=True, term=[1, 0.205])
    assert difference(data, dict(passed=False, term=[1, 0.205]))
    assert difference(data, dict(passed=True, term=[1, 0.20501]))
    assert difference(data, dict(passed=True, term=[1, 0.2050000001])) is None
    assert difference(data, dict(passed=True, term=[2, 0.205]))
    assert difference(data, dict(passed=True, term=[True, 0.205]))
