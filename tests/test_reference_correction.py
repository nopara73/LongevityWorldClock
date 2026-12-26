"""Independent checks on the population correction using synthetic data and locked aggregates."""

from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from lwc.age import quantiles
from lwc.files import RESULTS, ROOT, read_json
from lwc.inputs import compute
from lwc.reconstruct import detrend, predict
from lwc.reference_checks import MASKS, hidden_tests
from lwc.reference_ci import ResampledAge, multipliers, sampling_intervals
from lwc.reference_draws import SurveySampler, age_parameters, conditional, enforce_ratios
from lwc.reference_map import AGES, Reference, scores_at
from lwc.score import formula, score
from lwc.shapes import Feature
from lwc.splits import partition
from lwc.years import scale_for


@pytest.mark.parametrize("side", ["men", "women"])
def test_survey_age_changes_only_missing_terms(side):
    # A synthetic population with a strong RDW trend and independent residuals.
    panel = formula(side)
    sex = panel["sex"]
    pool = pd.DataFrame(dict(wave="III", weight=1.0, sex=sex), index=range(400))
    train = pool[partition(pool).eq("development")].iloc[:120].copy()
    train["age"] = np.repeat(np.arange(20, 80), 2)
    noise = np.tile([-0.1, 0.1], 60)
    ids, features = [], []
    values = pd.DataFrame(index=train.index)
    for t in panel["terms"]:
        k = t["metric"]
        ids.append(k)
        features.append(
            Feature(
                k,
                t["log"],
                t["center"],
                t["scale"],
                np.array(t["support"]),
                np.array([-3, 3]),
                None,
                None,
                None,
            )
        )
        z = noise + (train.age - 50) / 30 if k == 106 else noise
        v = t["center"] + t["scale"] * z
        values[k] = np.exp(v) if t["log"] else v
    geometry = SimpleNamespace(raw=np.eye(len(ids)), adjusted=np.eye(len(ids)))
    model = SimpleNamespace(
        sex=sex,
        train=train,
        panels={"small": {"ids": ids}},
        shape=SimpleNamespace(keys=ids, features=features, geometry=geometry),
    )
    sampler = SurveySampler(model, values)
    example = read_json(ROOT / "examples" / f"{side}.json")
    x = pd.DataFrame([{k: compute(k, example, sex) for k in ids}])
    x[19], x[29] = example.get("mass", np.nan), example.get("thigh", np.nan)

    def draw(age, basic=False):
        return sampler.draw(x, pd.Series([age]), n=32, seed=1, basic=basic)

    for age in [18, 79]:
        np.testing.assert_allclose(draw(age), score(side, example), rtol=0, atol=1e-12)
    x[106] = np.nan
    np.testing.assert_array_equal(draw(18), draw(20))
    np.testing.assert_array_equal(draw(20, basic=True), draw(79, basic=True))
    assert draw(79).mean() > draw(20).mean()
    assert draw(79).std() > 0
    with pytest.raises(ValueError, match="aligned"):
        draw(80)
    model.train = train.assign(wave="J")
    with pytest.raises(ValueError, match="development"):
        SurveySampler(model, values)


def test_age_means_use_measured_development_cells_and_adjust_for_wave():
    ages = np.tile(np.arange(20, 80), 4)
    wave = np.repeat(["A", "B"], len(ages) // 2)
    train = pd.DataFrame(dict(age=ages, wave=wave, sex=1))
    w = np.where(wave == "A", 3.0, 1.0)
    noise = 0.1 * np.repeat([-1, 1, -1, 1], 60)
    z = (ages - 20) * 0.03 + np.where(wave == "A", -0.1, 0.3) + noise
    obs = np.column_stack([z, 2 * z])
    obs[ages == 35, 1] = np.nan
    mu, sd = age_parameters(obs, train, w)
    # Independent centered ridge solution, including the missing cell at 35.
    from scipy.interpolate import CubicSpline

    grid = CubicSpline(np.linspace(20, 79, 6), np.eye(6), bc_type="natural")
    X = np.column_stack([wave == "A", wave == "B", grid(ages)[:, 1:]])
    ridge = np.zeros((7, 7))
    ridge[2:, 2:] = np.eye(5) - np.ones((5, 5)) / 6
    errors = detrend(obs, train, w, True)
    for j in range(2):
        ok = np.isfinite(obs[:, j])
        weights = w[ok]
        lhs = X[ok].T * weights
        b = np.linalg.solve(lhs @ X[ok] + weights.mean() * ridge, lhs @ obs[ok, j])
        np.testing.assert_allclose(
            mu[:, j], 0.75 * b[0] + 0.25 * b[1] + grid(AGES[2:])[:, 1:] @ b[2:], atol=1e-11
        )
        np.testing.assert_allclose(errors[ok, j], obs[ok, j] - X[ok] @ b, atol=1e-11)
        assert sd[j] == pytest.approx(np.average(errors[ok, j] ** 2, weights=weights) ** 0.5)
    assert np.max(np.abs(mu[:, 0] - (AGES[2:] - 20) * 0.03)) < 0.06
    with pytest.raises(ValueError, match="development"):
        age_parameters(obs, train.assign(age=80), w)


def test_joint_prediction_preserves_conditional_covariance():
    matrix = np.array([[1.0, 0.4, 0.7], [0.4, 1.0, 0.6], [0.7, 0.6, 1.0]])
    z = np.array([[2.0, np.nan, np.nan]])
    mean, sd = predict(z, matrix)
    b, factor, conditional_sd = conditional(matrix, np.isfinite(z[0]), [1, 2])
    np.testing.assert_allclose(2.0 * b[0], mean[0, 1:])
    np.testing.assert_allclose(conditional_sd, sd[0, 1:])
    expected = matrix[1:, 1:] - np.outer(matrix[0, 1:], matrix[0, 1:]) / 1.05
    np.testing.assert_allclose(factor.T @ factor, expected)
    assert expected[0, 1] > 0
    # A masked record with no surviving auxiliaries uses the full residual law.
    _, root, _ = conditional(matrix, np.zeros(3, bool), [0, 2])
    np.testing.assert_allclose(root.T @ root, matrix[::2, ::2])


def test_shared_ingredients_are_consistent_per_profile():
    male = {
        20: np.array([[90.0, 99], [80, 100]]),
        53: np.full((2, 2), 45.0),
        7052: np.full((2, 2), 10.0),
        6641: np.full((2, 2), 0.3),
    }
    enforce_ratios(male, {19: np.array([[81.0], [np.nan]])})
    np.testing.assert_allclose(male[7052], [[10, 11], [10, 10]])
    np.testing.assert_allclose(male[6641], 45 / np.array([[81, 81], [64, 100]]))
    female = {20: np.array([[80.0, 95]]), 7048: np.array([[2.0, 2.2]])}
    enforce_ratios(female, {29: np.array([[50.0]])})
    np.testing.assert_allclose(female[7048], [[1.6, 1.9]])


def test_reference_draws_respect_shared_ingredient_algebra():
    from lwc.reference_draws import compatible

    def val(n):
        return np.array([[float(n)]])

    measured = {7: val(118), 20: val(90), 100: val(15), 115: val(9)}
    simulated = {
        8: val(76),
        7414: val(7),
        29: val(60),
        7048: val(2.5),
        101: val(45),
        103: val(90),
        104: val(82),
        123: val(3.5),
        7235: val(10),
    }
    enforce_ratios(simulated, measured)
    np.testing.assert_allclose(simulated[7414], 42)
    np.testing.assert_allclose(simulated[7048], 1.5)
    np.testing.assert_allclose(simulated[104], 30)
    np.testing.assert_allclose(simulated[7235], 9.4)
    assert compatible(simulated, measured).all()
    assert not compatible({8: val(118)}, measured).any()
    assert not compatible({124: val(2)}, {123: val(4)}).any()
    assert not compatible({972: val(5)}, {108: val(4)}).any()
    measured[102] = val(4)
    enforce_ratios(simulated, measured)
    np.testing.assert_allclose(simulated[103], 112.5)
    np.testing.assert_allclose(simulated[104], 37.5)


def test_arm_derived_terms_and_implied_ecg_rate():
    from lwc.reference_draws import implied_ingredients

    arm = np.array([[35.0, 39.0]])
    skin = np.array([[12.0, 18.0]])
    drawn = {28: arm.copy(), 6628: np.zeros_like(arm)}
    enforce_ratios(drawn, {474: skin})
    np.testing.assert_allclose(drawn[6628], arm - np.pi * skin / 10)
    np.testing.assert_array_equal(drawn[28], arm)
    drawn = {7152: np.zeros_like(arm), 123: np.array([[4.0, 3.0]])}
    enforce_ratios(drawn, {972: np.array([[1.5, 2.0]])})
    np.testing.assert_allclose(drawn[7152], [[47.5, 40.0]])
    values = pd.DataFrame({691: [400.0, 300.0], 545: [400.0, 360.0], 9: [48.0, 54.0]})
    factor, lo, hi = implied_ingredients(values)[545, 691]
    assert (factor, lo, hi) == pytest.approx((1.0, 1.0, 1.2))


def test_masks_take_no_reading_from_donors_and_block_related_tests():
    f = pd.DataFrame({"age": [40, 40], "sex": [1, 1], "w": [1.0, 1.0]})
    values = pd.DataFrame({k: [99.0, 1.0] for k in (19, 20, 53, 6641, 7052, 81, 82, 84, 85, 958)})
    values.loc[0, [19, 81, 85]] = np.nan
    ids = [20, 53, 81, 84, 85, 6641, 7052]
    keys = [*ids, 82, 958]
    masked = hidden_tests(f.iloc[:1], f.iloc[1:], values, keys, ids, 1234)
    assert len(masked) == MASKS
    assert masked[[20, 53]].eq(1.0).all().all()
    assert masked[[19, 6641, 7052, 81, 82, 84, 85, 958]].isna().all().all()
    with pytest.raises(ValueError, match="donors"):
        hidden_tests(f, f.iloc[1:], values, keys, ids, 1234)


@pytest.mark.parametrize("sex", [1, 2])
@pytest.mark.parametrize("available", [[], ["mass"], ["height"], ["mass", "height"]])
def test_body_profile_reuses_the_raw_readings(sex, available):
    from lwc.reference_draws import HEIGHT, body_profile

    # The sampled waist and albumin are terms. The other simulated values
    # are only proposals and must agree with their ingredients.
    person = dict(waist=82.0, mass=57.2, height=172.0, albumin=3.6)
    measured = {
        19: np.array([[person["mass"] if "mass" in available else np.nan]]),
        HEIGHT: np.array([[person["height"] if "height" in available else np.nan]]),
    }
    proposals = {
        20: 82.0,
        123: 3.6,
        31: 0.4 if "height" in available else 82 / 172,
        7052: 10.5 if "mass" in available else 82 / np.sqrt(57.2),
        6638: 0.1,
        6639: 1.2,
        7482: 103.0,
    }
    if sex == 1:
        proposals[27] = 27.0 if "mass" in available else compute(27, person, sex)
    drawn = {k: np.array([[v, v]]) for k, v in proposals.items()}
    assert np.all(body_profile(drawn, measured, sex))
    for k, x in drawn.items():
        np.testing.assert_allclose(x, compute(k, person, sex))

    # Observations always win over inferred ingredients, even outside
    # the imputation model's empirical bounds.
    valid = body_profile(drawn, measured, sex, {19: (61, 110), HEIGHT: (152, 170)})
    assert np.all(valid) == bool(len(available) == 2)


def test_observed_waist_and_masked_height():
    from lwc.reference_draws import HEIGHT, body_profile

    f = pd.DataFrame({"age": [50] * 2, "sex": [2] * 2, "w": [1.0] * 2})
    ids = [20, 31, 123, 6638, 6639, 7052, 7482]
    x = pd.DataFrame({k: [1.0, 1.0] for k in [*ids, 19, HEIGHT]})
    x.loc[0, HEIGHT] = np.nan
    masked = hidden_tests(f.iloc[:1], f.iloc[1:], x, ids, ids, 1)
    assert masked[[HEIGHT, 31, 6638, 6639, 7482]].isna().all().all()
    assert masked[[19, 20, 123, 7052]].notna().all().all()
    person = dict(waist=90, mass=70, height=167, albumin=4.12)
    measured = {20: np.array([[90.0]]), 19: np.array([[70.0]]), HEIGHT: np.array([[167.0]])}
    copy = {k: v.copy() for k, v in measured.items()}
    drawn = {123: np.array([[4.12]]), 7482: np.array([[999.0]])}
    assert np.all(body_profile(drawn, measured, 2))
    np.testing.assert_allclose(drawn[7482], compute(7482, person, 2))
    for k, v in copy.items():
        np.testing.assert_array_equal(v, measured[k])


def test_mixture_preserves_person_weight_and_deterministic_ties():
    age = np.repeat(AGES, 2)
    center = (age + 0.5) / 100
    frame = pd.DataFrame(dict(sex=2, age=age, score=center, w=np.tile([1, 3], len(AGES))))
    draws = np.stack([center - 0.005, center + 0.005], axis=1)
    draws[1::2] = center[1::2, None]
    ref = Reference.fit(frame, draws)
    room = ref.rooms[40]
    assert room.below(0.405) == pytest.approx(0.125)
    assert room.below(0.406) == pytest.approx(0.875)
    assert room.median() == 0.405
    # Literal expansion with split weights is equivalent to the compact mixture.
    expanded = frame.loc[frame.index.repeat(2)].copy()
    expanded["score"] = draws.ravel()
    expanded["w"] /= 2
    expected = Reference.fit(expanded)
    scores = np.linspace(0.1, 2, 111)
    np.testing.assert_allclose(ref.evaluate(scores), expected.evaluate(scores))
    np.testing.assert_allclose(
        ref.evaluate(scores), Reference.fit(frame, np.tile(draws, (1, 3))).evaluate(scores)
    )
    # No fitting on the external older age group.
    with pytest.raises(ValueError, match="every reference age"):
        Reference.fit(frame.assign(age=frame.age.where(frame.age < 79, 80)), draws)


@pytest.mark.parametrize("block", [1, 4, 7, 128])
def test_survey_prefixes_agree_with_expanded_draws(block):
    rng = np.random.default_rng(14)
    scores = rng.normal(size=(17, 5)).round(1)
    units = np.arange(17) % 4
    w = rng.uniform(0.2, 1.5, len(scores))
    reps = np.array([[1, 1, 1, 1], [0, 0, 1, 2], [2, 1, 0, 0], [0, 3, 0, 1]], float)
    resampled = ResampledAge(scores, units, w, reps, block)
    probes = np.tile([-30.0, -0.2, 0.0, 0.1, 30.0], (4, 1))
    below = resampled.query(probes)
    excess = resampled.query(probes, excess=True)
    for i, rep in enumerate(reps):
        weights = np.repeat(rep[units] * w, scores.shape[1])
        val = scores.ravel()
        assert resampled.medians()[i] == pytest.approx(quantiles(val, weights, [0.5])[0])
        for j, t in enumerate(probes[i]):
            assert below[i, j] == pytest.approx(np.average(val < t, weights=weights))
            assert excess[i, j] == pytest.approx(
                np.average(np.maximum(0, t - val), weights=weights)
            )


def test_paired_bootstrap_against_literal_refits():
    rng = np.random.default_rng(100)
    age = np.repeat(AGES, 8)
    score = (age + 0.5) / 100 + np.tile(np.linspace(-0.05, 0.05, 8), len(AGES))
    f = pd.DataFrame(
        dict(
            sex=1,
            age=age,
            score=score,
            w=rng.uniform(0.5, 1.5, len(age)),
            wave="a",
            stratum=1,
            psu=np.arange(len(age)) % 4,
        )
    )
    draws = score[:, None] + rng.normal(size=(len(age), 7)) * 0.02
    old = Reference.fit(f).export()
    updated = Reference.fit(f, draws).export()
    q = scores_at(old, [20, 35, 78, 115])
    _, slopes, intervals = sampling_intervals(f, draws, 987, q, old, updated, count=8)
    unit, reps = multipliers(f, 987, 8)
    exact, changes = [], []
    for r in reps[1:]:
        ff = f.assign(w=f.w * r[unit])
        ok = ff.w > 0
        a = Reference.fit(ff[ok]).export()
        b = Reference.fit(ff[ok], draws[ok]).export()
        exact.append(b.slope)
        changes.append([b(float(s)) - a(float(s)) for s in q])
    np.testing.assert_allclose(slopes, np.percentile(exact, [2.5, 97.5]), atol=1e-12)
    np.testing.assert_allclose(intervals, np.percentile(changes, [2.5, 97.5], axis=0).T, atol=2e-7)


def test_corrected_reference_and_paired_masking():
    ref = read_json(RESULTS / "reference.json")
    assert ref["comparator"] == "Shared smoothing"
    assert ref["draws_per_person"] == 1024 and ref["resamples"] == 2000
    for sex in ("men", "women"):
        s = scale_for(sex)
        drift = ref[sex]["smoothing_change"]
        assert drift["all"]["n"] == ref[sex]["n"]
        assert 0 <= drift["measured"]["n"] <= ref[sex]["complete"]
        terms = {term["metric"] for term in formula(sex)["terms"]}
        assert set(map(int, ref[sex]["forced_index_tails"])) <= terms
        assert drift["all"]["median_absolute_change"] >= abs(drift["all"]["median_change"]) - 1e-8
        previous = ref[sex]["point_reference"]
        assert s.slope == ref[sex]["slope"] > 0
        assert previous["slope"] > 0
        rows = {v["before"]: v for v in previous["readings"]}
        for age in [20, 50, 100, 120]:
            entry = rows[age]
            assert entry["after"] == s(entry["score"])
            lo, hi = entry["change_interval"]
            assert lo <= hi
        assert rows[120]["after"] > rows[100]["after"] > 80
        data = ref[sex]["recovery"][sex]
        assert 0 < data["ages"] <= 60 and data["n"] >= data["ages"]
        assert data["partial"] is bool(data["omitted"])
        assert set(data["ids"]).isdisjoint(data["omitted"])
        assert set(data["ids"]) | set(data["omitted"]) == terms
        assert 0 < data["hidden_fraction"] <= 1
        for method in ("original", "basic", "corrected"):
            r = data[method]
            assert 0 <= r["mae"] <= data["ages"]
            if method != "original":
                assert 0 <= r["improved_masks"] <= data["masks"] == 32
            if "probe" in data:
                assert data["ages"] == 60
                assert data["probe"] == (
                    "99.5th development percentile" if data["partial"] else "original 100 years"
                )
                assert np.isfinite(r["projected_mae"]) and r["projected_mae"] >= 0
                assert 0 <= data["older_cdf_error"][method] <= 1
            else:
                assert "projected_mae" not in r


def test_protects_measured_values_when_derived_bounds_are_impossible():
    from lwc.reference_draws import (
        forced_nutrition_tail,
        ingredient_bounds,
        tail_limits,
        truncate_coordinate,
        waist_limits,
    )

    # Synthetic training support. For the heavier person no waist in this
    # interval could also satisfy the ABSI range. All other bounds still bind.
    class Identity:
        def __init__(self, lo, hi):
            self.limits = np.array([lo, hi])

        def raw(self, v):
            return v

    limits = {
        20: Identity(55, 175),
        31: Identity(0.3, 1.0),
        6638: Identity(0.067, 0.15),
        7052: Identity(7, 19),
        7482: Identity(73, 128),
    }
    x = {19: np.array([75.0, 300.0]), -1: np.array([165.0, 165.0]), 123: np.array([4.0, 1.6])}
    rows, forced = waist_limits(x, limits, [20, 31, 6638, 7052])
    assert set(forced) == {6638}
    assert forced[6638].tolist() == [False, True]
    assert rows[1, 0] == pytest.approx(7 * np.sqrt(300.0))
    assert rows[1, 1] == 165
    assert forced_nutrition_tail(x, limits, {}, [7482], 1).tolist() == [False, True]
    assert forced_nutrition_tail(x, limits, {}, [123, 7482], 2) is None
    # A tail more than 100 standard deviations from zero still transports
    # the other draw by its regression coefficient, without numerical failure.
    z = np.zeros((2, 64, 2))
    pick, bounds = tail_limits(limits, [20, 31], np.zeros((2, 2)), np.ones(2), {20: rows})
    simulated = {28: Identity(10, 70), 474: Identity(2, 60), 6628: Identity(10, 45)}
    spans, forced = ingredient_bounds({28: np.array([62, 67, np.nan])}, simulated, [474, 6628])
    assert forced[6628].tolist() == [False, True, False]
    assert spans[474][0, 0] == pytest.approx(170 / np.pi)
    assert spans[474][0, 1] == 60
    np.testing.assert_equal(spans[474][1:], [[2, 60], [2, 60]])
    spans, forced = ingredient_bounds({474: np.array([10])}, simulated, [28, 6628])
    assert not forced
    np.testing.assert_allclose(spans[28], [[10 + np.pi, 45 + np.pi]])
    assert ingredient_bounds({}, simulated, [28, 474, 6628]) == ({}, {})
    truncate_coordinate(
        z,
        np.random.default_rng(987),
        bounds,
        np.zeros(2),
        1.0,
        (0, np.array([1.0, 0.2])),
        pick == 0,
    )
    assert (
        np.isfinite(z).all()
        and (z[:, :, 0] >= rows[:, :1]).all()
        and (z[:, :, 0] <= rows[:, 1:]).all()
    )
    np.testing.assert_allclose(z[:, :, 1], 0.2 * z[:, :, 0])
    # Opposite tails for two people. An extreme latent proposal for the
    # calculated quantity must never displace a direct observation bound.
    features = {1064: Identity(11.1, 22), 28: Identity(15, 50), 6628: Identity(9, 45)}
    means = np.array([[8, 17, -150], [12, 55, 80], [15, 35, 25]])
    pick, bounds = tail_limits(features, list(features), means, np.array([0.28, 1, 1]))
    assert pick.tolist() == [0, 1, -1]
    rng = np.random.default_rng(815)
    noise = rng.standard_normal((3, 4000, 2)) @ np.array([[0.28, -0.6], [0, 0.8]])
    z = noise + means[:, None, :2]
    before = z.copy()
    for j, cov in enumerate([[0.28**2, -0.168], [-0.168, 1.0]]):
        truncate_coordinate(
            z, rng, bounds, means[:, j], (0.28, 1)[j], (j, np.array(cov)), pick == j
        )
        np.testing.assert_allclose(
            z[j] - before[j],
            (z[j, :, j : j + 1] - before[j, :, j : j + 1]) * np.array(cov) / cov[j],
            atol=1e-12,
        )
    assert z[0, :, 0].min() >= 11.1 and z[1, :, 1].max() <= 50
    np.testing.assert_array_equal(z[2], before[2])
