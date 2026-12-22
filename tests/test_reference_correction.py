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
    np.testing.assert_allclose(mu[:, 0], (AGES[2:] - 20) * 0.03, atol=1e-12)
    np.testing.assert_allclose(mu[:, 1], 2 * mu[:, 0], atol=1e-12)
    np.testing.assert_allclose(sd, [0.1, 0.2])
    np.testing.assert_allclose(detrend(obs, train, w, True)[:, 0], noise, atol=1e-12)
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
    for sex, expected_readings in [
        ("men", [20.815525, 49.6428, 94.499581, 112.040323]),
        ("women", [21.583861, 48.587482, 92.508865, 109.860509]),
    ]:
        s = scale_for(sex)
        drift = ref[sex]["smoothing_change"]
        assert drift["all"]["n"] == ref[sex]["n"]
        assert drift["measured"]["n"] == (5996 if sex == "men" else 0)
        assert drift["all"]["median_absolute_change"] == pytest.approx(
            0.0 if sex == "men" else 0.478, abs=0.0005
        )
        previous = ref[sex]["point_reference"]
        assert s.slope > previous["slope"]
        rows = {v["before"]: v for v in previous["readings"]}
        for age, target in zip([20, 50, 100, 120], expected_readings, strict=True):
            entry = rows[age]
            assert entry["after"] == s(entry["score"])
            assert entry["after"] == pytest.approx(target, abs=0.005)
            lo, hi = entry["change_interval"]
            assert lo < target - age < hi
    for case, n, original, corrected in [
        ("men", 1736, 0.886, 0.337),
        ("women", 893, 1.362, 0.501),
    ]:
        data = ref[case]["recovery"][case]
        assert data["n"] == n and data["ages"] == 60
        assert data["partial"] == (case == "women")
        assert data["omitted"] == ([135, 2125] if case == "women" else [])
        assert data["probe"] == (
            "99.5th development percentile" if case == "women" else "original 100 years"
        )
        assert data["ids"] == read_json(RESULTS / "participation.json")[case]["direct"]["ids"]
        assert data["corrected"]["projected_mae"] < data["original"]["projected_mae"]
        assert data["original"]["mae"] == pytest.approx(original, abs=0.0005)
        assert data["corrected"]["mae"] == pytest.approx(corrected, abs=0.0005)
        assert data["corrected"]["improved_masks"] == data["masks"] == 32
        assert data["corrected"]["projected_mae"] < data["basic"]["projected_mae"]
        assert data["older_cdf_error"]["corrected"] < data["older_cdf_error"]["original"]
