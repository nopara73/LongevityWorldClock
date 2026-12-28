"""Separate tests for the solver, band selection and the two released equations."""

import numpy as np
import pytest

from lwc.curvature import BANDS, choose, comparisons, describe, validate, zones
from lwc.files import RESULTS, read_json, sha256
from lwc.fit import Learner, bounds, conditional_loss, solve
from lwc.known_shapes import IDS, SCENARIOS, second_effect, simulate, summarize
from lwc.rank import Pairs, pairs
from lwc.score import contribution, formula
from lwc.shapes import Basis, Training
from lwc.train import serialize


def test_per_curve_penalties_align_with_selected_blocks():
    f, x = simulate(900, 1.0, 53)
    shape = Training.fit(f, x, IDS)
    learn = Learner.build(shape, x, pairs(f))
    # Reverse order and leave out a column. Mixing up the order changes the fit.
    q = [2, 0]
    common = learn.smooth(q, (0.25, 10.0))
    np.testing.assert_array_equal(common, learn.smooth(q, (0.25, [10.0, 10.0])))
    rho = [1, 0.01]
    full = 0.25 * (learn.mag + learn.uncertainty)
    for j, value in zip(q, rho, strict=True):
        ix = np.ix_(shape.columns[j], shape.columns[j])
        full[ix] += 0.25 * value * learn.curv[ix]
    cols = shape.indices(q)
    beta = solve(
        learn.data.smooth[:, cols], learn.pairs, full[np.ix_(cols, cols)], bounds(shape, q)
    )
    # Independent optimization in the original coordinates with explicit
    # linear inequalities. The unconstrained pilot here has an extra turn.
    from scipy.linalg import block_diag
    from scipy.optimize import LinearConstraint, minimize

    blocks = []
    for j, v in zip(q, np.split(beta, [shape.features[q[0]].basis.size]), strict=True):
        b = shape.features[j].basis
        rate = b.rates[0]
        all_splits = [np.vstack((-rate[:i], rate[i:])) for i in range(1, len(rate))]
        blocks.append(min(all_splits, key=lambda d: np.diff(b.knots) @ np.minimum(d @ v, 0) ** 2))
    C = block_diag(*blocks)
    assert (C @ beta < 0).any()
    fit = minimize(
        conditional_loss,
        np.zeros_like(beta),
        args=(
            learn.data.smooth[:, cols],
            learn.pairs,
            learn.pairs.w / learn.pairs.w.sum(),
            full[np.ix_(cols, cols)],
        ),
        method="SLSQP",
        jac=True,
        constraints=LinearConstraint(C, 0, np.inf),
        options={"ftol": 1e-13, "maxiter": 500},
    )
    assert fit.success
    actual = learn.smooth(q, (0.25, rho))
    np.testing.assert_allclose(fit.x, actual, atol=3e-5)
    assert np.min(C @ actual) >= -1e-10
    assert not np.allclose(beta, common)
    for invalid in ([1], [1, 2, 3], [1, -1], [np.nan, 1], np.inf):
        with pytest.raises(ValueError):
            learn.smooth(q, (0.25, invalid))


def test_single_minimum_is_enforced_between_knots_and_in_both_tails():
    rng = np.random.default_rng(111)
    for n in (3, 4, 5):
        for _ in range(10):
            knots = np.cumsum(rng.uniform(0.18, 2, n)) - 2
            b = Basis.build(knots)
            for j in range(1, n - 1):
                rates = rng.uniform(0.01, 1, n - 1)
                rates[:j] *= -1
                pilot = b.rates[1] @ rates
                R, d = b.cone(pilot)
                np.testing.assert_allclose(R @ d, pilot, atol=1e-10)
                for i in range(n):
                    weights = d.copy()
                    if i < n - 1:
                        weights[i] = 0
                    beta = R @ weights
                    b.certify(beta)
                    values = b.at(np.linspace(-12, 12, 3001)) @ beta
                    slope = np.diff(values)
                    signs = np.sign(slope[abs(slope) > 1e-10])
                    assert (np.diff(signs) >= 0).all()
    bad = b.rates[1] @ [-1, 1, -1, 1]
    with pytest.raises(ArithmeticError):
        b.certify(bad)


def test_only_measured_current_target_enters_validation():
    # Include exact boundary ties, interactions in both orders and a missing reading.
    z = np.array([-1.0, -0.5, 0.5, 1.0, np.nan])
    p = Pairs(
        np.array([0, 1, 2, 3, 0, 2, 4, 0]),
        np.array([2, 0, 1, 2, 3, 4, 1, 4]),
        np.ones(8),
        len(z),
    )
    bands = comparisons(p, zones(z, [-1, 0, 1]))
    assert [np.flatnonzero(k).tolist() for k in bands] == [[0, 1], [2], [3]]
    train, x = simulate(800, 1.0, 31)
    shape = Training.fit(train, x, IDS)
    learn = Learner.build(shape, x, pairs(train))
    test, y = simulate(500, 1.0, 32)
    y[IDS[1]] = np.nan
    rows = validate(learn, pairs(test), shape.transform(y), IDS, 0.25, [10.0, 0.1])
    assert all(rows[1][b]["pairs"] == 0 for b in BANDS)
    assert rows[0]["middle"]["pairs"] > 0


def test_validation_balances_bands_and_rejects_unstable_weakening():
    grid = [10.0, 1.0, 0.1]

    def record(low):
        def band(weight, values):
            return dict(pairs=weight, weight=weight, correct=(weight * np.array(values)).tolist())

        return dict(
            low=band(50, low), middle=band(10000, [0.75, 0.73, 0.73]), high=band(50, [0.6] * 3)
        )

    good = record([0.50, 0.65, 0.65])
    result = choose([good] * 5, grid)
    assert result["rho"] == 1.0
    assert result["balanced"] == pytest.approx([1.85 / 3, 1.98 / 3, 1.98 / 3])
    # The sole favorable fold cannot force a bend on the other four.
    weak = record([0.5, 0.5, 0.5])
    decision = choose([good, weak, weak, weak, weak], grid)
    assert decision["best"] == 1 and decision["chosen"] == 0
    absent = dict(weak, low=dict(pairs=0, weight=0, correct=[0.0] * 3))
    fallback = choose([good, absent, absent, absent, absent], grid)
    assert not fallback["supported"] and fallback["rho"] == 10.0


@pytest.mark.parametrize("side", ["men", "women"])
def test_frozen_shared_smoothing_formulas_and_scales(side):
    expected = {
        "men": tuple(
            [
                "01bb82d282bb33571841bed3bf7d470071fea6cd248d0a9926f1ce2823f6431a",
                "54ac700f0d3895e901e21dd3c70e91163b949d7bb945486ee548b16217853456",
            ]
        ),
        "women": tuple(
            [
                "72bc8c3f7ed78b77e18b1c85e2127095732bbab600a9d59b5089fea8dc33aa39",
                "6c2b51bd65e466d97f1e3929bb383ebc4436a43b98c9727fc7f9412d4266ece0",
            ]
        ),
    }
    for tag, digest in zip(("formula", "years"), expected[side], strict=True):
        assert sha256(RESULTS / f"{tag}-shared-{side}.json") == digest


@pytest.mark.parametrize("side", ["men", "women"])
def test_all_released_curves_and_tail_comparisons(side):
    study = read_json(RESULTS / f"curvature-{side}.json")
    shared = read_json(RESULTS / f"formula-shared-{side}.json")
    audit = read_json(RESULTS / f"audit-{side}.json")
    model = formula(side)
    assert shared["fields"] == model["fields"]
    assert [t["metric"] for t in model["terms"]] == study["ids"]
    assert len(study["stability"]) == 5
    for old, new, record, shape in zip(
        shared["terms"], model["terms"], study["settings"], study["shapes"], strict=True
    ):
        for field in ("metric", "knots", "scale", "center", "log", "support"):
            assert old[field] == new[field]
        assert record["metric"] == new["metric"]
        replay = choose(record["runs"], study["grid"])
        assert replay["rho"] == record["rho"]
        monotone = {
            "men": {9, 84, 106, 108, 118, 121, 125, 1125, 1239},
            "women": {9, 106, 123, 130, 864, 1239},
        }
        expected = [] if old["metric"] in monotone[side] else ["min"]
        assert [p["kind"] for p in describe(old)["turns"]] == expected
        current = describe(new)
        assert current["flat"] == shape["flat"]
        assert len(current["turns"]) == len(shape["turns"])
        for turn in shape["turns"]:
            v = turn["at"]
            assert contribution(new, v) == pytest.approx(turn["contribution"], abs=1e-10)
            assert new["support"][0] < v < new["support"][1]
        for check in audit.values():
            row = check["extremes"][str(new["metric"])]
            assert {"low", "high"} <= set(row)
            for part in row.values():
                assert part["n"] + part["middle_n"] <= check["all"]["n"]
                assert part["edge_contributors"] <= part["n"]
                if not part["pairs"]:
                    assert not part["estimates"]
                    continue
                for label in ("small", "one"):
                    delta = part["deltas"][label]
                    assert delta["changed_pairs"] <= part["pairs"]
                    assert delta["diff"] == pytest.approx(
                        part["estimates"][label]["c"] - part["estimates"]["shared"]["c"]
                    )
                    if not delta["changed_pairs"]:
                        assert delta["lo"] is delta["hi"] is None


def test_known_shapes_can_turn_without_a_turn_in_the_control():
    f, x = simulate(4000, 1.0, 946)
    shape = Training.fit(f, x, IDS)
    learn = Learner.build(shape, x, pairs(f))
    terms = serialize(shape, IDS, learn.smooth([0, 1, 2], (0.25, [0.1, 0.1, 10])))
    for center, term in zip((100, 93), terms[:2], strict=True):
        a, b, c = [contribution(term, center + shift) for shift in (-10, 0, 10)]
        assert b < min(a, c)
        assert [v["kind"] for v in describe(term)["turns"]] == ["min"]
    assert not describe(terms[-1])["turns"]
    assert contribution(terms[-1], 120) == contribution(terms[-1], 125)


def test_offset_u_and_j_are_distinct_controls():
    for d in (0.1, 0.5, 1.0, 1.5):
        readings = np.array([-0.7 - d, -0.7, -0.7 + d])
        for variant, ratio in [("offset_u", 1), ("j", 4)]:
            left, bottom, right = second_effect(readings, variant)
            assert bottom == 0 < left
            assert right == pytest.approx(left * ratio)


def test_known_shape_counts_come_from_all_repeats():
    controls = read_json(RESULTS.parent / "provenance/v2026-12-25.5/known-shapes.json")
    assert {(v["variant"], v["label"], v["signal"]) for v in controls["scenarios"].values()} == set(
        SCENARIOS
    )
    used = set()
    for experiment in controls["scenarios"].values():
        rows = experiment["runs"]
        assert len(rows) == controls["repeats"]
        for row in rows:
            assert row["seed"] not in used
            used.add(row["seed"])
        for side, (alpha, grid) in controls["parameters"].items():
            real = read_json(RESULTS.parent / "provenance/v2026-12-25.5/scoring.json")[side]
            assert alpha == real["alpha"] and grid == real["grid"]
            summary = summarize(rows, side, experiment["variant"])
            assert summary == experiment["summary"][side]


def test_changing_waist_updates_every_ratio_even_when_the_direct_term_disagrees():
    from lwc.files import ROOT
    from lwc.inputs import compute, ingredients
    from lwc.score import evaluate

    fixture = read_json(ROOT / "provenance/v2026-12-25.5/scoring.json")["men"]
    model, base = fixture["formula"], fixture["example"]
    terms = {t["metric"]: t for t in model["terms"] if "waist" in ingredients(t["metric"])}
    assert set(terms) == {20, 31, 6638, 6639, 7052}

    def pair(cm):
        values = dict(base, waist=cm)
        effects = {k: contribution(t, compute(k, values, 1)) for k, t in terms.items()}
        return effects[20], sum(effects.values()), evaluate(model, values)["score"]

    a, b = pair(85), pair(95)
    assert a[0] > b[0]
    assert a[1] < b[1]
    assert b[2] - a[2] == pytest.approx(b[1] - a[1])


def test_clock_terms_never_rise_and_turn_back_down():
    from lwc.eligibility import check_term

    for sex in ("men", "women"):
        for variant in ("primary", "shared", "common"):
            model = read_json(RESULTS / f"formula-{variant}-{sex}.json")
            for term in model["terms"]:
                check_term(term)
                assert [t["kind"] for t in describe(term)["turns"]] in ([], ["min"])
        for fold in read_json(RESULTS / f"curvature-{sex}.json")["stability"]:
            for shape in fold["shapes"]:
                assert [t["kind"] for t in shape["turns"]] in ([], ["min"])


def test_revised_curves_allow_turns_and_plateaus():
    terms = {t["metric"]: t for t in formula("men")["terms"]}
    turns = describe(terms[28])["turns"]
    assert [p["kind"] for p in turns] == ["min"]
    assert turns[0]["at"] == pytest.approx(33.435515, abs=0.0001)
    assert (
        contribution(terms[28], 25)
        > contribution(terms[28], turns[0]["at"])
        < contribution(terms[28], 45)
    )
    study = read_json(RESULTS / "curvature-men.json")
    i = study["ids"].index(28)
    assert all(q["shapes"][i]["turns"] for q in study["stability"])
    women = {t["metric"]: t for t in formula("women")["terms"]}
    # These five terms each had two minima separated by an interior maximum.
    for metric in (8, 100, 102, 474, 958):
        assert [p["kind"] for p in describe(women[metric])["turns"]] == ["min"]
    red_cells = women[102]
    minimum = describe(red_cells)["turns"][0]["at"]
    assert 4.2 < minimum < 4.3
    assert contribution(red_cells, minimum) < contribution(red_cells, 4.5)
    assert contribution(red_cells, 4.5) <= contribution(red_cells, 4.8) + 1e-12
    flow = terms[84]
    high = flow["support"][1]
    assert describe(flow)["flat"] == [False, True]
    assert contribution(flow, high) == pytest.approx(contribution(flow, high + 100), abs=1e-7)
    assert contribution(flow, 600) < contribution(flow, 300)
