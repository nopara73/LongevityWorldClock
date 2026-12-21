"""Checks for equal weight by age and an open, increasing projection beyond 79."""

import json
import math
import subprocess
import sys

import numpy as np
import pandas as pd
import pytest

from lwc.files import RESULTS, ROOT, read_json
from lwc.lock import verify_reference
from lwc.reference import exact_older_ages
from lwc.reference_ci import reweight_years
from lwc.reference_map import AGES, Reference, annual_weights
from lwc.score import biological_age, score
from lwc.years import Scale, scale_for


def artificial_panel():
    # An observation represents the middle of a completed age. The number of
    # observations and weights vary on purpose. The expected age slope is 0.01.
    return pd.DataFrame(
        [(1, a, (a + 0.5) / 100, 1 + j) for a in AGES for j in range(1 + a % 3)],
        columns=["sex", "age", "score", "w"],
    )


def test_exact_room_and_continuous_tail():
    panel = artificial_panel()
    ref = Reference.fit(panel)
    assert ref.slope == pytest.approx(0.01)
    assert sum(g.below(100) for g in ref.rooms.values()) == pytest.approx(62)
    assert ref.project(100, at=80) == pytest.approx(1)
    assert ref.project(0.79999, at=80) == 0
    assert ref.project(0.80001, at=80) == pytest.approx(1)
    assert ref.evaluate(np.array([0.01, 0.18, 0.20, 0.50, 0.8, 0.86, 1.1, 3.7])) == pytest.approx(
        [18, 18, 20, 50, 80, 86, 110, 370]
    )
    # A tie does not count as a strictly better score.
    assert ref.evaluate(0.185) == 18
    assert ref.evaluate(0.195) == pytest.approx(19)
    # No spread within an age would make a flat spot at exactly 80.
    # The release guard must catch this pathological reference.
    with pytest.raises(ValueError, match="Invalid reference scale"):
        ref.export()
    spread = pd.concat([panel.assign(score=panel.score + d) for d in (-0.02, 0.02)])
    scale = Reference.fit(spread).export()
    assert scale(1.10) == pytest.approx(110)
    assert scale(3.70) == pytest.approx(370)
    assert scale(-0.5) == 18


def test_nontrivial_room_by_direct_headcount():
    f = artificial_panel()
    f.score += np.sin(np.arange(len(f))) * 0.01
    ref = Reference.fit(f)
    for value in [0.15, 0.191, 0.43, 0.792, 0.801, 0.819, 1.2]:
        expected = 18 + sum(np.average(g.score < value, weights=g.w) for _, g in f.groupby("age"))
        # Integrate independently over the projected population to a fine grid.
        t = np.arange(0.0005, 100.0, 0.001)
        for a, g in f[f.age >= 70].groupby("age"):
            for v, w in zip(g.score, g.w, strict=True):
                projected = v + (t + 80 - a - 0.5) * ref.slope
                expected += np.count_nonzero(projected < value) * 0.001 * w / (10 * g.w.sum())
        assert ref.evaluate(value) == pytest.approx(expected, abs=0.00051)


def test_reference_guards():
    f = artificial_panel()
    with pytest.raises(ValueError, match="every reference age"):
        annual_weights(f[f.age >= 20])
    with pytest.raises(ValueError, match="One sex"):
        annual_weights(f.assign(sex=np.where(f.age > 50, 2, 1)))
    with pytest.raises(ValueError, match="trend"):
        Reference.fit(f.assign(score=-f.score))
    with pytest.raises(ValueError, match="every reference age"):
        Reference.fit(pd.concat([f, f.assign(age=80)]))
    with pytest.raises(ValueError):
        Scale(0, 1, 0.01, (18, 80, 80, 82))
    with pytest.raises(ValueError):
        Scale(0, 1, -0.01, (18, 80, 81))
    with pytest.raises(ValueError):
        scale_for("all")


def test_reweight_years_and_half_ties():
    ages = np.repeat(AGES, 3)
    weights = np.tile([1.0, 0.0, 1.0], (2, len(AGES)))
    scores = np.arange(len(ages))
    med = reweight_years(scores, ages, weights)
    np.testing.assert_allclose(med[0], np.arange(1, len(ages), 3))
    np.testing.assert_allclose(weights.reshape(2, -1, 3).sum(axis=2), 1)


def test_no_privacy_bins_or_missing_exam_ages():
    f = pd.DataFrame(
        {
            "age": [18, 19, 79, 79, 80, 84, 84],
            "RIDAGEEX": [np.nan, 230, 959, 960, np.nan, 1019, 1020],
        }
    )
    assert list(exact_older_ages(f, f.age.ge(18), 84)) == [
        True,
        True,
        False,
        True,
        False,
        True,
        False,
    ]


@pytest.mark.parametrize(
    "side,n,young,older", [("men", 32858, 2301, 999), ("women", 35560, 2296, 1060)]
)
def test_frozen_reference_and_audit(side, n, young, older):
    verify_reference()
    r = read_json(RESULTS / "reference.json")[side]
    s = scale_for(side)
    assert r["n"] == n == sum(t["n"] for t in r["annual"])
    assert [z["age"] for z in r["annual"]] == list(range(18, 80))
    assert 18 < r["annual"][0]["median"] < 40
    assert r["annual"][0]["below_20"] > 0
    assert r["max_lookup_error"] < 0.05
    assert r["slope"] == s.slope > 0
    assert r["checks"]["young"]["n"] == young
    old = r["checks"]["older"]
    assert old["n"] == older
    assert old["q25"] < 80 < old["q75"]
    assert old["complete"] == (0 if side == "men" else 81)
    for label in ("audit", "later"):
        v = r["checks"][label]
        published = read_json(RESULTS / f"audit-{side}.json")[label]["all"]
        assert v["pairs"] == published["pairs"]
        assert v["estimates"]["years"]["c"] == pytest.approx(
            published["estimates"]["small"]["c"], abs=1e-12
        )
        assert v["deltas"]["years-score"]["diff"] == pytest.approx(0, abs=1e-12)
    for d in (old, r["checks"]["young"]):
        assert d["survival"]["deltas"]["years-score"]["diff"] == pytest.approx(0, abs=1e-12)
    assert s(-1) == 18
    expected = {
        "men": [19.8643339, 73.6271517, 79.197982, 86.6372124, 97.8985238],
        "women": [20.3745071, 74.5869596, 81.4486296, 90.4860095, 103.8518835],
    }
    assert [s(x) for x in (-0.22, 0.85, 1.0, 1.2, 1.5)] == pytest.approx(expected[side], abs=1e-7)
    last = (s.first_tick + len(s.years) - 1) / s.ticks_per_score
    assert s(last + 0.5) - s(last) == pytest.approx(0.5 / s.slope)
    for bad in [None, True, "18", math.nan, math.inf, -math.inf]:
        with pytest.raises(ValueError):
            s(bad)
    for i, y in enumerate(s.years):
        assert s((s.first_tick + i) / s.ticks_per_score) == pytest.approx(y, abs=1e-12)


@pytest.mark.parametrize(
    "side,floor,low,high",
    [
        (
            "men",
            dict(
                waist=77,
                grip=65,
                albumin=4.95,
                rdw=11.5,
                crp=0.15,
                cystatin=0.57,
                pef=670,
                fev1=5.2,
                sri=93,
                sbp=110,
                attachment=0.1,
                a1c=4.8,
                urine_albumin=4,
                urine_creatinine=175,
            ),
            dict(
                waist=78,
                grip=54,
                albumin=4.7,
                rdw=12.3,
                crp=0.5,
                cystatin=0.68,
                pef=620,
                fev1=4.3,
                sri=82,
                sbp=110,
                attachment=0.4,
            ),
            dict(rdw=16.2, cystatin=1.45, grip=29, albumin=3.7),
        ),
        (
            "women",
            dict(
                waist=66,
                thigh=55,
                pef=585,
                rdw=11.7,
                albumin=4.88,
                fpg=80,
                attachment=0.08,
                urine_albumin=3,
                urine_creatinine=160,
            ),
            dict(waist=70, thigh=56, pef=530, rdw=12.2, albumin=4.6, fpg=83, attachment=0.3),
            dict(rdw=17, pef=205, albumin=3.5, waist=91),
        ),
    ],
)
def test_complete_synthetic_profiles(side, floor, low, high):
    path = ROOT / "examples" / (side + ".json")
    example = read_json(path)
    # More possible scores populate the low tail. These examples now display
    # 18.0 without being exact ties on the unrounded reference.
    minimum = biological_age(side, example | floor)
    assert 18.0 < minimum < 18.00002
    assert f"{minimum:.1f}" == "18.0"
    assert 18 < biological_age(side, example | low) < 20
    assert biological_age(side, example | high) > 80
    for key in ("age", "birth_year", "date_of_birth", "followup", "predicted_age"):
        with pytest.raises(ValueError):
            biological_age(side, example | {key: 80})
    proc = subprocess.run(
        [sys.executable, "-S", "-m", "lwc.score", "--sex", side, "--input", str(path)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    result = json.loads(proc.stdout)
    assert result["score"] == score(side, example)
    assert result["biological_age_years"] == biological_age(side, example)
