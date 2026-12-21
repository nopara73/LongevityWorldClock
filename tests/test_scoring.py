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
from lwc.score import contribution, evaluate, formula, parse_values, score

CASES = [
    ("men", "primary", 0.20739387519996752),
    ("women", "primary", 0.028029111559481807),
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
        for v in (math.nextafter(lo, -math.inf), math.nextafter(hi, math.inf)):
            with pytest.raises(ValueError):
                contribution(f, v)


def test_composites_and_cost():
    x = dict(grip=40, mass=64, waist=80, thigh=50, urine_albumin=12, urine_creatinine=60)
    assert compute(118, x, 1) == 20
    assert compute(6641, x, 1) == 0.625
    assert compute(7052, x, 1) == 10
    assert compute(7048, x, 2) == 1.6
    assert bill([53, 6641, 20, 7052]) == ["grip", "mass", "waist"]
    assert len(bill([6615])) == 17
