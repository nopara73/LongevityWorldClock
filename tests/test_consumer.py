"""Step 8 considers the exact result an ordinary person could obtain."""

import pytest

from lwc.catalogue import assessment, lookup
from lwc.consumer import check_routes
from lwc.files import lines
from lwc.inputs import report_troponin
from lwc.names import LABELS
from paper.research import catalogue


def test_access_does_not_reward_uncertainty_or_an_inexpensive_offer():
    example = dict(route="Clinic", allow=True, definition="A specified ordinary measurement.")
    check_routes({"Clinic": example}, {"Clinic"})
    for change in (
        dict(unverified=True),
        dict(borderline="No evidence"),
        dict(price=1),
        dict(allow=False, borderline="Probably", reference="https://example.com"),
    ):
        with pytest.raises(ValueError):
            check_routes({"Clinic": {**example, **change}}, {"Clinic"})
    check_routes({"Clinic": {**example, "allow": False, "unverified": True}}, {"Clinic"})


def test_every_access_route_has_one_decision_including_the_grouped_families():
    _, stages, _, evidence = assessment()
    routes = {r["route"]: r for r in lines("routes")}
    votes = lookup("decisions")
    checks = {votes[k]["access"] for k in stages[6]}
    checks.update(
        r["family"]["batch"]["access"]
        for r in lines("inventory")
        if "access" in r.get("family", {}).get("batch", {})
    )
    check_routes(routes, checks)
    for k in stages[6]:
        route = routes[evidence[7][k]["route"]]
        assert (k in stages[7]) is route["allow"]
        if route.get("borderline"):
            assert route["reference"] and not route.get("unverified")
    assert {82, 83, 84, 53, 52} <= stages[7]
    assert {117, 1771, 7190, 7196} <= stages[6] - stages[7]


def test_benchmark_and_compensation():
    c = catalogue()
    m = c["metrics"]
    for k in (99, 2908):
        assert m[k]["decisions"][6]["code"] == "benchmark"
    for k in (99, 2908, 156, 6623, 1770, 269, 1009, 1007, 1651, 1220):
        assert m[k]["exit"] == 6
        assert m[k]["decisions"][6]["source"].startswith("https://")
        assert 7 not in m[k]["decisions"]
    assert m[31]["decisions"][6]["allow"]  # Height is fixed, waist-to-height can change.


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
