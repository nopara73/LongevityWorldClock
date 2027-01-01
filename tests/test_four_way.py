import numpy as np
import pandas as pd
import pytest
from scipy.special import ndtr
from scipy.stats import norm

from studies.reconstruction.alternatives import (
    CurveModel,
    Mixture,
    blend,
    em,
    groups,
    posterior,
    probability,
    summaries,
)
from studies.reconstruction.profiles import Marginal
from studies.reconstruction.unified import Transfer


def example():
    law = Marginal.fit(np.arange(1.0, 5.0))
    return Transfer(
        [7],
        [7],
        {(7, "lab"): law},
        {7: "lab"},
        np.eye(1),
        np.arange(60.0)[:, None] / 10,
        np.ones((1, 1)),
        np.zeros(1),
    )


def test_conditional_likelihood_uses_mixture_scale_and_empirical_age_frequency():
    model = example()
    mixture = Mixture(
        np.array([0.7, 0.3]), np.array([[0.0], [1.0]]), np.array([[[0.49]], [[1.44]]])
    )
    x = np.array([[np.nan], [1.2], [3.8]])
    age, component, _ = posterior(model, mixture, [20, 20, 40], x, 64)
    for j, value in enumerate(x[:, 0]):
        probabilities = np.array([0.7 * 2, 0.7, 0.3 * 2, 0.3])
        if np.isfinite(value):
            probabilities *= norm.pdf(value, [0.0, 2.0, 1.0, 3.0], [0.7, 0.7, 1.2, 1.2])
        cdf = probabilities.cumsum() / probabilities.sum()
        ix = cdf.searchsorted((np.arange(64) + 0.5) / 64)
        np.testing.assert_array_equal(age[j], np.array([20, 40, 20, 40])[ix])
        np.testing.assert_array_equal(component[j], ix // 2)


def test_em_retains_conditional_variance_and_ignores_empty_rows():
    rng = np.random.default_rng(364)
    z = rng.normal(size=(500, 2))
    z[:300, 1] = np.nan
    fit, history = em(np.vstack((z, [np.nan, np.nan])), np.eye(2), 8)
    assert np.all(np.diff(history) >= -1e-8)
    second = fit.probability @ (fit.center[:, 1] ** 2 + fit.covariance[:, 1, 1])
    assert second == pytest.approx(np.nanmean(z[:, 1] ** 2), abs=0.05)
    assert np.all(np.linalg.eigvalsh(fit.covariance) > 0)


def test_local_cdf_preserves_ties_and_omits_unit_from_both_sources():
    x = np.array([1.0, 2.0, 2.0, 5.0])
    ref = Marginal.fit(x)
    law, alpha = blend(x, ref, 4)
    assert alpha == pytest.approx(0.5)
    np.testing.assert_allclose(ndtr(law.edges), [0.25, 0.75])
    p = pd.DataFrame(
        dict(wave="test", source="lab", stratum=1, psu=[1, 1, 2, 2, 2], cluster=np.nan)
    )
    masked = pd.DataFrame({7: [100.0, 200.0, np.nan, 5.0, 6.0]})
    donors = pd.DataFrame({7: [1.0, 2.0, 3.0, 4.0, np.nan]})
    result = list(groups(example(), p, masked, {(7, "lab"): 4}, True, p, donors))
    ix, law, _ = result[0]
    np.testing.assert_array_equal(ix, [0, 1])
    np.testing.assert_array_equal(law.laws[7, "lab"].values, [3.0, 4.0, 5.0, 6.0])


def test_conditional_update_keeps_measured_terms_fixed_and_reports_empty_support():
    fit = CurveModel(np.zeros(3), np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.6], [0.0, 0.6, 1.0]]))
    update = fit.update(np.zeros((3, 1)), np.array([[1.0, np.nan], [1.0, 2.0], [np.nan, np.nan]]))
    np.testing.assert_allclose(update, [[0.6, 0.64], [0.0, 1.0], [0.0, 1.0]])
    scores = np.array([[1.0, 2.0, np.nan], [3.0, 3.0, 4.0], [np.nan] * 3])
    plain, mass = probability(scores, update)
    assert mass[0, 1] > plain[0, 1]
    assert mass[0, 2] == 0.0
    np.testing.assert_allclose(mass[1:], plain[1:])
    ages, expected = summaries(scores, mass, np.ones((3, 3, 1)))
    assert np.isnan(ages[2]).all()
    np.testing.assert_allclose(expected[:2], 1.0)


def test_fixed_target_and_common_people_determine_choice(tmp_path):
    from studies.reconstruction.four_way import choose, load

    # Arm 3 has perfect agreement with its own restored values. Arm 4
    # wins by participant count, but loses when each sex has equal mass.
    for sex, n in [(1, 3), (2, 8)]:
        for arm, value in enumerate([1.0, 0.5, 3.0, 1.2 if sex == 1 else 0.0], 1):
            x = np.full((n, 1), value)
            if arm == 4:
                x[0] = np.nan
            y = x if arm == 3 else np.zeros_like(x)
            np.savez(tmp_path / f"four-personal-{sex}-{arm}.npz", partial=x, restored=y)
        _, ok = load(tmp_path, "personal", sex, [1, 2, 3, 4])
        assert ok.sum() == n - 1
    assert choose(tmp_path) == 2


def test_audit_includes_the_selected_challenger_and_extra_curve_check():
    from pathlib import Path

    folder = Path(__file__).resolve().parents[1] / "studies/reconstruction/adjusted"
    checks = pd.read_csv(folder / "four-coverage.csv")
    data = pd.read_csv(folder / "four-way.csv")
    baseline = pd.read_csv(folder / "reveal.csv").set_index(["sample", "sex", "group"])
    for row in checks.itertuples():
        assert row.participants == baseline.loc[(row.sample, row.sex, "all"), "people"]
        assert row.participants == row.eligible - row.prior_unscorable
        assert row.common <= row.participants - row.lost_either
        assert row.estimated / row.actual == pytest.approx(row.recovery)
    assert checks.groupby(["sample", "sex"]).participants.nunique().eq(1).all()
    assert checks.groupby(["sample", "sex"]).common.nunique().eq(1).all()
    for row in data.query('method==1 and groups=="fixed" and target=="fixed"').itertuples():
        earlier = baseline.loc[(row.sample, row.sex, row.group)]
        if row.people == earlier.people:
            assert row.mae == pytest.approx(earlier.mean_absolute)
            assert row.shift == pytest.approx(earlier.change)
    means = data.query(
        'sample=="personal" and groups=="fixed" and target=="fixed" and group=="all"'
    )
    by_method = means.groupby("method").mae.mean()
    assert set(by_method.index) == {1, 2, 3, 4}
    assert set(checks.query('sample=="paired"').method) == {1, by_method.drop(1).idxmin(), 3}


@pytest.mark.parametrize("k", [1, 2, 3, 5])
def test_em_full_data_first_step_and_initialization(k):
    # Use an independent likelihood calculation, with the original two-component scales.
    from scipy.stats import multivariate_normal

    z = np.random.default_rng(12).normal(size=(180, 3))
    scales = {1: [1.0], 2: [0.65, 1.35], 3: [0.65, 1.0, 1.35], 5: [0.65, 0.825, 1.0, 1.175, 1.35]}[
        k
    ]
    expected = np.column_stack([multivariate_normal.pdf(z, cov=s * np.eye(3)) for s in scales])
    expected /= expected.sum(axis=1, keepdims=True)
    fit, _ = em(z, np.eye(3), 1, components=k)
    np.testing.assert_allclose(fit.probability, expected.mean(axis=0))
    np.testing.assert_allclose(fit.center, (expected / expected.sum(axis=0)).T @ z, atol=1.0e-13)
    if k == 2:
        original, _ = em(z, np.eye(3), 1)
        np.testing.assert_array_equal(fit.covariance, original.covariance)


def test_component_check_reuses_same_groups_and_richer_baseline():
    from pathlib import Path

    folder = Path(__file__).resolve().parents[1] / "studies/reconstruction/adjusted"
    master = pd.read_csv(folder / "four-way.csv").query("sample=='paired' and method==2")
    groups = pd.read_csv(folder / "components.csv")
    coverage = pd.read_csv(folder / "component-coverage.csv")
    assert set(zip(coverage.sex, coverage.components, strict=True)) == {
        ("men", 2),
        ("men", 3),
        ("women", 2),
        ("women", 5),
    }
    for sex, part in coverage.groupby("sex"):
        assert part.common.nunique() == 1
        assert part.common.max() <= part.eligible.min() - part.unscorable.max()
        np.testing.assert_allclose(part.estimated / part.actual, part.recovery)
        if part.common.min() == part.eligible.min():
            base = groups[
                (groups.sex == sex) & (groups.components == 2) & (groups.groups != "two")
            ].copy()
            base["groups"] = base.groups.replace({"original": "fixed"})
            index = ["groups", "group", "target"]
            prior = master.loc[master.sex.eq(sex)].set_index(index).sort_index()
            now = base.set_index(index).sort_index()
            assert now.index.equals(prior.index)
            for name in ["shift", "mae", "inside", "width", "slope"]:
                np.testing.assert_allclose(now[name], prior[name])
    same = groups.query("groups!='regrouped' and target=='fixed'")
    for _, rows in same.groupby(["sex", "groups", "group"]):
        assert rows.people.nunique() == rows.richer.nunique() == 1
