"""Reproduce data availability, mortality testing and the direction check."""

from collections import Counter

from research.review import LABELS, digest

from .collect import archived_curves, tests
from .conflicts import review
from .intake import intake
from .parts import apply
from .reviewer import prepare, read, write


def verdicts(facts, passed):
    cases = apply(review(facts))
    counts = {}
    changes = []
    readings = []
    for (k, s), case in cases.items():
        if (k, s) not in passed:
            continue
        a, b = case["first"], case["repeat"]
        first, again = a["verdict"], b["verdict"]
        for group in (LABELS[s].lower(), "all"):
            z = counts.setdefault(group, Counter())
            z["entered"] += 1
            z[first] += 1
            if first == "unavailable":
                assert first == again
                continue
            z["examined"] += 1
            z["exact"] += int(first == again)
            z["same_selection"] += int((first == "opposite") == (again == "opposite"))
        if first != again:
            changes.append(dict(metric=k, sex=s, first=first, repeat=again))
        readings.append(dict(metric=k, sex=s, first=a, repeat=b))
    runs = [
        read(f"{prefix}readings-{i}.json")
        for prefix in ("", "input-", "additional-")
        for i in (1, 2)
    ]
    checks = dict(
        agreement=counts, disagreements=changes, records=digest(runs), comparisons=readings
    )
    return {(r["metric"], r["sex"]): r["first"] for r in readings}, checks


def count(pairs):
    return [sum(s == i for _, s in pairs) for i in (1, 2)] + [len({k for k, s in pairs})]


def register_digest(rows):
    """Canonicalize only the platform-dependent binomial endpoints for hashing."""
    return digest([dict(r, mc=[round(v, 10) for v in r["mc"]]) for r in rows])


def build(ts, curves):
    from research.verify import multiplicity

    retested = {key for key, r in ts.items() if r["retested"]}
    for s in (1, 2):
        multiplicity([ts[k] for k in sorted(retested)], s)
    # Replay all original requests byte for byte, including the retired cases.
    # Their verdicts cannot enter the current Step 14 or its agreement counts.
    archived = archived_curves()
    assert not archived.keys() & curves.keys()
    plan, facts = prepare({**curves, **archived})
    assert plan == read("frozen.json") and facts == read("cases.json")
    passed = {k for k, t in ts.items() if t["predicts"]}
    chosen, checks = verdicts(facts, passed)
    assert set(chosen) == passed
    keep = {k for k, v in chosen.items() if v["verdict"] in {"aligned", "unconfirmed", "silent"}}
    data = read("retests.json")
    assert all("score" in curves[p] for p in keep)
    family = {11: set(ts), 12: retested, 13: passed, 14: keep}
    baseline = read("before-retests.json")
    changes = {}
    for i, label in [
        (12, "availability"),
        (13, "mortality"),
        (14, "recommendations"),
        (14, "finalists"),
    ]:
        base = set(map(tuple, baseline[label]))
        changes[label] = dict(
            was=count(base),
            now=count(family[i]),
            lost=sorted(base - family[i]),
            added=sorted(family[i] - base),
        )
    return dict(
        edition="v2026-12-29.1",
        through=14,
        register=register_digest(ts.values()),
        curves=digest([curves[p] for p in sorted(passed)]),
        **checks,
        changes=changes,
        steps={str(j): dict(count=count(v), pairs=sorted(v)) for j, v in family.items()},
        tests=data,
    )


def main():
    from .atlas import curves

    ts = tests()
    early = intake(ts)
    d = build(ts, curves())
    write("entry.json", early)
    write("results.json", d)
    print(early["counts"], d["agreement"], d["disagreements"])
    print({k: v["count"] for k, v in d["steps"].items()})


if __name__ == "__main__":
    main()
