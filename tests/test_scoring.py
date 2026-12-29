"""The distributable calculation must work in isolation with no study data."""

import json
import math
import os
import subprocess
import sys

import numpy as np
import pytest
from scipy.interpolate import CubicSpline

from lwc.display import FIELDS
from lwc.files import ROOT, read_json
from lwc.inputs import bill, compute, ingredients
from lwc.score import biological_age, contribution, evaluate, formula, parse_values, score

CASES = [
    ("men", "primary", 0.016326929374366136),
    ("women", "primary", -0.12489738234962228),
    ("men", "common", 0.2291441025098699),
    ("women", "common", -1.5291281851622512e-06),
]


def example(sex, family):
    return ROOT / "examples" / (("common-" if family == "common" else "") + sex + ".json")


@pytest.mark.parametrize("sex,family,target", CASES)
def test_release_equations(sex, family, target):
    f = formula(sex, family)
    path = example(sex, family)
    values = read_json(path)
    assert bill([t["metric"] for t in f["terms"]]) == sorted(values)
    profile = read_json(ROOT / "examples/synthetic.json")[sex]
    assert values == {k: profile[k] for k in f["fields"]}
    assert abs(score(sex, values, family) - target) < 1e-13
    fields = subprocess.check_output(
        [sys.executable, "-S", "-m", "lwc.score", "--sex", sex, "--family", family, "--fields"],
        cwd=ROOT,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )
    assert fields.splitlines() == [f"{k:20} {FIELDS[k][0]} ({FIELDS[k][1]})" for k in f["fields"]]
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
    key = next(iter(values))
    for bad in (
        {**values, "age": 34},
        {},
        {**values, key: False},
        {**values, key: float("nan")},
        {**values, key: 10**500},
        {**values, key: -1},
        {**values, "sodium": 140},
    ):
        with pytest.raises(ValueError):
            evaluate(f, bad)
    assert all(ingredients(t["metric"]) != ("height",) for t in f["terms"])


def test_total_protein_and_white_cell_components():
    men = read_json(example("men", "primary"))
    with pytest.raises(ValueError, match="Total protein must exceed albumin"):
        score("men", men | {"total_protein": men["albumin"]})
    women = read_json(example("women", "primary"))
    # The count and derived index can still be evaluated outside the new panel.
    fields = ["lymphocytes", "wbc", "albumin"]
    with pytest.raises(ValueError, match="Lymphocytes exceed"):
        evaluate(
            {"fields": fields, "terms": []},
            {"wbc": 6.0, "lymphocytes": 6.1, "albumin": 4.0},
        )
    for count in (1.5, 3.0):
        reading = women | {"lymphocytes": count}
        assert compute(972, reading, 2) == count
        assert compute(7152, reading, 2) == 10 * women["albumin"] + 5 * count


def test_womens_primary_inputs():
    model = formula("women")
    terms = {t["metric"]: t for t in model["terms"]}
    assert not {109, 864, 972, 7152} & terms.keys()
    profile = read_json(example("women", "primary"))
    assert "urate" not in model["fields"] and "urate" not in profile
    for bun in (12, 24):
        v = evaluate(model, profile | {"bun": bun})["contributions"]
        assert v[110] == contribution(terms[110], bun)
        assert 864 not in v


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
        score("women", {**read_json(example("women", "primary")), "height": 0})
    with pytest.raises(ValueError):
        score("men", {**read_json(example("men", "primary")), "a1c": 101})
    for side in ("men", "women"):
        with pytest.raises(ValueError):
            score(side, {**read_json(example(side, "primary")), "rbc": 1e-310})


def test_sedimentation_rate_zero_is_an_extrapolated_observation():
    # Use an actual published ESR term. This input failed the repeatability screen.
    old = read_json(ROOT / "provenance/v2026-12-25.5/scoring.json")["women"]
    f, values = old["formula"], old["example"]
    observed = evaluate(f, dict(values, esr=0))
    near = evaluate(f, dict(values, esr=1e-100))
    assert observed["score"] == near["score"]
    assert [(v["metric"], v["value"]) for v in observed["extrapolated"]] == [(135, 0)]
    with pytest.raises(ValueError):
        evaluate(f, dict(values, esr=-0.01))
    with pytest.raises(ValueError):
        evaluate(f, dict(values, esr="<1"))


def test_arm_and_derived_circumference_extrapolate_independently():
    from lwc.years import scale_for

    f = formula("women")
    values = read_json(example("women", "primary"))
    derived = {**values, "arm": 60, "triceps": 10}
    result = evaluate(f, derived)
    assert [x["metric"] for x in result["extrapolated"]] == [6628]
    assert result["extrapolated"][0]["value"] == pytest.approx(60 - math.pi)
    with pytest.warns(UserWarning, match="Extrapolated"):
        assert biological_age("women", derived) == pytest.approx(
            scale_for("women")(result["score"])
        )
    direct = evaluate(f, {**values, "arm": 15, "triceps": 10})
    assert [x["metric"] for x in direct["extrapolated"]] == [28]
    term = next(t for t in f["terms"] if t["metric"] == 6628)
    assert direct["contributions"][6628] == contribution(term, 15 - math.pi)


@pytest.mark.parametrize("sex", ["men", "women"])
def test_current_urine_readings_recompute_the_actual_ratio(sex):
    f = formula(sex)
    values = read_json(example(sex, "primary"))
    terms = {t["metric"]: t for t in f["terms"]}
    # A familiar albumin reading can still give an unfamiliar ratio.
    albumin = values["urine_albumin"]
    creatinine = 100 * albumin / (1.1 * terms[118]["support"][1])
    profile = dict(values, urine_creatinine=creatinine)
    result = evaluate(f, profile)
    assert [x["metric"] for x in result["extrapolated"]] == [118]
    assert result["contributions"][118] == contribution(terms[118], 100 * albumin / creatinine)
    assert result["contributions"][1239] == contribution(terms[1239], albumin)
    with pytest.warns(UserWarning, match="118"):
        assert math.isfinite(biological_age(sex, profile))


def test_waist_and_ratio_extrapolate_independently():
    old = read_json(ROOT / "provenance/v2026-12-25.5/scoring.json")["women"]
    f, values = old["formula"], old["example"]
    # A small waist can still be inside the support of all five terms.
    original = evaluate(f, {**values, "waist": 50})
    assert not original["extrapolated"]
    assert original["score"] == pytest.approx(-0.36011019418881, abs=1e-10)
    both = {**values, "waist": 35}
    result = evaluate(f, both)
    terms = {t["metric"]: t for t in f["terms"]}
    assert [x["metric"] for x in result["extrapolated"]] == [20, 31, 6638, 6639, 7052]
    assert [x["value"] for x in result["extrapolated"]] == pytest.approx(
        [
            35,
            35 / 163,
            0.35 / ((62 / 1.63**2) ** (2 / 3) * math.sqrt(1.63)),
            0.35 / (0.109 * math.sqrt(62 / 1.63)),
            35 / math.sqrt(62),
        ]
    )
    assert result["score"] == pytest.approx(-0.35675670187789177, abs=1e-12)
    ratios = evaluate(f, {**values, "waist": 49, "height": 194, "mass": 103})
    assert [x["metric"] for x in ratios["extrapolated"]] == [31, 7052]
    waist = evaluate(f, {**values, "waist": 38, "height": 120, "mass": 40})
    assert [x["metric"] for x in waist["extrapolated"]] == [20]
    assert waist["contributions"][31] == contribution(terms[31], 38 / 120)
    # Both ratios lie on the same lower plateau. The opposite end distinguishes
    # recomputing from the raw reading from capping at the waist term's limit.
    wide = evaluate(f, {**values, "waist": 178, "height": 172, "mass": 110})
    assert [x["metric"] for x in wide["extrapolated"]] == [20]
    assert wide["contributions"][31] == contribution(terms[31], 178 / 172)
    assert wide["contributions"][31] != contribution(terms[31], terms[20]["support"][1] / 172)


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
                contribution(f, -0.01)
            if f["metric"] == 135:
                limit = f["heights"][0] + f["outward"][0] * f["taper"]
                assert contribution(f, 0) == contribution(f, 1e-100) == limit
            else:
                with pytest.raises(ValueError):
                    contribution(f, 0)


def test_composites_and_cost():
    x = dict(grip=40, mass=64, waist=80, thigh=50, urine_albumin=12, urine_creatinine=60)
    assert compute(118, x, 1) == 20
    assert compute(6641, x, 1) == 0.625
    assert compute(7052, x, 1) == 10
    assert compute(7048, x, 2) == 1.6
    assert bill([53, 6641, 20, 7052]) == ["grip", "mass", "waist"]
    # The laboratory frailty index has 17 items. One (MCV) uses two readings.
    assert len(bill([6615])) == 18
    assert ingredients(103) == ("hct", "rbc")
    assert {"hct", "rbc"}.issubset(bill([6615]))
