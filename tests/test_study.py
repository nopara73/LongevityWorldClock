"""Synthetic records only. No raw survey files are needed for the checks."""

import numpy as np
import pandas as pd
import pytest
from scipy.optimize import check_grad

from lwc.age import linkage
from lwc.fit import Learner, conditional_loss
from lwc.masking import protect
from lwc.measure import average_bp
from lwc.medical import interpretation
from lwc.rank import Cluster, pairs
from lwc.reconstruct import complete, mfa, pairwise, predict
from lwc.screen import adjust, score
from lwc.screen import test_one as mortality_test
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
    p = pairs(d, adjustment="historical")
    assert set(zip(p.earlier, p.later, strict=True)) == {(0, 2), (0, 3), (2, 3), (4, 5)}
    assert p.c([3, 0, 2, 1, 4, 0, 0, 0]) == 1
    assert p.c(np.ones(len(d))) == 0.5
    assert p.c([2, 0, 2, 1, 0, 1, 0, 0]) == 0.625
    for col, val in (("age", np.nan), ("sex", 2), ("months", -1), ("dead", 2), ("weight", 0)):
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
    historical = pairs(f, adjustment="historical")
    n, old = independently_rank(f, x)
    assert n == len(historical.w) and old == pytest.approx(historical.c(x))
    assert len(p.w) > n
    c = p.c(x)
    from lwc.balance import AgeBalance
    from lwc.incidence import Followup

    frozen = AgeBalance.frozen(1)
    eta = frozen.evaluate(Followup.read(f), 1)
    w = (f.weight / f.groupby("wave").weight.transform("mean")).to_numpy()
    expected = {
        (i, j): w[i] * w[j] * 2 / (1 + np.exp(eta[i] - eta[j]))
        for i, r in enumerate(f.itertuples())
        if r.dead
        for j, z in enumerate(f.itertuples())
        if z.wave == r.wave and z.months > r.months
    }
    observed = {(i, j): v for i, j, v in zip(p.earlier, p.later, p.w, strict=True)}
    assert observed == pytest.approx(expected)
    assert c == pytest.approx(
        sum(v * ((x[i] > x[j]) + 0.5 * (x[i] == x[j])) for (i, j), v in expected.items())
        / sum(expected.values())
    )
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


def test_one_linked_person_requires_neither_age_span_nor_deaths():
    frame = people(3).assign(sex=[1, 2, 2], age=72, dead=[0, np.nan, 0], months=[12, np.nan, 13])
    x = pd.DataFrame({53: [0.1, 0.2, np.nan]}, index=frame.index)
    w = x.notna().astype(float)
    values = linkage(
        frame,
        x,
        w,
        {53: dict(name="Grip", unit="kgf")},
        [53],
        {53: dict(source="demo", detail="demo")},
    )
    yes, no = values[0]["by_sex"]
    assert yes["available"] and yes["total"] == 1 and not no["available"]
    sample = mortality_test(frame, x, w, dict(metric=53, sex=1, name="Grip"))
    assert sample["reason"] == "No deaths in development"
    assert adjust([sample])[0]["q"] == 1


def test_delayed_entry_and_no_age_curve_restriction():
    f = people(5).assign(
        wave="study",
        age=71,
        dead=[1, 1, 1, 0, 1],
        months=[5, 12, 156, 360, 350],
        weight=1.0,
        entry_months=[0, 0, 24, 12, 180],
    )
    P = pairs(f)
    # The 5-month death cannot be compared to an as-yet unenrolled person.
    # The 350-month death still counts.
    assert set(zip(P.earlier, P.later, strict=True)) == {(0, 1), (2, 3), (4, 3)}
    values = np.arange(len(f), dtype=float)
    n, c = independently_rank(f, values)
    assert n == 3 and P.c(values) == pytest.approx(c)
    with pytest.raises(ValueError, match="delayed entry"):
        pairs(f.assign(entry_months=8))


def test_zero_month_death_in_a_study_with_delayed_entry():
    # Month zero means within the first month for these public records.
    frame = people(3).assign(
        wave="study", age=71, dead=[1, 0, 0], months=[0, 10, 20], entry_months=[0, 0, 2], weight=1.0
    )
    p = pairs(frame)
    assert list(zip(p.earlier, p.later, strict=True)) == [(0, 1)]
    assert independently_rank(frame, [2, 1, 0]) == (1, 1.0)


def test_cubic_curve_accounts_for_the_entire_space_and_separates_folds():
    from scipy.stats import f as fisher

    from lwc.turn import PENALTIES

    f = people(700).assign(wave="A", age=55, weight=1.0, psu=np.arange(700), stratum=1)
    rng = np.random.default_rng(731)
    x = pd.DataFrame({777: rng.normal(size=len(f))}, index=f.index)
    f["months"] = np.exp(-x[777].abs() + rng.normal(size=len(f)))
    f["dead"] = 1
    r = mortality_test(f, x, x * 0 + 1, dict(metric=777, sex=1, name="mock"))
    assert r["shape"] == "single-turn" and r["direction"] == "tails"
    assert r["rank"] == r["variance_rank"] == 10
    assert r["p"] < 0.005 and r["c"] > 0.6
    nu, k = r["design_df"], r["rank"]
    expected = fisher.sf(
        (r["margin"] / r["margin_se"]) ** 2 * (nu - k + 1) / (nu * k), k, nu - k + 1
    )
    assert r["p"] == pytest.approx(expected)
    assert r["curve"]["penalty"] == PENALTIES[np.argmin(r["loss"])]
    assert len(r["folds"]) == 5
    z = np.empty(len(f))
    for row in r["folds"]:
        held = folds(f) == row["fold"]
        z[held] = score(x[777].to_numpy()[held], row)
        assert row["penalty"] == PENALTIES[np.argmin(row["loss"])]
    p = pairs(f)
    q = p.selected(folds(f)[p.earlier] == folds(f)[p.later])
    assert r["pairs"] == len(q.w) < r["training_pairs"] == len(p.w)
    assert r["c"] == pytest.approx(q.c(z))
    # Changing a held fold's readings, event times and sampling weights
    # cannot affect that fold's fitted curve or choice of smoothing.
    change = folds(f) == 0
    f.loc[change, "months"] = 1 / f.loc[change, "months"]
    x.loc[change, 777] *= 100
    wt = x * 0 + 1
    wt.loc[change, 777] = 8.0
    other = mortality_test(f, x, wt, dict(metric=777, sex=1, name="mock"))
    for field in ("curve", "loss", "penalty"):
        assert other["folds"][0][field] == r["folds"][0][field]


def test_single_turn_and_low_rank_inputs():
    from lwc.turn_checks import artificial

    for key in ("trough", "j", "increasing", "plateau", "peak", "binary_null"):
        f, x, w = artificial(key, 438035)
        r = mortality_test(f, x, w, dict(metric=-1, sex=1, name="artificial"))
        lo, hi = r["curve"]["support"]
        values = score(np.linspace(lo - 1, hi + 1, 20001), r)
        diff = np.diff(values)
        assert np.count_nonzero(np.diff(np.sign(diff[abs(diff) > 1.0e-10]))) <= 1
        assert values[0] == pytest.approx(score([lo], r)[0])
        assert values[-1] == pytest.approx(score([hi], r)[0])
        if key == "binary_null":
            assert r["rank"] == r["variance_rank"] == 1
        elif key in ("trough", "peak"):
            assert r["direction"] == ("tails" if key == "trough" else "middle")
            assert r["p"] < 0.05
    z = mortality_test(f, x * 0, w, dict(metric=-1, sex=1, name="constant"))
    assert z["c"] is None and z["p"] is None


def test_medical_consistency_is_a_separate_filter():
    def check(expected, direction, plateaus=(0, 1)):
        row = dict(
            predicts=True,
            direction=direction,
            median=0.5,
            plateaus=plateaus,
            arms=[dict(supported=True), dict(supported=True)],
        )
        return interpretation(row, dict(expected=expected))[0]

    assert not check(["high"], "low")
    assert not check(["range"], "high")
    assert check(["range"], "high", (0.5, 1)) and check(["range"], "low", (0, 0.5))
    assert check(["range"], "tails")
    assert not check(["range"], "middle")
    assert not check(["low"], "tails")
    assert not check(["unclear"], "high")
    case = dict(
        predicts=True,
        direction="tails",
        bend=3.0,
        median=5.0,
        curve={"coefficients": [0.0, 0.1]},
        arms=[None, dict(supported=True, adverse="high")],
    )
    assert interpretation(case, dict(expected=["high"]))[0]
    assert not interpretation(case, dict(expected=["range"]))[0]
    assert not interpretation(case, dict(expected=["high"]), strict=True)[0]
    assert not interpretation(case, dict(expected=["low"]))[0]
    case["curve"]["coefficients"] = [0.0, -0.1]
    assert not interpretation(case, dict(expected=["high"]))[0]


def test_adjust_separately_without_inverting():
    data = [
        dict(sex=1, c=0.59, p=0.03),
        dict(sex=1, c=0.25, p=0.0001),
        dict(sex=1, c=0.55, p=None),
        dict(sex=2, c=0.58, p=0.035),
        dict(sex=2, c=0.55, p=None),
    ]
    result = adjust(data)
    assert [r["predicts"] for r in result] == [True, False, False, False, False]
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


def spline_value(curve, x):
    """Evaluate a frozen cubic by de Boor's algorithm without the training stack."""
    from bisect import bisect_right

    lo, hi = curve["support"]
    v = min(hi, max(lo, x))
    u = (v - lo) / (hi - lo)
    if "rfm_offset" in curve:
        a = curve["rfm_offset"]
        u *= (a - hi) / (a - v)
    knots, c = curve["knots"], curve["coefficients"]
    if u == 1.0:
        return c[-1]
    k = bisect_right(knots, u) - 1
    v = c[k - 3 : k + 1]
    for r in range(1, 4):
        for j in range(3, r - 1, -1):
            i = k - 3 + j
            a = (u - knots[i]) / (knots[i + 4 - r] - knots[i])
            v[j] = (1 - a) * v[j - 1] + a * v[j]
    return v[3]


@pytest.mark.parametrize("sex", [1, 2])
def test_reversible_scales_share_one_test_on_the_same_rows(sex):
    from lwc.screen import screen
    from lwc.turn import describe

    n = 420
    f = people(n)
    f["sex"] = sex
    f["psu"] = np.arange(n) // 4
    z = 0.31 + np.random.default_rng(303).uniform(0.0, 0.76, n)
    a = 64 + 12 * (sex - 1)
    data = pd.DataFrame({31: z, 6636: a - 20 / z}, index=f.index)
    w = pd.DataFrame({k: f.weight for k in data})
    rows = [dict(sex=sex, metric=k, name=str(k), unit="ratio") for k in (6636, 31)]
    other, primary = screen(f, data, w, rows)
    assert other["shared_test"] == 31 and primary["p"] is not None
    assert other["q"] == primary["q"] == primary["p"]
    for first, second in zip([primary, *primary["folds"]], [other, *other["folds"]], strict=True):
        values = np.linspace(0.25, 1.1, 150)
        np.testing.assert_allclose(score(values, first), score(a - 20 / values, second), atol=1e-11)
        for r, axis in [(first, values), (second, a - 20 / values)]:
            np.testing.assert_allclose(
                score(axis, r), [spline_value(r["curve"], x) for x in axis], atol=1e-11
            )
            assert describe(r["curve"])["direction"] == r["direction"]
    for col in (data, w):
        col.iloc[0, 1] += 1
        with pytest.raises(ValueError, match="same test"):
            screen(f, data, w, rows)
        col.iloc[0, 1] -= 1


def test_martin_ldl_missing_lipids_never_load_a_lookup(monkeypatch):
    from lwc import assays

    def unexpected():
        raise AssertionError("No eligible fasting result")

    monkeypatch.setattr(assays, "_martin_factors", unexpected)
    non_hdl = pd.Series([45.0, np.nan, 62.0])
    tg = pd.Series([np.nan, 56.0, 401.0])
    assert assays.martin_ldl(non_hdl, tg).isna().all()
    with pytest.raises(ValueError, match="different examinations"):
        assays.martin_ldl(non_hdl, tg.iloc[::-1])


def test_age_balancing_with_fractional_ages_delayed_entry_and_new_waves():
    from lwc.balance import AgeBalance
    from lwc.incidence import GRID, Followup

    model = AgeBalance(1, np.linspace(-1.1, 2.0, len(GRID)).tolist(), {})
    d = people(4).assign(
        wave="new",
        age=[30, 30, 70, 79],
        exam_age=[30.0, 30.8, 70.5, 79.4],
        weight=1,
        months=[1, 5, 6, 7],
        entry_months=[0, 0, 1, 2],
        dead=[1, 1, 0, 0],
    )
    ps = pairs(d, adjustment=model)
    assert set(zip(ps.earlier, ps.later, strict=True)) == {(0, 1), (1, 2), (1, 3)}
    assert ps.w[0] > 1 and ps.w[1] > ps.w[0]
    z = model.evaluate(Followup.read(d), 1)
    # Under the age-only null the mass assigned to either order is equal.
    i, j = ps.earlier, ps.later
    prior = 1 / (1 + np.exp(z[j] - z[i]))
    np.testing.assert_allclose(ps.w * prior, (2 - ps.w) * (1 - prior))
    with pytest.raises(ValueError, match="Mismatched sex"):
        pairs(d.assign(sex=2), adjustment=model)


def test_small_training_fold_preserves_variation_and_weight_units():
    from lwc.reconstruct import detrend

    d = people(5).assign(wave="one", age=[25, 37, 51, 63, 74])
    z = np.array([-0.2, 0.2, 0.5, -0.65, 0.6])[:, None]
    w = d.weight.to_numpy()
    residual = detrend(z, d, w, True)
    assert np.std(residual) > 0.01
    assert abs(w @ residual[:, 0]) < 1e-12
    np.testing.assert_allclose(residual, detrend(z, d, 30 * w, True), atol=1e-12)
