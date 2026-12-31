"""One population, one law and measured inputs for the research reconstruction."""

import numpy as np
import pandas as pd
import pytest
from scipy.special import softmax

from lwc.splits import partition
from studies.reconstruction.checks import PANELS, predict, train
from studies.reconstruction.external import groups
from studies.reconstruction.inputs import bases, calculate, label
from studies.reconstruction.joint import JointModel, Profiles, _age_mass, population_moments
from studies.reconstruction.overlap import fill_gaps, overlap


def frame():
    i = np.arange(240)
    p = pd.DataFrame(
        dict(wave="A", age=20 + i % 60, exam_age=20 + i % 60 + (i % 3) / 4, sex=1, weight=100 + i),
        index=[f"test-joint-{j}" for j in i],
    )
    x = pd.DataFrame(
        {
            label("A", "A", 7): 90 + i % 60 + i % 7,
            label("A", "A", 9): 60 + i % 10 + i % 13,
            label("A", "A", 1239): 2 + (i % 4),
            label("A", "A", 1253): 50 + 10 * (i % 6),
        },
        index=p.index,
        dtype=float,
    )
    tr = partition(p).eq("development")
    return p[tr], x[tr]


def test_overlap_uses_only_observations_and_preserves_every_measured_pair():
    p, x = frame()
    x = x.iloc[:, :3].copy()
    x.columns = [7, 9, 1239]
    measured = x.notna()
    measured.iloc[::2, 0] = False
    measured.iloc[1::2, 2] = False
    r, n = overlap(p, x, measured)
    other, _ = overlap(p.drop(columns="weight"), x.where(measured, 1e6), measured)
    pd.testing.assert_frame_equal(r, other)
    assert n.loc[7, 1239] == 0 and np.isfinite(r.loc[7, 1239])
    np.testing.assert_array_equal(n, measured.astype(int).T @ measured.astype(int))
    # Inconsistent pairwise evidence can make a joint covariance fit shift
    # observed entries. The discount must keep them exactly as measured.
    observed = np.array([[1, 0.98, np.nan], [0.98, 1, -0.98], [np.nan, -0.98, 1]])
    filled = fill_gaps(observed, n.to_numpy())
    known = np.isfinite(observed)
    np.testing.assert_array_equal(filled[known], observed[known])
    assert filled[0, 2] < 0
    with pytest.raises(ValueError, match="Undefined"):
        fill_gaps(observed, n.to_numpy() + 1)
    with pytest.raises(ValueError, match="No shared"):
        fill_gaps(np.where(np.eye(3), 1.0, np.nan), np.eye(3))


def test_age_integration_and_single_covariance():
    p, x = frame()
    m = JointModel.fit(p, x)
    for field in ("prior", "trends", "covariance"):
        np.testing.assert_array_equal(
            getattr(m, field), getattr(JointModel.fit(p.drop(columns="weight"), x), field)
        )
    np.testing.assert_array_equal(m.prior, p.exam_age.value_counts(normalize=True).sort_index())
    a, b = x.columns[:2]
    observed = np.array([[140.0]])
    mean, factor, posterior = m.conditional([a], [b], observed, None)
    mu = np.column_stack([np.interp(m.ages, np.arange(20, 80), m.trends[:, j]) for j in (0, 1)])
    var = m.covariance[0, 0]
    residual = m.marginals[0].normal(140) - mu[:, 0]
    expected = softmax(np.log(m.prior) - 0.5 * residual**2 / var)
    np.testing.assert_allclose(posterior, expected)
    assert not np.allclose(posterior, m.prior)
    np.testing.assert_allclose(mean[:, 0], mu[:, 1] + residual * m.covariance[1, 0] / var)
    np.testing.assert_allclose(factor**2, m.covariance[1, 1] - m.covariance[0, 1] ** 2 / var)
    ids, weights = _age_mass(posterior)
    np.testing.assert_allclose(
        np.bincount(ids, weights=weights, minlength=len(posterior)), expected, atol=1e-14
    )
    row = pd.Series({a: 140.0, b: np.nan})
    with pytest.raises(TypeError):
        m.personal(row, wave="A", exam_age=50)
    result = m.personal(row, wave="A")
    assert np.all(result.readings[:, 0] == 140) and np.isclose(result.mass.sum(), 1)
    np.testing.assert_array_equal(result.readings, m.personal(row, wave="A").readings)
    assert np.all(m.research(row, 40, wave="A").readings[:, 0] == 140)
    # Complete records have no uncertainty, even with an age-dependent trend.
    assert m.personal(row.fillna(70), wave="A").moments(lambda z: z[:, 0])[1] == 0


def test_shared_inputs_are_drawn_once_and_measured_combinations_are_constraints():
    p, x = frame()
    m = JointModel.fit(p, x)
    u, r, c, b = [label("A", "A", k) for k in (1239, 118, 1253, 9)]
    raw = x.copy()
    raw[r] = 100 * raw[u] / raw[c]
    with pytest.raises(ValueError, match="underlying"):
        JointModel.fit(p, raw)
    row = pd.Series({u: np.nan, r: np.nan, c: np.nan, b: 70.0})
    for draw in [m.personal(row, wave="A"), m.research(row, 30, wave="A")]:
        np.testing.assert_array_equal(
            draw.readings[:, 1], 100 * draw.readings[:, 0] / draw.readings[:, 2]
        )
    # With a ratio and albumin the denominator is uniquely determined.
    given = row.copy()
    given.loc[r], given.loc[u] = 4.0, 2.0
    np.testing.assert_array_equal(m.personal(given, wave="A").readings, [[2, 4, 50, 70]])
    given.loc[u] = np.nan
    recovered = m.personal(given, wave="A")
    assert np.all(recovered.readings[:, 1] == 4)
    np.testing.assert_array_equal(recovered.readings[:, 0] * 100 / recovered.readings[:, 2], 4.0)
    assert np.isclose(recovered.mass.sum(), 1.0)
    with pytest.raises(ValueError, match="leaks"):
        predict(m, "A", "A", {1239: np.array([2.0])}, np.array([40.0]), [1239], [118])
    given.loc[u], given.loc[c] = 2.0, 80.0
    with pytest.raises(ValueError, match="Inconsistent"):
        m.personal(given, wave="A")
    wrong = pd.Series({(118, "IJ"): np.nan, u: 2.0})
    with pytest.raises(ValueError, match="Incompatible"):
        m.personal(wrong, wave="A")


def test_protocol_specific_formulas():
    from lwc.combined import SIDES, eligible

    assert bases("J", 129) == (127, "uibc")
    assert calculate("J", 129, {127: 100, "uibc": 150}) == 40
    assert calculate("A", 129, {127: 100, 128: 250}) == 40
    assert bases("III", 972) == (972,)
    assert calculate("I", 972, {108: 5, 1022: 30}) == 1.5
    assert calculate("A", 2719, {97: 125}) == 25
    assert calculate("A", 6628, {28: 35, 474: 20}) == 35 - 2 * np.pi
    assert calculate("J", 7088, {21: 99, 26: 180}) == 99 / (1.8**1.5) - 18
    assert calculate("G", 7074, {53: 50, 7191: 40}) == 90
    assert bases("A", 85) == (85,) and bases("A", 951) == (951,)
    assert len(set(sum(PANELS.values(), ()))) == sum(map(len, PANELS.values()))
    assert set(sum(PANELS.values(), ())) == {t["metric"] for s in SIDES for t in eligible(s)}
    with pytest.raises(ValueError, match="Unreviewed"):
        bases("A", 7153)


def test_every_person_has_one_vote_and_joint_spread_survives():
    cols = pd.Index(["a", "b"])
    first = Profiles(cols, np.zeros(2, bool), np.array([[0, 2], [2, 0]]), np.array([0.25, 0.75]))
    second = Profiles(cols, np.ones(2, bool), np.array([[3, 3]]), np.array([1.0]))
    mean, cov = population_moments([first, second], lambda x: x)
    vals = np.array([[0, 2]] + [[2, 0]] * 3 + [[3, 3]] * 4)
    np.testing.assert_allclose(mean, vals.mean(axis=0))
    np.testing.assert_allclose(cov, np.cov(vals.T, bias=True))
    center, var = population_moments([first, second], lambda x: x.sum(axis=1) ** 2)
    assert center == 20 and var == 256
    assert first.moments(lambda x: x.sum(axis=1))[1] == 0


def test_study_splits_external_families_and_isolated_later_experiment():
    p, x = frame()
    family = p.assign(wave="KOMPAS", cluster=["family-" + str(i // 2) for i in range(len(p))])
    assert groups(family).groupby(family.cluster).nunique().max() == 1
    trial = p.assign(wave="I", source="I", partition="later")
    with pytest.raises(ValueError, match="development"):
        JointModel.fit(trial, x)
    with pytest.raises(ValueError, match="donor"):
        train(trial, x, [7], donor="H")
    with pytest.raises(ValueError, match="donor"):
        train(trial.assign(partition="reference"), x, [7], donor="I")
    with pytest.raises(ValueError, match="aligned"):
        JointModel.fit(p, x.iloc[::-1])


def test_protocol_boundaries_and_partial_formula_inputs():
    from studies.reconstruction.inputs import Plan

    def plan(wave, readings):
        return Plan.for_row(wave, pd.Series({label(wave, wave, k): v for k, v in readings.items()}))

    known = plan("J", {127: 100.0, "uibc": 150.0, 128: np.nan, 129: np.nan})
    np.testing.assert_array_equal(known.finish(None, np.ones(1)).readings, [[100, 150, 250, 40]])
    partial = plan("H", {53: 35.0, 7074: np.nan})
    assert partial.targets == [(7191, "GH")]
    np.testing.assert_array_equal(partial.valid(np.array([[30.0], [36.0]])), [True, False])
    assert partial.finish(np.array([[30.0]]), np.ones(1)).readings[0, 1] == 65
    with pytest.raises(ValueError, match="Impossible"):
        plan("A", {97: 405.0, 2719: np.nan}).finish(None, np.ones(1))
    with pytest.raises(ValueError, match="Incompatible"):
        Plan.for_row("J", pd.Series({(87, "ABC"): np.nan}))
    np.testing.assert_allclose(
        calculate("KOMPAS", 129, {127: 14 * 5.5845, "transferrin": 2.78}), 20
    )


def test_no_unverified_link_or_holdout_training():
    p, x = frame()
    y = x.iloc[:, :2].copy()
    y.iloc[::2, 0] = np.nan
    y.iloc[1::2, 1] = np.nan
    m = JointModel.fit(p, y)
    with pytest.raises(ValueError, match="Disconnected"):
        m.personal(y.iloc[0], wave="A")
    trial = p.assign(wave="I", source="I", partition="later")
    with pytest.raises(ValueError, match="development"):
        JointModel.fit(trial, x)
    # The only allowed use of later records is the isolated transfer check.
    later = train(trial, x, [7, 9], donor="I")
    assert later.shared[0, 1] == len(p)


def test_single_missing_input_integrates_over_age_exactly():
    from scipy.special import ndtr

    p, x = frame()
    m = JointModel.fit(p, x)
    row = x.iloc[0, :2].copy()
    row.iloc[1] = np.nan
    drawn = m.personal(row, wave="A")
    mu, chol, prob = m.conditional(row.index[:1], row.index[1:], np.array([[row.iloc[0]]]), None)
    bounds = np.r_[-np.inf, m.marginals[1].edges, np.inf]
    law = prob @ np.diff(ndtr((bounds - mu) / chol.item()), axis=1)
    expected = law @ (m.marginals[1].values ** 2)
    np.testing.assert_allclose(drawn.moments(lambda v: v[:, 1] ** 2)[0], expected)


def test_hidden_pair_stats_include_within_person_covariance(monkeypatch):
    from studies.reconstruction import checks

    monkeypatch.setattr(checks, "frozen", lambda k, sex: ([0, 4], [0, 4]))
    observed = np.array([[0, 0], [1, 1], [3, 3], [2, np.nan]])
    draws = np.array([[[0, 2], [2, 0]], [[0, 2], [2, 0]], [[2, 4], [4, 2]], [[2, 2], [4, 4]]])
    stats, pairs = [], []
    checks.report({"sex": 1}, [7, 8], observed, draws, stats, pairs)
    assert [v["n"] for v in stats] == [4, 3]
    assert len(pairs) == 2
    for record in pairs:
        assert record["n"] == 3 and record["actual"] == pytest.approx(1)
        assert record["reconstructed"] == pytest.approx(
            np.corrcoef(draws[:3].reshape(-1, 2).T)[0, 1]
        )


def test_hiding_a_study_removes_its_other_waves():
    from studies.reconstruction.stress import study_gaps

    p = pd.DataFrame({"wave": ["A", "B", "III"], "partition": "development"})
    p["source"] = p.wave
    x = pd.DataFrame({label("A", "A", 7): [101, 107, np.nan], (7, "III"): [np.nan, np.nan, 97]})
    assert label("A", "A", 7) == label("B", "B", 7)
    rows = list(study_gaps(p, x, [7]))
    assert len(rows) == 3
    assert all(r["other_studies"] == 0 for r in rows)


def test_factors_infer_missing_link_in_a_one_factor_population():
    from studies.reconstruction.factors import choose, loadings

    amounts = np.array([0.8, 0.7, -0.65, 0.58, 0.53, -0.75, 0.45, 0.71])
    corr = np.outer(amounts, amounts)
    np.fill_diagonal(corr, 1.0)
    corr[0, 1] = corr[1, 0] = np.nan
    support = np.isfinite(corr).astype(float) * 100
    rank = choose(corr, support)
    assert rank == 1
    z = loadings(corr, support, rank)
    assert z[0] @ z[1] == pytest.approx(0.56, abs=1e-4)
    assert np.all(np.sum(z**2, axis=1) <= 1 + 1e-12)


def test_age_moments_reproduce_expanded_pair_audit():
    from studies.reconstruction.checks import report
    from studies.reconstruction.factors import Trial
    from studies.reconstruction.stress import pair_results

    p, x = frame()
    masked = x.copy()
    masked.iloc[::2, 0] = np.nan
    masked.iloc[1::2, 1] = np.nan
    models = Trial()(p, masked)
    np.testing.assert_allclose(models["reference"].covariance, JointModel.fit(p, masked).covariance)
    actual = x.iloc[:12, :2].copy()
    actual.columns = [7, 9]
    actual.iloc[0, 0] = np.nan
    ages = np.tile([30, 30, 65.4, 70], 3)
    for model in models.values():
        assert model.shared[0, 1] == 0
        np.linalg.cholesky(model.covariance)
        draws = predict(model, "A", "A", {}, ages, [], [7, 9])
        rows = []
        report(dict(sex=1), [7, 9], actual.to_numpy(), draws.transpose(0, 2, 1), [], rows)
        fast = list(pair_results(model, 1, "A", "A", ages, actual, [7, 9], [(7, 9)]))
        assert len(fast) == len(rows) == 2
        for row, previous in zip(fast, rows, strict=True):
            assert row["n"] == previous["n"] == 11
            for key in ("actual", "reconstructed"):
                assert row[key] == pytest.approx(previous[key], abs=1e-10)
