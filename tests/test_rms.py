"""Independent checks for the Step 12 decision score."""

import numpy as np
import pytest
from scipy.integrate import quad
from scipy.optimize import isotonic_regression
from scipy.stats import truncnorm

from research.bounded import bounded_rms, interpolate, one_valley
from research.rms import age_row, curve, illustration, mean_se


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


def test_uncentered_age_fit_and_quantifiable_support():
    m = dict(
        age_knots=[20, 40, 60],
        age_marker=[5, 0, 0],
        smooth=dict(x=[-2, 0, 2], y=[-1, 0, 1], slope=[0.5, 0.5, 0.5]),
        rms=dict(
            month=12,
            origin=[6, 0, 0],
            bounds=[3.5, 9],
            local=[4, 8],
            grid=[-2, 0, 2],
            rotation=[[0.6, 0, 0]],
            influence=[[0.8, 0]] * 3,
            illustration=dict(age=40, bounds=[3, 8]),
        ),
    )
    assert len(age_row(m, 40)) == 3
    assert illustration(m) == (4, 7)
    loss, se = mean_se(m, [4, 5, 7], age=40)
    np.testing.assert_allclose(loss, [6.5, 6, 5])
    np.testing.assert_allclose(se, [1, 1, 1])
    c = curve(m, age=40)
    assert c.minimum() == [7, 7]
    assert c.at(5) == pytest.approx(float(bounded_rms(6, 1, 12)))
    with pytest.raises(ValueError):
        c.at(3.4)
    with pytest.raises(ValueError):
        mean_se(m, 7.1, age=40)
    with pytest.raises(ValueError):
        curve(m, age=18)
