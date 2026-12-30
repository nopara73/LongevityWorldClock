"""Freeze the input comparisons. Reuse paired readings only for the same protocol and sex."""

import argparse
from pathlib import Path

from lwc.inputs import FIELDS, ingredients
from research.review import digest
from studies.variation.step14 import INPUT_IDS

from .conflicts import checked_rules
from .corpus import HERE
from .protocol import direction
from .reviewer import ident, packet, read, run_jobs, write


# The 360-cell table is an assay calculation, not a public clock input.
def fields(k):
    return ("tc", "hdl", "tg") if k == 1229 else ingredients(k)


def combined():
    return {
        (r["metric"], c["sex"]): fields(r["metric"])
        for r in read("cases.json")
        if len(fields(r["metric"])) > 1
        for c in r["cases"]
    }


def capacity(v):
    # Both maxima are valid efforts, irrespective of which hand won.
    if v == "other_grip":
        return direction(INPUT_IDS["grip"])
    if v in NO_DIRECTION or v == "ecg_rate":
        return 0
    return direction(INPUT_IDS[v])


# These inputs lack a transferable direction in the available register.
# In particular a collection protocol is not a daily fluid intake goal.
NO_DIRECTION = {
    "height": "Standing height sets the scale. No adult direction was identified.",
    "timed_min": "The length of the timed collection is a protocol detail.",
    "timed_ml": "Survey collection volume is not daily urine volume.",
    "timed_uc": "No target for the timed concentration alone was identified.",
    "urine_creatinine": "The dilution correction does not set a target for the concentration.",
    "other_grip": "The weaker hand is a capacity. Best-hand clinical thresholds do not transfer.",
}


def jobs():
    needed = {(INPUT_IDS[v], s): v for (_, s), vs in combined().items() for v in vs}
    for row in read("input-passages.json"):
        k = row["metric"]
        units = set()
        for sex in row["groups"]:
            v = needed[k, int(sex)]
            name, unit, _ = FIELDS[v]
            if v == "ecg_rate":
                name = "Resting heart rate measured on the same resting ECG as QT"
            units.add(unit)
        assert len(units) == 1
        case = {"heading": name, "cases": [{"unit": units.pop()}]}
        yield row, *packet(row, case)


def plan():
    return dict(
        original=digest(read("frozen.json")),
        inputs=[
            [k, s, [[v, INPUT_IDS[v], capacity(v)] for v in vs]]
            for (k, s), vs in sorted(combined().items())
        ],
        rule="G on each ingredient plus loss of capacity",
        primary=1,
        repeat=2,
        passages=digest(read("input-passages.json")),
        requests={ident(r): digest(q) for r, q, _ in jobs()},
        limits=NO_DIRECTION,
    )


def input_rules(audit):
    assert read("input-lock.json") == plan()
    new = checked_rules(list(jobs()), "input-")
    assert not new.keys() & audit.keys()
    result = {}
    for (_, s), vs in combined().items():
        for v in vs:
            pair = INPUT_IDS[v], s
            if pair in audit:
                result[v, s] = audit[pair]["rules"]
            elif pair in new:
                result[v, s] = new[pair]
            elif v in NO_DIRECTION:
                result[v, s] = []
            else:
                raise ValueError(f"Review missing ingredient {v} for sex {s}")
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", type=Path)
    opts = ap.parse_args()
    lock = plan()
    if (HERE / "input-lock.json").exists() and read("input-lock.json") != lock:
        raise ValueError("Archive the previous input checks before changing the plan.")
    if opts.live:
        assert read("input-lock.json") == lock
        run_jobs(opts.live, list(jobs()), "input-")
    else:
        write("input-lock.json", lock)
