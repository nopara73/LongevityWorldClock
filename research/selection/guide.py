"""Publish the active screening without substituting its results into the fitted clocks."""

from functools import lru_cache
from types import SimpleNamespace

from paper import guide, ledger
from paper.metadata import CALCULATOR
from paper.steps import GROUPS, STEPS
from research import guidelines
from research.review import digest

from .intake import additions, register
from .paths import paths
from .reviewer import read

SITE = CALCULATOR + "curves/"


@lru_cache(maxsize=1)
def current():
    results = read("results.json")
    early = read("entry.json")
    counts = early["counts"]

    def count(i):
        if i <= len(counts):
            return dict(either=counts[i - 1])
        return dict(zip(("men", "women", "either"), results["steps"][str(i)]["count"], strict=True))

    evidence = SimpleNamespace(rows=set(map(tuple, results["steps"]["11"]["pairs"])), count=count)
    study = guidelines.assemble(evidence)
    c = study.catalogue
    register(c)
    assert digest(c["docs"]) == early["documents"]
    extra = additions(c)
    keys = {v["metric"] for v in extra}
    assert keys == {v["result"]["metric"] for v in early["new"]}
    for v in extra:
        k = v["metric"]
        r = c["raw"][v["raw"]]
        r["domain"] = c["raw"][c["metrics"][r["parents"][0]]["raw"]]["domain"]
        rec = c["metrics"][k]["decisions"].get(8)
        if rec and rec["allow"]:
            assert r["origin"] == "Source 78"
            rec["doc"] = 78
    sc = study.screen
    for name in ("later_candidates", "raw", "inventory_rows", "expanded", "represented_seeds"):
        sc[name] += len(extra)
    sc["decisions"]["retain"] += len(extra)
    sc["rounds"] = counts
    sc["documents"] = len(c["docs"])
    study.survivors = [count(i)["either"] for i in range(1, 15)]
    study.sex_counts["r13"] = count(14)
    evidence.qualification = (
        "We used only passages we could read. [Source texts and scope](../research/selection/sources.md) · [Every decision]("
        + SITE
        + "#step-9/all)"
    )
    study.evidence = evidence
    return study


def link(target):
    route = target.split("#", 1)[1]
    key = route.partition("?")[0]
    if key in (
        "inventory",
        "inventory/individual",
        "inventory/backfilled",
        "inventory/families",
        "step-2/kept",
        "step-10",
    ) or key in {f"step-{i}/{action}" for i in range(3, 11) for action in ("lost", "kept")}:
        return SITE + "#" + route
    return target


def chapters():
    study = current()
    info = dict(version=read("hold.json")["clock"])
    pages = guide.guide(info, study, selection_link=link)
    pages["docs/criteria.md"] = ledger.criteria(study, selection=True)
    return pages


def dataset():
    study = current()
    c = study.catalogue
    raw, measurements = [], []
    new = {v["result"]["metric"]: v["result"] for v in read("entry.json")["new"]}
    for i, r in sorted(c["raw"].items()):
        later = bool(
            r.get("backfill")
            or r.get("origin") == "Later candidate"
            or any(v.get("metric") in new for v in r["choices"])
        )
        raw.append(
            [
                i,
                r["name"],
                r["domain"],
                int("family" in r),
                int(later),
                [v["metric"] for v in r["choices"] if v.get("metric") in c["metrics"]],
            ]
        )
    for k, m in sorted(c["metrics"].items()):
        if m["exit"] == 1:
            continue
        measurements.append(
            [k, m["name"], min(m["exit"] + 1, 11), m["decisions"].get(8, {}).get("doc"), m["raw"]]
        )
    assert sum(not r[3] for r in raw) == study.survivors[0]
    assert sum(r[4] for r in raw) == study.screen["backfilled"] + study.screen["later_candidates"]
    for i in range(2, 11):
        assert sum(m[2] > i for m in measurements) == study.survivors[i - 1]
    return dict(
        steps=[
            [title, slug, study.survivors[i - 1], GROUPS.get(i)]
            for i, (title, slug) in enumerate(STEPS[:14], 1)
        ],
        raw=raw,
        measurements=measurements,
        extra=new,
        **paths(c),
    )
