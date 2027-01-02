"""Publish the active screening together with the fitted clocks."""

from functools import lru_cache
from types import SimpleNamespace

from lwc.display import named_rows
from paper import guide, ledger
from paper import study as published
from paper.exclusions import Example
from paper.metadata import CALCULATOR
from paper.steps import GROUPS, SCREEN_STEPS
from research import guidelines
from research.review import digest

from . import identities
from .collect import original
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

    # Assemble the sealed supplement against its own IDs before applying Step 2.
    archived = {(r["metric"], r["sex"]) for r in original()}
    study = guidelines.assemble(SimpleNamespace(rows=archived, count=count))
    linked = set(map(tuple, results["steps"]["11"]["pairs"]))
    evidence = SimpleNamespace(rows=linked, count=count)
    published.label_cohorts(study.cohorts, published.dataset("participation"))
    study.availability = named_rows(identities.active(study.availability))
    assert linked == {
        (r["metric"], v["sex"]) for r in study.availability for v in r["by_sex"] if v["available"]
    }
    c = study.catalogue
    identities.group(c)
    assert c["aliases"] == {r["previous"]: r["metric"] for r in early["merges"]}
    register(c)
    assert digest(c["docs"]) == early["documents"]
    extra, aliases = additions(c)
    assert aliases == early["aliases"]
    keys = {v["metric"] for v in extra}
    study.extra = {v["result"]["metric"]: v["result"] for v in early["new"]}
    assert keys == study.extra.keys()
    for v in extra:
        k = v["metric"]
        r = c["raw"][v["raw"]]
        if "domain" not in r:
            r["domain"] = c["raw"][c["metrics"][r["parents"][0]]["raw"]]["domain"]
        m = c["metrics"][k]
        if "availability" in m:
            study.availability.append(m["availability"])
    sc = study.screen
    for name in ("later_candidates", "raw", "inventory_rows", "expanded", "represented_seeds"):
        sc[name] += len(extra) + len(aliases)
    sc["decisions"]["retain"] += len(extra) - len(c["aliases"])
    sc["decisions"]["alias"] += len(aliases) + len(c["aliases"])
    sc["rounds"] = counts
    sc["ids"] = sorted(k for k, m in c["metrics"].items() if m["exit"] >= 10)
    assert len(sc["ids"]) == len(study.availability) == counts[9]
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
    if key.startswith("test/"):
        k = int(key.split("/")[1])
        if k in current().catalogue["metrics"]:
            return SITE + f"#m{k}"
        for i, r in current().catalogue["raw"].items():
            if any(v.get("method") == k for v in r["choices"]):
                return SITE + f"#raw{i}"
    if key in (
        "inventory",
        "inventory/individual",
        "inventory/backfilled",
        "inventory/families",
        "step-2/kept",
        "step-10",
        "step-11",
    ) or key in {f"step-{i}/{action}" for i in range(3, 12) for action in ("lost", "kept")}:
        return SITE + "#" + route
    if key == "surveys":
        return "cohorts.md#where-the-comparisons-came-from"
    if key.startswith("entry/"):
        return SITE + "#raw" + key.split("/")[1]
    return SITE + "#" + route


def views(c):
    """Keep detail links from the first eleven chapters on the same study."""
    choices = {
        "step-2/unmapped": ("No numerical result", "raw", []),
        "step-2/split": ("Splits", "raw", []),
        "step-2/different": ("Replacements", "raw", []),
        "step-2/merged": ("Merges", "raw", []),
        "step-2/ratings": ("Ratings", "raw", []),
        "step-2/lost": ("Scores and procedures", "m", []),
        "step-7/uncertain": ("Uncertain modifiability", "m", []),
        "step-8/uncertain": ("Borderline access", "m", []),
        "step-9/proxy": ("Indirect matches", "m", []),
        "inventory/grouped": ("Grouped entries", "group", sorted(c["grouped"]["rows"])),
    }
    for k, r in c["raw"].items():
        if r.get("family") or r.get("backfill"):
            continue
        rows = r["choices"]
        if not rows:
            choices["step-2/unmapped"][2].append(k)
        elif len(rows) > 1:
            choices["step-2/split"][2].append(k)
        elif rows[0]["decision"] == "retain" and rows[0].get(
            "sourceName", rows[0]["name"]
        ) != r.get("sourceName", r["name"]):
            choices["step-2/different"][2].append(k)
        for v in rows:
            if v["decision"] in ("alias", "rating"):
                category = "merged" if v["decision"] == "alias" else "ratings"
                choices["step-2/" + category][2].append((k, v["name"]))
    for k, m in c["metrics"].items():
        d = m["decisions"]
        if m["exit"] == 1:
            choices["step-2/lost"][2].append(k)
        if d.get(6, {}).get("uncertain"):
            choices["step-7/uncertain"][2].append(k)
        access = d.get(7, {})
        if access.get("uncertain") or c["routes"].get(access.get("route"), {}).get("borderline"):
            choices["step-8/uncertain"][2].append(k)
        if d.get(8, {}).get("match") == "Established proxy":
            choices["step-9/proxy"][2].append(k)
    return choices


def chapters(version=None):
    study = current()
    info = dict(version=version or read("results.json")["edition"])
    losses = {
        "access": [7596],
        "recognition": [7606, 7608],
        "reviews": [7601, 7604, 7600, 7607],
        "surveys": [7593, 7594, 7595, 7605],
    }
    highlights = {}
    for slug, ids in losses.items():
        highlights[slug] = []
        for k in ids:
            item = study.extra[k]
            reason = (
                item["availability"]["note"]
                if "availability" in item
                else item["decisions"][str(item["exit"])]["reason"]
            )
            highlights[slug].append(Example(k, item["name"], reason))
    pages = guide.guide(info, study, selection_link=link, extra_losses=highlights)
    pages["docs/criteria.md"] = ledger.criteria(study, selection=True)
    pages["docs/data-search.md"] = ledger.search(study, info, selection_link=link)
    return pages


def dataset():
    study = current()
    c = study.catalogue
    raw, measurements = [], []
    new = study.extra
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
            [k, m["name"], min(m["exit"] + 1, 12), m["decisions"].get(8, {}).get("doc"), m["raw"]]
        )
    assert sum(not r[3] for r in raw) == study.survivors[0]
    assert sum(r[4] for r in raw) == study.screen["backfilled"] + study.screen["later_candidates"]
    for i in range(2, 12):
        assert sum(m[2] > i for m in measurements) == study.survivors[i - 1]
    return dict(
        steps=[
            [title, slug, study.survivors[i - 1], GROUPS.get(i)]
            for i, (title, slug) in enumerate(SCREEN_STEPS, 1)
        ],
        raw=raw,
        measurements=measurements,
        views=views(c),
        redirects={k: v[0] for k, v in identities.MERGES.items()},
        extra=sorted(new),
        **paths(c),
    )
