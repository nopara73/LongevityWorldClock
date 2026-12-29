"""Regression checks for the pooled prediction rule, including its two grip sources."""

import csv
import json
from copy import deepcopy
from zipfile import ZipFile

import numpy as np
import pandas as pd
import pytest
from scipy.stats import t

from studies.variation import check_step14 as audit
from studies.variation import grip
from studies.variation import prediction_report as report
from studies.variation import step14 as step


def test_second_visit_uses_the_same_forty_reaction_trials_as_the_first():
    from lwc.measure import reaction_time
    from studies.variation.pairs import SRTT

    # At the two cutoffs the trial is invalid. The second person is one
    # valid response short. The practice trials cannot affect either.
    trials = pd.DataFrame(
        {f"CNRRT{i:02d}": [200 if i <= 30 else 50, 200 if i < 30 else 750] for i in range(1, 51)}
    )
    trials["CNRMENRT"] = 200.0
    trials["CNRSDRT"] = 0.0
    assert set(SRTT) == {"CNRMENRT", "CNRSDRT"} | {f"CNRRT{i}" for i in range(11, 51)}
    mean, spread = reaction_time(trials[list(SRTT)].rename(columns=SRTT))
    assert mean[0] == 200 and spread[0] == 0
    assert pd.isna(mean[1]) and pd.isna(spread[1])
    assert "usual pace" in step.gap(911) and "five-minute" in step.gap(13)


def test_ratio_of_errors_and_paired_margin():
    # One perfectly predicted baseline stays in the comparison. The ratio
    # of errors is defined even though its per-person counterpart is not.
    a = np.array([9, 12, 10, 15, 18, 25, 29], float)
    b = np.array([10, 11, 13, 15, 17, 25, 30], float)
    out = step.compare(a, b, 10)
    base = np.abs(b - 10)
    own = np.abs(b - a)
    assert out["n"] == 7
    assert out["reduction"] == pytest.approx(1 - own.sum() / base.sum())
    assert out["population_mae"] == pytest.approx(base.mean())
    assert out["personal_mae"] == pytest.approx(own.mean())
    diff = base - own
    statistic = diff.mean() * np.sqrt(7) / diff.std(ddof=1)
    assert step.TARGET == 0
    assert out["mean_margin"] == pytest.approx(base.mean() - own.mean())
    assert out["statistic"] == pytest.approx(statistic)
    assert out["p"] == pytest.approx(t.sf(statistic, 6))
    assert out["p"] < 0.05
    audit.check_fields(audit.reference(list(zip(base, own, strict=True))), out)
    scaled = step.compare(3 * a + 100, 3 * b + 100, 130)
    assert scaled["p"] == pytest.approx(out["p"])
    assert scaled["reduction"] == pytest.approx(out["reduction"])
    assert scaled["personal_mae"] == pytest.approx(3 * out["personal_mae"])
    # A nonlinear, order-preserving change of scale can alter this statistic.
    assert step.compare(a**2, b**2, 100)["reduction"] != pytest.approx(out["reduction"])


def test_zero_improvement_negative_and_undefined_evidence():
    # Errors of 1, 2, 3 against median errors of 2 each give a tie.
    r = step.compare([1, 4, 5], [2, 2, 2], 0)
    assert r["reduction"] == 0 and r["p"] == pytest.approx(0.5)
    assert step.decision(r, 0.01) == "below"
    assert step.decision(dict(reduction=0.000001), 0.05) == "retain"
    assert step.decision(dict(reduction=0.75), 0.051) == "insufficient"
    # A small, consistent improvement counts. Equal errors are the null.
    small = step.compare([1, 2] * 15, [100] * 30, 0)
    assert small["reduction"] == pytest.approx(0.015)
    assert step.decision(small, small["p"]) == "retain"
    assert step.compare([10, 20, 35], [1, 1, 2], 0)["reduction"] < 0
    assert step.compare([], [], 0) is None
    for a, b in [([1], [2]), ([1, 2], [0, 0]), ([1, 1], [1, 1])]:
        result = step.compare(a, b, 0)
        assert result["p"] is None
        assert step.decision(result, None) == "untested"
    for a, b in [([1], [1, 2]), ([np.nan, 2], [3, 4]), ([1, 2], [3, np.inf])]:
        with pytest.raises(ValueError):
            step.compare(a, b, 0)


def test_median_precedes_matching_and_does_not_change_by_period():
    initial = pd.Series([2, 7, 18, 26, 80, 90, 100, 120, np.nan])
    second = pd.Series({4: 77, 2: 19, 1: 6, 3: 25, 0: 0, 8: 15, 100: 300})
    days = pd.Series({0: 8, 1: 14, 2: 16, 3: 18, 4: 40})
    r = step.nhanes(initial, second, days, 16)
    assert r["median"] == 53 and r["reference_n"] == 8 and r["other_median"] == 100
    assert r["pooled"]["n"] == 5 and r["early"]["n"] == 3 and r["late"]["n"] == 2
    assert r["pooled"]["personal_mae"] == pytest.approx(8 / 5)
    assert r["early"]["population_mae"] == pytest.approx((53 + 47 + 34) / 3)
    assert r["late"]["population_mae"] == 26
    changed = step.nhanes(initial, second, days, 14)
    assert r["pooled"] == changed["pooled"]
    assert r["early"] != changed["early"]
    with pytest.raises(ValueError, match="one reading"):
        step.nhanes(pd.concat([initial, initial]), second, days, 16)
    with pytest.raises(ValueError, match="elapsed"):
        step.nhanes(initial, second, days.drop(2), 16)


def test_no_cross_study_median_or_second_visit_scale(monkeypatch):
    # Separate offsets and units across the two studies should cancel.
    rng = np.random.default_rng(934)
    hands = {
        s: rng.integers(15, 60, (n, 2, 2)).astype(float)
        for s, n in zip(grip.SHORT, [17, 27], strict=True)
    }
    monkeypatch.setattr(grip, "matching_hands", lambda path: hands)
    results = step.bilateral(None, 16)
    for k in step.HANDS:
        x = []
        for side, cols in hands.items():
            reducer = {grip.BEST: np.max, step.OTHER_HAND: np.min, grip.SUM: np.sum}[k]
            y = reducer(cols, axis=2)
            first = y[:, 0]
            low, m, high = np.percentile(first, [25, 50, 75])
            assert results[k]["studies"][side]["median"] == m
            assert results[k]["studies"][side]["iqr"] == high - low
            x.append((y - m) / (high - low))
        joined = np.vstack(x)
        assert results[k]["pooled"] == pytest.approx(step.compare(*joined.T, 0))
        assert results[k]["late"] is None and results[k]["early"] == results[k]["pooled"]
    for k, r in step.bilateral(None, 12).items():
        assert r["pooled"] == results[k]["pooled"]
        assert r["early"]["n"] == len(hands["survivors"])
        assert r["late"] is None
    hands["young"] = 100 * hands["young"] + 400
    for k, r in step.bilateral(None, 16).items():
        assert r["pooled"] == pytest.approx(results[k]["pooled"])
    with pytest.raises(ValueError, match="IQR"):
        step.standardize([[1, 2], [1, 4], [1, 6]])


def test_missing_evidence_and_timing_cannot_decide_eligibility():
    rows = [
        dict(pooled=dict(p=p, reduction=0.66), early=dict(p=0.99), late=dict(p=0.9))
        for p in [0.001, 0.03, 0.8]
    ] + [{}]
    step.classify(rows)
    assert [r["decision"] for r in rows] == ["retain", "insufficient", "insufficient", "untested"]
    assert [r["q"] for r in rows[:3]] == pytest.approx([0.004, 0.06, 1])
    assert rows[3]["q"] is None
    assert audit.correct({i: rows[i]["pooled"]["p"] for i in range(3)}, 4) == pytest.approx(
        {0: 0.004, 1: 0.06, 2: 1}
    )
    rows[1]["early"] = rows[1]["late"] = dict(p=0.00001)
    step.classify(rows)
    assert rows[1]["decision"] == "insufficient"
    assert rows[1]["early"]["q"] < 0.05


def test_each_candidate_is_tested_in_its_own_units():
    d = step.load()
    rows = d["rows"]
    assert report.counts(rows) == dict(
        total=111,
        tested=90,
        above=88,
        nominal=87,
        supported=86,
        inputs=0,
        retain=86,
        insufficient=2,
        below=2,
        untested=21,
    )
    actual = {r["metric"]: r for r in rows}
    assert set(actual) == set(step.candidates())
    assert not ({1222, 1594, 6629} & actual.keys())
    assert {81, 82, 83, 84} <= set(report.retained(d)["retained"])
    assert actual[6636]["pooled"]["reduction"] == pytest.approx(0.87933913)
    assert actual[31]["pooled"]["reduction"] == pytest.approx(0.80714674)
    assert actual[106]["reference_n"] == 10204
    assert actual[106]["pooled"]["n"] == 828
    assert actual[106]["median"] == 12.95
    assert actual[106]["pooled"]["reduction"] == pytest.approx(0.60698766)
    assert actual[106]["decision"] == "retain"
    # The routine assay, fasting reference assay and the restricted VLDL transform have
    # different eligible samples. Each must carry its own repeatability evidence.
    for k, n, reduction in (
        (165, 236, 0.2547070403),
        (136, 782, 0.4245173925),
        (1235, 429, 0.4617265437),
        (2719, 416, 0.4129598409),
    ):
        assert actual[k]["decision"] == "retain"
        assert actual[k]["pooled"]["n"] == n
        assert actual[k]["pooled"]["reduction"] == pytest.approx(reduction)
    assert actual[2719]["inputs"] == [97] and "inputs" not in actual[1235]
    assert all(actual[k]["decision"] == "untested" for k in (13, 866, 911, 6462, 6466, 6705))
    assert actual[115]["pooled"]["p"] == pytest.approx(0.04564763076587868)
    assert actual[115]["q"] == pytest.approx(0.058240080632327974)
    assert {k for k, r in actual.items() if r["decision"] == "insufficient"} == {115, 7235}
    assert {k for k, r in actual.items() if r["decision"] == "below"} == {111, 114}
    assert actual[958]["name"] == "Random blood glucose"
    assert actual[958]["pooled"]["reduction"] == pytest.approx(0.4340878)
    assert {7, 8, 9, 85, 94, 107, 118, 958} <= step.selected(d)
    assert actual[30]["q"] is None and actual[30]["decision"] == "untested"
    assert all("gap" in r and "pooled" not in r for r in rows if r["q"] is None)
    for k, gain, q in [
        (53, 0.695625385, 1.697794234095534e-09),
        (7074, 0.714948836, 1.9978696897465782e-09),
    ]:
        r = actual[k]
        assert r["decision"] == "retain" and r["pooled"]["n"] == 53
        assert r["pooled"]["reduction"] == pytest.approx(gain)
        assert r["q"] == pytest.approx(q, rel=1e-12, abs=0) and r["late"] is None
        assert all(study["p"] < 0.05 for study in r["studies"].values())
    q = audit.correct({r["metric"]: r["pooled"]["p"] for r in rows if "pooled" in r}, len(rows))
    assert {r["metric"] for r in rows if step.outcome(r) == "retain"} == {
        k for k, v in q.items() if v <= 0.05
    }
    for k, v in q.items():
        assert actual[k]["q"] == pytest.approx(v, rel=1e-13, abs=0)


def test_no_combination_can_rescue_a_failed_or_untested_input():
    # Two formulas share an input with no matching second visit. A third
    # needs two reliable inputs but its own repeatability is inadequate.
    shared = dict(metric=1)
    good = dict(metric=2, pooled=dict(reduction=0.8, p=0.0001))
    bad = dict(metric=3, pooled=dict(reduction=0.04, p=0.25))
    extra = dict(metric=4, pooled=dict(reduction=0.7, p=0.004))
    a = dict(metric=5, inputs=[1, 2], pooled=dict(reduction=0.7, p=0.005))
    b = dict(metric=6, inputs=[1, 3, 4], pooled=dict(reduction=0.9, p=0.001))
    c = dict(metric=7, inputs=[2, 4], pooled=dict(reduction=-0.04, p=0.86))
    rows = [b, good, c, bad, shared, a]
    step.classify(rows, [extra])
    assert (a["decision"], a["blocked_by"]) == ("inputs", [1])
    assert (b["decision"], b["blocked_by"]) == ("inputs", [1, 3])
    assert (c["decision"], c["blocked_by"]) == ("below", [])
    assert extra["q"] == 0.004
    assert step.selected(dict(rows=rows, auxiliary=[extra])) == {2}


def test_timed_clearance_cannot_use_the_spot_urine_retest():
    from lwc.files import lines

    inventory = {r["raw"]: r for r in lines("inventory")}
    assert {k: inventory[-k]["name"] for k in step.PROTOCOL_INPUTS.values()} == {
        -10069: "Timed urine creatinine",
        -10071: "Collection duration",
    }
    d = step.load()
    row = next(r for r in d["rows"] if r["metric"] == 6705)
    extra = {r["metric"]: r for r in d["auxiliary"]}
    assert row["inputs"] == [-10069, 1588, -10071, 109]
    assert extra[1253]["decision"] == "retain"
    assert row["decision"] == "untested"
    assert set(row["blocked_by"]) == {-10069, 1588, -10071}
    assert all(extra[k]["decision"] == "untested" for k in row["blocked_by"])


def test_every_formula_has_verified_inputs_without_expanding_the_candidate_pool():
    d = step.load()
    rows = {r["metric"]: r for r in d["rows"]}
    extra = {r["metric"]: r for r in d["auxiliary"]}
    assert set(extra) == {-10071, -10069, 19, 26, 95, 97, 119, 120, 558, 1253, 1588, 7191}
    assert extra[558]["decision"] == "untested" and extra[558]["q"] is None
    assert extra[97]["pooled"]["n"] == 426
    assert extra[97]["pooled"]["reduction"] == pytest.approx(0.379079276)
    assert extra[19]["pooled"]["n"] == 813
    assert extra[26]["pooled"]["n"] == 846
    assert extra[7191]["pooled"]["n"] == 53
    assert extra[7191]["q"] == pytest.approx(5.303501395619268e-09, rel=1e-12, abs=0)
    assert {k for k, v in extra.items() if v["decision"] == "retain"} == set(extra) - {
        558,
        1588,
        -10069,
        -10071,
    }
    assert sum("inputs" in r for r in rows.values()) == 38
    assert rows[93]["inputs"] == rows[1230]["inputs"] == [95, 94, 97]
    assert (rows[93]["pooled"]["n"], rows[1230]["pooled"]["n"]) == (415, 422)
    assert rows[93]["decision"] == rows[1230]["decision"] == "retain"
    assert rows[7569]["decision"] == "retain"
    assert rows[7569]["inputs"] == rows[7482]["inputs"] == [123, 19, 26]
    assert rows[7074]["inputs"] == [53, 7191]
    assert rows[7052]["inputs"] == [20, 19]
    assert rows[545]["inputs"] == [691, 558]
    assert rows[545]["decision"] == "untested"
    assert {k: set(v["blocked_by"]) for k, v in rows.items() if v.get("blocked_by")} == {
        545: {691, 558},
        6705: {-10069, 1588, -10071},
        7235: {115},
    }
    assert not any(row["decision"] == "inputs" for row in rows.values())
    all_rows = rows | extra
    passed = {k for k, r in all_rows.items() if r["q"] is not None and r["q"] <= 0.05}
    selected = set(report.retained(d)["retained"])
    assert selected == {
        k for k, row in rows.items() if k in passed and set(row.get("inputs", [])) <= passed
    }
    assert {7074, 7052, 31, 36, 83, 7077, 7082, 7083, 7084, 7085} <= selected
    assert not selected & set(extra)
    assert len(selected) == 86
    assert len({field for k in selected for field in step.ingredients(k)}) == 59


def test_sensitivity_is_reported_but_cannot_replace_primary_decisions():
    d = step.load()
    assert (d["development_n"], d["returners"], d["split"], d["early_n"]) == (10708, 875, 16, 454)
    selected = set(report.retained(d)["retained"])
    early, late, other = (step.selected(d, period) for period in step.CHECKS)
    assert len(selected & early & late) == 79
    assert selected - late == {53, 7074, 113, 127, 129, 165}
    assert selected - early == {118, 127, 129}
    assert early <= selected and late <= selected
    assert other == selected
    before = deepcopy(d["rows"])
    for row in [*d["rows"], *d["auxiliary"]]:
        for period in step.CHECKS:
            row.pop(period, None)
    step.classify(d["rows"], d["auxiliary"])
    for a, b in zip(before, d["rows"], strict=True):
        assert (a["decision"], a["q"]) == (b["decision"], b["q"])


def test_replay_rejects_an_incomplete_family_and_changes_to_inputs():
    d = step.load()
    d["rows"].pop()
    with pytest.raises(ValueError, match="candidates"):
        step.validate(d)
    d = step.load()
    d["auxiliary"].pop()
    with pytest.raises(ValueError, match="input tests"):
        step.validate(d)
    d = step.load()
    row = next(r for r in d["rows"] if r["metric"] == 7077)
    row["inputs"].remove(97)
    with pytest.raises(ValueError, match="Wrong inputs"):
        step.validate(d)
    d = step.load()
    row = next(r for r in d["rows"] if r["metric"] == 7077)
    row.update(decision="inputs", blocked_by=[97])
    with pytest.raises(ValueError, match="disagrees"):
        step.validate(d)
    d = step.load()
    d["screen_sha256"] = "changed"
    with pytest.raises(ValueError, match="sources"):
        step.validate(d)
    d = step.load()
    d["target"] = 0.5
    with pytest.raises(ValueError, match="test rule"):
        step.validate(d)
    d = step.load()
    d["rows"][0]["decision"] = "untested"
    with pytest.raises(ValueError):
        step.validate(d)


def test_tables_and_offline_files_match_the_frozen_calculations(tmp_path):
    d = step.load()
    for path, expected in report.tables(d).items():
        assert (step.HERE / path).read_text(encoding="utf8") == expected
    summary = report.findings(d)
    assert "D_i=B_i-A_i" in summary and "D_i=0.5" not in summary
    assert "79 of the 84" in summary and "71.5%" in summary
    report.render(d, tmp_path)
    with (tmp_path / "step-14.csv").open(encoding="utf-8-sig", newline="") as handle:
        results = {int(r["metric"]): r for r in csv.DictReader(handle)}
    assert len(results) == len(d["rows"]) and sum(
        r["decision"] == "retain" for r in results.values()
    ) == len(report.retained(d)["retained"])
    assert results[7077]["blocked_by"] == "" and results[7077]["decision"] == "retain"
    with (tmp_path / "step-14-inputs.csv").open(encoding="utf-8-sig", newline="") as handle:
        inputs = {int(r["metric"]): r for r in csv.DictReader(handle)}
    assert len(inputs) == 12 and inputs[97]["decision"] == "retain"
    assert results[30]["p"] == results[30]["q"] == ""
    assert results[53]["median"] == results[53]["late_q"] == ""
    assert float(results[53]["reduction"]) == pytest.approx(0.695625385)
    with (tmp_path / "step-14-grip.csv").open(encoding="utf-8-sig", newline="") as handle:
        studies = list(csv.DictReader(handle))
    assert len(studies) == 6 and all(float(r["iqr"]) > 0 for r in studies)
    with ZipFile(tmp_path / "step-14.zip") as z:
        assert not z.testzip()
        assert set(z.namelist()) == {
            "step-14.html",
            "step-14.md",
            "decisions-14.md",
            "step-14.csv",
            "step-14-grip.csv",
            "step-14-inputs.csv",
            "retained-14.json",
        }
        assert json.loads(z.read("retained-14.json")) == report.retained(d)
        html = z.read("step-14.html").decode("utf8")
        assert "@@" not in html and "script src" not in html
        body = json.loads(html.split('id="data">')[1].split("</script>")[0])
        assert len(body["rows"]) == len(d["rows"]) and "SEQN" not in html
        assert b"](../../" not in z.read("decisions-14.md")
