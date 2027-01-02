"""Generate the person-free selection supplement from the frozen evidence chain."""

from html import escape

from lwc.files import ROOT, lines, read_json
from lwc.trace import Ledger

from .steps import FILTERS
from .study import SIDES


def criteria(study, *, selection=False, finalists=None):
    from .steps import SCREEN_STEPS, STEPS

    rows = [
        "# How the candidate list narrowed",
        "Each row links to the rule and its evidence. Until Step 2 we count individual names. Steps 11–13 test each sex separately and count each biomarker once if it qualifies in either. Step 14 pools repeat visits, then removes unreliable measurements from each list.",
        "| Step | Men | Women | Retained |\n|---|---:|---:|---:|",
    ]
    if selection:
        rows[1] = (
            "We count names in the inventory and distinct biomarkers thereafter. Step 12 checks retest availability across men and women together. Where decisions differ by sex, we count each biomarker once if it qualifies for either sex."
        )
    for i, (name, slug) in enumerate(SCREEN_STEPS if selection else STEPS[: len(FILTERS)], 1):
        record = study.sex_counts[f"r{i - 1}"] if i >= 11 else study.evidence.count(i)
        count = record["either"]
        assert count == study.survivors[i - 1]
        rows[-1] += (
            f"\n| [{i}. {name}]({slug}.md) | {record.get('men', '—')} | {record.get('women', '—')} | {count:,} |"
        )
    if finalists is not None:
        from .composition import STAGES

        men, women, total = finalists["repeatability"]["count"]
        name, slug = STAGES[14]
        rows[-1] += f"\n| [15. {name}]({slug}.md) | {men} | {women} | {total} |"
        men, women, total = finalists["count"]
        name, slug = STAGES[20]
        rows[-1] += f"\n| [21. {name}]({slug}.md) | {men} | {women} | {total} |"
        rows.append(
            "Step 15 lists the biomarkers that received positive weight when we optimized repeatability in biological years in [Step 20](stability.md). Every Step 14 survivor entered that calculation. Step 21 distributes influence among the terms that remain."
        )
    if selection:
        rows.append(
            "[Explore the measurements at each step](https://nopara73.github.io/LongevityWorldClock/curves/#guide) · [Individual decisions](../research/selection/decisions.md)"
        )
        return "\n\n".join(rows) + "\n"
    rows += [
        "Every candidate for a clock passed all 14 steps for that sex. Each input to a formula also had to pass the repeatability test.",
        "[Individual decisions](eligibility.md) · [Fitting the score](fitting.md) · [Study design](analysis-plan.md)",
    ]
    return "\n\n".join(rows) + "\n"


def cell(x):
    return escape(str(x), quote=False).replace("|", "&#124;").replace("\n", " ")


def disposition(item):
    if item["exit"] is None:
        return f"Term {item['term']}"
    if item["exit"] in ("joint", "separate"):
        return item["reason"]
    if item["exit"] == "selection":
        return "Full panel only"
    return f"{FILTERS[item['exit']]} · {item['reason']}"


def keytext(row):
    return (row["name"].casefold(), row["metric"])


def access_changes(study):
    """Make it possible to audit rejected cases without loading JSON."""
    ledger = Ledger()
    rows = lines("access")
    previous = sum(x["prior_allow"] is True for x in rows)
    kept = sum(x["allow"] for x in rows)
    if kept != study.history["counts"]["access"]:
        raise ValueError("Change log and access screen disagree")
    result = [
        f"# Historical access decisions · {study.history['edition']}",
        "These two earlier screens considered only measurements with a recommendation match. "
        "The [current screen](access.md) assesses practical access earlier.",
        f"Of {len(rows):,} candidates, {kept:,} passed. The earlier screen accepted "
        f"{previous} out of {sum(x['prior_allow'] is not None for x in rows):,}. "
        "See the [comparison with this release](screen-history.md).",
    ]
    for heading, prior, now in [
        ("No longer accessible", True, False),
        ("Restored", False, True),
        ("New to this screen", None, None),
    ]:
        selected = [
            x for x in rows if x["prior_allow"] is prior and (now is None or x["allow"] is now)
        ]
        result.append(f"## {heading} · {len(selected)}")
        table = ["| ID | Measurement | Prior route | Archived decision |", "|---:|---|---|---|"]
        selected.sort(key=lambda x: (x["route"], x["measure"].casefold()))
        routes = {}
        for x in selected:
            routes[x["route"]] = ledger.prior_routes[x["route"]]
            status = "Keep" if x["allow"] else "Remove"
            table.append(
                f"| {x['metric']} | {cell(x['measure'])} | {cell(x['prior_route'] or '—')} | "
                f"{status} · {cell(x['route'])} |"
            )
        result.append("\n".join(table))
        for key, row in routes.items():
            link = row.get("source", row.get("reference"))
            result.append(
                f"**{key}.** {row['definition']}" + (f" [Source]({link})" if link else "")
            )
    return "\n\n".join(result) + "\n"


def href(url):
    return url.replace("(", "%28").replace(")", "%29").replace(" ", "%20")


def appendix(study, info):
    from research.records import probability

    from .metadata import reader

    e = study.evidence
    blocks = [
        "# From the mortality test to the equations",
        "Each row follows one linked measurement. The adjusted p-value covers the mortality test. Step 14 shows how much the first result reduced the error in predicting the repeat visit. A dash means the test was unavailable or the measurement had already fallen out. Open a measurement to see all its decisions for that sex.",
        "[All candidates reaching the data search](data-search.md) · [Statistical methods](../research/methods.md) · [Recommendation passages](../research/medical.md) · [Repeat visits and ingredients](../studies/variation/decisions-14.md)",
    ]
    for i, side in enumerate(SIDES, 1):
        rows = [
            "| Measurement | Records | Deaths | Adjusted p | Direction check | Step 14 reduction | Result |",
            "|---|---:|---:|---:|---|---:|---|",
        ]
        for k in sorted(e.set(11, i), key=lambda k: study.names[k].casefold()):
            t = study.single[i, k]
            m = study.catalogue["metrics"][k]
            verdict = disposition(m[side])
            title = cell(m["name"])
            p = probability(t["q"]) if t["p"] is not None else "—"
            link = reader(info, f"test/{k}/{side}")
            paired = study.retest[k].get("pooled") if t["pass13"] else None
            reduction = (
                f"{paired['reduction']:.1%}" if paired and paired["reduction"] is not None else "—"
            )
            rows.append(
                f"| [{title}]({link}) | {t['n']:,} | {t['deaths']:,} | {p} | {t.get('judgment') or '—'} | {reduction} | {cell(verdict)} |"
            )
        blocks += [f"## {side.title()}", "\n".join(rows)]
    return "\n\n".join(blocks) + "\n"


def search(study, info, *, selection_link=None):
    from .metadata import reader

    archive = read_json(ROOT / "provenance" / "search-window.json")
    raw = {r["metric"]: r for r in lines("linkage")}
    for row in study.availability:
        if row["metric"] not in raw:
            raw[row["metric"]] = dict(
                search=row.get("search", row["name"]), source=row.get("source"), detail=row["note"]
            )
    if {r["metric"] for r in study.availability} != set(study.screen["ids"]):
        raise ValueError("Missing linkage decisions")
    external = []
    for row in study.availability:
        waves = {wave for s in row["by_sex"] for wave in s["waves"]}
        if waves and not waves & {"I-1971", "II-1976", "III", *list("ABCDEFGHIJ")}:
            external.append(row)

    def test(k, name):
        target = reader(info, "test/" + str(k))
        return f"[{cell(name)}]({selection_link(target) if selection_link else target})"

    content = [
        "# Where we looked for linked measurements",
        f"Finding a distribution by age is much easier than finding the same people again years later. We found at least one linked reading for {study.survivors[10]} of {len(study.availability)} candidates. For {len(external)} of these we had to go outside the US National Health and Nutrition Examination Surveys. [See the populations and their roles](cohorts.md).",
        "## What qualifies as a linked reading?",
        "An older cohort can tell us who died first among peers even if it includes no younger adults. The result must match the protocol and have individual follow-up.",
        f"- Health ABC recorded a {test(6860, 'rapid walk')} separately from a usual walk. We matched the rapid test to the correct examination and checked the times and speeds. A freely chosen usual pace had already failed Step 6.",
        f"- Costa Rica’s CRELES studies recorded {test(911, 'five chair rises')} with death follow-up. A usual-pace series cannot supply the fastest possible completion time.",
        f"- In MUSIC we derived {test(6462, 'short-term heart rate variability')} from recorded beats. We checked the extraction against annotated beats. The heart failure cohort and its recording conditions matter to the interpretation.",
        f"- The Parkinson’s study in Japan recorded {test(884, 'cognition')} alongside blood tests. We downloaded its [supplement](https://datadryad.org/dataset/doi%3A10.5061/dryad.63vc5) after signing in and verified the paired sheets. [Study](https://doi.org/10.1371/journal.pone.0134118)",
        "Some studies followed patients only through discharge. We counted live discharge as the end of observation. We tested how much the [results depend on clinical cohorts](sensitivity.md).",
        "## Why some leads still fell short",
        f"Researchers at the Cooper Center reported {test(52, 'a one-repetition maximum on the leg press')} in [8,762 men](https://www.bmj.com/content/337/bmj.a439). The paper gives group results. The [individual records require approval](https://pmc.ncbi.nlm.nih.gov/articles/PMC12184544/). The Study of Muscle, Mobility and Aging also measured [leg power and strength](https://academic.oup.com/biomedgerontology/article/78/11/2083/7031779). Its [data application](https://sommaonline.ucsf.edu/Account/Register) requires an institutional agreement. We could not reconstruct individual lifts and follow-up from either paper.",
        "The table covers every measurement referred for data. The linked source can be a protocol, a data file or a lead we had to rule out. Each count includes all partitions. A zero means no eligible records were available to us. Open a measurement for the study breakdown and subsequent decisions.",
    ]
    for matched, title in [(True, "Linked readings"), (False, "No usable linkage acquired")]:
        tests = sorted(
            (r for r in study.availability if any(s["available"] for s in r["by_sex"]) == matched),
            key=keytext,
        )
        content.append(f"## {title} · {len(tests)}")
        table = [
            "| Measurement | Men | Women | Search and source | What we could use |",
            "|---|---:|---:|---|---|",
        ]
        for row in tests:
            k = row["metric"]
            a = raw[k]
            m, w = (s["total"] for s in row["by_sex"])
            label = cell(a["search"])
            if a.get("source"):
                label = f"[{label}]({href(a['source'])})"
            if a.get("alternate"):
                label += f" · [More]({href(a['alternate'])})"
            table.append(
                f"| {test(k, row['name'])} | {m:,} | {w:,} | {label} | {cell(a['detail'])} |"
            )
        content.append("\n".join(table))
    content.extend(
        [
            "## Search limits",
            "We followed study reports, data dictionaries and secondary analyses back to repositories. We checked archived files and searched again for primary records, supplements and signal recordings. Exact methods, subject identifiers, dates and vital status mattered more than the words in a catalogue. We did not submit applications on behalf of research institutions.",
            f"An [earlier saved search](../provenance/search-window.json) records {len(archive['queries']):,} queries and {len(archive['files']):,} file names. Its counts below are returned records before removing overlap. The later hand searches are documented by lead in the tables above. We cannot reconstruct an exhaustive count of papers or records inspected across all searches.",
            " | ".join(f"{name} · {n:,}" for name, n in archive["counts"].items()),
            "[Study population](cohorts.md) · [Back to Step 11](surveys.md)",
        ]
    )
    return "\n\n".join(content) + "\n"
