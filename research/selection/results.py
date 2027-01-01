"""Step 13 independent readings and Step 14 exact two-family recomputation."""

from collections import Counter
from copy import deepcopy

from research.review import LABELS, digest
from studies.variation import step14 as st

from .collect import archived_curves, original, tests
from .conflicts import review
from .identities import MERGES
from .intake import intake
from .parts import apply
from .reviewer import prepare, read, write


def verdicts(facts):
    cases = apply(review(facts))
    counts = {}
    changes = []
    readings = []
    for (k, s), case in cases.items():
        if k in MERGES:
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
    runs = [read(f"{prefix}readings-{i}.json") for prefix in ("", "input-") for i in (1, 2)]
    checks = dict(
        agreement=counts, disagreements=changes, records=digest(runs), comparisons=readings
    )
    return {(r["metric"], r["sex"]): r["first"] for r in readings}, checks


def repeat(primary, old):
    inputs, extra = st.requirements(sorted(primary))
    tests = {r["metric"]: r for r in old["rows"] + old["auxiliary"]}

    def rebind(k):
        # The raw paired statistics, the protocol and the subjects are unchanged.
        r = deepcopy(tests[k])
        assert r.get("inputs") == inputs.get(k)
        if r.get("pooled"):
            st.validate_fit(r["pooled"])
        return r

    rows = [rebind(k) for k in sorted(primary)]
    aux = [rebind(k) for k in sorted(extra)]
    st.classify(rows, aux)
    for family in (rows, aux):
        st.validate_correction(family)
    result = dict(rows=rows, auxiliary=aux, target=st.TARGET, fdr=st.FDR)
    keep = st.selected(result)
    by_id = {r["metric"]: r for r in rows + aux}
    assert keep == {
        k for k in primary if all(st.outcome(by_id[j]) == "retain" for j in (k, *inputs.get(k, ())))
    }
    return result, keep


def count(pairs):
    return [sum(s == i for _, s in pairs) for i in (1, 2)] + [len({k for k, s in pairs})]


def register_digest(rows):
    """Canonicalize only the platform-dependent binomial endpoints for hashing."""
    return digest([dict(r, mc=[round(v, 10) for v in r["mc"]]) for r in rows])


def build(ts, curves):
    from research.verify import multiplicity

    for s in (1, 2):
        multiplicity(list(ts.values()), s)
    # Replay all original requests byte for byte, including the retired cases.
    # Their verdicts cannot enter the current Step 13 or its agreement counts.
    archived = archived_curves()
    assert not archived.keys() & curves.keys()
    plan, facts = prepare({**curves, **archived})
    assert plan == read("frozen.json") and facts == read("cases.json")
    chosen, checks = verdicts(facts)
    passed = {k for k, t in ts.items() if t["predicts"]}
    assert set(chosen) == passed
    keep = {k for k, v in chosen.items() if v["verdict"] in {"aligned", "unconfirmed", "silent"}}
    old = st.load()
    data, accepted = repeat({k for k, s in keep}, old)
    retained = {(k, s) for k, s in keep if k in accepted}
    before = {(r["metric"], r["sex"]) for r in original() if r["pass13"]}
    past = {(k, s) for k, s in before if k in st.selected(old)}
    assert all("score" in curves[p] for p in retained)
    assert {k for k, _ in retained} == accepted
    family = {11: set(ts), 12: passed, 13: keep, 14: retained}
    changes = {
        str(j): dict(
            was=count(base),
            now=count(family[j]),
            lost=sorted(base - family[j]),
            added=sorted(family[j] - base),
        )
        for j, base in ((13, before), (14, past))
    }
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
