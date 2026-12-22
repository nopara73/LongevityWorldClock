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
    "side,n,young,older", [("men", 32853, 2301, 999), ("women", 35551, 2295, 1058)]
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
    assert old["complete"] == (395 if side == "men" else 0)
    for label in ("audit", "later"):
        v = r["checks"][label]
        # The reference is US-only and begins in 1988. The joint survival models
        # include additional countries and older US cohorts. Check the same pairs.
        from lwc.source import WAVES

        trace = read_json(RESULTS / "participation.json")[side]["sources"][label]
        assert v["pairs"] == sum(t["pairs"] for w, t in trace.items() if w in WAVES)
        expected = read_json(RESULTS / f"audit-{side}.json")[label]["period"]
        assert v["pairs"] == sum(t["pairs"] for w, t in expected.items() if w in WAVES)
        assert v["estimates"]["years"]["c"] == pytest.approx(
            v["estimates"]["score"]["c"], abs=1e-12
        )
        assert v["deltas"]["years-score"]["diff"] == pytest.approx(0, abs=1e-12)
    for d in (old, r["checks"]["young"]):
        assert d["survival"]["deltas"]["years-score"]["diff"] == pytest.approx(0, abs=1e-12)
    assert s(-1) == 18
    expected = {
        "men": [21.8653369, 74.3274512, 79.8712733, 87.3630607, 98.5625395],
        "women": [18.2140542, 75.3069083, 82.6905659, 92.4400375, 106.9075087],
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
                albumin=4.9,
                pef=740,
                fev1=5.3,
                rdw=11.9,
                crp=0.1,
                urine_albumin=3,
                urine_creatinine=185,
            ),
            dict(
                albumin=4.5,
                pef=700,
                fev1=4.9,
                rdw=12,
                crp=0.2,
                urine_albumin=4,
                urine_creatinine=165,
            ),
            dict(rdw=17, pef=205, fev1=1.4, albumin=3.5, urine_albumin=50, crp=12),
        ),
        (
            "women",
            dict(
                albumin=4.3,
                pef=500,
                fev1=3.9,
                rdw=12,
                crp=1.9,
                urine_albumin=5,
                urine_creatinine=140,
                sbp=124,
                glucose=82,
                esr=12,
                waist=75,
                thigh=57,
            ),
            dict(
                albumin=3.9,
                pef=500,
                fev1=3.9,
                rdw=12,
                crp=1.9,
                urine_albumin=5,
                urine_creatinine=140,
                sbp=124,
                glucose=82,
                esr=12,
                waist=75,
                thigh=57,
            ),
            dict(rdw=17, pef=205, fev1=1.4, albumin=3.5, urine_albumin=50, crp=12),
        ),
    ],
)
def test_complete_synthetic_profiles(side, floor, low, high):
    path = ROOT / "examples" / (side + ".json")
    example = read_json(path)
    # More possible scores populate the low tail. These examples now display
    # 18.0 without being exact ties on the unrounded reference.
    minimum = biological_age(side, example | floor)
    assert 18.0 < minimum < 18.01
    assert f"{minimum:.1f}" == "18.0"
    assert minimum < biological_age(side, example | low) < 20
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
