"""Synthetic checks for the pre-clock variation study. No participant files."""

import numpy as np
import pytest
from scipy.optimize import check_grad

from lwc.inputs import compute, ingredients
from studies.variation.analyze import best, contrast_summary, difference, modeled
from studies.variation.challenges import WAIST, move_waist
from studies.variation.components import DERIVED, endpoints, slopes, spread
from studies.variation.curves import Curve, breslow, hazard
from studies.variation.evidence import Scale


def test_breslow_risk_sets_include_censored_ties_and_never_mix_waves():
    x = np.array(
        [[3.0, 2.0], [1.0, 1.0], [2.0, 0.0], [1.0, 2.0], [4.0, 0.0], [3.0, 1.0], [1.0, 1.0]]
    )
    time = np.array([1, 1, 3, 2, 2, 2, 1.0])
    event = np.array([True, True, False, True, True, False, False])
    wave = np.array(["a", "a", "a", "a", "b", "b", "c"])
    obj = breslow(x, time, event, wave)

    def explicit(beta):
        return sum(
            np.log(np.exp(x[(wave == wave[i]) & (time >= time[i])] @ beta).sum()) - x[i] @ beta
            for i in np.flatnonzero(event)
        )

    for beta in [np.zeros(2), np.array([-0.71, 0.28])]:
        np.testing.assert_allclose(obj(beta)[0], explicit(beta), rtol=1e-13)
        assert check_grad(explicit, lambda b: obj(b)[1], beta) < 1e-5
    assert hazard(x, time, event & (wave == "b"), wave)[0] is None


def test_cox_recovers_slopes_and_ignores_stratum_offsets():
    rng = np.random.default_rng(914)
    x = rng.normal(size=(5500, 3))
    wave = np.arange(len(x)) % 2
    beta = np.array([0.49, -0.32, 0.25])
    time = rng.exponential(np.exp(-x @ beta + wave * 2))
    event = time <= 2
    capped = np.minimum(time, 2)
    result, status = hazard(x, capped, event, wave)
    assert status == "Fit"
    np.testing.assert_allclose(result, beta[-2:], atol=0.055)
    shift = wave[:, None] * np.array([[0, 1, -2]])
    np.testing.assert_allclose(hazard(x + shift, capped, event, wave)[0], result, atol=1e-6)


def curve(k=7):
    row = dict(
        metric=k,
        sex=1,
        model=dict(age_knots=[20, 30], age_marker=[0, 0], knots=[1, 2, 4], coef=[1, 0]),
    )
    return Curve(
        row,
        np.array([1.0, 2.0, 2.0, 3.0, 4.0]),
        np.array([20.0, 20.0, 20.0, 20.0, 24.0]),
        np.array([0.5, 0.0]),
        "Fit",
    )


def test_midrank_ties_and_no_reward_by_default():
    c = curve()
    np.testing.assert_allclose(c.percentile(np.array([-1, 1, 2, 4, 5])), [0, 10, 40, 90, 100])
    unchanged = modeled(c, c.values, c.values)[0]
    assert unchanged["points"] == unchanged["hazard"] == 0
    # Leaving a modeled observation out avoids automatically crossing itself.
    narrow = curve()
    narrow.values = np.arange(1.0, 6.0)
    assert modeled(narrow, narrow.values - 0.001, narrow.values + 0.001)[0]["points"] == 0
    points = c.by_year(c.values - 0.0001, c.values + 0.0001, c.ages)
    assert np.isnan(points[-1])
    assert np.max(points[:-1]) < 0.01
    assert best(curve(19)) is None
    r = best(c)
    assert r["scenarios"][0]["improves"] == 0 and r["scenarios"][0]["all_points"] > 0
    assert r["hazard"] < 0 and r["months"] > 0


def test_opposite_hazard_and_original_choice():
    x = (np.array([3.0, 4.0]), np.array([1.0, -1.0]), np.log([2.0, 0.5]), np.zeros(2, bool))
    result = contrast_summary(x, choice=True)
    assert result["points"] == 1.5 and result["improves"] == 50
    assert result["hazard"] == pytest.approx(-50)
    assert result["opposite"] == 50
    assert contrast_summary(x)["hazard"] == pytest.approx(50)
    assert contrast_summary((*x[:2], None, x[3]))["hazard"] is None
    assert contrast_summary((x[0], -x[1], -x[2], x[3]))["hazard"] == pytest.approx(50)


def test_difference_scaling_and_correlation():
    v = np.array([2.0, 5.0])
    a, b = difference(v, Scale("test", "SD", 3), 1)
    np.testing.assert_allclose(b - a, 3 * np.sqrt(2))
    a, b = difference(v, Scale("test", "CV%", 12), 1)
    np.testing.assert_allclose(a * b, v**2)
    np.testing.assert_allclose(np.log(b / a), np.sqrt(2 * np.log1p(0.12**2)))
    assert np.all(a > 0)
    np.testing.assert_allclose(spread([3, -4]), [1, 5, 7])
    assert spread([3, 4, 5])[0] == 0
    for kind in ("raw", "logit", "log", "offset log"):
        low, high = endpoints(v, kind, np.array([0, 0.1]), 1)
        assert low[0] == high[0] == v[0] and low[1] < v[1] < high[1]


SAMPLE = dict(
    height=177,
    mass=52,
    waist=85,
    hip=90,
    thigh=53,
    arm=26,
    triceps=11,
    urine_albumin=18,
    urine_creatinine=82,
    fpg=89,
    insulin=7,
    tg=105,
    hdl=51,
    tc=150,
    ast=24,
    alt=31,
    ggt=20,
    platelets=210,
    calcium=9.3,
    albumin=4.3,
    lymphocytes=2.2,
    iron=75,
    tibc=320,
)


@pytest.mark.parametrize("k", sorted(WAIST))
@pytest.mark.parametrize("sex", [1, 2])
def test_waist_substitution_matches_recipe(k, sex):
    key = 31 if k == 6636 else k
    x = SAMPLE
    for delta in (-8.1, -2.0, 1.3):
        changed = compute(key, {**x, "waist": x["waist"] + delta}, sex)
        result = move_waist(key, sex, compute(key, x, sex), x["waist"], delta, compute(31, x, sex))
        assert result == pytest.approx(changed, rel=1e-12)


@pytest.mark.parametrize("k", sorted(DERIVED - {6636}))
@pytest.mark.parametrize("sex", [1, 2])
def test_derivatives_against_public_recipes(k, sex):
    x = SAMPLE
    transform, gradient = slopes(k, sex, x)

    def transformed(item, increment):
        value = compute(k, {**x, item: x[item] * np.exp(increment)}, sex)
        if transform == "log":
            return np.log(value)
        if transform == "logit":
            return np.log(value / (100 - value))
        if transform == "offset log":
            return np.log(value + 18)
        return value

    h = 1e-5
    for item, slope in zip(ingredients(k), gradient, strict=True):
        numerical = (transformed(item, h) - transformed(item, -h)) / (2 * h)
        assert numerical == pytest.approx(slope, rel=2e-7, abs=1e-7)


def test_six_estimates_coverage_and_missing_evidence():
    from studies.variation import report

    study = report.read()
    report.check(study)
    assert study["nodes"] == 64
    assert study["convergence"]["nodes"] == 32
    maxima = study["convergence"]["largest"]
    assert all(r["delta"] < 0.052 for k, r in maxima.items() if k.endswith("_points"))
    assert all(r["delta"] < 0.020 for k, r in maxima.items() if k.endswith("_hazard"))
    rows = study["rows"]
    for sex, measurements, ranks, hazards in [
        (1, 91, [46, 52, 78], [46, 51, 77]),
        (2, 94, [50, 54, 81], [49, 50, 77]),
    ]:
        group = [r for r in rows if r["sex"] == sex]
        totals = report.counts(group)
        assert len(group) == measurements
        assert totals["full"] == 23
        assert [totals[f]["points"] for f in report.FIELDS] == ranks
        assert [totals[f]["hazard"] for f in report.FIELDS] == hazards
        for row in group:
            for name in report.FIELDS:
                estimate = row[name]
                if not estimate:
                    assert report.gap(row["metric"], name)
                    continue
                assert report.refs(row, name)
                assert all(
                    report.SOURCES[k][1].startswith("https://") for k in report.refs(row, name)
                )
                if name == "game":
                    assert estimate["months"] >= 0
                    assert all(
                        s["months"] <= estimate["months"] + 1e-7 for s in estimate["scenarios"]
                    )
                else:
                    assert estimate["hazard"] is None or 0 <= estimate["hazard"] <= 100
            if row["paired"]:
                assert row["paired"]["all_pairs"] == row["paired"]["n"]
    assert {(r["metric"], r["sex"]) for r in rows if not r["coefficients"]} == {
        (142, 2),
        (1064, 1),
        (1064, 2),
        (1454, 2),
        (7234, 2),
    }
    assert (
        sum(
            1
            for r in rows
            if r["paired"]
            and r["analytical"]
            and r["analytical"]["points"] > r["paired"]["repeat"]["points"]
        )
        == 10
    )
