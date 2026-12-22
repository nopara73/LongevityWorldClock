"""Check the boundary between the immutable model and subsequent protocol audits."""

from collections import Counter

import pytest

from lwc.files import RESULTS, read_json
from lwc.trace import Ledger


def test_all_inventory_rows_can_be_traced():
    ledger = Ledger()
    assert len(ledger.raw) == 9021
    assert len(ledger.families) == 42
    assert ledger.families[100001]["family"]["terminal"] == 7
    assert not ledger.families.keys() & ledger.raw.keys()
    for row in ledger.families.values():
        family = row["family"]
        assert family["why"] and family["scope"] and family["count"] and family["unit"]
        assert all(k in ledger.raw for k in family["examples"])
    assert len(ledger.omitted) == 1307
    assert Counter(row["reason"] for row in ledger.omitted.values()) == {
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
        assert item.get("exit") == 1 or item["outputs"]
    assert len(ledger.stages[7]) == 251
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
    assert ledger.metric(135)["women"]["exit"] is None
    assert ledger.metric(135)["men"]["exit"] == "selection"
    for sex, side in enumerate(("men", "women"), 1):
        counts = Counter(ledger.metric(k)[side]["exit"] for k in ledger.stages[-1])
        assert counts[None] == (6 if sex == 1 else 11)
        for i in (8, 9, 10):
            phase = sum(row[f"r{i}"] for (k, j), row in ledger.phase.items() if j == sex)
            assert len(ledger.stages[-1]) - sum(counts[j] for j in range(8, i + 1)) == phase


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
