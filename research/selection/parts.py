"""Step 14 on individual inputs. Public replay uses only counts of interval patterns."""

from collections import Counter
from copy import deepcopy

from research.review import digest

from .conflicts import decide
from .input_review import capacity, combined, input_rules
from .reviewer import read


def cuts(rules):
    """Keep the order of all boundaries, even for a disputed interpretation."""
    if any("bins" in r for r in rules):
        raise ValueError("Category charts require both complete bins, not point boundaries")
    return sorted({r[b] for r in rules for b in ("lo", "hi") if r[b] is not None})


def ordinal(rules):
    # Source limits go on multiples of three. Each open band has two ordered
    # positions. This preserves even an improvement wholly inside a band.
    edges = cuts(rules)
    return [
        {
            **r,
            **{b: 3 * (edges.index(r[b]) + 1) if r[b] is not None else None for b in ("lo", "hi")},
        }
        for r in rules
    ]


def weight_advice(r):
    return r["source"] == 58 and r["kind"] == "avoid"


def arm(code, n):
    sign, lo, hi, healthy = code
    assert sign in (-1, 1) and 0 <= lo <= hi <= n and healthy in (0, 1)
    a, b = 3 * lo + 1, 3 * hi + 2
    return [a, b] if sign == 1 else [b, a]


def outcome(row, rules, run):
    """Never pool the left side of a boundary from one person with the right from another."""
    v = row["input"]
    ranked = ordinal(rules)
    limit = len(cuts(rules))
    normal = [dict(r, accepted=[False, False]) if weight_advice(r) else r for r in ranked]
    side = capacity(v)
    assert row["capacity"] == side and row["limits"] == cuts(rules)
    assert sum(n for n, _ in row["patterns"]) == row["n"]
    lookup = {}
    reasons = Counter()
    count = 0
    signs = set()
    for n, codes in row["patterns"]:
        assert n > 0 and codes == sorted(codes)
        conflicts = set()
        for code in codes:
            sign = code[0]
            signs.add(sign)
            key = tuple(code)
            if key not in lookup:
                interval = arm(code, limit)
                d = decide([interval], ranked if code[3] else normal, run)
                hits = {(sign, tuple(e["uses"])) for e in d["spans"]}
                if sign * side < 0:
                    hits.add((sign, ()))
                lookup[key] = hits
            conflicts.update(lookup[key])
        if conflicts:
            count += n
            for reason in conflicts:
                reasons[reason] += n
    return dict(
        input=v,
        n=row["n"],
        conflicts=count,
        signs=sorted(signs),
        reasons=[
            dict(sign=d, uses=list(indices), profiles=n)
            for (d, indices), n in sorted(
                reasons.items(), key=lambda x: (len(x[0][1]), -x[1], x[0])
            )
        ],
    )


def apply(audit):
    """Retain the whole-curve interpretation even when an input vetoes it."""
    from .additional import EXTRA, extend

    rules = input_rules(audit)
    extend(audit, rules)
    study = read("sweeps.json")
    assert study["plan"] == digest(read("input-lock.json"))
    expected = [(k, s, v) for (k, s), vs in sorted(combined().items()) for v in vs]
    assert [(r["metric"], r["sex"], r["input"]) for r in study["rows"]] == expected
    extra = read("additional-sweeps.json")
    assert extra["plan"] == study["plan"]
    assert [(r["metric"], r["sex"], r["input"]) for r in extra["rows"]] == [
        (k, s, v) for (k, s), vs in EXTRA.items() for v in vs
    ]
    for row in study["rows"] + extra["rows"]:
        k, s, v = row["metric"], row["sex"], row["input"]
        item = audit[k, s]
        item.setdefault("part_rules", {})[v] = rules[v, s]
        for n, run in enumerate(("first", "repeat")):
            d = item[run]
            if "parts" not in d:
                d["whole"] = deepcopy(d)
                d["parts"] = []
            result = outcome(row, rules[v, s], n)
            d["parts"].append(result)
            if result["conflicts"]:
                d["verdict"] = "opposite"
    return audit
