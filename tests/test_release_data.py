"""Check the release boundary and every link from a selected term to a raw field."""

import numpy as np
import pytest
from scipy.stats import f as f_dist
from scipy.stats import false_discovery_control

from lwc.age import counts
from lwc.catalogue import (
    CRITERIA,
    Decisions,
    assessment,
    check_documents,
    check_use,
    lookup,
    replay,
)
from lwc.files import EVIDENCE, RESULTS, lines, read_json, sha256
from lwc.inputs import bill, panel_ids
from lwc.lock import verify
from lwc.medical import expectations, interpretation
from lwc.reproduce import difference
from lwc.score import formula
from lwc.turn import PENALTIES, describe, position, reading
from lwc.turn import score as curve_score


def test_active_record_and_masking_families():
    from lwc import eligibility
    from lwc.reconstruct import masking_domains

    eligibility.verify()
    families, _ = masking_domains([93, 1230, 95, 94, 97])
    assert len(set(families)) == 1
    for group in read_json(RESULTS / "eligibility.json")["overlap"]:
        keys = group["main"]
        index, n = masking_domains(keys)
        assert len(index) == len(keys) and all(0 <= j < n for j in index)
        domain = dict(zip(keys, index, strict=True))
        for a, b in ((691, 545), (1064, 7234), (119, 7075), (120, 7075), (951, 6603), (1022, 1040)):
            if a in domain and b in domain:
                assert domain[a] == domain[b]
    with pytest.raises(ValueError, match="Assign reconstruction blocks"):
        masking_domains([-999])


def test_release_boundary_and_access():
    verify()
    _, stages, details = replay()
    assert details["rounds"] == read_json(RESULTS / "screen.json")["rounds"]
    assert sorted(stages[-1]) == read_json(RESULTS / "screen.json")["ids"]
    routes = {r["route"]: r for r in lines("routes")}
    votes = lookup("decisions")
    for k in stages[6]:
        r = routes[votes[k]["access"]]
        assert (k in stages[7]) == r["allow"]
        assert not r.get("unverified") or k not in stages[7]
    prior = lookup("access")
    assert any(not prior.get(k, {}).get("allow") for k in stages[7])
    files = read_json(EVIDENCE / "files.json")
    assert "BPXO_J.xpt" in files and "BPXO_L.xpt" not in files
    available = read_json(RESULTS / "availability.json")
    assert {r["metric"] for r in available} == stages[9]
    linked = {}
    for m in available:
        assert {r["sex"] for r in m["by_sex"]} == {1, 2}
        for r in m["by_sex"]:
            assert r["available"] == (r["total"] > 0)
            assert (
                sum(r["waves"].values()) == r["development"] + r["audit"] + r["later"] == r["total"]
            )
            if r["available"]:
                linked[m["metric"], r["sex"]] = r
    # An older-only walk qualifies. A later-wave-only test cannot use that
    # sample to learn its direction. Information passes only forward.
    assert all((6860, i) in linked for i in (1, 2))
    assert linked[1100, 1]["later"] and not linked[1100, 1]["development"]
    assert (52, 1) not in linked and (52, 2) not in linked
    mortality = read_json(RESULTS.parent / "provenance/v2026-12-25.5/mortality.json")
    screened = read_json(RESULTS / "screening.json")
    # All linked estimates disaggregated at Step 2 must be in the current
    # study. They did not exist separately in the archived mortality screen.
    archive = read_json(RESULTS.parent / "provenance/estimator-aliases.json")
    separated = {r["metric"] for r in archive["former_aliases"] if r["decision"] == "retain"}
    extra = {k for k in linked if k[0] in separated}
    assert extra == {(k, s) for k in (1224, 1229, 1230, 7569) for s in (1, 2)}
    revised = read_json(RESULTS.parent / "research/results/screening.json")["tests"]
    assert {(r["metric"], r["sex"]) for r in revised if r["metric"] in separated} == extra
    assert not extra.intersection((t["metric"], t["sex"]) for t in screened["tests"])
    linked = {k: v for k, v in linked.items() if k not in extra}
    # Check the entire historical screen against its original enrollment.
    # The six wrist measurements no longer reach linkage in the active ledger.
    prior = read_json(RESULTS.parent / "provenance/sleep-screen.json")
    removed = {m["metric"] for m in prior["availability"]}
    assert removed == {71, 73, 75, 6480, 6481, 7066}
    assert removed.isdisjoint(stages[5])
    linked.update(
        ((m["metric"], r["sex"]), r)
        for m in prior["availability"]
        for r in m["by_sex"]
        if r["available"]
    )
    access = read_json(RESULTS.parent / "provenance/access-screen.json")
    linked.update(
        ((m["metric"], r["sex"]), r)
        for m in access["availability"]
        for r in m["by_sex"]
        if r["available"]
    )
    rules = expectations()
    assert not set(rules).intersection(r["metric"] for r in access["medicine"])
    rules.update((r["metric"], r) for r in access["medicine"])
    assert {k for k, _ in linked} == set(rules)
    assert len(mortality["tests"]) == len(screened["tests"]) == len(linked)
    assert {(x["metric"], x["sex"]) for x in screened["tests"]} == set(linked)
    for t, d in zip(mortality["tests"], screened["tests"], strict=True):
        assert all(d[k] == v for k, v in t.items())
        assert d["n"] == linked[t["metric"], t["sex"]]["development"]
        assert d["predicts"] == (d["q"] <= 0.05 and d["c"] is not None and d["c"] > 0.5)
        if d["p"] is None:
            assert not d["predicts"] and d["q"] == 1
        else:
            assert d["shape"] == "single-turn" and d["rank"] == d["variance_rank"] <= 10
            assert describe(d["curve"])["direction"] == d["direction"]
            assert d["pairs"] == sum(v["pairs"] for v in d["folds"]) <= d["training_pairs"]
            for r in (d, *d["folds"]):
                assert r["curve"]["penalty"] == PENALTIES[np.argmin(r["loss"])]
                diff = np.diff(r["curve"]["coefficients"])
                assert np.count_nonzero(np.diff(np.sign(diff[abs(diff) > 1e-11]))) <= 1
            k, nu = d["rank"], d["design_df"]
            statistic = (max(0.0, d["margin"]) / d["margin_se"]) ** 2 * (nu - k + 1) / (nu * k)
            assert f_dist.sf(statistic, k, nu - k + 1) == pytest.approx(d["p"])
        assert (d["pass"], d["medical_reason"]) == interpretation(t, rules[t["metric"]])
    for s in (1, 2):
        rows = [d for d in screened["tests"] if d["sex"] == s and "shared_test" not in d]
        shared = [d for d in screened["tests"] if d["sex"] == s and "shared_test" in d]
        assert [(d["metric"], d["shared_test"]) for d in shared] == [(6636, 31)]
        source = next(d for d in rows if d["metric"] == 31)
        for key in ("c", "lo", "hi", "p", "q", "n", "deaths", "pairs", "predicts"):
            assert shared[0][key] == source[key]
        for ratio, fat in zip(
            [source, *source["folds"]], [shared[0], *shared[0]["folds"]], strict=True
        ):
            values = np.linspace(0.15, 1.20, 231)
            adiposity = (64 if s == 1 else 76) - 20 / values
            np.testing.assert_allclose(
                curve_score(values, ratio), curve_score(adiposity, fat), rtol=0, atol=1e-12
            )
            raw = np.asarray([reading(u, fat["curve"]) for u in position(adiposity, fat["curve"])])
            np.testing.assert_allclose(
                raw, np.clip(adiposity, *fat["curve"]["support"]), rtol=0, atol=1e-11
            )
        q = false_discovery_control([1 if d["p"] is None else d["p"] for d in rows], method="bh")
        np.testing.assert_allclose(q, [d["q"] for d in rows])
    assert counts(screened["tests"], lambda d: d["pass"]) == screened["summary"]
    assert counts(mortality["tests"], lambda d: d["predicts"]) == mortality["summary"]


def test_original_frozen_scope_and_recommendation_evidence():
    docs = {r["doc"]: r for r in lines("documents")}
    check_documents(docs)
    assert len(docs) == 100
    assert [docs[k]["url"] for k in (98, 99, 100)] == [
        "https://bodyrecomposition.com/muscle-gain/the-baseline-diet",
        "https://bodyrecomposition.com/fat-loss/body-composition-recommendations",
        "https://bodyrecomposition.com/research/antioxidant-vitamin-d-supplements",
    ]
    for k in (98, 99, 100):
        with pytest.raises(ValueError):
            check_documents({**docs, k: {**docs[k], "scope": "Whole site"}})
    for k in [6, 26, 86, 97, 98, 99, 100]:
        other = {**docs, k: {**docs[k], "source": "Another edition"}}
        with pytest.raises(ValueError):
            check_documents(other)
    votes = lookup("recognition")
    _, stages, _ = replay()
    assert votes.keys() == stages[7]
    assert {k for k, r in votes.items() if r["allow"]} == stages[8]
    assert votes[39]["allow"] and votes[17]["match"] == "Established proxy"
    assert not votes[961]["allow"]
    assert 1055 in stages[6] - stages[7] and 1055 not in votes
    # A site-specific tape reading can implement the adult training advice.
    # Tracking a change in response to a dose or season stopped at progression.
    for k, doc, match in (
        (23, 99, "Measurement variant"),
        (24, 99, "Measurement variant"),
        (142, 98, "Established proxy"),
    ):
        assert votes[k]["allow"] and votes[k]["doc"] == doc and votes[k]["match"] == match
    assert 23 in stages[9] and 24 not in stages[9]
    assert 142 in stages[9]
    stopped = {7524, 7549, 7550, 7553}
    assert stopped <= stages[3] - stages[4]
    assert stopped.isdisjoint(votes)
    for k, doc, match in (
        (59, 13, "Established proxy"),
        (17, 17, "Established proxy"),
        (7191, 15, "Measurement variant"),
    ):
        assert votes[k]["allow"] and votes[k]["doc"] == doc and votes[k]["match"] == match
        assert (k in stages[9]) == (k == 17)
    assert votes[7074]["allow"] and votes[951]["allow"]
    for key in ("doc", "locator", "note", "target", "basis"):
        with pytest.raises(ValueError):
            check_use({**votes[17], key: ""}, docs)
    with pytest.raises(ValueError):
        check_use({**votes[961], "allow": True}, docs)


@pytest.mark.parametrize("side,sex", [("men", 1), ("women", 2)])
def test_search_and_evidence(side, sex):
    results = read_json(RESULTS / f"audit-{side}.json")
    path = read_json(RESULTS / f"path-primary-{side}.json")
    ids = panel_ids(read_json(RESULTS / "eligibility.json")["tests"], sex)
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
            r["absolute_error"]
            for r in read_json(RESULTS.parent / "provenance/v2026-12-25.5/supplement.json")[
                "enumeration"
            ][side]
        )
        < 1e-10
    )


def test_previous_comparison_matches_the_access_baseline():
    revision = read_json(RESULTS.parent / "provenance/sleep-comparison.json")
    assert (
        revision["revised_lock"]
        == read_json(RESULTS.parent / "provenance/readout-comparison.json")["prior_lock"]
    )
    assert (
        revision["prior_lock"] == "3b6ba7f26c79cabcb5ff5c65311cba97ecdf175b4096dc5145144dcb95d69a5a"
    )
    for side in ("men", "women"):
        row = revision[side]
        assert row["step_13"]["removed"] == row["full_panel"]["removed"] == [75]
        assert row["step_13"]["added"] == ([1454, 7085] if side == "women" else [])
        assert row["full_panel"]["added"] == ([7085] if side == "women" else [])


def test_access_revision_accounts_for_every_panel_and_paired_test():
    archive = RESULTS.parent / "provenance"
    revision = read_json(archive / "readout-comparison.json")
    later = read_json(archive / "reliability-comparison.json")
    current = read_json(archive / "repeatability-comparison.json")
    latest = read_json(archive / "shape-comparison.json")
    rms = read_json(archive / "rms-comparison.json")
    scale = read_json(archive / "scale-comparison.json")
    assert scale["prior_lock"] == rms["revised_lock"]
    assert rms["prior_lock"] == latest["revised_lock"]
    assert current["revised_lock"] == latest["prior_lock"]
    assert revision["revised_lock"] == later["prior_lock"]
    assert later["revised_lock"] == current["prior_lock"]
    history = read_json(archive / "access-screen.json")
    assert revision["prior"] == history["edition"]
    assert revision["screening"] == later["prior_screening"]
    removed = {r["metric"] for r in history["prior_ledger"]}
    assert sorted(removed) == revision["excluded_at_step_8"]
    assert revision["step_14"] == dict(before=41, after=39, removed=[1594, 6629], added=[])
    for side in ("men", "women"):
        row = revision[side]
        excluded = [1594, 6629] if side == "men" else [1222, 1594, 6629]
        assert row["step_13"]["removed"] == row["full_panel"]["removed"] == excluded
        assert not row["step_13"]["added"] and not row["full_panel"]["added"]
        cohort = row["training"]
        assert cohort["folds_changed"] == 0
        assert cohort["prior"] == cohort["revised"] == cohort["both"]
        assert row["primary"]["readings"]["added"] == (
            ["iron", "lymphocytes"] if side == "women" else []
        )
        assert row["primary"]["readings"]["removed"] == (
            ["fev1", "folate", "magnesium"] if side == "women" else []
        )
        for family in ("primary", "sensitivity", "common"):
            fit = read_json(RESULTS / f"path-{family}-{side}.json")
            assert removed.isdisjoint(fit["panels"]["full"]["ids"])
            assert {"fev6", "fef", "apoa1"}.isdisjoint(fit["panels"]["full"]["fields"])
            for label, name in (("terms", "ids"), ("readings", "fields")):
                actual = set(fit["panels"]["small"][name])
                # Walk all later revisions back to the access edition.
                for comparison in (scale, rms, latest, current, later):
                    transition = comparison[side][family][label]
                    assert transition["after"] == len(actual)
                    assert set(transition["added"]) <= actual
                    assert actual.isdisjoint(transition["removed"])
                    actual = actual - set(transition["added"]) | set(transition["removed"])
                    assert len(actual) == transition["before"]
                delta = row[family][label]
                assert delta["after"] == len(actual)
                assert actual.issuperset(delta["added"]) and actual.isdisjoint(delta["removed"])
                assert delta["before"] + len(delta["added"]) - len(delta["removed"]) == len(actual)
                if family == "common":
                    assert not delta["added"] and not delta["removed"]
        for split in ("audit", "later"):
            records = row[split]
            assert records["revised_only"] == records["prior_only"] == 0
            for key in ("same_people", "both_complete"):
                pair = records[key]
                if pair["pairs"]:
                    assert pair["difference"]["diff"] == pytest.approx(
                        pair["revised"] - pair["prior"]
                    )


def test_consequence_of_enforcing_repeatability():
    archive = RESULTS.parent / "provenance"
    change = read_json(archive / "reliability-comparison.json")
    assert change["prior"] == "v2026-12-27.7"
    current = read_json(archive / "repeatability-comparison.json")
    assert change["revised_lock"] == current["prior_lock"]
    assert change["revised_reference"] == current["prior_reference"]
    assert change["screening"] == current["prior_screening"]
    assert change["step_14"] == dict(before=34, after=34, removed=[], added=[])
    for side, failed in (("men", 13), ("women", 18)):
        row = change[side]
        assert row["step_13"]["added"] == [7569]
        assert row["step_13"]["removed"] == ([] if side == "men" else [1454, 7085])
        assert row["step_14"] == dict(before=31, after=31, removed=[], added=[])
        assert row["set_aside"] == ([] if side == "men" else [6636])
        assert len(row["prior_terms_failing_step_14"]) == failed
        assert 7 in row["prior_terms_failing_step_14"]
        assert 7 in row["primary"]["terms"]["removed"]
        assert "sbp" in row["primary"]["readings"]["removed"]
        assert row["training"]["folds_changed"] == 0
        assert not row["full_panel"]["added"]
        assert row["full_panel"]["after"] == current[side]["full_panel"]["before"]


def test_repeatability_null_comparison():
    from studies.variation import step14

    change = read_json(RESULTS.parent / "provenance/repeatability-comparison.json")
    latest = read_json(RESULTS.parent / "provenance/shape-comparison.json")
    assert change["prior"] == "v2026-12-27.8"
    assert change["prior_screening"] == change["screening"] == latest["prior_screening"]
    assert change["null_reduction"] == [0.5, 0.0]
    assert change["revised_lock"] == latest["prior_lock"]
    assert change["revised_reference"] == latest["prior_reference"]
    kept = step14.selected(step14.load())
    rms = read_json(RESULTS.parent / "provenance/rms-comparison.json")
    scale = read_json(RESULTS.parent / "provenance/scale-comparison.json")
    for delta in (scale["step_14"], rms["step_14"], latest["step_14"]):
        kept = (kept - set(delta["added"])) | set(delta["removed"])
    assert change["step_14"]["before"] == 34
    assert change["step_14"]["after"] == len(kept) == 81
    assert not change["step_14"]["removed"]
    assert len(change["step_14"]["added"]) == 47
    assert {7, 9, 958, 7077} <= set(change["step_14"]["added"]) <= kept
    for side, n in (("men", 74), ("women", 72)):
        row = change[side]
        assert row["step_13"]["added"] == row["step_13"]["removed"] == []
        assert row["step_14"]["before"] == 31 and row["step_14"]["after"] == n
        assert row["step_14"]["removed"] == []
        assert row["set_aside"] == ([] if side == "men" else [6636])
        assert not row["prior_terms_failing_step_14"]
        assert row["training"]["folds_changed"] == 0
        assert row["full_panel"]["after"] == latest[side]["full_panel"]["before"]
        for split in ("audit", "later"):
            q = row[split]["same_people"]
            assert q["difference"]["diff"] == pytest.approx(q["revised"] - q["prior"])


def test_shape_revision_and_paired_comparisons():
    from studies.variation import step14

    def reverse(after, delta):
        assert len(after) == delta["after"]
        assert after.issuperset(delta["added"]) and after.isdisjoint(delta["removed"])
        before = (after - set(delta["added"])) | set(delta["removed"])
        assert len(before) == delta["before"]
        return before

    study = RESULTS.parent
    change = read_json(study / "provenance/scale-comparison.json")
    rms = read_json(study / "provenance/rms-comparison.json")
    shape = read_json(study / "provenance/shape-comparison.json")
    repeat = step14.load()
    assert shape["prior"] == "v2026-12-27.9"
    assert change["prior"] == "v2026-12-28.2"
    assert rms["prior"] == "v2026-12-28.1"
    overall = rms["overall"]
    for key in ("prior", "prior_lock", "prior_reference", "prior_screening"):
        assert overall[key] == shape[key]
    for item in ("lock", "reference"):
        assert change["prior_" + item] == rms["revised_" + item]
        assert rms["prior_" + item] == shape["revised_" + item]
    assert rms["prior_screening"] == shape["screening"]
    assert change["prior_screening"] == rms["screening"]
    assert (
        change["screening"]
        == read_json(study / "research/release.json")["tag"]
        == repeat["screening"]
    )
    assert change["screening"] != change["prior_screening"]
    assert change["revised_lock"] == sha256(RESULTS / "lock.json")
    assert change["revised_reference"] == sha256(RESULTS / "years-lock.json")
    records = read_json(study / "research/results/screening.json")["tests"]
    tests = change["repeatability"]
    assert tests["null_reduction"] == repeat["target"] == 0.0
    joint = {r["metric"] for r in [*repeat["rows"], *repeat["auxiliary"]]}
    earlier = reverse(joint, tests["all_tests_including_inputs"])
    assert tests["shared_tests"] == len(joint & earlier)
    assert tests["shared_with_pairs"] == sum(
        "pooled" in r and r["metric"] in earlier for r in [*repeat["rows"], *repeat["auxiliary"]]
    )
    kept = step14.selected(repeat)
    prior = reverse(kept, change["step_14"])
    assert reverse(prior, rms["step_14"]) == prior
    before_shape = reverse(prior, shape["step_14"])
    assert len(before_shape) == 81 and len(prior) == 85
    assert prior - before_shape == {136, 165, 1235, 2719} and before_shape <= prior
    for sex, side, n12, n13, n14 in ((1, "men", 97, 90, 74), (2, "women", 95, 90, 72)):
        row = change[side]
        s12 = {r["metric"] for r in records if r["sex"] == sex and r["predicts"]}
        s13 = {r["metric"] for r in records if r["sex"] == sex and r["pass13"]}
        assert s13 <= s12
        assert row["step_12"]["removed"] == (
            [32, 133, 967, 6639, 7483] if sex == 1 else [1454, 7077, 7483]
        )
        assert row["step_12"]["added"] == ([] if sex == 1 else [690, 866, 6705])
        assert row["step_14"]["removed"] == ([32, 6639, 7483] if sex == 1 else [7077, 7483])
        assert row["step_14"]["added"] == ([] if sex == 1 else [93, 1230])
        assert row["primary"]["readings"]["removed"] == ([] if sex == 1 else ["urate"])
        assert row["primary"]["terms"]["removed"] == ([] if sex == 1 else [864])
        assert not row["primary"]["terms"]["added"] and not row["primary"]["readings"]["added"]
        at_shape = shape[side]
        same12 = reverse(s12, row["step_12"])
        shape13 = reverse(s13, row["step_13"])
        shape14 = reverse(s13 & kept, row["step_14"])
        rms_row = rms[side]
        assert reverse(same12, rms_row["step_12"]) == same12
        assert reverse(shape13, rms_row["step_13"]) == shape13
        assert reverse(shape14, rms_row["step_14"]) == shape14
        assert (len(same12), len(shape13), len(shape14)) == (
            (106, 96, 75) if sex == 1 else (106, 98, 79)
        )
        assert shape13 <= same12 and shape14 == shape13 & prior
        prev12 = reverse(same12, at_shape["step_12"])
        prev13 = reverse(shape13, at_shape["step_13"])
        prev14 = reverse(shape14, at_shape["step_14"])
        assert (len(prev12), len(prev13), len(prev14)) == (n12, n13, n14)
        assert prev13 <= prev12 and prev14 == prev13 & before_shape
        selected = at_shape["primary"]
        assert selected["readings"]["added"] == (
            ["total_protein"] if sex == 1 else ["creatinine", "lymphocytes"]
        )
        assert selected["readings"]["removed"] == ([] if sex == 1 else ["bun", "urate"])
        assert selected["terms"]["added"] == ([124] if sex == 1 else [109, 972, 7152])
        assert selected["terms"]["removed"] == ([] if sex == 1 else [110, 864])
        revised = rms_row["primary"]
        assert revised["readings"]["added"] == ([] if sex == 1 else ["bun", "urate"])
        assert revised["readings"]["removed"] == ([] if sex == 1 else ["creatinine", "lymphocytes"])
        assert revised["terms"]["added"] == ([] if sex == 1 else [110, 864])
        assert revised["terms"]["removed"] == ([] if sex == 1 else [109, 972, 7152])
        model = read_json(RESULTS / f"formula-primary-{side}.json")
        for key, now in (
            ("readings", set(model["fields"])),
            ("terms", {r["metric"] for r in model["terms"]}),
        ):
            current = reverse(now, row["primary"][key])
            earlier = reverse(current, revised[key])
            original = reverse(earlier, selected[key])
            if sex == 2:
                assert original == current
            else:
                assert earlier == current and original == current - (
                    {"total_protein"} if key == "readings" else {124}
                )
            assert reverse(current, overall[side]["primary"][key]) == original
        assert row["training"]["folds_changed"] == 0
        assert not at_shape["prior_terms_failing_step_14"]
        assert not row["prior_terms_failing_step_14"]
        panel = read_json(RESULTS / f"path-primary-{side}.json")["panels"]["full"]
        assert set(panel["ids"]) == (s13 & kept) - set(row["set_aside"])
        rms_panel = reverse(set(panel["ids"]), row["full_panel"])
        assert rms_panel == shape14 - set(rms_row["set_aside"])
        shape_panel = reverse(rms_panel, rms_row["full_panel"])
        assert shape_panel == shape14 - set(at_shape["set_aside"])
        assert reverse(shape_panel, at_shape["full_panel"]) <= prev14
        for split, audit in read_json(RESULTS / f"audit-{side}.json").items():
            compared = row[split]
            q = compared["same_people"]
            through = overall[side][split]["same_people"]
            old = rms_row[split]["same_people"]
            assert through["n"] == old["n"] and through["pairs"] == old["pairs"]
            assert through["prior"] == pytest.approx(at_shape[split]["same_people"]["prior"])
            assert through["revised"] == pytest.approx(old["revised"])
            assert through["difference"]["diff"] == pytest.approx(old["revised"] - through["prior"])
            assert q["n"] + compared["revised_only"] == audit["all"]["n"]
            assert q["pairs"] <= audit["all"]["pairs"]
            if compared["revised_only"] == 0:
                assert q["revised"] == pytest.approx(audit["all"]["estimates"]["small"]["c"])
            assert q["difference"]["diff"] == pytest.approx(q["revised"] - q["prior"])
            complete = compared["both_complete"]
            assert complete["n"] <= audit["measured"]["n"]
            if complete["pairs"]:
                assert complete["difference"]["diff"] == pytest.approx(
                    complete["revised"] - complete["prior"]
                )


def test_screening_applies_before_training_in_every_fold():
    from lwc import eligibility
    from lwc.train import COMMON
    from studies.variation import step14

    gate = eligibility.checked_gate()
    repeats = step14.load()
    readings = {r["metric"]: r for r in [*repeats["rows"], *repeats["auxiliary"]]}
    # Independent of the training selection and the publication's retained list.
    reliable = {
        k
        for k, r in readings.items()
        if r["q"] is not None and r["q"] <= 0.05 and r["pooled"]["reduction"] > 0
    }
    for sex, side in enumerate(("men", "women"), 1):
        step13 = {
            r["metric"]
            for r in read_json(eligibility.SCREEN)["tests"]
            if r["sex"] == sex and r["pass13"]
        }
        expected = {k for k in step13 & reliable if set(readings[k].get("inputs", [])) <= reliable}
        assert expected == {r["metric"] for r in gate["tests"] if r["pass"] and r["sex"] == sex}
        assert {7, 9, 958} <= expected
        assert (7077 in expected) == (sex == 1)
        women_only = {31, 32, 93, 1230, 6639}
        assert expected & women_only == (women_only if sex == 2 else set())
        assert 97 in reliable and not {111, 114, 115, 7235, 7483} & expected
        for family in ("primary", "common", "sensitivity"):
            path = read_json(RESULTS / f"path-{family}-{side}.json")
            ids = set(path["panels"]["full"]["ids"])
            assert ids == (expected - {6636}) & (COMMON if family == "common" else expected)
            for curve, row in zip(path["curve"], path["development_path"], strict=True):
                assert len(curve["folds"]) == 5
                for panel in [row, *curve["folds"]]:
                    assert set(panel["ids"]) <= ids
                    assert panel["fields"] == bill(panel["ids"])
                    assert not {"sodium", "bicarb", "calcium"} & set(panel["fields"])
                    for k in panel["ids"]:
                        assert set(readings[k].get("inputs", [])) <= reliable
            assert path["chosen_budget"] == next(
                r["budget"] for r in path["curve"] if r["retained"] >= 0.95
            )
        for family in ("primary", "shared", "common"):
            eq = read_json(RESULTS / f"formula-{family}-{side}.json")
            terms = [t["metric"] for t in eq["terms"]]
            assert set(terms) <= expected
            assert eq["fields"] == bill(terms)


def test_retained_list_with_right_count_but_wrong_inputs_cannot_train(monkeypatch, tmp_path):
    from lwc import eligibility
    from lwc.files import write_json

    copy = tmp_path / "step14.jsonl"
    copy.write_bytes(eligibility.REPEATS.read_bytes())
    survivors = read_json(eligibility.REPEATS.with_name("retained-14.json"))
    assert 111 not in survivors["retained"]
    survivors["retained"][0] = 111
    write_json(tmp_path / "retained-14.json", survivors)
    monkeypatch.setattr(eligibility, "REPEATS", copy)
    with pytest.raises(ValueError, match="Published Step 14"):
        eligibility.checked_gate()


def test_rejected_reading_in_an_unselected_fold_blocks_release():
    from lwc import eligibility

    path = read_json(RESULTS / "path-primary-men.json")
    fold = path["curve"][0]["folds"][0]
    fold.update(ids=[111], fields=["sodium"])
    with pytest.raises(ValueError, match="unscreened term"):
        eligibility.verify_search(path, path["panels"]["full"]["ids"])


def test_no_skipped_or_mislabeled_search_budgets():
    from lwc import eligibility

    path = read_json(RESULTS / "path-primary-men.json")
    expected = path["panels"]["full"]["ids"]
    path["curve"][0]["folds"][0]["budget"] = 2
    with pytest.raises(ValueError, match="measurement budget"):
        eligibility.verify_search(path, expected)
    del path["curve"][0], path["development_path"][0]
    with pytest.raises(ValueError, match="Incomplete measurement budgets"):
        eligibility.verify_search(path, expected)


def test_step_13_only_or_tampered_eligibility_cannot_train(monkeypatch, tmp_path):
    from lwc import eligibility
    from lwc.files import write_json

    saved = read_json(RESULTS / "eligibility.json")
    monkeypatch.setattr(eligibility, "RESULTS", tmp_path)
    write_json(
        tmp_path / "eligibility.json", {k: v for k, v in saved.items() if k != "repeatability"}
    )
    with pytest.raises(ValueError, match="Step 14"):
        eligibility.checked_gate()
    for k in (111, 7235):
        row = next(r for r in saved["tests"] if r["metric"] == k and r["pass13"])
        assert not row["pass"]
        row["pass"] = True
        write_json(tmp_path / "eligibility.json", saved)
        with pytest.raises(ValueError, match="Step 13 and 14"):
            eligibility.checked_gate()
        row["pass"] = False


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
        "personal_history",
        "progression",
        "behavior",
        "change",
        "access",
        "recognition",
        "review",
        "data",
        "mortality",
        "consistency",
    )
    assert tuple(summary["criteria"]) == CRITERIA[:10]
    for i in range(2, 10):
        assert evidence[i].keys() == stages[i - 1]
        assert {k for k, row in evidence[i].items() if row["allow"]} == stages[i]
    # Age-prescribed bike load, pack-years, weight change, daily steps, stature, gum attachment loss, cell ratio,
    # Cooper conversion. Each has a different first reason for exclusion.
    for i, k in enumerate((654, 7044, 7522, 67, 26, 1771, 6669, 6693), 2):
        assert k in stages[i - 1] - stages[i]
    # Each recommended-use decision belongs to an accessible measurement.
    assert 26 not in lookup("recognition") and 26 not in evidence[8]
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

    old = read_json(ROOT / "provenance" / "edition-comparison.json")["baseline"]
    screen = read_json(RESULTS / "screen.json")
    gained = set(screen["ids"]) - set(old["reviewed"])
    links = lookup("linkage")
    assert gained and all(links[k]["search"] and links[k]["detail"] for k in gained)
    tests = read_json(RESULTS / "screening.json")["tests"]
    revised = read_json(ROOT / "research/results/screening.json")["tests"]
    avail = read_json(RESULTS / "availability.json")
    assert {
        (r["metric"], r["sex"])
        for m in avail
        if m["metric"] in gained
        for r in m["by_sex"]
        if r["available"]
    } == {(t["metric"], t["sex"]) for t in revised if t["metric"] in gained}
    # Compare the historical change with its original screen only.
    for i, side in enumerate(("men", "women"), 1):
        earlier = set(old["finalists"][side])
        current = {t["metric"] for t in tests if t["sex"] == i and t["pass"]}
        assert current - earlier and earlier - current
        assert 64 not in current and 884 not in current
        assert {9, 82, 7482} <= current - earlier
        assert 117 in earlier - current
