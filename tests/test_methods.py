"""A single target has one vote, even when several methods supply measurements."""

import numpy as np
import pandas as pd
import pytest

from lwc import methods
from lwc.files import RESULTS, lines, read_json
from lwc.inputs import bill
from lwc.masking import protect
from lwc.participation import linked_predictors
from lwc.trace import Ledger


@pytest.mark.parametrize("direct", [True, False])
def test_morning_albumin_is_counted_once_as_a_reading_and_ratio_input(monkeypatch, direct):
    from lwc import observations

    frame = pd.DataFrame(dict(wave=["F", "F"]), index=["F-1", "F-2"])
    specimen = pd.DataFrame(
        dict(wave="F", BMXHT=161, URXUCR=56, URXUMA2=[28.0, 15.0], URXUCR2=[70.0, 75.0]),
        index=[1, 2],
    )
    x = pd.DataFrame({1276: [40.0, 20.0]}, index=frame.index)
    if direct:
        x[1275] = [28.0, np.nan]
    monkeypatch.setattr(observations, "harmonized_raw", lambda wave: specimen.copy())
    fields = observations.readings(frame, x)
    assert fields.columns.is_unique
    assert fields.morning_albumin.iloc[0] == 28
    if direct:
        assert np.isnan(fields.morning_albumin.iloc[1])
    else:
        assert fields.morning_albumin.iloc[1] == 15
    assert fields.morning_creatinine.tolist() == [70, 75]


def test_identification_is_not_interchangeability():
    ledger = Ledger()
    decisions = lines("quantification")
    groups = lines("methods")
    merged = methods.identity_map(decisions)
    assert len(merged) == sum(len(g["former"]) for g in groups)
    assert merged[558] == merged[687] == merged[718] == 9
    assert merged[528] == merged[529] == merged[742] == 7
    assert merged[1233] == 99 and ledger.metric(99)["exit"] == 6
    independent = {93, 1224, 1229, 1230, 116, 6706, 6692, 6693, 6698, 6636}
    assert independent <= ledger.stages[1]
    assert independent.isdisjoint(merged)
    assert merged[942] == merged[943] == 64
    assert merged[6645] == 6603 and merged[6637] == 31
    assert merged[7057] == 464 and merged[7195] == 234
    assert merged[7053] == 7054 and merged[6604] == 88 and merged[6643] == 87
    assert {53, 7074, 118, 1276, 97, 1235, 64, 6860} <= ledger.stages[1]
    for k, dest in merged.items():
        assert ledger.metric(k)["equivalents"] == [ledger.metric(dest)]
        assert all(k not in stage for stage in ledger.stages[1:])
    bad = [dict(i, metric=7) if i.get("method") == 558 else i for i in decisions]
    with pytest.raises(ValueError, match="protocol"):
        methods.identity_map(bad)
    for side in ("men", "women"):
        keys = ledger.panels[side]["full"]["ids"]
        assert not merged.keys() & set(keys)
        assert not (set(merged) | {64, 6538}) & set(ledger.panels[side]["small"]["ids"])
        for name in ("primary", "common"):
            m = read_json(RESULTS / f"formula-{name}-{side}.json")
            assert m["fields"] == bill(t["metric"] for t in m["terms"])
            assert "walk" not in m["fields"]
            assert ("ecg_rate" in m["fields"]) == any(t["metric"] == 545 for t in m["terms"])
            if name == "primary":
                assert m["fields"].count("pulse") == int(any(t["metric"] == 9 for t in m["terms"]))
    tests = read_json(RESULTS / "eligibility.json")["tests"]
    for s in (1, 2):
        counts = [r["metric"] for r in tests if r["sex"] == s]
        assert counts.count(9) == 1 and not merged.keys() & set(counts)
        assert len(counts) == len(set(counts))


def test_protocol_comparisons_precede_the_age_model(tmp_path, monkeypatch):
    from lwc import files, splits

    monkeypatch.setattr(files, "RESULTS", tmp_path)
    monkeypatch.setattr(splits, "partition", lambda f: pd.Series("development", index=f.index))
    monkeypatch.setattr(methods, "COMPARISONS", {(9, 558): "Pulse and resting ECG"})
    f = pd.DataFrame(
        dict(
            sex=1,
            wave="A",
            stratum=1,
            psu=[1, 2, 3],
            age=[50, 50, 60],
            months=[1, 2, 3],
            dead=[1, 1, 0],
        )
    )
    x = pd.DataFrame({9: [70, 80, 65], 558: [75, 65, 70]})
    methods.compare_methods([(f, x, x * 0 + 1)])
    row = read_json(tmp_path / "methods.json")[0]["sex"][0]
    assert row["comparison"]["pairs"] == row["other_alone"]["pairs"] == 1
    scores = row["comparison"]["estimates"]
    assert scores["primary"]["c"] == 0 and scores["other"]["c"] == 1


def test_protocol_comparisons_and_no_hidden_copy():
    contrasts = {(r["first"], r["second"]): r for r in read_json(RESULTS / "methods.json")}
    assert contrasts.keys() == methods.COMPARISONS.keys()
    for pair, r in contrasts.items():
        assert r["context"] == (pair in methods.CONTEXTS)
        assert sum(a["paired"] for a in r["sex"]) == r["total"]["paired"]
        for group in r["sex"]:
            if "comparison" not in group:
                continue
            q = group["comparison"]
            assert q["n"] <= group["paired"]
            if q["pairs"]:
                assert q["deltas"]["other-primary"]["diff"] == pytest.approx(
                    q["estimates"]["other"]["c"] - q["estimates"]["primary"]["c"]
                )
    for key in ((6603, 6645), (31, 6637)):
        r = contrasts[key]["total"]
        assert r["paired"] == r["first"] == r["second"] > 10_000
        assert max(map(abs, r["quantiles"])) < 1e-10
    assert contrasts[9, 558]["total"]["median_absolute"] > 0
    assert contrasts[9, 687]["total"]["paired"] == 0  # later waves only
    assert contrasts[7, 742]["total"]["median_absolute"] == 0
    assert contrasts[1226, 7086]["total"]["median_absolute"] == 0
    assert contrasts[7080, 7081]["total"]["median_absolute"] == 0
    assert protect([7, 8, 9, 7414, 53], [7]) == [0, 1, 3]
    assert protect([118, 1276, 1239, 9], [1239]) == [0, 1, 2]
    assert protect([53, 6641, 7074, 9], [53]) == [0, 1, 2]


def test_a_restricted_refit_cannot_learn_from_a_disconnected_measurement():
    a, b, c = 9, 123, 884
    x = pd.DataFrame({a: [1, 2, None, None], b: [2, 3, 4, 5], c: [None, None, 2, 0]})
    assert linked_predictors(x, [a, c]) == ([a, b, c], [])
    x.loc[2, b] = np.nan
    assert linked_predictors(x, [a]) == ([a, b], [])
    assert linked_predictors(x, [a, c]) == ([], [a, c])
    x.loc[2, b] = 5
    assert linked_predictors(x, [a]) == ([a, b], [])  # shared but constant
    x[c] = np.nan
    assert linked_predictors(x, [a, c]) == ([], [c])
    with pytest.raises(ValueError):
        linked_predictors(x, [556])
