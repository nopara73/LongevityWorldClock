"""The same availability and cost rules apply to every purchase path."""

from statistics import median

import pytest

from lwc.consumer import check_costs, cost
from lwc.inputs import report_troponin
from lwc.names import LABELS
from paper.costs import pricing
from paper.research import catalogue


def test_one_checkout_per_supplier():
    quotes = {
        "a": {"provider": "Lab", "price": 1.03, "fee": 9.99},
        "b": {"provider": "Lab", "price": 3.02, "fee": 9.99},
        "c": {"provider": "Store", "price": 4.96, "fee": 1.57},
        "d": {"provider": "Lab", "price": 4.50},
    }
    assert cost([], quotes) is None
    assert cost(["a", "b", "c"], quotes) == 20.57
    with pytest.raises(ValueError, match="Conflicting"):
        cost(["a", "d"], quotes)
    with pytest.raises(ValueError, match="once"):
        cost(["c", "c"], quotes)


def test_visit_and_all_access_decisions_can_be_recomputed_from_receipts():
    c = catalogue()
    quotes = c["quotes"]
    routes = c["routes"]
    price = check_costs(routes, quotes)

    def cents(offer):
        items = [quotes[k] for k in offer["items"]]
        if not items:
            return None
        fees = {q["provider"]: round(100 * q.get("fee", 0)) for q in items}
        return sum(fees.values()) + sum(round(100 * q["price"]) for q in items)

    limit = median(cents(offer) for offer in price["options"])
    assert price["benchmark"] * 100 == pytest.approx(limit)
    screened = [m["decisions"][5] for m in c["metrics"].values() if 5 in m["decisions"]]
    amounts = []
    for row in screened:
        path = routes[row["route"]]
        amount = cents(path)
        if path["available"]:
            assert amount is not None
            amounts.append(amount)
        assert row["allow"] is (path["available"] and amount <= limit)
    summary = pricing(c)
    assert summary["tested"] - summary["unavailable"] == len(amounts)
    for q in summary["choices"]:
        assert q["retained"] == sum(value <= cents(q) for value in amounts)
    key = next(k for k, v in routes.items() if v["allow"])
    with pytest.raises(ValueError, match="Inconsistent access"):
        check_costs({**routes, key: {**routes[key], "allow": False}}, quotes)


def test_benchmark_and_compensation():
    c = catalogue()
    m = c["metrics"]
    for k in (99, 1233, 2908):
        assert m[k]["decisions"][4]["code"] == "benchmark"
    for k in (99, 1233, 2908, 156, 6623, 1770, 269, 1009, 1007, 1651, 1220):
        assert m[k]["exit"] == 4
        assert m[k]["decisions"][4]["source"].startswith("https://")
        assert 5 not in m[k]["decisions"]
    assert m[31]["decisions"][4]["allow"]  # Height is fixed, waist-to-height can change.


def test_body_shape_dimensions_match_the_definition():
    # Waist / (BMI^(2/3) × sqrt(height)), Krakauer & Krakauer 2012, p. 2.
    # Length exponent = 1 + 2(2/3) − 1/2 = 11/6.
    assert catalogue()["metrics"][6638]["unit"] == "m^(11/6)·kg^(−2/3)"
    assert LABELS[6638][2] == "m¹¹ᐟ⁶/kg²ᐟ³"


def test_clinical_troponin_precision():
    assert [report_troponin(x) for x in (0, 2.99, 5.9, 6, 6.49, 6.5, 17.9)] == [
        6,
        6,
        6,
        6,
        6,
        7,
        18,
    ]
