"""Checks with synthetic paired examinations. No participant data or outcome fitting."""

import numpy as np
import pandas as pd
import pytest

from lwc.changes import (
    BMI_CHANGE,
    LB_TO_KG,
    SIX_MONTH_LOSS,
    WEIGHT_CHANGE,
    WEIGHT_RATE,
    clinic_changes,
    survey_changes,
)
from lwc.clinical import single_exam


def survey():
    first = pd.DataFrame(
        dict(NEXAMMO=6, NEXAMYR=72, age=30, sex=2, months=180, kg=70.0, cm=160.0),
        index=[1, 2, 3, 4, 5, 6],
    )
    follow = pd.DataFrame(
        dict(
            NEXDTMO=6,
            NEXDTYR=72,
            RECAGENH=30,
            SEXSUBJ=2,
            FINTDMO=6,
            FINTDYR=82,
            SUBAGE=40,
            PMR5b1=[140, 996, 995, 999, 170, 147],
            PMR5b2=[np.nan, 140, np.nan, np.nan, np.nan, np.nan],
        ),
        index=first.index,
    )
    first.loc[5, "cm"] = np.nan
    first.loc[6, "months"] = 120
    return first, follow


def test_second_exam_origin_and_same_height():
    base, follow = survey()
    a = survey_changes(base, follow.iloc[::-1])
    assert a.age.eq(40).all() and a.months.eq(60).all()
    assert not a.duplicated(["uid", "metric"]).any()
    assert base.age.eq(30).all() and base.loc[1, "months"] == 180
    x = a.pivot(index="uid", columns="metric", values="valuenum")
    assert set(x.index) == {"I-1971-1", "I-1971-2", "I-1971-5"}
    delta = 140 * LB_TO_KG - 70
    for uid in ["I-1971-1", "I-1971-2"]:
        assert x.at[uid, WEIGHT_CHANGE] == pytest.approx(delta)
        assert x.at[uid, WEIGHT_RATE] == pytest.approx(delta / (3652.5 / 7))
        assert x.at[uid, BMI_CHANGE] == pytest.approx(delta / 1.60**2)
    assert np.isnan(x.at["I-1971-5", BMI_CHANGE])
    assert x.at["I-1971-5", WEIGHT_CHANGE] > 0
    assert SIX_MONTH_LOSS not in x
    # The rest of the panel must keep the first date and its follow-up.
    baseline = base.rename(index=lambda j: f"I-1971-{j}")
    read = pd.DataFrame({19: baseline.kg})
    weights = pd.DataFrame({19: 1.5}, index=baseline.index)
    baseline["weight"] = 1.5
    new, val, wt = single_exam(baseline, read, weights, WEIGHT_CHANGE, a)
    assert new.loc["I-1971-2", ["age", "months"]].tolist() == [40, 60]
    assert new.loc["I-1971-3", ["age", "months"]].tolist() == [30, 180]
    assert val.loc["I-1971-2", WEIGHT_CHANGE] == pytest.approx(delta)
    assert wt.loc["I-1971-2", WEIGHT_CHANGE] == 1.5
    assert val[WEIGHT_CHANGE].isna().equals(wt[WEIGHT_CHANGE].isna())
    original, values, _ = single_exam(baseline, read, weights, 19, a)
    assert original.loc["I-1971-2", ["age", "months"]].tolist() == [30, 180]
    assert list(values) == [19] and list(read) == [19]


@pytest.mark.parametrize(
    "field,wrong,why",
    [
        ("SEXSUBJ", 1, "linkage"),
        ("NEXDTMO", 8, "linkage"),
        ("PMR5b2", 180, "repeat"),
        ("FINTDMO", 99, "date"),
        ("SUBAGE", 50, "age"),
    ],
)
def test_inconsistent_nhefs_is_rejected(field, wrong, why):
    before, after = survey()
    after.loc[1, field] = wrong
    with pytest.raises(ValueError, match=why):
        survey_changes(before, after)


def clinic(rows, end_day=300):
    first = pd.Timestamp("2020-12-01")
    people = pd.DataFrame({"anchor_age": [45], "anchor_year": [2020]}, index=[1])
    events = []
    for order, (n, pounds, inches) in enumerate(rows):
        for name, number in [("Weight (Lbs)", pounds), ("Height (Inches)", inches)]:
            if number is not None:
                events.append((1, first + pd.Timedelta(days=n), order, name, str(number)))
    chart = pd.DataFrame(
        events, columns=["subject_id", "chartdate", "seq_num", "result_name", "result_value"]
    )
    start = pd.Series([first], index=[1])
    end = start + pd.Timedelta(days=end_day)
    a = clinic_changes("clinic", chart.iloc[::-1], people, start, end)
    assert not a.duplicated(["uid", "metric"]).any()
    return a.set_index("metric")


def test_weight_follows_visit_order_and_bmi_needs_its_own_pair():
    a = clinic([(-10, 190, 66), (0, 160, 66), (0, 155, 66), (35, 150, 5), (182, 144, 66)])
    assert a.loc[WEIGHT_CHANGE, "valuenum"] == pytest.approx(-10 * LB_TO_KG)
    assert a.loc[WEIGHT_RATE, "valuenum"] == pytest.approx(-2 * LB_TO_KG)
    assert a.loc[WEIGHT_CHANGE, "age"] == 46
    assert a.loc[WEIGHT_CHANGE, "months"] == pytest.approx(265 * 12 / 365.25)
    assert a.loc[BMI_CHANGE, "months"] == pytest.approx(118 * 12 / 365.25)
    assert a.loc[BMI_CHANGE, "valuenum"] == pytest.approx(-16 * LB_TO_KG / (66 * 0.0254) ** 2)
    assert a.loc[SIX_MONTH_LOSS, "valuenum"] == pytest.approx(10.0)
    assert a.loc[SIX_MONTH_LOSS, "months"] == pytest.approx(118 * 12 / 365.25)


def test_date_limits_and_no_unit_guessing():
    assert clinic([(0, 154, 66), (183, 70, 66), (230, 156, 66)]).empty
    assert clinic([(0, 70, 66), (183, 154, 66)]).empty
    assert clinic([(0, 150, 65), (183, 147, 65)], end_day=183).empty
    assert clinic([(0, 150, None)]).empty
    for n in (180, 181, 182, 183, 184, 185):
        results = clinic([(0, 150, None), (n, 147, None)])
        assert (SIX_MONTH_LOSS in results.index) == (181 <= n <= 184)
        assert set(results.index) - {SIX_MONTH_LOSS} == {WEIGHT_CHANGE, WEIGHT_RATE}
