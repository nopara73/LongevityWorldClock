"""Evidence for joint eligibility must survive both future data additions and data-free CI."""

import numpy as np
import pandas as pd
import pytest

from lwc import splits
from lwc.files import EVIDENCE, RESULTS, read_json
from lwc.inputs import REPLACED, panel_ids
from lwc.participation import survey_rows, verify_entry
from lwc.rank import pairs
from lwc.reference_checks import measured_subset


def synthetic():
    f = pd.DataFrame(
        [
            (source, sex, 63, time, death, 2.0, 1, k)
            for source in ("III", "Extra-2023", "I", "J", "Age-only")
            for sex in (1, 2)
            for k in range(64)
            for time, death in [(18, 1), (24, 0)]
        ],
        columns=["wave", "sex", "age", "months", "dead", "weight", "stratum", "psu"],
    )
    f.index = f.wave + ":" + f.index.astype(str)
    f.loc[f.wave == "Age-only", ["months", "dead"]] = np.nan
    x = pd.DataFrame({7: 100 + f.psu, 135: (10 + f.psu).where(f.wave == "Extra-2023")})
    return f, x, x.notna().astype(float)


@pytest.mark.parametrize("sex", [1, 2])
def test_unseen_source_and_exclusive_marker(monkeypatch, sex):
    f, values, weights = synthetic()
    monkeypatch.setattr(splits, "load", lambda: (f, values, weights))
    records, x, _ = splits.sample(sex=sex, joint=True)
    assert set(records.wave) == {"III", "Extra-2023"}
    assert set(records.sex) == {sex}
    assert set(x[135].dropna().index) == set(records.index[records.wave == "Extra-2023"])
    assert set(splits.sample("later", sex, True)[0].wave) == {"I", "J"}
    assert "Age-only" in set(splits.sample("development", sex)[0].wave)
    audit = splits.sample("audit", sex, True)[0]
    assert set(audit.wave) == {"III", "Extra-2023"}
    assert set(records.index).isdisjoint(audit.index)
    tests = [dict(metric=k, sex=sex, **{"pass": True}) for k in (7, 135)]
    verify_entry(f, values, records, [7, 135], tests, sex)
    with pytest.raises(ValueError, match="dropped"):
        verify_entry(f, values, records[records.wave == "III"], [7, 135], tests, sex)
    with pytest.raises(ValueError, match="unaccounted"):
        verify_entry(f, values, records, [7], tests, sex)
    with pytest.raises(ValueError, match="endpoint"):
        verify_entry(f, values, records.assign(months=14), [7, 135], tests, sex)
    with pytest.raises(ValueError, match="support"):
        verify_entry(
            f,
            values.reindex(columns=[7, 999]).rename(columns={999: 135}),
            records,
            [7, 135],
            tests,
            sex,
        )
    with pytest.raises(ValueError, match="keys"):
        verify_entry(f, values.iloc[::-1], records, [7, 135], tests, sex)
    # Identical ages on two continents must not produce cross-continent pairs.
    p = pairs(records)
    assert len(p.w) == sum(
        int(g.dead.sum() * (1 - g.dead).sum()) for _, g in records.groupby("wave")
    )
    assert np.array_equal(records.wave.to_numpy()[p.earlier], records.wave.to_numpy()[p.later])
    rows, _, _, _ = survey_rows(
        records,
        x,
        splits.partition(records),
        [7, 135],
        [7, 135],
        "development",
        {"III": "X", "Extra-2023": "Y"},
    )
    assert rows["III"]["complete"] == 0
    assert rows["Extra-2023"]["complete"] == sum(records.wave == "Extra-2023")


@pytest.mark.parametrize("dead,time", [(0, np.nan), (np.nan, 120), (2, 4), (0, -1), (1, np.inf)])
def test_incomplete_or_invalid_endpoints_fail(dead, time):
    with pytest.raises(ValueError, match="vital status"):
        splits.mortality_records(pd.DataFrame({"dead": [dead], "months": [time]}))


def test_new_finalist_cannot_silently_disappear():
    with pytest.raises(KeyError):
        panel_ids([{"metric": 999999, "sex": 2, "pass": True}], 2)
    # A representative that failed in this sex cannot replace a finalist.
    # Only when both qualify do we collapse the monotone transformation.
    for secondary, (primary, _) in REPLACED.items():
        marker = {"metric": secondary, "sex": 1, "pass": True}
        other = {"metric": primary, "sex": 1, "pass": True}
        assert panel_ids([marker], 1) == [secondary]
        assert panel_ids([marker, {**other, "pass": False}], 1) == [secondary]
        assert panel_ids([marker, dict(other, sex=2)], 1) == [secondary]
        assert panel_ids([marker, other], 1) == [primary]


def test_observable_subset_is_selected_on_joint_records():
    x = pd.DataFrame({7: [120, 130, 140], 135: [9, np.nan, np.nan], 958: [np.nan, 80, 130]})
    assert measured_subset([7, 135, 958], x) == [7, 958]
    x.loc[0, 958] = 110
    assert measured_subset([7, 135, 958], x) == [7, 135, 958]


@pytest.mark.parametrize("sex,side", [(1, "men"), (2, "women")])
def test_distributed_source_and_overlap_ledger(sex, side):
    def result(name):
        return read_json(RESULTS / (name + ".json"))

    trace = result("participation")[side]
    samples = trace["sources"]
    info = read_json(EVIDENCE / "cohort_notes.json")
    studies = [w for study in info["sources"] for w in study["waves"]]
    assert len(studies) == len(set(studies))
    coverage = {k["wave"]: k for k in result("coverage")["waves"] if k["sex"] == sex}
    assert set(coverage) == set(studies)
    eligible = {k for k, rec in coverage.items() if rec["linked"]}
    training = set(samples["development"])
    assert training | set(samples["audit"]) == eligible - set(splits.LATER)
    assert training - set(info["previous_fit"]) >= {
        "I-1971",
        "II-1976",
        "CRELES-2005",
        "CRELES-2010",
        "Hidaka-1993",
        "Nomura-2014",
    }
    assert set(samples["later"]) == set(splits.LATER)
    path = result("path-primary-" + side)
    checks = result("audit-" + side)
    for k, t in coverage.items():
        assert t["linked"] == sum(g.get(k, {}).get("linked", 0) for g in samples.values())
    for label, rows in samples.items():
        for v in rows.values():
            assert 0 <= v["complete"] <= v["n"] <= v["linked"]
            assert bool(v["pairs"]) == bool(v["share"])
            assert (v["estimated"] is None) == (not v["n"])
        assert sum(row["share"] for row in rows.values()) == pytest.approx(1)
        target = path["train"] if label == "development" else checks[label]["all"]
        for name in ("n", "pairs", "deaths"):
            assert sum(v[name] for v in rows.values()) == target[name]
        if label != "development":
            assert sum(v["complete"] for v in rows.values()) == checks[label]["measured"]["n"]
            balanced = trace["balanced"][label]
            assert sum(v["pairs"] for v in balanced["countries"].values()) == target["pairs"]
            for model, v in balanced["overall"].items():
                c = {
                    name: rec["estimates"][model]["c"]
                    for name, rec in balanced["countries"].items()
                }
                assert v["original"] == pytest.approx(
                    sum(c[name] * share for name, share in balanced["shares"].items())
                )
                assert v["original"] == pytest.approx(target["estimates"][model]["c"])
                assert v["equal"] == pytest.approx(np.mean(list(c.values())))
    for label in ("audit", "later"):
        r = result("reference")[side]["all_pairs"][label]
        target = checks[label]["all"]
        assert (r["n"], r["pairs"]) == (target["n"], target["pairs"])
        assert r["changed"] == r["resolved_ties"] == 0
        assert r["max_resolved_gap"] == 0
        assert r["rounded_ties"] == r["display_changed"]
        assert r["score_c"] == pytest.approx(target["estimates"]["small"]["c"], abs=1e-12)
        assert r["years_c"] == pytest.approx(r["score_c"], abs=1e-12)
        assert 0 <= r["display_changed"] <= r["pairs"]
    markers = trace["candidates"]
    from lwc.eligibility import SCREEN

    active = read_json(SCREEN)["tests"]
    from studies.variation import step14

    eligible = {q["metric"] for q in active if q["pass13"] and q["sex"] == sex}
    passed = eligible & step14.selected(step14.load())
    assert {7, 53, 958} <= passed and {111, 114, 115, 7235} <= eligible - passed
    gate = read_json(RESULTS / "eligibility.json")
    overlap = next(g for g in gate["overlap"] if g["sex"] == sex)
    assert trace["separate"] == overlap["unpaired"] == []
    assert {q["metric"] for q in gate["tests"] if q["sex"] == sex and q["pass"]} == passed
    assert 7569 in passed
    assert "1454" not in markers
    assert {"7084", "7085"} <= markers.keys()
    assert ("165" in markers) == (sex == 1)
    for k in ("136", "1235", "2719"):
        assert (k in markers) == (sex == 2)
    for family in ("primary", "common", "sensitivity"):
        panel = result(f"path-{family}-{side}")["panels"]["full"]
        assert {71, 73, 75, 6480, 6481, 7066, 7285}.isdisjoint(panel["ids"])
        assert {"sleep", "waso", "sri", "duration_sd", "onset_sd", "midpoint_sd"}.isdisjoint(
            panel["fields"]
        )
    # Both repeatable readings in this cohort now contribute to each full panel.
    utano = samples["development"]["Utano-PD"]
    assert utano["n"] > 0 and set(utano["terms"]) == {"123", "1125"}
    assert all(samples["development"][wave]["n"] > 0 for wave in ("CRELES-2005", "Nomura-2014"))
    assert ("20" in markers) == (sex == 2)
    if sex == 2:
        assert {"CRELES-2005", "CRELES-2010", "Nomura-2014"} <= set(markers["20"]["sources"])
    clinical = next(r for r in active if r["metric"] == 884 and r["sex"] == sex)
    assert not clinical["predicts"]
    assert "884" not in markers
    collapsed = {k for k in passed if k in REPLACED and REPLACED[k][0] in passed}
    assert (
        {int(i) for i in markers}
        == set(path["panels"]["full"]["ids"])
        == passed - collapsed - set(trace["separate"])
    )
    assert "6645" not in markers and ("6603" in markers) == (sex == 2)
    assert {int(i) for i in trace["represented"]} == collapsed
    for v in trace["represented"].values():
        assert str(v[0]) in markers and v[1]
    for k, v in markers.items():
        assert v["n"] == sum(v["sources"].values())
        assert v["in_formula"] == (int(k) in path["panels"]["small"]["ids"])
        assert v["bridges"] and v["pairs"] > 0
        assert min(v["folds"]) > 0 and sum(v["folds"]) == 4 * v["n"]
        assert v["sources"] == {
            code: m["terms"][k] for code, m in samples["development"].items() if k in m["terms"]
        }
        for j, n in v["bridges"].items():
            assert markers[j]["bridges"][k] == n <= min(v["n"], markers[j]["n"])
    assert {"135", "111", "114", "115"}.isdisjoint(markers)
    assert {"7", "123", "1125"} <= markers.keys()
    assert "28" in markers["53"]["bridges"] and "28" in markers["29"]["bridges"]
    assert "29" not in markers["53"]["bridges"]
    assert not any(trace["direct"]["omitted"].count(k) > 1 for k in trace["direct"]["omitted"])
    if not trace["direct"]["omitted"] and checks["audit"]["measured"]["pairs"]:
        assert trace["direct"]["results"]["estimates"]["observed_sum"]["c"] == pytest.approx(
            checks["audit"]["measured"]["estimates"]["small"]["c"]
        )
    elif trace["direct"]["omitted"]:
        assert set(trace["direct"]["omitted"]) < set(path["panels"]["small"]["ids"])
        assert trace["direct"]["results"]["n"] >= checks["audit"]["measured"]["n"]


@pytest.mark.parametrize("side", ["men", "women"])
def test_country_refit_freezes_the_comparison_and_counts_real_measurements(side):
    trace = read_json(RESULTS / "participation.json")[side]
    check = trace["refit_us"]
    assert not check["unsupported"]
    us = {
        wave: sample
        for wave, sample in trace["sources"]["development"].items()
        if sample["country"] == "United States" and sample["n"]
    }
    assert set(check["samples"]) == set(us)
    # A study measuring only a non-finalist contributes no joint records.
    unavailable = {
        int(k) for k, col in trace["candidates"].items() if not set(col["sources"]) & set(us)
    }
    assert set(check["omitted"]) == unavailable
    assert trace["sources"]["development"]["Houston-ADMDC"]["n"] == 0
    assert not any(trace["candidates"][str(k)]["in_formula"] for k in check["omitted"])
    for key in ("n", "deaths", "pairs"):
        assert check["training"][key] == sum(r[key] for r in us.values())
    audit = read_json(RESULTS / f"audit-{side}.json")["audit"]
    same = check["tests"]
    for group, ref in {
        "pooled": audit["all"],
        "complete": audit["measured"],
        **trace["balanced"]["audit"]["countries"],
    }.items():
        row = same[group]
        for key in ("n", "deaths", "pairs"):
            assert row[key] <= ref[key]
            if key in {"n", "pairs"} and (not check["omitted"] or group == "complete"):
                assert row[key] == ref[key]
        if not row["pairs"]:
            assert not row["estimates"]
            continue
        c = row["estimates"]
        if row["pairs"] == ref["pairs"]:
            assert c["all"]["c"] == pytest.approx(ref["estimates"]["small"]["c"])
        assert row["no_selected_term"] <= row["n"]
        for contrast, delta in row["deltas"].items():
            left, right = contrast.split("-")
            assert delta["diff"] == pytest.approx(c[left]["c"] - c[right]["c"])
        if not check["omitted"]:
            assert c["same"]["c"] == pytest.approx(c["all"]["c"])
    if not check["omitted"]:
        assert same["pooled"]["no_selected_term"] == audit["coverage"]["small"]["unmeasured"]
    if same["complete"]["n"]:
        assert same["complete"]["estimated"] == 0
    assert us
    assert (
        sum(r["n"] for k, r in same.items() if k not in {"pooled", "complete"})
        == same["pooled"]["n"]
    )


def test_cuff_protocol_and_subsample_weight_separation():
    from lwc.measure import cuff_readings, design_weight

    records = pd.DataFrame({"weight": [2.0, 3.0, 4.0], "SSTST_WTSSTS2Y": [0.0, 7.0, 9.0]})
    for prefix in ("BPXOSY", "BPXODI", "BPXOPLS"):
        records[prefix + "1"] = [90.0, 0.0, 70.0]
        records[prefix + "2"] = [100.0, 90.0, np.nan]
        records[prefix + "3"] = [np.nan, 80.0, np.nan]
    distinct = {}
    cuff_readings(records, distinct.__setitem__)
    assert set(distinct) == {742, 556, 687}
    for k in distinct:
        np.testing.assert_allclose(distinct[k], [95, 85, np.nan], equal_nan=True)
        np.testing.assert_allclose(design_weight(records, "J", k), [2, 3, 4])
    cuff_readings(records, distinct.__setitem__, primary=True)
    np.testing.assert_allclose(distinct[528], [90, np.nan, 70], equal_nan=True)
    np.testing.assert_allclose(distinct[529], [100, 90, np.nan], equal_nan=True)
    np.testing.assert_allclose(design_weight(records, "J", 1100), [0, 7, 9])


def test_ldl_uses_lookup_only_for_valid_paired_inputs(monkeypatch):
    from lwc import assays

    def unavailable():
        raise AssertionError("No eligible examination requires a lookup")

    monkeypatch.setattr(assays, "_martin_factors", unavailable)
    h = pd.Series([np.nan, 110.0, 95.0, -1.0], index=[4, 2, 1, 5])
    t = pd.Series([180.0, 400.0, np.nan, 210.0], index=h.index)
    empty = assays.martin_ldl(h, t)
    assert empty.isna().all() and empty.index.equals(h.index)
    with pytest.raises(ValueError):
        assays.martin_ldl(h, t.sort_index())
    monkeypatch.setattr(
        assays,
        "_martin_factors",
        lambda: (np.array([52.0]), np.array([150.0]), np.array([[5.0, 6.0], [4.0, 3.0]])),
    )
    assert assays.martin_ldl(pd.Series([106.0, 181.0]), pd.Series([50.0, 60.0])).tolist() == [
        96.0,
        161.0,
    ]


def test_new_derivations_keep_participants_and_missingness():
    from lwc.measure import common, measure

    d = pd.DataFrame(
        {
            "wave": "Example",
            "age": 50,
            "sex": 1,
            "stratum": 1,
            "psu": 1,
            "weight": 1.0,
            "months": 100.0,
            "dead": 0,
            "v111": [140.0, 142.0, 139.0, 135.0],
            "v113": [101.0, np.nan, 104.0, 100.0],
            "v114": [26.0, 23.0, np.nan, 25.0],
        }
    )
    _, x, _, _ = measure(d, {779})
    np.testing.assert_allclose(x[779], [13, np.nan, np.nan, 10], equal_nan=True)
    empty = pd.Series(np.nan, index=d.index)
    y = {}
    common(
        d,
        y.__setitem__,
        lambda k: y.get(k, empty),
        empty,
        empty,
        empty,
        empty,
        empty,
        pd.Series([12.0, 12.0, 10.0, 6.0]),
        empty,
        pd.Series([90.0, 63.0, 61.0, 100.0]),
        pd.Series([9.0, 5.0, 3.0, 8.0]),
        empty,
    )
    # The standard expression has a singularity at 3.5 mmol/L. Exclude values
    # at or below it and do not use insulin from a non-fasting participant.
    np.testing.assert_allclose(y[6644], [120.0, np.nan, np.nan, np.nan], equal_nan=True)


def test_cluster_and_turn_sensitivity_keep_the_same_family():
    baseline = read_json(RESULTS / "screening.json")["tests"]
    report = read_json(RESULTS.parent / "provenance/v2026-12-25.5/robustness.json")
    assert "Houston-ADMDC" in report["omitted"] and "A" not in report["omitted"]
    for key in ("community", "strict_turns"):
        other = report[key]["tests"]
        assert len(other) == len(baseline)
        for orig, row in zip(baseline, other, strict=True):
            assert (orig["metric"], orig["sex"]) == (row["metric"], row["sex"])
            assert row["changed"] == (orig["pass"] != row["kept"])
            assert 0 <= row["q"] <= 1
            if key == "community":
                assert row["n"] <= orig["n"]
            else:
                assert orig["n"] == row["n"] and row["q"] == orig["q"]
                assert orig["pass"] or not row["kept"]
    assert set(report["transfer"]) == {"Mayo-PBC"}
    assert report["transfer"]["Mayo-PBC"]["checks"]
