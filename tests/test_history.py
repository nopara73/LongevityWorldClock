"""Check the boundary between the immutable model and subsequent protocol audits."""

from collections import Counter

import pytest

from lwc.backfill import check, mentions, reconcile, spelling
from lwc.files import RESULTS, lines, read_json
from lwc.trace import Ledger, public_record


def test_all_inventory_rows_can_be_traced():
    ledger = Ledger()
    screen = read_json(RESULTS / "screen.json")
    assert len(ledger.raw) == screen["raw"]
    assert len(ledger.families) == screen["family_rows"]
    assert ledger.families[100001]["family"]["stop_step"] == 5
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
    assert all(k in ledger.primary for row in ledger.reviews.values() for k in row["related"])
    for k in ledger.raw:
        item = ledger.entry(k)
        assert item.get("exit") == 1 or item.get("linked") or item["outputs"]
    assert len(ledger.stages[7]) == screen["rounds"][-1]
    assert {r["raw"] for r in ledger.search("vo2max")} == {
        r["raw"] for r in ledger.search("VO₂max")
    }
    assert ledger.metric(6692)["exit"] == 5
    assert ledger.metric(117)["men"]["exit"] == "selection"
    assert ledger.metric(1801)["exit"] == 5
    assert ledger.entry(1221)["outputs"][0]["result"]["metric"] == 7074
    assert ledger.entry(1221)["recheck"]["related"] == [53]
    assert ledger.metric(53)["women"]["exit"] == "selection"
    assert ledger.metric(7074)["women"]["exit"] == 11
    assert ledger.metric(911)["women"]["exit"] == "selection"
    assert public_record(ledger.metric(26))["exit"] == 5
    assert public_record(ledger.metric(742))["women"]["exit"] == 12
    assert public_record(ledger.entry(100001))["shared_exclusion"] == 5
    assert 6 in public_record(ledger.metric(742))["decisions"]
    assert ledger.metric(135)["women"]["exit"] is None
    assert ledger.metric(135)["men"]["exit"] == "selection"
    for sex, side in enumerate(("men", "women"), 1):
        counts = Counter(ledger.metric(k)[side]["exit"] for k in ledger.stages[-1])
        assert counts[None] == (5 if sex == 1 else 14)
        for i in (8, 9, 10):
            phase = sum(row[f"r{i}"] for (k, j), row in ledger.phase.items() if j == sex)
            assert len(ledger.stages[-1]) - sum(counts[j] for j in range(8, i + 1)) == phase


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
        7190: 5,
        7191: 7,
        7192: 5,
        7193: 5,
        7194: 5,
        7195: 5,
        7196: 5,
    }


def test_grip_protocols_on_common_support():
    data = read_json(RESULTS / "grip.json")
    for side in ("men", "women"):
        for key in ("best", "both", "published"):
            p = data["profiles"][side][key]
            assert 30 <= p["values"].index(max(p["values"])) + p["start"] <= 34
        for part in ("development", "audit"):
            test = data[part][side]
            assert test["age"] == [30, 79]
            assert test["distinct_sums"] == test["n"] > test["deaths"] > 0
            for key in ("both", "published"):
                v = test["deltas"][f"{key}-best"]
                assert v["diff"] == pytest.approx(
                    test["estimates"][key]["c"] - test["estimates"]["best"]["c"]
                )
                assert v["lo"] <= v["diff"] <= v["hi"]
