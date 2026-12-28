"""Checks for the shape-restricted screen and the separate survival estimates."""

import numpy as np
import pytest
from scipy.interpolate import CubicHermiteSpline, make_smoothing_spline

from research.calibrate import artificial
from research.curves import mesh, pilot_influence, predictions, summary
from research.fit import Set, marker, shape_score
from research.implications import contrast, shape
from research.search import collect, winner
from research.smoothing import PENALTIES, Problem, constrained, solve, subset


def test_restricted_score_agrees_with_search_over_admissible_slopes():
    angle = np.arange(20000) * np.pi / 10000
    basis = np.column_stack([np.cos(angle), np.sin(angle)])
    basis = basis[(basis[:, 0] >= -1e-12) | (basis.sum(axis=1) <= 1e-12)]
    rng = np.random.default_rng(1973)
    counts = 0
    for _ in range(50):
        v = rng.normal(size=(5, 2))
        V = v.T @ v
        h = rng.normal(size=2)
        expected = np.max(np.maximum(basis @ h, 0) ** 2 / np.sum((basis @ V) * basis, axis=1))
        actual = shape_score(h, V)
        np.testing.assert_allclose(actual, expected, rtol=2e-6, atol=1.0e-7)
        full = h @ np.linalg.solve(V, h)
        assert 0 <= actual <= full + 1.0e-9
        counts += actual < full - 1.0e-8
    assert 0 < counts < 50
    assert shape_score([-1.0, 2.0], np.eye(2)) == 4.5
    assert shape_score([1.0, -2.0], np.eye(2)) == 5.0


def test_pilot_matches_independent_cubic_smoothing_spline():
    rng = np.random.default_rng(8)
    x = np.round(np.sort(rng.uniform(-3, 6, 110)), 11)
    y = rng.normal(size=len(x))
    model = Problem(x, y, np.ones((len(x), 1)))
    probe = np.linspace(x[0], x[-1], 1001)
    for lam in (0.001, 0.1, 5):
        ref = make_smoothing_spline(x, y, lam=lam)
        model.system(lam)
        model.solve()
        np.testing.assert_allclose(model.fit(probe), ref(probe), atol=1e-7)


def test_confidence_grid_tolerates_only_basis_rounding():
    x = np.arange(-4, 5) / 3
    m = Problem(x, 2 * x + 1, np.ones((len(x), 1)))
    m.system(0.01)
    ends = x[[0, -1]]
    np.testing.assert_allclose(pilot_influence(m, ends).T @ m.y, 2 * ends, atol=1e-9)
    with pytest.raises(AssertionError):
        pilot_influence(m, ends + 0.01)


def test_tight_knots_and_strong_smoothing_keep_linear_trends_exact():
    x = np.unique(np.r_[np.linspace(-1.0, 1.0, 101), 0.2 + np.arange(1, 20) * 1e-9, 15.0])
    y = -8.0 + 0.29 * x
    m = Problem(x, y, np.ones((len(x), 1)))
    m.system(len(x) * 1e4)
    t = np.array([-0.9, -0.1, 0.2, 5, 13])
    jac = pilot_influence(m, t)
    np.testing.assert_allclose(m.fit(x), y, atol=1e-9, rtol=0)
    np.testing.assert_allclose(jac.T @ y, 0.29 * t, atol=1e-9, rtol=0)


def test_centered_steps_recover_the_constrained_solution_with_a_long_tail():
    # A strictly increasing response projected onto decreasing functions
    # is constant at the mean. The same constant also minimizes curvature.
    x = np.r_[np.linspace(-2, 2, 241), 15.0, 86.0, 284.0]
    y = np.arctan(x) * 30
    f = Problem(x, y, np.ones((len(x), 1)))
    f.system(32 * len(x))
    constrained(f, -np.ones(len(f.d)), predictor_steps=0)
    assert f.slope.max() <= 1.0e-6
    assert f.cost() == pytest.approx(np.sum((y - y.mean()) ** 2), abs=1.0e-4)
    np.testing.assert_allclose(f.fit(x), y.mean(), atol=1.0e-5)


def test_influence_includes_age_and_matches_perturbed_response():
    rng = np.random.default_rng(1732)
    x = rng.normal(size=125)
    a = np.column_stack([np.ones(len(x)), rng.normal(size=(len(x), 4))])
    y = rng.normal(size=len(x))
    points = np.linspace(-1.5, 1.5, 19)
    problem = Problem(x, y, a)
    problem.system(0.35)
    gradients = pilot_influence(problem, points)
    np.testing.assert_allclose(a.T @ gradients, 0, atol=1e-11)
    second = y + rng.normal(size=len(y))
    other = Problem(x, second, a)
    other.system(0.35)
    other.solve()
    np.testing.assert_allclose(
        gradients.T @ second, other.fit(points) - other.fit(0.0), atol=1.0e-8
    )


@pytest.mark.parametrize("mode", ["increase", "decrease", "peak", "valley", "bumps"])
def test_only_monotonic_or_one_interior_survival_peak(mode):
    rng = np.random.default_rng(93)
    x = np.repeat(np.linspace(-2.5, 2.5, 81), 3)
    age = np.full(len(x), 50.0)
    signal = {
        "increase": x,
        "decrease": -x,
        "peak": -(x**2),
        "valley": x**2,
        "bumps": np.cos(4 * x),
    }
    y = signal[mode] + 0.01 * rng.normal(size=len(x))
    c, model, folds, scores = solve(age, x, y, np.arange(len(x)) // 3)
    assert folds == 5 and scores.shape == PENALTIES.shape
    assert len(model.ux) == 81
    d = c.spline.derivative().c[: len(model.d)]
    nz = d[np.abs(d) > 1e-8]
    assert np.all(np.diff(np.sign(nz)) <= 0)
    if mode == "peak":
        assert c.turn is not None and abs(c.turn) < 0.05
    if mode in ("increase", "decrease"):
        assert c.turn is None
    xref = np.linspace(-2.0, 2.0, 2001)
    grid = np.linspace(-2.0, 2.0, 21)
    if c.turn is not None and abs(c.turn * model.norm) < 2:
        grid = np.unique(np.r_[grid, c.turn * model.norm])
    fit = mesh(c, model.norm, 1.0, grid)
    published = CubicHermiteSpline(fit["x"], fit["y"], fit["slope"])
    np.testing.assert_allclose(
        published(xref), c.spline(xref / model.norm) - c.spline(0.0), atol=6e-5
    )
    z = published(xref, 1)
    assert np.all(np.diff(np.sign(z[abs(z) > 1.0e-8])) <= 0)


def test_nonlinear_terms_are_built_on_readings_before_joint_age_adjustment():
    f = artificial(238)
    f.value[:] = np.round(f.age * 0.4 + f.value, 1)
    ids = np.arange(len(f))
    fitted = Set(f, ids)
    raw = marker(f.value, np.quantile(f.value, [0.005, 0.5, 0.995]))
    np.testing.assert_allclose(fitted.x, raw - fitted.q @ (fitted.q.T @ raw))
    train = ids % 5 != 0
    p, z, _ = subset(f.age, f.value, f.time, train)
    assert p.center == np.median(f.value[train])
    np.testing.assert_allclose(z * p.norm + p.center, f.value)
    assert len(p.ux) == len(np.unique(f.value[train]))


def test_aggregate_readings_permit_paired_contrasts():
    f = artificial(225)
    w = max(collect(f)[0], key=lambda row: row["stat"])
    _, d = winner(f, w["month"])
    r = dict(winning=w, model=d.details, seed=499)
    s = summary(f, r)
    m = {"smooth": s}
    assert shape(m)["direction"] != "middle"
    assert s["max_error"] <= 5.0e-5
    same = contrast(m, 1, 0.25, 0.25)
    assert same == dict(delta=0, lo=0, hi=0)
    a, b = contrast(m, 1, 0.25, -0.5), contrast(m, 1, -0.5, 0.25)
    assert a["lo"] <= a["delta"] <= a["hi"]
    np.testing.assert_allclose([a["delta"], a["lo"]], [-b["delta"], -b["hi"]])
    with pytest.raises(ValueError, match="range"):
        predictions(s, np.array([s["x"][-1] + 2.0]))


def test_flat_shape_does_not_collapse_pilot_uncertainty():
    flat = dict(
        x=[-1, 0, 1],
        y=[0, 0, 0],
        slope=[0, 0, 0],
        nodes=[-1, 0, 1],
        pilot=[0.1, 0, -0.2],
        factor=[[0.3], [0], [-0.3]],
        multiplier=2.0,
    )
    delta, lo, hi = predictions(flat, -1.0, 1.0)
    assert delta == 0 and lo < 0 < hi
    assert (lo, hi) == pytest.approx((-0.9, 1.5))
    left, right = np.nextafter([-1.0, 1.0], [-np.inf, np.inf])
    assert predictions(flat, left, right) == pytest.approx((delta, lo, hi))
    with pytest.raises(ValueError, match="range"):
        predictions(flat, 0, 1.0001)


def test_every_measurement_has_a_protocol_and_a_review_label():
    from lwc.screen import seen_rows
    from research.context import PROTOCOL
    from research.intake import availability
    from research.passages import passages
    from research.plain import NOUN

    for k in {r["metric"] for r in seen_rows(availability())}:
        assert PROTOCOL[k] and NOUN[k] and passages(k)["assessment"]["doc"]
    for k in (93, 1224, 1229, 1230):
        assert any(r["compare"] and r["doc"] == 30 for r in passages(k)["additional"])


def test_reviewer_gets_only_supported_intervals_in_their_own_units():
    from research.review import source_text

    context = dict(age=60, settings=["community"])
    case = dict(
        sex=1,
        context=context,
        comparison_unit="10³/µL",
        changes=[
            dict(readings=[0.2, 0.15, 0.05], supported=[[0.2, 0.15]], resolved=True, flat=False),
            dict(readings=[0.05, 0.025], supported=[], resolved=False, flat=False),
        ],
    )
    docs = dict(
        assessment=dict(doc=1, locator="sample", text="example", compare=False),
        additional=[],
        scope="",
    )
    text = source_text("Illustrative values in cells/µL.", [case], docs)
    assert "in 10³/µL: 0.2 → 0.15." in text
    assert "0.05" not in text and "0.025" not in text


def test_intermediate_support_does_not_claim_a_benefit_at_the_boundary():
    from research.plain import description, profile

    arm = dict(readings=[1.004, 1.02, 1.035], supported=[[1.004, 1.02]], flat=False, resolved=True)
    facts = dict(changes=[arm], unit="", setting=["community"])
    case = dict(sex=1, profile=profile(142, facts), changes=[arm], comparison_unit="")
    text = description(142, [case])
    assert "longer survival at 1.02 than at 1.004" in text
    assert "uncertain" in text and "up to 1.035" not in text
