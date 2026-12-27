"""Regression checks for the proposed pooled, age-free retest screen."""

import csv
from collections import Counter
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
import pandas as pd
import pytest
from scipy.stats import rankdata, t

from studies.variation import agreement, check_pooled, first_pass, grip, keep, pooled


def concordance(a, b, *, ranks=True):
    """Direct covariance formula, without using the variance components."""
    if ranks:
        a, b = rankdata(np.r_[a, b]).reshape(2, -1)
    cov = np.cov(a, b)
    return 2 * cov[0, 1] / (np.trace(cov) + (a.mean() - b.mean()) ** 2)


def test_paired_rank_deletions_and_absolute_agreement():
    rng = np.random.default_rng(86)
    a = rng.integers(1, 30, 112)
    b = a + rng.integers(-8, 3, len(a))
    fit, deleted = agreement.jackknife(a, b)
    expected = np.array([concordance(np.delete(a, i), np.delete(b, i)) for i in range(len(a))])
    np.testing.assert_allclose(deleted, expected, atol=1e-13)
    c = concordance(a, b)
    assert fit["rank"]["agreement"] == pytest.approx(c)
    assert fit["raw"]["agreement"] == pytest.approx(concordance(a, b, ranks=False))
    assert fit["raw"]["within"] == pytest.approx(((b - a).var(ddof=1) + (b - a).mean() ** 2) / 2)
    # Paired deletion includes a new common reference after each removal.
    z = np.arctanh(expected)
    se = z.std() * np.sqrt(len(a) - 1)
    p = t.sf((np.arctanh(c) - np.arctanh(0.5)) / se, len(a) - 1)
    assert fit["rank"]["p"] == pytest.approx(p, rel=1e-9, abs=1e-24)
    assert fit["rank"]["se_z"] == pytest.approx(se)
    assert p + first_pass.inference(c, deleted)["p"] == pytest.approx(1)
    assert agreement.jackknife(3 * b, 3 * a)[0]["rank"] == pytest.approx(fit["rank"])
    # A perfect ordering with a systematic shift must lose agreement.
    biased = agreement.jackknife(a, a + 9)[0]
    assert biased["rank"]["agreement"] < 1 and biased["raw"]["agreement"] < 1


def test_ties_and_undefined_tests_do_not_pass():
    x = pd.Series([0.1 + 0.2, 0.3, 0.300000002])
    a, b, c = pooled.measurements(x)
    assert a == b < c
    group, count = check_pooled.tie_groups(x.to_numpy())
    assert count == 1 and list(group) == [0, 0, 1]
    assert agreement.jackknife([1, 2], [2, 1])[0] == {}
    assert agreement.jackknife([1] * 6, [1] * 6)[0] == {}
    same = agreement.jackknife(np.arange(7), np.arange(7))[0]
    assert same["rank"]["agreement"] == 1 and "p" not in same["rank"]
    assert pooled.test(dict(early=same, late=same)) is None
    with pytest.raises(ValueError):
        agreement.jackknife([1, np.nan, 3], [2, 3, 4])


def test_pooled_inputs_need_no_ages_and_preserve_return_times():
    rng = np.random.default_rng(83)
    n = 120
    lag = pd.Series(np.tile([4, 5, 14, 16, 17, 19, 28, 41], n // 8))
    design = pooled.reference(lag)
    ages = np.linspace(20, 79, n)
    people = pd.DataFrame(dict(wave="III", sex=rng.integers(1, 3, n)))
    base = pd.DataFrame({99: ages + people.sex * 13 + rng.normal(size=n)})
    next_exam = pd.DataFrame({99: base[99] + rng.normal(size=n) * lag * 0.4})
    study = SimpleNamespace(people=people, values=base)

    def compute():
        return pooled.nhanes(study, (next_exam, lag), 99, design, history=False)

    first = compute()
    people["exam_age"] = ages[::-1]
    people["sex"] = 1
    second = compute()
    assert design["split"] == 16
    for name, take in (("all", lag > 0), ("early", lag <= 16), ("late", lag >= 17)):
        assert first[name]["rank"] == second[name]["rank"]
        assert first[name]["n"] == take.sum()
        c = concordance(base.loc[take, 99], next_exam.loc[take, 99])
        assert first[name]["rank"]["agreement"] == pytest.approx(c)
    assert first["cuts"] == second["cuts"]
    assert first["cuts"]["16"] == pooled.test(first)
    assert second["all"]["trend"]["week"]["estimate"] < 0
    assert first["next14"]["n"] == lag.between(15, 28).sum()
    assert pooled.nhanes(study, (next_exam, lag), 98, design) == {}


def test_joint_test_missing_evidence_and_multiplicity():
    early, late = (dict(rank=dict(p=x, agreement=0.74)) for x in (0.002, 0.03))
    row = dict(early=early, late=late)
    assert pooled.test(row) == 0.03
    assert pooled.test(dict(early=early, late={})) is None
    assert pooled.test(dict(early=early, studies={"exercise": late})) is None
    assert pooled.test(dict(early=early, studies={"exercise": late}), exercise=True) == 0.03
    corrected = pooled.adjust({1: 0.002, 2: 0.03, 3: None, 4: 0.99})
    assert corrected[1] == pytest.approx(0.008)
    assert corrected[2] == pytest.approx(0.06)
    assert corrected[3] is None and corrected[4] == 1
    assert pooled.decision(1, row, 0.05) == "keep"
    assert pooled.decision(1, row, 0.051) == "inconclusive"
    assert pooled.decision(1, {}, None) == "missing"
    assert pooled.decision(grip.BEST, dict(early=early), None) == "open"


def test_design_uses_participants_and_no_midpoint_substitution():
    dates = pooled.reference([5, 7, 8, 16, 16, 18, 25, 48])
    assert dates["split"] == 16 and dates["early"] == 5
    assert dates["counts"][16] == 2
    for bad in ([0, 1], [1, np.nan], [1.5, 2], [14] * 8):
        with pytest.raises(ValueError):
            pooled.reference(bad)
    for low, high, expected in [
        (14, 14, "early"),
        (7, 16, "early"),
        (17, 48, "late"),
        (15, 19, None),
        (55, 55, None),
    ]:
        assert grip.classify(low, high, 16, 48) == expected


def test_distinct_grip_questions_and_decimal_sums():
    trials = np.array([[[[1, 4, 2], [3, 2, 2]], [[5, 4, 1], [2, 6, 1]]]])
    scores = grip.bilateral(grip.maxima(trials))
    np.testing.assert_array_equal(scores[grip.BEST], [[4, 6]])
    np.testing.assert_array_equal(scores[grip.SUM], [[7, 11]])
    tied = np.array([[[10.1, 20.2], [10.0, 20.3]]])
    np.testing.assert_array_equal(grip.bilateral(tied)[grip.SUM], [[30.3, 30.3]])
    with pytest.raises(ValueError):
        grip.maxima(trials[:, :, :1])
    with pytest.raises(ValueError):
        grip.bilateral(np.zeros((1, 2, 2)))


def test_grip_studies_keep_separate_scales():
    rng = np.random.default_rng(110)
    a = rng.normal(size=(28, 2))
    b = rng.normal(size=(39, 2))
    a[:, 1] += a[:, 0]
    b[:, 1] += 2 * b[:, 0]
    first = grip.pool([a])
    raw = agreement.jackknife(*a.T)[0]["rank"]
    for key in ("p", "agreement", "lo", "hi", "se_z"):
        assert first["rank"][key] == pytest.approx(raw[key])
    expect = (len(a) * concordance(*a.T) + len(b) * concordance(*b.T)) / (len(a) + len(b))
    pool = grip.pool([a, b * 500 + 20000])
    assert pool["rank"]["agreement"] == pytest.approx(expect)
    assert pool["rank"] == pytest.approx(grip.pool([b, a])["rank"])
    assert pool["n"] == 67 and pool["rank"]["df"] <= 65
    assert grip.pool([]) == {}


def test_all_step_13_names_and_alternatives():
    data = keep.load()
    rows = keep.validate(data)
    assert len(rows) == 105 and len({r["key"] for r in rows}) == 104
    assert data["reference"]["n"] == 875 and data["reference"]["early"] == 454
    assert data["reference"]["last"] == 48 and data["reference"]["split"] == 16
    assert Counter(r["decision"] for r in rows) == dict(keep=76, inconclusive=9, missing=18, open=2)
    labels = {r["metric"]: r for r in rows}
    assert labels[31]["q"] == labels[6636]["q"]
    for w in pooled.BOTH:
        assert labels[6636]["native_rfm"][w]["agreement"] > 0.98
        assert labels[6636]["native_rfm"][w]["p"] < 0.0001
    assert labels[30]["decision"] == "missing"
    assert all(r["n"] == 32 for r in data["leg"].values())
    for k, c in [(grip.BEST, 0.90255), (grip.SUM, 0.91987)]:
        r = labels[k]
        assert r["decision"] == "open" and r["q"]["primary"] is None
        assert r["early"]["rank"]["agreement"] == pytest.approx(c, abs=0.00001)
        assert r["early"]["rank"]["p"] < 0.00002
        assert r["early"]["n"] == 53 and r["q"]["exercise"] <= 0.05
        assert r["early"]["minimum_days"] == 3 and r["early"]["maximum_days"] == 14
    assert [data["dominant"][w]["n"] for w in ["early", "late", "outside"]] == [77, 37, 4]

    def names(key):
        return {r["name"] for r in rows if pooled.kept(r["q"][key])}

    assert names("primary") == names("sex_only") == names("age_only") == names("four_weeks")
    assert len(names("age_sex")) == 73
    assert names("primary") - names("age_sex") == {
        "Potassium",
        "Resting heart rate",
        "Urine albumin-to-creatinine ratio",
    }
    assert len(names("mixed")) == 82
    assert len(names("mixed_nhanes")) == 80
    assert names("mixed_nhanes") - names("mixed_age_only") == {
        "Serum iron",
        "Spot urine albumin concentration",
    }
    assert names("mixed_sex_only") - names("mixed_age_sex") == {"Spot urine albumin concentration"}
    assert names("primary") - names("day_17") == {"Resting heart rate"}
    assert names("mixed") - names("primary") - names("exercise") == {
        "Mean corpuscular hemoglobin concentration",
        "Transferrin saturation",
        "Serum iron",
        "Spot urine albumin concentration",
    }
    assert len(names("raw")) == 70
    assert not names("difference") and not names("slope")
    splits = [names(f"day_{day}") for day in data["reference"]["cuts"]]
    assert [len(g) for g in splits] == [75, 74, 78, 77, 76, 75, 75, 76, 77, 71]
    assert len(set.intersection(*splits)) == 70 and len(set.union(*splits)) == 78


def test_archived_ranks_require_their_own_screen():
    data = keep.load()
    assert {1222, 1594, 6629} <= {r["metric"] for r in pooled.inventory(data)}
    assert {1222, 1594, 6629}.isdisjoint(r["metric"] for r in pooled.inventory())
    data["screen_sha256"] = "different"
    with pytest.raises(ValueError, match="Archived Step 13"):
        pooled.inventory(data)


def test_offline_aggregate_export(tmp_path):
    data = keep.load()
    rows = keep.validate(data)
    md = keep.markdown(data, rows)
    assert md == (keep.HERE / "pooled-decisions.md").read_text(encoding="utf8")
    keep.render(data, tmp_path)
    with (tmp_path / "pooled.csv").open(encoding="utf-8-sig", newline="") as handle:
        table = list(csv.DictReader(handle))
    assert len(table) == 105
    row = next(r for r in table if int(r["metric"]) == grip.BEST)
    assert row["p"] == row["q"] == row["early_first_day"] == ""
    assert row["study_minimum_days"] == "3" and row["study_maximum_days"] == "14"
    with ZipFile(tmp_path / "proposed-14.zip") as archive:
        assert archive.testzip() is None
        assert set(archive.namelist()) == {
            "keep.html",
            "pooled.csv",
            "grip-studies.csv",
            "keep.md",
            "pooled-decisions.md",
        }
        reader = archive.read("keep.html")
        assert b"__DATA__" not in reader and b"__HEADLINE__" not in reader
        assert b"SEQN" not in reader and b"grip-pairs" not in reader
        assert b"](../../" not in archive.read("keep.md")


def test_comparison_tables_use_the_recomputed_probabilities():
    notes = (keep.HERE / "keep.md").read_text(encoding="utf8")
    rows = keep.validate(keep.load())
    for r in rows:
        name = r["name"]
        q = r["q"]
        early, late = (keep.pct(keep.num(r, w)) for w in pooled.BOTH)
        if r["decision"] == "keep" and not pooled.kept(q["age_sex"]):
            cells = [
                name,
                f"{q['age_sex']:.5f}",
                f"{q['sex_only']:.5f}",
                early,
                late,
                f"{q['primary']:.5f}",
            ]
        elif r["decision"] == "inconclusive":
            if pooled.kept(q["mixed_nhanes"]):
                cells = [name, keep.pct(keep.num(r, "all")), early, late, f"{q['primary']:.4f}"]
            else:
                cells = [name.split(" (reported as")[0], early, late]
        else:
            continue
        assert "| " + " | ".join(cells) + " |" in notes
