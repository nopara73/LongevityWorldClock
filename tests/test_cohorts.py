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
    with pytest.raises(ValueError, match="primary"):
        panel_ids([{"metric": 528, "sex": 1, "pass": True}], 1)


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
    assert training == set(samples["audit"]) == eligible - set(splits.LATER)
    assert training - set(info["previous_fit"]) == {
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
        assert all(v["n"] and v["pairs"] for v in rows.values())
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
        assert r["changed"] == 0
        assert r["years_c"] == r["score_c"] == pytest.approx(target["estimates"]["small"]["c"])
        assert 0 <= r["display_changed"] <= r["pairs"]
    markers = trace["candidates"]
    passed = {q["metric"] for q in result("screening")["tests"] if q["pass"] and q["sex"] == sex}
    assert {int(i) for i in markers} == set(path["panels"]["full"]["ids"]) == passed - set(REPLACED)
    assert {int(i) for i in trace["represented"]} == passed & set(REPLACED)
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
    assert set(trace["changes"]) == ({"135"} if sex == 1 else {"135", "911"})
    assert set(markers["135"]["sources"]) == {"I-1971"}
    if sex == 2:
        assert set(markers["135"]["bridges"]) == {"7", "123"}
        assert set(markers["911"]["sources"]) == {"CRELES-2005", "CRELES-2010"}
        assert trace["direct"]["omitted"] == [135, 2125]
        assert trace["direct"]["results"]["pairs"] == 2614
        assert markers["135"]["in_formula"]
    else:
        assert not trace["direct"]["omitted"]
        assert trace["direct"]["results"]["estimates"]["observed_sum"]["c"] == pytest.approx(
            checks["audit"]["measured"]["estimates"]["small"]["c"]
        )


@pytest.mark.parametrize("side", ["men", "women"])
def test_country_refit_freezes_the_comparison_and_counts_real_measurements(side):
    trace = read_json(RESULTS / "participation.json")[side]
    check = trace["refit_us"]
    assert not check["unsupported"]
    us = {
        wave: sample
        for wave, sample in trace["sources"]["development"].items()
        if sample["country"] == "United States"
    }
    assert set(check["samples"]) == set(us)
    assert set(check["omitted"]) == {
        int(k) for k, col in trace["candidates"].items() if not set(col["sources"]) & set(us)
    }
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
            assert row[key] == ref[key]
        if not row["pairs"]:
            assert not row["estimates"]
            continue
        c = row["estimates"]
        assert c["all"]["c"] == pytest.approx(ref["estimates"]["small"]["c"])
        assert row["no_selected_term"] <= row["n"]
        for contrast, delta in row["deltas"].items():
            left, right = contrast.split("-")
            assert delta["diff"] == pytest.approx(c[left]["c"] - c[right]["c"])
        if not check["omitted"] or group != "Costa Rica" and group != "pooled":
            assert c["same"]["c"] == pytest.approx(c["all"]["c"])
    assert same["pooled"]["no_selected_term"] == audit["coverage"]["small"]["unmeasured"]
    if side == "men":
        assert same["complete"]["estimated"] == 0
        # HbA1c now enters the male score and is the only measured term in Hidaka.
        assert us and trace["candidates"]["87"]["in_formula"]
        assert same["Japan"]["no_selected_term"] == 0
    else:
        assert not trace["candidates"]["87"]["in_formula"]
        assert same["Japan"]["no_selected_term"] == trace["sources"]["audit"]["Hidaka-1993"]["n"]


def test_cuff_protocol_age_distribution_and_weight_separation():
    from lwc.cohorts import AGE_ONLY
    from lwc.measure import cuff_readings, measure

    records = pd.DataFrame(
        {
            "wave": AGE_ONLY,
            "age": [25, 37, 60],
            "sex": [2, 2, 1],
            "psu": [1, 1, 2],
            "weight": [2.0, 3.0, 4.0],
            "stratum": 1,
            "WTPH2YR": [0.0, 7.0, 9.0],
            "v1097": [2.0, 3.0, 4.0],
            "months": np.nan,
            "dead": np.nan,
        }
    )
    for prefix in ("BPXOSY", "BPXODI", "BPXOPLS"):
        records[prefix + "1"] = [90.0, 0.0, 70.0]
        records[prefix + "2"] = [100.0, 90.0, np.nan]
        records[prefix + "3"] = [np.nan, 80.0, np.nan]
    distinct = {}
    cuff_readings(records, distinct.__setitem__)
    assert set(distinct) == {742, 556, 687}
    frame, x, w, _ = measure(records, {7, 8, 528, 529, 556, 687, 742, 1097})
    for k in (7, 8, 742, 556, 687):
        np.testing.assert_allclose(x[k], [95, 85, np.nan], equal_nan=True)
        np.testing.assert_allclose(w[k], [2, 3, np.nan], equal_nan=True)
    np.testing.assert_allclose(x[1097], [np.nan, 3, 4], equal_nan=True)
    np.testing.assert_allclose(w[1097], [np.nan, 7, 9], equal_nan=True)
    np.testing.assert_allclose(x[528], [90, np.nan, 70], equal_nan=True)
    np.testing.assert_allclose(x[529], [100, 90, np.nan], equal_nan=True)
    assert frame[["months", "dead"]].isna().all().all()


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


def test_profile_checks_report_only_aggregate_changes():
    checks = read_json(RESULTS / "supplement.json")["profile_sensitivity"]
    assert {(r["metric"], r["sex"]) for r in checks} == {
        (k, s) for k in [678, 682, 779, 6644] for s in [1, 2]
    }
    for row in checks:
        assert row["max_delta"] >= 0 and row["end"] > row["start"]
        assert 0 < row["removed"] <= 2 * np.ceil(row["n"] * 0.001)
        assert row["limits"][0] < row["limits"][1]
