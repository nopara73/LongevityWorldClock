"""Separate tests for the solver, band selection and the two released equations."""

import numpy as np
import pytest

from lwc.curvature import BANDS, choose, comparisons, describe, validate, zones
from lwc.files import RESULTS, read_json, sha256
from lwc.fit import Learner, bounds, solve
from lwc.known_shapes import IDS, SCENARIOS, second_effect, simulate, summarize
from lwc.rank import Pairs, pairs
from lwc.score import contribution, formula
from lwc.shapes import Training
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
    np.testing.assert_allclose(beta, learn.smooth(q, (0.25, rho)), atol=1e-9)
    assert not np.allclose(beta, common)
    for invalid in ([1], [1, 2, 3], [1, -1], [np.nan, 1], np.inf):
        with pytest.raises(ValueError):
            learn.smooth(q, (0.25, invalid))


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
                "ff4f23104576b6ee287d1e6a486e16fb07b1c8bc2a8681553ec17e1e2f8a46e0",
                "874c2a4e168c2315346caf12dcee972c67ddc262a1417620aee348cb79ca2a75",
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
        shared_turns = {
            "men": {
                7: 1,
                9: 0,
                28: 1,
                84: 0,
                87: 1,
                101: 1,
                102: 1,
                103: 1,
                106: 0,
                108: 0,
                110: 1,
                118: 0,
                121: 0,
                123: 1,
                124: 1,
                125: 0,
                1125: 0,
                1239: 0,
            },
            "women": {
                7: 1,
                8: 3,
                9: 0,
                28: 1,
                84: 1,
                94: 1,
                100: 3,
                101: 1,
                102: 3,
                103: 1,
                104: 1,
                105: 1,
                106: 0,
                108: 1,
                109: 1,
                118: 1,
                121: 1,
                123: 0,
                125: 1,
                130: 0,
                474: 3,
                958: 1,
                972: 1,
                1125: 1,
                1239: 0,
                6628: 1,
                7152: 1,
                7414: 1,
            },
        }
        assert len(describe(old)["turns"]) == shared_turns[side][old["metric"]]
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
    assert [p["kind"] for p in describe(women[102])["turns"]] == ["min", "max", "min"]
    flow = terms[84]
    high = flow["support"][1]
    assert describe(flow)["flat"] == [False, True]
    assert contribution(flow, high) == pytest.approx(contribution(flow, high + 100), abs=1e-7)
    assert contribution(flow, 600) < contribution(flow, 300)
