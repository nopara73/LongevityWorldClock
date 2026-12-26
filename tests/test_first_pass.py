"""Synthetic examples and checks of the aggregate repeatability screen."""

import csv
import json
from copy import deepcopy
from zipfile import ZipFile

import numpy as np
import pytest
from scipy.stats import false_discovery_control, rankdata, t

from studies.variation import decisions, report
from studies.variation.check_first_pass import reference
from studies.variation.first_pass import TESTS, analysis, components, inference, ordering, select


def test_intercept_only_recovers_concordance_with_bias_penalty():
    a = np.array([1, 2, 2, 4, 6, 8, 11, 20, 22, 32.0])
    b = np.array([1, 2, 3, 4, 8, 9, 21, 40, 21, 65.0])
    fit = components(a, b, np.ones(len(a)) * 45)
    u, v = (rankdata(np.r_[a, b]) - 0.5).reshape(2, -1) * 50 / len(a)
    for i, (x, y) in enumerate([(u, v), (a, b)]):
        var = np.cov(x, y)
        cov = var[0, 1]
        expected = 2 * cov / (np.trace(var) + (x.mean() - y.mean()) ** 2)
        assert fit["agreement"][i] == pytest.approx(expected)
        assert fit["stable"][i] == pytest.approx(cov)
        assert fit["within"][i] == pytest.approx(((y - x).var(ddof=1) + (y - x).mean() ** 2) / 2)
    assert fit["agreement"][2] == pytest.approx(2 * np.cov(u, v)[0, 1] / np.trace(np.cov(u, v)))
    assert fit["agreement"][2] > fit["agreement"][0]
    assert fit["change"][0] == 0


def test_subject_rank_is_independent_of_scale_and_visit_order():
    rng = np.random.default_rng(44)
    age = rng.uniform(20, 80, size=200)
    a, b = rng.lognormal(size=(2, len(age)))
    a += age
    b += age
    x = components(a, b, age)
    swapped = components(b, a, age)
    np.testing.assert_allclose(x["agreement"], swapped["agreement"])
    np.testing.assert_allclose(x["shift"], -swapped["shift"])
    assert components(np.log(a), np.log(b), age)["agreement"][0] == pytest.approx(x["agreement"][0])
    assert x["agreement"][0] < 0.3
    assert components(a, b, age * 0)["agreement"][0] > 0.8


def test_variance_boundary_has_an_explicit_interpretation():
    # For these orthogonal, centered vectors the two variance components are equal.
    m = np.tile([-1.0, 1.0, -1.0, 1.0], 20) * np.sqrt(3)
    h = np.tile([-1.0, -1.0, 1.0, 1.0], 20)
    z = components(m - h, m + h, np.zeros(len(h)))
    assert z["agreement"][1] == pytest.approx(0.5)
    assert z["stable"][1] == pytest.approx(z["within"][1])
    assert components(m, m, np.ones(len(h)))["agreement"][0] == pytest.approx(1)
    assert components(m[:1], m[:1], np.zeros(1)) is None
    assert inference(1, np.ones(4)) is None


def test_ordering_excludes_unmatched_years_and_preserves_all_ties():
    age = np.array([21.1, 21.9, 22.3, 22.5, 23.0, 23.1, 24.0, 24.5])
    a = np.array([1, 2, 1, 2, 1, 1, 1, 2])
    b = np.array([1, 2, 2, 1, 1, 2, 2, 2])
    assert ordering(a, b, age) == dict(unchanged=1, reversed=1, tied=2)
    assert ordering(a, b, age) == ordering(b, a, age)


def test_recompute_ranks_knots_and_agreement_on_each_replication():
    rng = np.random.default_rng(12)
    a, b = rng.integers(1, 10, size=(2, 110))
    age = rng.integers(18, 90, size=len(a))
    days = rng.integers(1, 40, size=len(a))
    result = analysis(a, b, age, days)
    assert result["near"]["n"] + result["later"]["n"] == len(a)
    assert result["rank"]["agreement"] == pytest.approx(reference(a, b, age))
    z = np.arctanh(result["rank"]["agreement"])
    estimates = []
    for j in range(len(a)):
        ix = np.arange(len(a)) != j
        estimates.append(np.arctanh(reference(a[ix], b[ix], age[ix])))
    se = np.std(estimates) * np.sqrt(len(a) - 1)
    assert result["rank"]["se_z"] == pytest.approx(se)
    assert result["rank"]["p"] == pytest.approx(t.cdf((z - np.arctanh(0.5)) / se, len(a) - 1))


def test_family_includes_missing_and_counts_equivalent_quantity_once():
    rows = [
        dict(
            metric=k,
            key=key,
            sex=sex,
            rank=dict(p=p, within=2, stable=1) if p is not None else None,
        )
        for k, key, sex, p in [
            (31, 31, 2, 0.02),
            (6636, 31, 2, 0.02),
            (8, 8, 2, None),
            (8, 8, 1, 0.049),
        ]
    ]
    select(rows)
    assert [r["decision"] for r in rows] == ["exclude", "exclude", "untested", "exclude"]
    assert rows[0]["rank"]["q"] == pytest.approx(0.04)
    assert rows[0]["rank"] == rows[1]["rank"]
    assert rows[3]["rank"]["q"] == pytest.approx(0.049)
    assert [r["family"] for r in rows] == [2, 2, 2, 1]


def test_full_handoff_and_aggregate_checks():
    step = report.read(decisions.SNAPSHOT)
    six = report.read()
    decisions.validate(step, six)
    groups = decisions.groups(step["rows"])
    assert decisions.counts(groups["entered"]) == [91, 94, 80, 105]
    assert decisions.counts(groups["tested"]) == [77, 78, 70, 85]
    assert decisions.counts(groups["kept"]) == [90, 94, 79, 105]
    assert decisions.counts(groups["untested"]) == [14, 16, 10, 20]
    assert decisions.counts(groups["below"]) == [4, 4, 4, 4]
    assert list(decisions.keys(groups["exclude"])) == [(114, 1)]
    assert {(r["metric"], r["sex"]) for r in groups["tested"] if r["raw"]["exclude"]} == {
        (114, 1),
        (114, 2),
    }
    for r in groups["tested"]:
        assert r["near"]["n"] + r["later"]["n"] == r["n"]
        assert 0 <= decisions.reversal(r) <= 100
        assert r["n"] <= r["first_n"]
        assert 0 <= r["composition_gap"] <= 100
        for name in TESTS:
            v = r[name]
            z = (np.arctanh(v["agreement"]) - np.arctanh(0.5)) / v["se_z"]
            assert t.cdf(z, r["n"] - 1) == pytest.approx(v["p"], abs=1e-12)
    assert step["audit"]["tests"] == 155
    assert step["audit"]["maximum_error"] < 1e-9
    for key in ("1", "2"):
        check = step["audit"]["bicarbonate"][key]
        assert check["median_absolute_change"] == 2
        assert check["first_exam_scale"] < 0.5
        assert (
            check["rank_interval"][0]
            < check["min_replicate"]
            < check["max_replicate"]
            < check["rank_interval"][1]
        )
    assert (
        step["audit"]["bicarbonate"]["difference"]["lo"]
        < 0
        < step["audit"]["bicarbonate"]["difference"]["hi"]
    )
    with pytest.raises(ValueError):
        decisions.validate(dict(step, rows=step["rows"][1:]), six)
    changed = deepcopy(step)
    changed["rows"][0]["rank"]["q"] = 0.001
    with pytest.raises(ValueError):
        decisions.validate(changed, six)


@pytest.mark.parametrize("scale", TESTS)
def test_slider_all_1001_positions_against_direct_full_family_bh(scale):
    rows = report.read(decisions.SNAPSHOT)["rows"]
    boundary = decisions.boundaries(rows, scale)
    grid = np.arange(1, 1000) / 1000
    for sex in (1, 2):
        unique = {r["key"]: r for r in rows if r["sex"] == sex}
        n = len(unique)
        assert n == (91 if sex == 1 else 93)
        direct = np.ones((n, len(grid)))
        expected = np.zeros_like(direct, dtype=bool)
        for j, (key, r) in enumerate(unique.items()):
            if "n" not in r:
                assert (key, sex) not in boundary
                continue
            x = r[scale]
            score = (np.arctanh(x["agreement"]) - np.arctanh(grid)) / x["se_z"]
            direct[j] = t.cdf(score, r["n"] - 1)
            expected[j] = grid >= boundary[key, sex]
            assert 0 < boundary[key, sex] < 1
        np.testing.assert_array_equal(false_discovery_control(direct, axis=0) <= 0.05, expected)
        # At 0 none of the measured rows are excluded, at 1 all are.
        assert sum((key, sex) in boundary for key in unique) == sum(
            "n" in r for r in unique.values()
        )


def test_offline_reader_exports_and_published_tables(tmp_path):
    step, six = report.read(decisions.SNAPSHOT), report.read()
    folder = report.HERE
    for name, text in [
        ("first-pass-decisions.md", decisions.table(step)),
        ("first-pass.md", decisions.summary(step)),
        ("table.md", report.summary_table(six)),
    ]:
        assert (folder / name).read_text(encoding="utf8") == text
    prior = deepcopy(six)
    summary = report.render(six, tmp_path, step)
    assert six == prior
    assert summary["cells"] == 711 and summary["full"] == 46 and summary["paired"] == 155
    expected = set(decisions.keys(step["rows"]))
    for filename in ("values.csv", "first-pass.csv", "sources.csv", "scenarios.csv"):
        with (tmp_path / filename).open(encoding="utf-8-sig", newline="") as f:
            output = list(csv.DictReader(f))
        assert output and all(None not in r for r in output)
        if filename in ("values.csv", "first-pass.csv"):
            assert len(output) == 185
            assert {(int(r["id"]), 1 if r["sex"] == "Men" else 2) for r in output} == expected
        if filename == "first-pass.csv":
            assert sum(r["decision"] == "exclude" for r in output) == 1
            assert sum(r["rank_p"] == "" for r in output) == 30
        if filename == "values.csv":
            assert next(r["comparison_unit"] for r in output if r["id"] == "6636") == "ratio"
    with ZipFile(tmp_path / "variation.zip") as bundle:
        assert len(bundle.namelist()) == 6 and bundle.testzip() is None
        for name in bundle.namelist():
            assert bundle.read(name) == (tmp_path / name).read_bytes()
    for page in ("index.html", "first-pass.html"):
        content = (tmp_path / page).read_text(encoding="utf8")
        assert "@@" not in content and "script src=" not in content
        payload = json.loads(content.split('id="data">')[1].split("</script>")[0])
        assert payload["step"]["summary"]["kept"]["counts"] == [90, 94, 79, 105]
        assert len(payload["rows"]) == 185
        assert all(
            r["step"]["decision"] in ("retain", "exclude", "untested") for r in payload["rows"]
        )
