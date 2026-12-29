"""Step 13 independent readings and Step 14 exact two-family recomputation."""

from collections import Counter
from copy import deepcopy

from research.review import LABELS, digest
from studies.variation import step14 as st

from .collect import tests
from .intake import intake
from .reviewer import check, prepare, read, write


def verdicts(facts):
    chosen = {}
    counts = {}
    differences = []
    ids = set()
    runs = [read(f"readings-{i}.json") for i in (1, 2)]
    for f, first, repeat in zip(facts, *runs, strict=True):
        k = f["metric"]
        for i, r in enumerate((first, repeat), 1):
            check(f, r, i)
            assert r["receipt"] not in ids
            ids.add(r["receipt"])
        for c in f["cases"]:
            s = c["sex"]
            label = LABELS[s].lower()
            v, w = [r["answers"][label] for r in (first, repeat)]
            assert (k, s) not in chosen
            chosen[k, s] = v
            a, b = v["verdict"], w["verdict"]
            for group in (label, "all"):
                z = counts.setdefault(group, Counter())
                z["examined"] += 1
                z["exact"] += int(a == b)
                z["same_selection"] += int((a == "opposite") == (b == "opposite"))
                z[a] += 1
            if a != b:
                differences.append(dict(metric=k, sex=s, first=a, repeat=b))
    return chosen, dict(agreement=counts, disagreements=differences, records=digest(runs))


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


def build(ts, curves):
    from research.verify import multiplicity

    for s in (1, 2):
        multiplicity(list(ts.values()), s)
    plan, facts = prepare(curves)
    assert plan == read("frozen.json") and facts == read("cases.json")
    chosen, checks = verdicts(facts)
    passed = {k for k, t in ts.items() if t["predicts"]}
    assert set(chosen) == passed
    keep = {k for k, v in chosen.items() if v["verdict"] != "opposite"}
    old = st.load()
    data, accepted = repeat({k for k, s in keep}, old)
    retained = {(k, s) for k, s in keep if k in accepted}
    before = {p for p, r in ts.items() if r["pass13"]}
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
        register=digest(list(ts.values())),
        curves=digest([curves[p] for p in sorted(passed)]),
        **checks,
        changes=changes,
        steps={str(j): dict(count=count(v), pairs=sorted(v)) for j, v in family.items()},
        tests=data,
    )


def main():
    import sys
    from pathlib import Path

    from .collect import load

    ts = tests()
    early = intake(ts)
    write("entry.json", early)
    d = build(ts, load(Path(sys.argv[1]), False))
    print(early["counts"], d["agreement"], d["changes"], flush=True)
    print(
        "Added inputs", [(r["metric"], r["decision"]) for r in d["tests"]["auxiliary"]], flush=True
    )
    print(
        "Survivors",
        [(r["metric"], r["name"]) for r in d["tests"]["rows"] if r["decision"] == "retain"],
        flush=True,
    )
    write("results.json", d)


if __name__ == "__main__":
    main()
