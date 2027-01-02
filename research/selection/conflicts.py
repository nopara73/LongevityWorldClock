"""Rule G. The reader checks the meaning of a passage, never the curve or the verdict."""

import math
from collections import defaultdict
from itertools import product

from .reviewer import check, read, requests

DIRECT = {"clinical", "avoid", "public", "direction"}
PREFERENCE = {"personal", "preference", "healthy"}
SECOND = {"trial", "risk", "diagnosis", "action", "reference"}
OTHER = {"points"}


def overlap(rule, arms):
    """Open intervals, in the direction in which the adjusted score improves."""
    mode, lo, hi = rule["mode"], rule["lo"], rule["hi"]
    assert mode in {"more", "less", "toward", "cross"}
    assert all(math.isfinite(v) for v in (lo, hi) if v is not None)
    assert lo is None or hi is None or lo < hi
    if mode in {"toward", "cross"}:
        assert lo is not None or hi is not None
    hits = []
    for a, b in arms:
        if a == b:
            continue
        if "bins" in rule:
            # Require the observed arm to connect the two complete, stated bins.
            # Never interpolate a precise cutoff from a sloping shaded band.
            (p, q), (r, t) = rule["bins"]
            assert p <= q < r <= t and hi == r and lo is None
            if a <= p and b >= t:
                hits.append([r, t])
        elif mode in {"less", "more"}:
            if (mode == "less") != (a < b):
                continue
            left, right = sorted([a, b])
            if lo is not None:
                left = max(left, lo)
            if hi is not None:
                right = min(right, hi)
            if left < right:
                hits.append([left, right] if a < b else [right, left])
        elif a < b and hi is not None and b > hi and (mode != "cross" or a < hi):
            hits.append([max(a, hi), b])
        elif a > b and lo is not None and b < lo and (mode != "cross" or a > lo):
            hits.append([min(a, lo), b])
    return hits


def shared(first, second):
    for (a, b), (u, v) in product(first, second):
        if (a - b) * (u - v) <= 0:
            continue
        left = max(min(a, b), min(u, v))
        right = min(max(a, b), max(u, v))
        if left < right:
            yield [left, right] if a < b else [right, left]


def decide(arms, rules, run, unavailable=False):
    """Direct advice alone or a preference plus corroboration on the same movement."""
    if unavailable:
        assert not arms
        return dict(verdict="unavailable", used=[], spans=[])
    active = {i: r for i, r in enumerate(rules) if r["accepted"][run] and r["kind"] not in OTHER}
    opposing = {i: overlap(r, arms) for i, r in active.items()}

    def conflicts(kinds):
        return [i for i, r in active.items() if r["kind"] in kinds and opposing[i]]

    direct = conflicts(DIRECT)
    prefs = conflicts(PREFERENCE)
    spans = [dict(uses=[i], interval=interval) for i in direct for interval in opposing[i]]
    for i, j in product(prefs, conflicts(SECOND)):
        for interval in shared(opposing[i], opposing[j]):
            spans.append(dict(uses=[i, j], interval=interval))
    if spans:
        return dict(
            verdict="opposite",
            used=list(dict.fromkeys(i for b in spans for i in b["uses"])),
            spans=spans,
        )
    if prefs:
        return dict(verdict="unconfirmed", used=prefs, spans=[])
    reverse = [[b, a] for a, b in arms]
    agreement = [
        i for i, r in active.items() if r["kind"] in DIRECT | PREFERENCE and overlap(r, reverse)
    ]
    return dict(verdict="aligned" if agreement else "silent", used=agreement, spans=[])


def checked_rules(jobs, prefix=""):
    readings = [read(f"{prefix}readings-{n}.json") for n in (1, 2)]
    receipts = set()
    rules = defaultdict(list)
    for (row, request, mapping), a, b in zip(jobs, *readings, strict=True):
        if a.get("transport") != b.get("transport"):
            raise ValueError("The two readings used different review methods.")
        for n, res in enumerate([a, b], 1):
            check(row, request, res, n)
            assert res["receipt"] not in receipts
            receipts.add(res["receipt"])
        for sex, group in row["groups"].items():
            for j, r in enumerate(group["rules"]):
                code = mapping[int(sex), j]
                assert r["kind"] in DIRECT | PREFERENCE | SECOND | OTHER
                fact = group["facts"][r["ref"]]
                rules[row["metric"], int(sex)].append(
                    dict(
                        **r,
                        **fact,
                        batch=row["batch"],
                        code=code,
                        accepted=[rec["answer"][code] == "yes" for rec in (a, b)],
                    )
                )
    return rules


def review(facts):
    rules = checked_rules(list(requests(facts)))
    output = {}
    for f in facts:
        for c in f["cases"]:
            key = f["metric"], c["sex"]
            assert key not in output
            rr = rules[key]
            output[key] = dict(
                rules=rr,
                **{
                    name: decide(c["changes"], rr, n, c.get("unavailable", False))
                    for n, name in enumerate(["first", "repeat"])
                },
            )
    assert rules.keys() == output.keys()
    return output
