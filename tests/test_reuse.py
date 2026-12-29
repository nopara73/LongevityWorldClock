"""Protect both sides of reuse: skip unrelated work, never trust counts or stale outputs."""

from copy import deepcopy
from dataclasses import replace

import numpy as np
import pandas as pd
import pytest

from lwc import dependencies as dep
from lwc import fingerprints as fp
from lwc import inputs, preparation, train, update
from lwc.files import RESULTS, read_json, sha256
from research import update as screen
from research.cohort import Frame
from studies.variation import refresh, step14


def test_changes_to_docs_mtime_and_unrelated_methods(tmp_path):
    source = "def f():\n return 1\n"
    text = '"""Study notes."""\n# heading\n' + source + "\ndef g(): return 5\n"
    assert dep.ast_key(source, ("f",)) == dep.ast_key(text, ("f",))
    assert dep.ast_key(source) != dep.ast_key(source.replace("1", "2"))
    path = tmp_path / "case.json"
    dep.write_atomic(path, {"result": 1})
    key = [1, 2]
    old = dep.artifact(path, key)
    path.touch()
    assert dep.verified(path, key, old)
    assert not dep.verified(path, [1, 3], old)
    dep.write_atomic(path, {"result": 0})
    assert not dep.verified(path, key, old)


def test_linkage_depends_on_membership_and_development_deaths_only():
    f = pd.DataFrame(dict(sex=[1, 2, 2], wave=["III", "G", "I"], dead=[0, 1, 1]))
    labels = pd.Series(["development", "audit", "development"])
    seen = pd.Series([True, True, False])

    def key():
        return preparation.linkage_inputs(f, f, labels, seen, seen)

    start = key()
    f.loc[1, "dead"] = 0  # Test outcome
    f.loc[2, "wave"] = "III"  # Someone with no reading
    assert key() == start
    f.loc[0, "dead"] = 1
    assert key() != start
    f.loc[0, "dead"] = 0
    seen[0], seen[2] = False, True
    assert key() != start


def test_separate_search_fit_and_resolution_keys():
    f = Frame(
        wave=np.array(["A", "A", "B"]),
        age=np.array([20, 40, 70]),
        value=np.array([5.0, 7.0, 9.0]),
        time=np.array([10, 20, 30]),
        died=np.array([True, False, False]),
        delayed=np.zeros(3, bool),
        limit=np.array([40, 40, 40]),
        unit=np.arange(3),
        stratum=np.zeros(3, int),
        clinical=np.zeros(3, bool),
    )
    ids = [1, 2, 3]
    case = screen.inputs(f, ids, 53, 1, "kgf")
    assert case == screen.inputs(replace(f, clinical=~f.clinical), ids, 53, 1, "kgf")
    assert case != screen.inputs(f, [1, 3, 2], 53, 1, "kgf")
    assert case != screen.inputs(f, ids, 53, 1, "other protocol")
    r = dict(
        winning=dict(month=18),
        model=dict(age_marker=[1], age_knots=[2], knots=[3], sse0=5, sst=6),
        seed=8,
        p=0.02,
    )
    # Follow-up after this duration matters to the complete search, not to the selected smooth.
    later = replace(f, time=np.array([10, 20, 31]))
    other = screen.inputs(later, ids, 53, 1, "kgf")
    assert screen.test_key(case) != screen.test_key(other)
    fit = screen.smooth_key(f, case, r)
    assert fit == screen.smooth_key(later, other, dict(r, p=0.3))
    assert fit != screen.smooth_key(f, case, dict(r, winning=dict(month=19)))
    q = np.ones(3, bool)
    mesh = dict(penalty=1, scale=8, x=[1], y=[2], nodes=[3])

    def key(mask):
        return screen.absolute_key(fit, mesh, dict(age=40, radius=5), mask, f, 18)

    assert key(q) != key(~q)


def test_repeatability_rebinds_full_provenance_without_retesting(monkeypatch):
    verified = refresh.verify()
    before = step14.source()
    new = dict(before, screening="a different tag", screen_sha256="b" * 64)

    def forbid(*a, **kw):
        raise AssertionError("an unrelated screening change must not rerun paired tests")

    monkeypatch.setattr(step14, "source", lambda: new)
    for fn in ("development", "bilateral", "nhanes", "classify"):
        monkeypatch.setattr(step14, fn, forbid)
    data, _, _, changed = refresh.compute((), *refresh.prior(step14.SNAPSHOT, refresh.RECEIPT))
    assert not changed
    assert data == dict(verified, **new)
    step14.validate(data)


def test_missing_repeatability_receipt_or_tampered_column_never_reuses(tmp_path):
    evidence = tmp_path / "repeat-inputs.json"
    assert refresh.prior(step14.SNAPSHOT, evidence) == ({}, {})
    receipt = read_json(refresh.RECEIPT)
    receipt["columns"]["53"] = "0" * 64
    dep.write_atomic(evidence, receipt)
    assert refresh.prior(step14.SNAPSHOT, evidence) == ({}, {})


def test_identity_change_and_family_drop_without_retesting_remaining_rows(monkeypatch):
    cache, old = refresh.prior(step14.SNAPSHOT, refresh.RECEIPT)
    # Replace one direct test by a different identity, leaving the family size alone.
    a, b = list(cache["plan"]["readings"])[:2]
    new = deepcopy(cache["plan"])
    new["readings"][a] = new["readings"][b]
    assert refresh.changes(cache["plan"], new) == {int(a)}
    primary = step14.candidates()
    raw = next(
        k
        for k in primary
        if k in inputs.DIRECT
        and k not in step14.HANDS
        and all(k not in row.get("inputs", []) for row in old["rows"])
    )
    current = {k: v for k, v in primary.items() if k != raw}
    monkeypatch.setattr(step14, "candidates", lambda: current)
    classify = step14.classify
    called = []

    def correct(*args):
        called.append(True)
        return classify(*args)

    monkeypatch.setattr(step14, "classify", correct)
    data, _, _, changed = refresh.compute((), cache, old)
    assert called == [True] and not changed
    assert {r["metric"] for r in data["rows"]} == set(current)
    step14.validate(data)


def test_sex_specific_terms_ingredients_and_folds(monkeypatch):
    f = pd.DataFrame(
        dict(
            sex=[1, 1, 2, 2],
            age=[47, 68, 54, 58],
            wave=["A"] * 4,
            weight=[1.0] * 4,
            months=[20, 40, 60, 80],
            dead=[0, 1, 0, 1],
            editorial=[None] * 4,
        )
    )
    x = pd.DataFrame(
        {7: [120.0, 118.0, 124.0, 132.0], 8: [88.0, 70.0, 76.0, 82.0], 9: [66.0, 80.0, 70.0, 90.0]}
    )
    tests = [{"sex": s, "metric": k, "pass": k != 8} for s in (1, 2) for k in (7, 8, 9)]
    monkeypatch.setattr(train, "development", lambda: (f, x))
    monkeypatch.setattr(fp, "definitions", lambda: {7: "SBP", 8: "DBP", 9: "pulse"})

    def jobs():
        d = fp.Development(tests)
        return [d.job(s, family) for s in (1, 2) for family in ("primary", "common")]

    initial = jobs()
    f.loc[0, "editorial"] = "unrelated"
    x.loc[0, 8] = 85
    assert jobs() == initial
    x.loc[0, 9] = 67
    changed = jobs()
    assert changed[0] != initial[0] and changed[1:] == initial[1:]
    x.loc[0, 9] = 66
    tests[2]["pass"] = False
    tests[1]["pass"] = True
    assert jobs()[0] != initial[0] and jobs()[2:] == initial[2:]
    tests[2]["pass"] = True
    tests[1]["pass"] = False
    monkeypatch.setattr(fp, "folds", lambda frame: np.full(len(frame), 99))
    assert jobs()[0] != initial[0]
    sig = fp.specifications([31], {31: "ratio"})
    monkeypatch.setitem(inputs.DERIVED, 31, ("waist mass", "test substitution"))
    assert sig != fp.specifications([31], {31: "ratio"})


def test_entry_rebind_keeps_real_decisions_and_rejects_sex_swap():
    old = read_json(RESULTS / "eligibility.json")
    tests = update.eligibility.projection()
    expected = update.rebind_gate(old, deepcopy(tests))
    assert expected["screen"] == sha256(update.eligibility.SCREEN)
    assert expected["repeatability"] == sha256(step14.SNAPSHOT)
    a = next(r for r in tests if r["pass"])
    b = next(r for r in tests if not r["pass"] and r["sex"] != a["sex"])
    a["pass"], b["pass"] = False, True
    with pytest.raises(ValueError, match="identities"):
        update.rebind_gate(old, tests)


def test_integrity_miss_is_local_and_whole_family_is_checked(tmp_path, monkeypatch):
    monkeypatch.setattr(update, "RESULTS", tmp_path)
    monkeypatch.setattr(fp, "algorithms", lambda: {"curves": "method1"})
    files = ["curvature-men", "formula-primary-men"]
    for k in files:
        dep.write_atomic(tmp_path / (k + ".json"), dict(data=1))
    prior = update.Plan({}, 1)
    prior.reuse("curves", 1, [7, 9], files)
    record = update.signed(dict(stages=prior.keys, outputs=update.outputs()))
    assert update.valid(record)
    plan = update.Plan(record, 1)
    assert plan.reuse("curves", 1, [7, 9], files)
    assert not plan.reuse("curves", 1, [8, 9], files)
    plan.methods["curves"] = "method2"
    assert not plan.reuse("curves", 1, [7, 9], files)
    plan.methods["curves"] = "method1"
    (tmp_path / "formula-primary-men.json").unlink()
    assert not plan.reuse("curves", 1, [7, 9], files)
    assert not preparation.matches(tmp_path, {}, ["absent"])
    assert train.tasks({(1, "primary"): None}, [0]) == [
        (s, k, 0) for s in (1, 2) for k in train.FAMILIES if (s, k) != (1, "primary")
    ]


def test_reselect_budget_from_released_folds():
    for sex, family in update.BOTH:
        stored = fp.result("path-" + family, sex)
        _, _, folds, last = train.replay_path(sex, family)
        curve, small, targets = train.summarize(folds)
        assert curve == stored["curve"] and targets == stored["thresholds"]
        assert small["budget"] == stored["chosen_budget"]
        assert last["rows"] == stored["development_path"]


def test_comparison_relabels_only_an_identical_verified_analysis(tmp_path, monkeypatch):
    monkeypatch.setattr(update, "ROOT", tmp_path)
    monkeypatch.setattr(update, "RESULTS", tmp_path / "results")
    f = tmp_path / "provenance" / "scale-comparison.json"
    for key in ("lock", "years-lock"):
        dep.write_atomic(update.RESULTS / (key + ".json"), {"new": key})
    dep.write_atomic(tmp_path / "research" / "release.json", {"tag": "new"})
    dep.write_atomic(
        f, {"revised_lock": "x", "revised_reference": "y", "screening": "old", "men": 42}
    )
    previous = dict(
        comparison_inputs="effective",
        comparison=sha256(f),
        outputs={"lock.json": "x", "years-lock.json": "y"},
    )
    assert update.refresh_comparison(previous, "changed") is None
    assert sha256(f) == previous["comparison"]
    assert update.refresh_comparison(previous, "effective") == sha256(f)
    assert read_json(f) == dict(
        revised_lock=sha256(update.RESULTS / "lock.json"),
        revised_reference=sha256(update.RESULTS / "years-lock.json"),
        screening="new",
        men=42,
    )
    with pytest.raises(ValueError, match="prior release"):
        update.refresh_comparison(previous, "effective")
