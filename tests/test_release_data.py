"""Check the release boundary and every link from a selected term to a raw field."""

import numpy as np
import pytest

from lwc.catalogue import CRITERIA, Decisions, assessment, lookup, replay
from lwc.files import EVIDENCE, RESULTS, lines, read_json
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
    # Current eligibility must come from the costed route, not a historical exception.
    routes = {r["route"]: r for r in lines("routes")}
    votes = lookup("decisions")
    visit = read_json(EVIDENCE / "consumer.json")
    limit = sorted(q["total"] for q in visit["options"])[1]
    assert limit == visit["benchmark"]
    for k in stages[4]:
        r = routes[votes[k]["access"]]
        assert (k in stages[5]) == (r["available"] and r["total"] <= limit)
    prior = lookup("access")
    assert any(not prior.get(k, {}).get("allow") for k in stages[5])
    assert {r["metric"] for r in read_json(RESULTS / "availability.json")} == stages[7]
    assert "BPXO_L.xpt" in read_json(EVIDENCE / "files.json")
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


def test_sequential_decisions_must_be_explicit():
    primary, stages, summary, evidence = assessment()
    assert CRITERIA == (
        "inventory",
        "definition",
        "age",
        "behavior",
        "change",
        "access",
        "recognition",
        "review",
        "data",
        "trend",
        "direction",
        "mortality",
    )
    assert tuple(summary["criteria"]) == CRITERIA[:8]
    for i in range(2, 8):
        assert evidence[i].keys() == stages[i - 1]
        assert {k for k, row in evidence[i].items() if row["allow"]} == stages[i]
    # Filtration estimate, daily steps, stature, gum attachment loss, running mechanics,
    # Cooper conversion. Each has a different first reason for exclusion.
    for i, k in enumerate((116, 67, 26, 1801, 41, 6693), 2):
        assert k in stages[i - 1] - stages[i]
    # A recognition recorded in the earlier order cannot override an earlier exclusion.
    assert 26 in lookup("recognition") and 26 not in evidence[6]
    d = Decisions(primary)
    d.votes[7].pop("behavior")
    with pytest.raises(ValueError, match="Missing or premature behavior"):
        d.apply(stages[:2], {})
    d = Decisions(primary)
    d.votes[26]["access"] = "Vitals"
    with pytest.raises(ValueError, match="Missing or premature access"):
        d.apply(stages[:2], {})
    d = Decisions(primary)
    d.votes[7]["review"] = "missing"
    with pytest.raises(ValueError, match="Invalid review"):
        d.apply(stages[:2], {})


def test_newly_reached_candidates_complete_followup():
    from lwc.files import ROOT

    old = read_json(ROOT / "provenance" / "screening-revision.json")["study"]
    screen = read_json(RESULTS / "screen.json")
    gained = set(screen["ids"]) - set(old["reviewed"])
    links = lookup("linkage")
    assert len(gained) == 89 and all(links[k]["search"] and links[k]["detail"] for k in gained)
    phases = read_json(RESULTS / "phases.json")["rows"]
    tests = read_json(RESULTS / "screening.json")["tests"]
    assert {(r["metric"], r["sex"]) for r in phases if r["metric"] in gained and r["r10"]} == {
        (t["metric"], t["sex"]) for t in tests if t["metric"] in gained
    }
    for i, side in enumerate(("men", "women"), 1):
        earlier = set(old["finalists"][side])
        current = {t["metric"] for t in tests if t["sex"] == i and t["pass"]}
        assert current - earlier == ({221, 570, 966, 2235} | ({2489} if i == 2 else set()))
        assert earlier - current == {82, 83, 156, 1512, 1594, 1770, 2125, 6623, 6629}
        assert current - earlier <= gained
