"""Restrict the enrollment register to quantities that reached linkage."""

from lwc.files import RESULTS, read_json

from .accessible import DROPPED


def availability():
    rows = read_json(RESULTS / "availability.json")
    return [r for r in rows if r["metric"] not in DROPPED]


def baseline():
    # The original enrollment file also includes tests eliminated before linkage.
    active = {r["metric"] for r in availability()}
    tests = read_json(RESULTS / "screening.json")["tests"]
    return {(r["metric"], r["sex"]): r for r in tests if r["metric"] in active}
