"""Check the boundary between the immutable model and subsequent protocol audits."""

from collections import Counter

import pytest

from lwc.backfill import check, mentions, reconcile, spelling
from lwc.files import RESULTS, lines, read_json
from lwc.trace import Ledger, public_record


def test_all_inventory_rows_can_be_traced():
    ledger = Ledger()
    screen = ledger.screen
    assert len(ledger.raw) == screen["raw"]
    assert len(ledger.families) == screen["family_rows"]
    assert ledger.families[100001]["family"]["stop_step"] == 7
    assert not ledger.families.keys() & ledger.raw.keys()
    for row in ledger.families.values():
        family = row["family"]
        assert family["why"] and family["scope"] and family["count"] and family["unit"]
        assert all(k in ledger.raw for k in family["examples"])
    assert len(ledger.omitted) == 446
    assert len(ledger.omitted | ledger.legacy) == 1307
    assert Counter(row["reason"] for row in (ledger.omitted | ledger.legacy).values()) == {
        "codebook category": 672,
        "quantitative scale unconfirmed": 523,
        "category or procedure": 60,
        "categorical result": 31,
        "cover": 12,
        "drop": 9,
    }
    assert all(
        k in ledger.primary or k in ledger.retired
        for row in ledger.reviews.values()
        for k in row["related"]
    )
    for k in ledger.raw:
        item = ledger.entry(k)
        assert item.get("exit") == 1 or item.get("linked") or item["outputs"]
    assert public_record(ledger.entry(10189))["exit"] == 2
    assert "category" in ledger.entry(10189)["resolution"]["note"]
    # Equal counts can hide a dropped candidate and an unrelated replacement.
    assert [len(stage) for stage in ledger.stages] == screen["rounds"]
    assert ledger.stages[1] <= {
        c["metric"]
        for entry in ledger.current["raw"].values()
        if "family" not in entry
        for c in entry["choices"]
        if c["decision"] == "retain"
    }
    assert ledger.tests.keys() == {
        (k, r["sex"]) for k, t in ledger.data.items() for r in t["by_sex"] if r["available"]
    }
    assert {r["raw"] for r in ledger.search("vo2max")} == {
        r["raw"] for r in ledger.search("VO₂max")
    }
    assert {6692, 6693, 6698} <= ledger.stages[1]
    assert ledger.metric(6693)["exit"] == 9
    assert ledger.metric(117)["exit"] == 7
    assert ledger.metric(1801)["equivalents"][0]["exit"] == 7
    assert ledger.entry(1221)["outputs"][0]["result"]["metric"] == 7074
    assert ledger.entry(1221)["recheck"]["related"] == [53]
    assert ledger.metric(53)["men"]["mortality"]["pass13"]
    assert ledger.metric(53)["women"]["mortality"]["pass13"]
    assert ledger.metric(7074)["women"]["exit"] == 11
    assert ledger.metric(911)["women"]["exit"] == 13
    assert public_record(ledger.metric(26))["exit"] == 7
    assert public_record(ledger.metric(742))["exit"] == "merged"
    assert public_record(ledger.entry(100001))["shared_exclusion"] == 7
    assert 8 in public_record(ledger.metric(7))["decisions"]
    assert public_record(ledger.metric(884))["women"]["exit"] == 12
    assert public_record(ledger.metric(135))["women"]["mortality"]["pass13"]
    assert public_record(ledger.metric(6645))["exit"] == "merged"
    for sex, side in enumerate(("men", "women"), 1):
        count = Counter(ledger.metric(k)[side]["exit"] for k in ledger.stages[-1])
        assert count[None] == len(ledger.panels[side]["small"]["ids"])
        available = sum(
            r["available"] for row in ledger.data.values() for r in row["by_sex"] if r["sex"] == sex
        )
        tests = [r for (_, s), r in ledger.tests.items() if s == sex]
        assert len(ledger.stages[-1]) - count[10] == available == len(tests)
        assert count[11] == sum(not t["predicts"] for t in tests)
        assert count[12] == sum(t["predicts"] and not t["pass13"] for t in tests)
        from studies.variation import step14

        eligible = step14.selected(step14.load())
        assert {
            k
            for k in ledger.stages[-1]
            if ledger.metric(k)[side]["exit"] in (None, "selection", "joint", "separate")
        } == {t["metric"] for t in tests if t["pass13"] and t["metric"] in eligible}
        assert count[13] == sum(t["pass13"] and t["metric"] not in eligible for t in tests)
        assert public_record(ledger.metric(7))[side]["exit"] is None
        assert ledger.metric(7)[side]["mortality"]["pass13"]
        assert ledger.metric(53)[side]["exit"] == "selection"
        for k in (111, 114, 115, 7235):
            assert ledger.metric(k)[side]["mortality"]["pass13"]
            assert public_record(ledger.metric(k))[side]["exit"] == 14


def test_all_prior_unmapped_entries_are_accounted_for():
    ledger = Ledger()
    reviewed = {k: r for k, r in ledger.reconciled.items() if r["review"] == "Recheck"}
    assert set(reviewed) == ledger.reviews.keys() - {1221}
    assert len(reviewed) == 67 and len(ledger.reconciled) == 445
    assert Counter(t["resolution"] for t in reviewed.values()) == {
        "Screened": 29,
        "Equivalent": 35,
        "Split": 1,
        "Response record": 1,
        "Procedure": 1,
    }
    for k, r in ledger.reconciled.items():
        record = ledger.entry(k)
        assert record["review"] == r and r["note"]
        if r.get("metrics") and r["resolution"] in {"Screened", "Equivalent", "Split"}:
            assert {x["result"]["metric"] for x in record["outputs"]} == set(r["metrics"])
    assert 9717 not in ledger.raw or ledger.raw[9717]["name"] != ledger.raw[463]["name"]
    assert ledger.reconciled[1378]["metrics"] == [7234]
    assert ledger.reconciled[1167]["metrics"] == [867]
    for k, item in ledger.retired.items():
        assert {t["metric"] for t in ledger.metric(k)["equivalents"]} == set(item["metrics"])
    for k in ledger.rediscovered:
        assert ledger.entry(k)["rediscovery"] and ledger.quant[k]


def test_backfill_covers_later_names_and_never_creates_an_extra_vote():
    inventory = lines("inventory")
    proposals = lines("quantification")
    names = {spelling(r["name"]) for r in inventory if "family" not in r}
    members = lines("grouped")
    archived = {r["current"]["metric"] for r in members if "current" in r}
    names.update(spelling(r["seed"]["name"]) for r in members)
    assert all(spelling(name) in names for _, name, *_ in mentions(proposals, archived))
    assert reconcile(inventory, proposals) == inventory

    # A new public label for an existing reading needs a traceable name,
    # even when there is no change to the evidence or fitted equation.
    newer = [
        dict(q, name="New definition of one measurement") if q["entry"] == 7 else q
        for q in proposals
    ]
    with pytest.raises(ValueError, match="Inventory missing or stale"):
        check(inventory, newer)
    updated = reconcile(inventory, newer)
    assert len(updated) == len(inventory) + 1
    assert updated[-1]["backfill"] == {"proposal": [7]}
    check(updated, newer)

    ledger = Ledger()
    assert ledger.backfilled.isdisjoint(ledger.quant)
    assert {
        link["parent"] for link in ledger.entry(9206)["linked"] if link["role"] == "umbrella"
    } == {7, 8}
    assert {link["result"]["metric"] for link in ledger.entry(9038)["linked"]} == {13}
    assert {m: ledger.metric(m)["exit"] for m in range(7190, 7197)} == {
        7190: 7,
        7191: 9,
        7192: 7,
        7193: 7,
        7194: 7,
        7195: "merged",
        7196: 7,
    }


def test_archived_grip_protocols_on_common_support():
    data = read_json(RESULTS.parent / "provenance/v2026-12-25.5/grip.json")
    for side in ("men", "women"):
        for part in ("development", "audit"):
            test = data[part][side]
            assert test["age"] == [20, 79]
            assert test["distinct_sums"] == test["n"] > test["deaths"] > 0
            for key in ("both", "published"):
                v = test["deltas"][f"{key}-best"]
                assert v["diff"] == pytest.approx(
                    test["estimates"][key]["c"] - test["estimates"]["best"]["c"]
                )
                assert v["lo"] <= v["diff"] <= v["hi"]
