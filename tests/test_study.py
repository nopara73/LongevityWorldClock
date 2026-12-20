"""Synthetic records only. No raw survey files are needed for the checks."""

import numpy as np
import pandas as pd
import pytest
from scipy.optimize import check_grad

from lwc.age import curve
from lwc.fit import Learner, conditional_loss
from lwc.masking import protect
from lwc.measure import average_bp
from lwc.phases import extremum
from lwc.rank import Cluster, pairs
from lwc.reconstruct import complete, mfa, pairwise, predict
from lwc.screen import adjust
from lwc.shapes import Basis, Feature, Training
from lwc.sleep import summarize
from lwc.splits import folds, partition
from lwc.supplement import independently_rank
from lwc.uncertainty import retention


def people(n=200):
    rng = np.random.default_rng(615)
    return pd.DataFrame(
        dict(
            wave=rng.choice(["A", "B"], n),
            sex=1,
            age=rng.choice([42, 43, 44], n),
            stratum=rng.integers(1, 4, n),
            psu=rng.integers(1, 3, n),
            dead=rng.integers(0, 2, n),
            months=rng.integers(0, 20, n),
            weight=rng.uniform(0.1, 1.5, n),
        ),
        index=[f"A-{j}" for j in range(n)],
    )


def test_exact_matching_and_ties():
    d = people(8)
    d["months"] = [1, 1, 2, 3, 0, 421, 2, 1]
    d["dead"] = [1, 0, 1, 0, 1, 0, 1, 0]
    d["age"] = [40, 40, 40, 40, 40, 40, 41, 41]
    d["wave"] = ["A"] * 4 + ["B"] * 4
    d["weight"] = 1
    p = pairs(d)
    assert set(zip(p.earlier, p.later, strict=True)) == {(0, 2), (0, 3), (2, 3), (4, 5)}
    assert p.c([3, 0, 2, 1, 4, 0, 0, 0]) == 1
    assert p.c(np.ones(len(d))) == 0.5
    assert p.c([2, 0, 2, 1, 0, 1, 0, 0]) == 0.625
    for col, val in (("age", 42.1), ("sex", 2), ("months", -1), ("dead", 2), ("weight", 0)):
        b = d.copy()
        b[col] = b[col].astype(float)
        b.loc[b.index[0], col] = val
        with pytest.raises(ValueError):
            pairs(b)
    assert pairs(d.assign(dead=0)) is None
    with pytest.raises(ValueError):
        pairs(pd.concat([d, d]))


def test_design_influence_matches_perturbation():
    f = people()
    p = pairs(f)
    x = np.arange(len(f)) % 7
    n, c = independently_rank(f, x)
    assert n == len(p.w)
    assert abs(c - p.c(x)) < 1e-12
    assert p.c(-x) == pytest.approx(1 - c)
    cluster = Cluster(f, f, p)
    _, dz = p.linearize(p.credits(x))
    # Perturb each endpoint in pair weights without re-normalizing the survey.
    for i in (0, 3, 4, 45):
        weights = p.w * (1 + 1e-5 * ((p.earlier == i) | (p.later == i)))
        new_c = weights @ p.credits(x) / weights.sum()
        assert (new_c - c) / 1e-5 == pytest.approx(dz[i], abs=1e-7)
    assert cluster.diff(p, x, x)["se"] == 0
    assert cluster.se(dz) > 0
    r = retention(p, cluster, x, x) if c > 0.5 else retention(p, cluster, -x, -x)
    assert r["fraction"] == pytest.approx(1)


def test_disjoint_samples_and_stable_folds():
    d = people()
    d.loc[d.index[:3], "wave"] = ["I", "J", "J"]
    group = partition(d)
    assert group.iloc[:3].eq("later").all()
    assert set(group.unique()) == {"development", "audit", "later"}
    assert np.array_equal(folds(d), folds(d.iloc[::-1])[::-1])
    assert group.equals(partition(d.assign(dead=0, months=1)))
    assert set(folds(d)) == set(range(5))
    with pytest.raises(ValueError):
        partition(pd.concat([d, d]))


def test_median_age_profile_and_actual_reversal():
    age = np.repeat(np.arange(20, 80), 8)
    y = age.astype(float)
    y[::7] += 1000
    result = curve(y, np.ones(len(y)), np.array(["A"] * len(age)), age, False)
    np.testing.assert_allclose(result["values"], np.arange(20, 80))
    row = dict(reference=result, external=None)
    assert extremum(row, "+")["last_age"] is None
    r = extremum(row, "+:25-40*66")
    assert (r["first_age"], r["last_age"], r["sign"]) == (25, 66, 1)
    assert extremum(row, "-:30-39")["fit_age"] == 39
    with pytest.raises(ValueError):
        extremum(row, "+*90")


def test_adjust_separately_without_inverting():
    data = [
        dict(sex=1, c=0.59, p=0.03),
        dict(sex=1, c=0.25, p=0.0001),
        dict(sex=1, c=0.55, p=None),
        dict(sex=2, c=0.58, p=0.035),
        dict(sex=2, c=0.55, p=None),
    ]
    result = adjust(data)
    assert [r["pass"] for r in result] == [True, False, False, False, False]
    assert result[0]["q"] == pytest.approx(0.045)
    assert result[-2]["q"] == pytest.approx(0.07)


def test_conditional_reconstruction_and_masks():
    z = np.array(
        [
            [0, 0, np.nan],
            [1, 1, np.nan],
            [2, 2, np.nan],
            [np.nan, 0, 2],
            [np.nan, 1, 1],
            [np.nan, 2, 0],
        ],
        dtype=float,
    )
    r, n, count = pairwise(z, np.ones(len(z)))
    assert r[0, 1] == 1 and np.isnan(r[0, 2]) and r[1, 2] == -1 and count[2, 0] == 0
    final = complete(r, n)
    assert np.linalg.eigvalsh(final).min() > 0
    assert final[0, 2] < 0
    np.testing.assert_allclose(final.diagonal(), 1)
    with pytest.raises(ValueError):
        complete(r[::2, ::2], n[::2, ::2])
    v = np.vstack([z, np.full(3, np.nan)])
    pred, sd = predict(v, final)
    np.testing.assert_allclose(pred[np.isfinite(v)], v[np.isfinite(v)])
    assert (sd[np.isfinite(v)] == 0).all()
    assert (pred[-1] == 0).all() and (sd[-1] == 1).all()
    assert pred[2, 2] < 0
    assert protect([53, 6641, 20, 7052, 87], [53]) == [0, 1]
    assert protect([81, 82, 83, 84, 20, 1594], [81]) == [0, 1, 2, 3, 5]
    # VAI (6640) uses lipids and anthropometry but no glucose.
    assert protect([85, 958, 6603, 6626, 6640], [85]) == [0, 1, 2, 3]
    assert protect([106, 87, 6615, 118], [87]) == [1, 2]


def test_mfa_duplicate_resistance():
    # Eleven copies of the same variable occupy one unit of inertia together.
    r = np.eye(12)
    r[:11, :11] = 1
    r[:11, 10] *= -1
    r[10, :11] *= -1
    groups, d, _, e = mfa(r)
    assert groups == [list(range(11)), [11]]
    assert d[0] == pytest.approx(1 / np.sqrt(11))
    np.testing.assert_allclose(e[:2], 1)
    assert np.max(abs(e[2:])) < 1e-12


def test_transform_ignores_outcomes_and_age():
    d = people()
    rng = np.random.default_rng(456)
    x = pd.DataFrame(
        {7: rng.normal(125, 12, len(d)), 20: rng.normal(90, 10, len(d))}, index=d.index
    )
    x.loc[x.index[::3], 20] = np.nan
    h = Training.fit(d, x, [7, 20])
    a = h.transform(x)
    b = h.transform(x.assign(dead=1, dob="1970", age=999))
    np.testing.assert_array_equal(a.smooth, b.smooth)
    assert h.transform(x, drop=[0, 1]).observed.sum() == 0
    assert np.all(np.isfinite(a.smooth))
    assert np.max(abs(a.sd[::3, 1])) > 0
    with pytest.raises(ValueError):
        Training.fit(d, x.iloc[::-1], [7, 20])
    p = pairs(d)
    learner = Learner.build(h, x, p)
    beta = learner.smooth([0, 1], (0.05, 1.0))
    path, _ = learner.search(beta, (0.05, 1.0))
    assert path[-1]["cost"] == 2


def test_gradient():
    d = people(95)
    p = pairs(d)
    rng = np.random.default_rng(19)
    x = rng.normal(size=(len(d), 8))
    v = rng.normal(size=x.shape[1])
    penalty = np.eye(x.shape[1]) * 0.02

    def evaluate(u):
        return conditional_loss(u, x, p, p.w / p.w.sum(), penalty)

    assert check_grad(lambda u: evaluate(u)[0], lambda u: evaluate(u)[1], v) < 3e-7


def test_curve_basis_allows_u_shape_and_saturation():
    b = Basis.build([-2.0, -1.0, 0.0, 1.0, 2.0])
    coef = np.array([1.0, 0.2, 0.2, 1.0])
    grid = np.array([-90, -10, -2, -1, 0, 1, 2, 10, 90])
    y = b.at(grid) @ coef
    assert np.all(np.diff(y[:5]) < 0)
    assert np.all(np.diff(y[4:]) > 0)
    assert abs(y[-1] - y[-2]) < 0.001
    assert ((b.integrate(np.zeros(1), np.ones(1)) @ coef)[0]) > 0
    assert np.linalg.eigvalsh(b.curve_penalty).min() > -1e-10
    with pytest.raises(ValueError):
        Feature.fit(7, np.full(10, 120.0), np.ones(10))
    with pytest.raises(ValueError):
        Feature.fit(106, np.arange(10.0), np.ones(10))


def test_wrist_and_cuff_quality():
    pattern = np.r_[np.full(360, 2), np.ones(960), np.full(120, 2)].astype("uint8")
    assert summarize({i: pattern for i in range(1, 9)})[-1] == 100
    assert np.isnan(summarize({1: pattern, 2: pattern})[-1])
    p = average_bp(pd.Series([100, 0, 110]), pd.Series([110, 0, 0]), pd.Series([0, 80, 130]))
    np.testing.assert_allclose(p, [105, np.nan, 120])
