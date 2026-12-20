"""Apply the documented visual review and determine entry windows for testing."""

import re

import numpy as np

from .catalogue import lookup
from .files import RESULTS, read_json, write_json

FAIL = {
    "r": "Unresolved reversal",
    "n": "Inconsistent or insufficient trend",
    "f": "Flat or at resolution floor",
}
LABEL = {1: "men", 2: "women"}


def counts(rows, criterion):
    sets = [{r["metric"] for r in rows if r["sex"] == s and criterion(r)} for s in LABEL]
    return dict(
        men=len(sets[0]),
        women=len(sets[1]),
        either=len(sets[0] | sets[1]),
        both=len(sets[0] & sets[1]),
    )


def extremum(row, code):
    """Return the fitted extremum in the reviewed bracket, never a fabricated young age."""
    match = re.fullmatch(r"([+-])(?::(\d+)-(\d+))?(?:\*(\d+))?", code)
    if not match:
        raise ValueError(f"Incorrect review code {code}")
    direction = 1 if match[1] == "+" else -1
    find = np.argmin if direction == 1 else np.argmax
    upper = int(match[4]) if match[4] else None
    if row["external"]:
        bands = row["external"]
        i = int(find([v[3] for v in bands]))
        low, high, _, value = bands[i]
        while i + 1 < len(bands) and bands[i + 1][3] == value:
            i += 1
            high = bands[i][1]
        return dict(
            sign=direction,
            bracket=[low, high],
            level=value,
            fit_age=None,
            first_age=low,
            last_age=upper,
            external=True,
        )
    c = row["reference"]
    ages = np.arange(c["start"], c["end"] + 1)
    lo, hi = (int(match[2]), int(match[3])) if match[2] else (c["start"], c["start"] + 9)
    idx = np.flatnonzero((ages >= lo) & (ages <= hi))
    y = np.array(c["values"])
    age = int(ages[idx[find(y[idx])]])
    start = max(age // 5 * 5, c["start"])
    end = min(age // 5 * 5 + 4, c["end"])
    if upper and not end < upper < c["end"]:
        raise ValueError("Reversal bound outside support")
    return dict(
        sign=direction,
        bracket=[start, end],
        level=float(y[age - c["start"]]),
        fit_age=age,
        first_age=start,
        last_age=upper,
        external=False,
    )


def decide():
    rows = read_json(RESULTS / "profiles.json")
    reviews = lookup("phases")
    directions = lookup("directions") | lookup("direction_updates")
    measures = {x["metric"]: x for x in read_json(RESULTS / "availability.json")}
    if set(reviews) != {x["metric"] for x in rows if x["status"] == "Review"}:
        raise ValueError("Age profiles changed. Inspect and record every decision.")
    out = []
    for row in rows:
        k, sex = row["metric"], row["sex"]
        avail = row["status"] == "Review"
        result = dict(
            metric=k,
            sex=sex,
            name=measures[k]["name"],
            unit=measures[k]["unit"],
            r8=avail,
            r9=False,
            r10=False,
            reason=row["status"],
        )
        out.append(result)
        ch = reviews[k][LABEL[sex]] if k in reviews else "x"
        if (ch != "x") != avail:
            raise ValueError(f"Mismatch between age review and data for {k}, {sex}")
        if not avail:
            continue
        if ch in FAIL:
            result.update(reason=FAIL[ch])
            continue
        pos = extremum(row, ch)
        expected = directions[k]["favorable"]
        aligned = expected == ("higher" if pos["sign"] == -1 else "lower")
        verdict = (
            "Pass"
            if aligned
            else "Uncertain direction"
            if expected == "unclear"
            else "Incompatible direction"
        )
        result.update(r9=True, **pos, favorable=expected, r10=aligned, reason=verdict)
    summary = {k: counts(out, lambda r, key=k: r[key]) for k in ("r8", "r9", "r10")}
    write_json(RESULTS / "phases.json", dict(summary=summary, rows=out))
    print(summary)
    return out


if __name__ == "__main__":
    decide()
