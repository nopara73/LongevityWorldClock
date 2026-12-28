"""Independent checks for the Step 12 decision score."""

import numpy as np
import pytest
from scipy.integrate import quad
from scipy.optimize import isotonic_regression
from scipy.stats import truncnorm

from research.bounded import bounded_rms, interpolate, one_valley
from research.extrapolation import diffusion, profile
from research.rms import curve, illustration, mean_se


def test_full_second_moment_and_extreme_tails():
    m = np.array([-3.2, -0.5, 0, 5, 10, 12.5, 14, 0.1, 3])
    s = np.array([1, 0.5, 5, 1, 3, 1, 2, 0.01, 20])
    mu, var = truncnorm.stats(-m / s, (10 - m) / s, loc=m, scale=s, moments="mv")
    np.testing.assert_allclose(bounded_rms(m, s, 10), np.hypot(mu, np.sqrt(var)), rtol=1e-10)
    # With the mean far outside the interval ordinary CDF subtraction underflows.
    # Substitute t = distance from the nearer boundary in units of 1/k.
    for k in (50, 1e4, 1e9):

        def density(t, k=k):
            return np.exp(-t - 0.5 * (t / k) ** 2)

        norm = quad(density, 0, np.inf)[0]
        second = quad(lambda t: t**2 * density(t), 0, np.inf)[0]
        expect = np.sqrt(second / norm) / k
        np.testing.assert_allclose(bounded_rms(-k, 1, 10), expect, rtol=1e-10)
        upper = np.sqrt(quad(lambda t, k=k: (10 - t / k) ** 2 * density(t), 0, np.inf)[0] / norm)
        np.testing.assert_allclose(bounded_rms(10 + k, 1, 10), upper, rtol=1e-10)
    np.testing.assert_allclose(bounded_rms(3, 1e14, 10), 10 / np.sqrt(3), rtol=1e-11)
    np.testing.assert_array_equal(bounded_rms([-100, 2, 100], 0, 10), [0, 2, 10])
    assert 0 < bounded_rms(-4, 0.3, 10) < bounded_rms(0, 0.3, 10)
    assert bounded_rms(17, 0.5, 10) < 10
    for args in [(3, -1, 10), (0, 1, 0), (np.nan, 1, 4), (2, np.inf, 4)]:
        with pytest.raises(ValueError):
            bounded_rms(*args)


def test_minimum_over_all_splits_and_between_nodes():
    rng = np.random.default_rng(731)
    for raw in ([1, 1, 1], [0, 1, 2], [2, 1, 0], [3, 1, 2, 0, 5], [1, 5, 1], *rng.random((10, 21))):
        raw = np.asarray(raw, dtype=float)
        brute = []
        for j in range(len(raw) + 1):
            left = isotonic_regression(raw[:j], increasing=False).x if j else []
            right = isotonic_regression(raw[j:]).x if j < len(raw) else []
            brute.append(sum((raw - np.r_[left, right]) ** 2))
        y, split = one_valley(raw)
        assert brute[split] == pytest.approx(min(brute))
        assert sum((raw - y) ** 2) == pytest.approx(min(brute))
        x = np.cumsum(rng.uniform(0.05, 3, len(raw)))
        f = interpolate(x, y)
        z = f(np.linspace(x[0], x[-1], 801))
        signs = np.sign(np.diff(z))
        assert np.all(np.diff(signs[signs != 0]) >= 0)
    with pytest.raises(ValueError):
        interpolate([1, 2, 3], [0, 1, 0])


def test_one_score_per_reading_with_separate_extrapolation():
    m = dict(
        smooth=dict(x=[3, 5, 7], y=[-1, 0, 1], slope=[0.5, 0.5, 0.5]),
        rms=dict(
            month=12,
            origin=6,
            bounds=[3, 7],
            grid=[3, 5, 7],
            se=[1, 1, 1],
            slopes=[-0.5, -0.5],
            covariance=[[[1, 0.1], [0.1, 0.04]]] * 2,
            diffusion=dict(tau2=0.75),
            illustration=dict(bounds=[4, 8]),
        ),
    )
    assert illustration(m) == (4, 7)
    loss, se = mean_se(m, [4, 5, 7])
    np.testing.assert_allclose(loss, [6.5, 6, 5])
    np.testing.assert_allclose(se, [1, 1, 1])
    c = curve(m)
    assert c.minimum() == [7, 7]
    assert c.at(5) == pytest.approx(float(bounded_rms(6, 1, 12)))
    with pytest.raises(ValueError):
        c.at(2)
    with pytest.raises(ValueError):
        mean_se(m, 7.1)
    with pytest.raises(TypeError):
        curve(m, age=40)
    loss, se = mean_se(m, [1, 4, 7, 9], extrapolate=True)
    np.testing.assert_allclose(loss, [8, 6.5, 5, 4])
    np.testing.assert_allclose(se**2, [1 - 0.4 + 0.16 + 2, 1, 1, 1 + 0.4 + 0.16 + 2])
    extended = curve(m, extend=(1, 18))
    probes = np.linspace(3, 7, 1037)
    np.testing.assert_allclose(extended.at(probes), c.at(probes), atol=1e-11)
    assert extended.minimum()[0] > 7
    assert np.all(np.diff(extended.y[: extended.split + 1]) <= 0)
    assert np.all(np.diff(extended.y[extended.split :]) >= 0)


def test_innovations_reml_matches_dense_integrated_wiener_covariance():
    rng = np.random.default_rng(477)
    x = np.repeat(np.linspace(2, 9, 24), [3, 1, 2] * 8)
    ages = np.column_stack([np.ones(len(x)), rng.normal(size=(len(x), 2))])
    lost = (x - 6) ** 2 + ages[:, 1] + rng.normal(size=len(x))
    cost, df, span = profile(x, ages, lost)
    z = (x - min(x)) / span
    a, b = np.minimum.outer(z, z), np.maximum.outer(z, z)
    kernel = a**2 * (3 * b - a) / 6
    q = np.linalg.qr(np.column_stack([ages, z]), mode="complete")[0][:, -df:]
    assert df == len(x) - 4
    for ratio in (0, 0.1, 1e2, 1e6):
        cov = np.eye(df) + ratio * (q.T @ kernel @ q)
        y = q.T @ lost
        noise = y @ np.linalg.solve(cov, y) / df
        truth = np.linalg.slogdet(cov)[1] + df * np.log(noise)
        np.testing.assert_allclose(cost(ratio), (truth, noise), atol=1e-8)
    # d³ and the fitted slope diffusion must respond inversely to a unit change.
    t = diffusion(x, ages, lost)
    converted = diffusion(10 * x + 17, ages, lost)
    assert t["tau2"] > 0 and t["gain"] > 0
    assert converted["tau2"] * 1000 == pytest.approx(t["tau2"], rel=2e-5)


@pytest.mark.parametrize("duplicate", [False, True])
def test_zero_noise_limit_agrees_with_restricted_covariance(duplicate):
    x = np.linspace(0, 1, 15)
    if duplicate:
        x = np.r_[x, x[3]]
    y = (x - 0.4) ** 2
    cost, df, _ = profile(x, np.ones((len(x), 1)), y)
    a, b = np.minimum.outer(x, x), np.maximum.outer(x, x)
    kernel = a**2 * (3 * b - a) / 6
    q = np.linalg.qr(np.column_stack([np.ones(len(x)), x]), mode="complete")[0][:, -df:]
    cov = q.T @ kernel @ q
    tau2 = (q.T @ y) @ np.linalg.pinv(cov, rcond=1e-12) @ (q.T @ y) / df
    value, scale = cost(np.inf)
    assert scale == pytest.approx(tau2, rel=1e-8)
    if duplicate:
        assert value == -np.inf
        d = diffusion(x, np.ones((len(x), 1)), y)
        assert d["boundary"] == "unbounded likelihood"
        assert d["noise"] == 0 and d["gain"] is None
        assert d["tau2"] == pytest.approx(tau2)
        y[-1] += 0.1
        assert profile(x, np.ones((len(x), 1)), y)[0](np.inf)[0] == np.inf
    else:
        reference = np.linalg.slogdet(cov)[1] + df * np.log(tau2)
        assert value == pytest.approx(reference, abs=1e-8)


def test_nearly_singular_curvature_profile_keeps_duplicate_contrasts():
    rng = np.random.default_rng(108)
    x = rng.integers(0, 40, 3000)
    age = rng.normal(size=(len(x), 3))
    lost = 3 * x + age[:, 0] + rng.normal(size=len(x))
    objective, df, _ = profile(x, age, lost)
    # In the limit, one free level per reading leaves only within-reading
    # variation and the age terms. Two levels already belong to the fixed fit.
    design = np.column_stack((np.eye(40)[x], age))
    e = lost - design @ np.linalg.lstsq(design, lost, rcond=None)[0]
    a, b = (objective(np.exp(v)) for v in (36, 40))
    assert b[0] - a[0] == pytest.approx((40 - 2) * 4, rel=1e-6)
    assert a[1] == pytest.approx(e @ e / df, rel=1e-8)
