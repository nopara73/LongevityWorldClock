"""The distributable calculation must work in isolation with no study data."""

import json
import math
import subprocess
import sys

import numpy as np
import pytest
from scipy.interpolate import CubicSpline

from lwc.files import ROOT, read_json
from lwc.inputs import bill, compute, ingredients
from lwc.score import biological_age, contribution, evaluate, formula, parse_values, score

CASES = [
    ("men", "primary", 0.1734581384089918),
    ("women", "primary", -0.108429220561155),
    ("men", "common", 0.516686765072389),
    ("women", "common", -0.158328795036273),
]


def example(sex, family):
    return ROOT / "examples" / (("common-" if family == "common" else "") + sex + ".json")


@pytest.mark.parametrize("sex,family,target", CASES)
def test_release_equations(sex, family, target):
    f = formula(sex, family)
    path = example(sex, family)
    values = read_json(path)
    assert bill([t["metric"] for t in f["terms"]]) == sorted(values)
    assert abs(score(sex, values, family) - target) < 1e-13
    out = subprocess.run(
        [
            sys.executable,
            "-S",
            "-m",
            "lwc.score",
            "--sex",
            sex,
            "--family",
            family,
            "--input",
            str(path),
        ],
        cwd=ROOT,
        capture_output=True,
        check=True,
        text=True,
    )
    d = json.loads(out.stdout)
    assert d["score"] == pytest.approx(target, abs=2e-13)
    assert math.fsum(d["contributions"].values()) == d["score"]
    assert d["extrapolated"] == []
    assert not {"age", "dob", "birthday", "year", "sex", "wave"} & values.keys()
    for bad in (
        {**values, "age": 34},
        {},
        {**values, "albumin": False},
        {**values, "rdw": float("nan")},
        {**values, "urine_creatinine": 0},
        {**values, "waist": 1e6},
    ):
        with pytest.raises(ValueError):
            evaluate(f, bad)
    assert all(ingredients(t["metric"]) != ("height",) for t in f["terms"])


def test_invalid_input():
    with pytest.raises(ValueError):
        formula("pooled")
    with pytest.raises(ValueError):
        parse_values([("mass", 89), ("mass", 80)])
    with pytest.raises(ValueError):
        score("men", {**read_json(example("men", "primary")), "sri": 101})
    with pytest.raises(ValueError):
        score("men", {**read_json(example("men", "primary")), "attachment": -1})
    with pytest.raises(ValueError):
        score("women", {**read_json(example("women", "primary")), "thigh": 0})
    with pytest.raises(ValueError):
        score("men", {**read_json(example("men", "primary")), "a1c": 101})
    with pytest.raises(ValueError):
        score("women", {**read_json(example("women", "primary")), "thigh": 1e-310})


def test_waist_and_ratio_extrapolate_independently():
    f = formula("women")
    values = read_json(example("women", "primary"))
    # The earlier edition flagged 50 cm on its own. It is now in training support.
    original = evaluate(f, {**values, "waist": 50, "thigh": 90})
    assert [x["metric"] for x in original["extrapolated"]] == [7048, 7084]
    assert original["score"] == pytest.approx(-0.0911899856018792, abs=1e-12)
    both = {**values, "waist": 35, "thigh": 90}
    result = evaluate(f, both)
    assert [x["metric"] for x in result["extrapolated"]] == [20, 7048, 7084]
    assert [x["value"] for x in result["extrapolated"]] == [35, 35 / 90, 35 * math.log(98 * 91 / 2)]
    assert result["score"] == pytest.approx(-0.08904679087379735, abs=1e-12)
    with pytest.warns(UserWarning, match="20, 7048"):
        assert biological_age("women", both) == pytest.approx(22.94921853430541, abs=1e-10)
    ratio = evaluate(f, {**values, "waist": 78, "thigh": 90})
    assert [x["metric"] for x in ratio["extrapolated"]] == [7048]
    assert ratio["extrapolated"][0]["value"] == 78 / 90
    waist = evaluate(f, {**values, "waist": 35, "thigh": 22})
    assert [x["metric"] for x in waist["extrapolated"]] == [20, 7084]
    term = next(t for t in f["terms"] if t["metric"] == 7048)
    assert waist["contributions"][7048] == contribution(term, 35 / 22)
    # The score uses the original numerator. A cap at 39 would change the ratio.
    assert waist["contributions"][7048] != contribution(term, 39 / 22)


@pytest.mark.parametrize("sex,family,_", CASES)
def test_polynomials_against_scipy(sex, family, _):
    for f in formula(sex, family)["terms"]:
        knots = np.asarray(f["knots"])
        assert len(knots) >= 3 and np.min(np.diff(knots)) > 0
        expected = CubicSpline(knots, f["heights"], bc_type="natural")
        assert np.allclose(np.array(f["pieces"]).T, expected.c, atol=2e-12)
        assert f["heights"][f["anchor"]] == pytest.approx(0, abs=2e-12)
        assert np.allclose(expected(knots[[0, -1]], 1), [-f["outward"][0], f["outward"][1]])
        assert min(f["outward"]) >= 0
        assert f["taper"] > 0 and f["scale"] > 0
        # Unrelated implementation based only on knot ordinates, including both tails.
        lo, hi = f["support"]
        inputs = np.geomspace(lo, hi, 501) if f["log"] else np.linspace(lo, hi, 501)
        x = ((np.log(inputs) if f["log"] else inputs) - f["center"]) / f["scale"]
        v = np.clip(x, knots[0], knots[-1])
        y = expected(v) + expected(v, 1) * f["taper"] * np.tanh((x - v) / f["taper"])
        actual = np.array([contribution(f, float(a)) for a in inputs])
        np.testing.assert_allclose(actual, y, atol=1e-12)
        assert np.all(np.diff(actual[x < knots[0]]) < 1e-10)
        assert np.all(np.diff(actual[x > knots[-1]]) > -1e-10)
        # Every curve, including ratios, uses its fitted rule outside survey support.
        for i, edge in [(0, lo), (-1, hi)]:
            direction = -1 if i == 0 else 1
            close = math.nextafter(edge, direction * math.inf)
            assert contribution(f, close) == pytest.approx(contribution(f, edge), abs=1e-12)
            far = edge * math.exp(direction) if f["log"] else edge + direction * f["scale"]
            z = ((math.log(far) if f["log"] else far) - f["center"]) / f["scale"]
            expected_tail = expected(knots[i]) + expected(knots[i], 1) * f["taper"] * math.tanh(
                (z - knots[i]) / f["taper"]
            )
            assert contribution(f, far) == pytest.approx(expected_tail, abs=1e-12)
            assert contribution(f, far) >= contribution(f, edge) - 1e-12
            assert contribution(f, far) <= f["heights"][i] + f["outward"][i] * f["taper"] + 1e-12
        for v in (float("nan"), float("inf"), -float("inf")):
            with pytest.raises(ValueError):
                contribution(f, v)
        if f["log"]:
            with pytest.raises(ValueError):
                contribution(f, 0)


def test_composites_and_cost():
    x = dict(grip=40, mass=64, waist=80, thigh=50, urine_albumin=12, urine_creatinine=60)
    assert compute(118, x, 1) == 20
    assert compute(6641, x, 1) == 0.625
    assert compute(7052, x, 1) == 10
    assert compute(7048, x, 2) == 1.6
    assert bill([53, 6641, 20, 7052]) == ["grip", "mass", "waist"]
    assert len(bill([6615])) == 17
