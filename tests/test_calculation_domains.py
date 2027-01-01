"""A formula failure changes both panels before any participant enters."""

import csv
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from lwc.combined import SIDES
from lwc.inputs import compute
from lwc.splits import partition
from research.selection.domain_review import REGISTER, register
from studies.reconstruction import domain_audit, domains
from studies.reconstruction.database import materialize, read_blocks
from studies.reconstruction.inputs import calculate
from studies.reconstruction.unified import COMPOSITES, derive, differential, scope, study_ids

BASE = Path(domain_audit.__file__).parent


def test_inventory_and_the_two_correction_families_are_replayable():
    text, counts = register()
    assert text == REGISTER.read_text("utf8")
    rows = list(csv.DictReader(text.splitlines()))
    assert len({r["metric"] for r in rows}) == len(rows) == counts.total() == 2461
    assert counts == dict(reported=1687, defined=451, fails=89, unverified=234)
    assert {int(r["metric"]) for r in rows if "drop" in (r["men"], r["women"])} == set(
        domains.EXCLUSIONS
    )
    for side, keys in zip(SIDES, domains.panel_ids(), strict=True):
        assert [int(r["metric"]) for r in rows if r[side] == "keep"] == keys
        assert all(r["domain"] in {"reported", "defined"} for r in rows if r[side] == "keep")
    assert all(
        r["men"].startswith("out") and r["women"].startswith("out")
        for r in rows
        if r["domain"] == "unverified"
    )


def test_counterexamples_apply_to_the_identity_not_to_high_values_or_one_sex():
    for sex in (1, 2):
        assert compute(2719, {"tg": 125}, sex) == 25
        with pytest.raises(ValueError, match="400"):
            compute(2719, {"tg": 400}, sex)
        assert compute(7088, {"height": 120, "hip": 160}, sex) > 100
    original = domains.panel_ids(released=True)
    active = domains.panel_ids()
    assert set(original[0]) - set(active[0]) == {1022}
    assert set(original[1]) - set(active[1]) == {1022, 2719, 7088}
    assert len(set().union(*active)) == 50
    # Simulate the same two estimates having cleared the other sex's tests.
    both = [original[0] + [2719, 7088], original[1]]
    assert domains.review(both, ["A", "J", "KOMPAS"]) == active
    assert 1235 in active[1] and 97 not in active[1]
    assert set(scope(original[1])) - set(scope(active[1])) == {2719, 7088, 26, 97}


def test_zero_white_cell_count_does_not_require_or_invent_a_percentage():
    for keys in domains.panel_ids():
        assert 972 in keys and 1022 not in keys and 1022 in scope(keys)
    with np.errstate(divide="raise", invalid="raise"):
        total = np.array([[0.0, 0.0], [4.0, 4.0], [5.0, 5.0]])
        count = np.array([[0.0], [1.0], [np.nan]])
        pct = differential(count, total, np.full_like(total, 20.0))
        assert np.isnan(pct[0]).all()
        np.testing.assert_array_equal(pct[1:], [[25, 25], [20, 20]])
        np.testing.assert_array_equal(
            derive("A", {108: total, 1022: pct}, [972])[972], [[0, 0], [1, 1], [1, 1]]
        )


def test_store_keeps_zero_counts_without_scoring_or_imputing_a_fraction(tmp_path):
    rng = np.random.default_rng(35)
    n = 150
    people = pd.DataFrame(
        dict(wave="A", sex=2, age=20 + np.arange(n) % 60),
        index=[f"sample-{i}" for i in range(n)],
    )
    people.loc["sample-0", "wave"] = "Wuhan"
    people["study"] = study_ids(people)
    people["source"] = people.wave
    people["exam_age"] = people.age
    people["partition"] = partition(people)
    v = pd.DataFrame(
        {108: rng.uniform(3, 8, n), 1022: rng.uniform(15, 40, n), 27: np.nan, 884: np.nan},
        index=people.index,
    )
    v[972] = calculate("A", 972, v)
    v.iloc[:2, v.columns.get_loc(108)] = 0
    v.iloc[:2, v.columns.get_loc(1022)] = np.nan
    v.iloc[:2, v.columns.get_loc(972)] = [0, np.nan]
    root = tmp_path / "private"
    counts, _ = materialize(people, v, [108, 972], root)
    assert counts.all_nodes.sum() == n
    for ix, data in read_blocks(root):
        assert np.isnan(data[1022][ix < 2]).all()
        assert (data[972][ix < 2] == 0).all()
    assert pd.read_parquet(root / "pairing.parquet").missing_inputs.iloc[:2].eq(0).all()


def test_new_protocol_or_equal_sized_substitution_needs_review(monkeypatch):
    original = domains.panel_ids(released=True)
    with pytest.raises(ValueError, match="inventory"):
        domains.review([[99999, *original[0][1:]], original[1]], ["A"])
    with pytest.raises(ValueError, match="inventory"):
        domains.review([original[0] + [original[0][0]], original[1]], ["A"])
    before = domains.parents
    monkeypatch.setattr(
        domains, "parents", lambda w, k: (127, 1253) if w == "J" and k == 129 else before(w, k)
    )
    with pytest.raises(ValueError, match="129 in J"):
        domains.panel_ids()


def test_qualified_ingredients_and_feasible_boundary_values():
    assert calculate("J", 129, {127: 100, "uibc": 0}) == 100
    assert calculate("KOMPAS", 129, {127: 14 * 5.5845, "transferrin": 2.78}) == pytest.approx(20)
    assert calculate("B", 129, {127: 210, 128: 200}) == 105
    assert calculate("A", 118, {1239: 0, 1253: 1}) == 0
    assert calculate("A", 972, {108: 3.0, 1022: 0}) == 0
    assert calculate("A", 7074, {53: 3, 7191: 0}) == 3
    assert calculate("A", 6628, {28: 32, 474: 25}) == pytest.approx(32 - 2.5 * np.pi)


def test_existing_profiles_keep_every_person_input_and_node(tmp_path, monkeypatch):
    released = domains.panel_ids(released=True)[1]
    keys = domains.panel_ids()[1]
    layout = dict(keys=released, fields=scope(released), nodes=128, pairing="adjusted_empirical")
    (tmp_path / "layout.json").write_text(json.dumps(layout))
    values = {k: np.ones((3, 128)) for k in scope(released)}
    values[97][:] = np.array([80, 400, 650])[:, None]
    values[97][0, 1::2] = 450
    values[26][:] = 120
    values[21][:] = 160
    original = derive("A", {k: x for k, x in values.items() if k not in COMPOSITES}, released)
    order = np.array([2, 0, 1])
    monkeypatch.setattr(domain_audit, "read_blocks", lambda _: [(order, original)])
    [(ix, filtered)] = domain_audit.retained_blocks(tmp_path, 2)
    assert np.array_equal(ix, order)
    assert set(filtered) == set(scope(released)) - {2719, 7088}
    assert all(filtered[k] is original[k] for k in filtered)
    assert all(np.isfinite(filtered[k]).all() for k in keys)


def test_all_profile_counts_match_the_original_adjusted_grid():
    totals = json.loads((BASE / "domain-coverage.json").read_text("utf8"))
    # Pairing preserves the coverage grid. Its single published copy is in transfer.
    grid = pd.read_csv(BASE / "transfer/grid.csv")
    people = pd.read_csv(BASE / "adjusted/people.csv")
    for side, keys in zip(SIDES, domains.panel_ids(), strict=True):
        record = totals[side]
        base = people.loc[people.sex == side]
        cells = grid.loc[grid.sex == side]
        assert keys == record["terms"]
        assert record["participants"] == base.people.sum()
        assert record["zero_white_counts"] == 0
        assert record["paired_counts_wuhan"] == base[base.wave.eq("Wuhan")].people.sum()
        assert record["profiles"] == 128 * base.people.sum()
        assert record["previous_all_profiles"] == base.all_nodes.sum()
        assert record["previous_complete_people"] == base.complete.sum()
        assert record["previous_complete_profiles"] == base.complete_nodes.sum()
        assert record["age_only"] == base.age_only_people.sum()
        kept = cells[cells.metric.isin(scope(keys))]
        assert set(kept.metric) == set(scope(keys))
        assert kept.partial.sum() == 0
        gaps = kept.groupby("metric").missing.sum()
        assert {str(k): v for k, v in gaps.items() if v} == record["absent"]
        assert record["all_profiles"] == record["complete_people"] == base.people.sum() - gaps.max()
        assert record["complete_profiles"] == record["all_profiles"] * 128
        assert record["all_informed"] == record["all_profiles"] - record["age_only"]
        dropped = cells[cells.metric.isin(domains.EXCLUSIONS)]
        assert set(map(int, record["removed"])) == set(dropped.metric)
        for k, rows in dropped.groupby("metric"):
            assert record["removed"][str(k)] == dict(
                observed=rows.observed.sum(),
                unsupported=rows.missing.sum(),
                partial=rows.partial.sum(),
            )
    women = totals["women"]
    tg = women["fasting_tg_400_or_above"]
    assert tg["measured"] == 224 and tg["every_profile"] - tg["measured"] == 23
    assert tg["some_profiles"] == women["removed"]["2719"]["partial"]
    assert tg["profiles"] == women["profiles"] - women["previous_complete_profiles"]
    assert women["body_fat_outside_percent"] == 0
