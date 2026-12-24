"""Generate the person-free selection supplement from the frozen evidence chain."""

import re
from html import escape
from pathlib import Path

from lwc.files import ROOT, lines, read_json
from lwc.trace import Ledger

from .steps import FILTERS
from .study import SIDES, fixed, interval, value


def criteria(study):
    screen = study.screen
    totals = screen["rounds"]
    tests = [t for t in study.mortality["tests"] if "shared_test" not in t]
    values = {
        **screen,
        **screen["decisions"],
        **{f"corrected_{k}": v for k, v in screen["corrections"].items()},
        **study.mortality["summary"],
        **{f"n{i}": n for i, n in enumerate(totals)},
        **{f"drop{i}": totals[i - 1] - totals[i] for i in range(2, len(totals))},
        **{f"tests_{s}": sum(t["sex"] == i for t in tests) for i, s in enumerate(SIDES, 1)},
        "sources": len(lines("sources")),
        "sim_people": study.turn_checks["n"],
        "sim_units": study.turn_checks["units"],
        "n10": study.sex_counts["r10"]["either"],
        "unsupported": sum(t["p"] is None for t in tests),
    }
    template = Path(__file__).with_name("criteria.md.in").read_text(encoding="utf8")
    cases = study.turn_checks["cases"]
    shapes = [
        "| Actual effect | Rising | Falling | Dip | Peak | Flat |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    rows = [
        "| Simulated effect | Detected / simulated | Fraction (95% interval) | Mean C |",
        "|---|---:|---:|---:|",
    ]
    for key, name in (
        ("null", "None · continuous"),
        ("binary_null", "None · binary"),
        ("increasing", "Rising"),
        ("trough", "U shape"),
        ("peak", "Peak"),
        ("j", "J shape"),
        ("plateau", "Decline to a plateau"),
    ):
        case = cases[key]
        n, total = case["detected"], case["simulations"]
        if sum(case["shapes"].values()) != total or case["answered"] != total:
            raise ValueError("Incomplete simulation results")
        shapes.append(
            f"| {name} | "
            + " | ".join(str(case["shapes"][k]) for k in ("high", "low", "tails", "middle", "flat"))
            + " |"
        )
        rows.append(
            f"| {name} | {n} / {total} | {n / total:.1%} ({case['low']:.1%}–{case['high']:.1%}) | {case['mean_c']:.3f} |"
        )
    template = template.replace("@@sim_table@@", "\n".join(rows)).replace(
        "@@sim_shapes@@", "\n".join(shapes)
    )
    values["spurious_dip"] = cases["plateau"]["shapes"]["tails"]
    values["plateau_total"] = cases["plateau"]["simulations"]
    return re.sub(r"@@(\w+)@@", lambda m: format(values[m[1]], ","), template)


def cell(x):
    return escape(str(x), quote=False).replace("|", "&#124;").replace("\n", " ")


def disposition(item):
    if item["exit"] is None:
        return f"**Term {item['term']}**"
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


def ordering(t):
    direction = t.get("direction")
    if direction is None:
        return "—"
    ordering = {
        "high": "Higher",
        "low": "Lower",
        "tails": "Both ends",
        "middle": "Middle",
        "flat": "Flat",
    }[direction]
    if t["bend"] is None:
        return ordering
    pivot = f"{value(t['bend'], 4)} {cell(t['unit'])}".strip()
    return f"{ordering} · turn near {pivot}"


def appendix(study):
    rows = Ledger()
    content = [
        "# Mortality rankings and decisions",
        "The first two tables show all measurements with linked observations, including tests where too few people could be compared. The [medical evidence](#medical-evidence) and the [disposition](#disposition) show how far each measurement went.",
        "The higher risk column describes the curve fitted to all development observations. A turn marks a fitted peak or trough. Many turns have little evidence on one side. See the medical decisions below for these cases. Do not interpret a bend as a health target.",
        "People and deaths count eligible development records. Pairs count only comparisons where both people were tested together outside the training folds. C is the survey-weighted fraction correct, with half credit for ties. Its 95% interval conditions on the fitted scores. The adjusted P instead tests the mean score difference, accounting for the freedom to learn a curve and for all tests within the sex. A dash means the data could not support an estimate. [Method and simulations](criteria.md#allowing-for-direction-and-shape) · [Study populations](cohorts.md)",
    ]
    for i, side in enumerate(SIDES, 1):
        tests = sorted((v for v in study.screening["tests"] if v["sex"] == i), key=keytext)
        kept = sum(t["pass"] for t in tests)
        n = sum(t["predicts"] for t in tests)
        content.extend(
            [
                f"## {side.title()}",
                f"Of {len(tests)} linked measurements, {n} passed the mortality test and {kept} also passed the medical evidence check. The {sum('shared_test' not in t for t in tests)} distinct tests count waist-to-height ratio and relative fat mass together. Within a sex the formulas use exactly the same information.",
            ]
        )
        table = [
            "| ID | Measurement | People / deaths / pairs | Higher risk | C (95% CI) | Adjusted P | First failure or use |",
            "|---:|---|---:|---|---|---:|---|",
        ]
        for t in tests:
            k = t["metric"]
            counts = " / ".join(f"{t[field]:,}" for field in ("n", "deaths", "pairs"))
            p = "—" if t["p"] is None else ("&lt;0.0001" if t["q"] < 0.0001 else fixed(t["q"], 4))
            verdict = disposition(rows.metric(k)[side])
            table.append(
                f"| {k} | {cell(t['name'])} | {counts} | {ordering(t)} | {interval(t) if t['c'] is not None else '—'} | {p} | {cell(verdict)} |"
            )
        content.append("\n".join(table))
    content.append("## Medical evidence")
    content.append(
        "We recorded the adverse direction or range separately, then compared it with the mortality results. A dash indicates that the preceding step gave us no clear signal to check. Most sources concern a disease or function. They cannot establish that changing a reading will change a person’s survival."
    )
    table = ["| Measurement | Expected concern and basis | Men | Women |", "|---|---|---|---|"]
    for k in sorted(study.medical, key=lambda k: rows.data[k]["name"].casefold()):
        r = study.medical[k]
        expectation = " or ".join(
            {
                "high": "high",
                "low": "low",
                "tails": "both extremes",
                "range": "outside a healthy range",
                "unclear": "no clear direction",
            }[u]
            for u in r["expected"]
        )
        refs = " · ".join(f"[Source {j}]({href(url)})" for j, url in enumerate(r["sources"], 1))

        def finding(t):
            if not t or not t["predicts"]:
                return "—"
            return ("Keep" if t["pass"] else "Remove") + " · " + cell(t["medical_reason"])

        verdicts = " | ".join(finding(study.single.get((sex, k))) for sex in (1, 2))
        table.append(
            f"| {k} · {cell(rows.data[k]['name'])} | **{expectation.capitalize()}**. {cell(r['reason'])} {refs} | {verdicts} |"
        )
    content.append("\n".join(table))
    content.append("## Disposition")
    content.append(
        "Each row gives the first failed check or the role in the score. A term number refers to that sex’s public equation. A missing dataset is a limit of our [search](data-search.md). The reviews in the last column need not address mortality."
    )
    table = ["| ID | Measurement | Men | Women | Review |", "|---:|---|---|---|---|"]
    reviews = {r["metric"]: r for r in lines("reviews")}
    for item in sorted(rows.data.values(), key=keytext):
        k = item["metric"]
        detail = rows.metric(k)
        sides = " | ".join(cell(disposition(detail[side])) for side in SIDES)
        ref = reviews[k]["reference"]
        rec = study.review_titles[ref]
        label = cell(f"{rec['journal']} · {rec['year']}")
        table.append(f"| {k} | {cell(item['name'])} | {sides} | [{label}]({href(ref)}) |")
    content.extend(
        [
            "\n".join(table),
            "[Measurement budgets](performance.md) · [Back to the project](../README.md)",
        ]
    )
    return "\n\n".join(content) + "\n"


def search(study, info):
    from .metadata import reader

    archive = read_json(ROOT / "provenance" / "search-window.json")
    raw = {r["metric"]: r for r in lines("linkage")}
    if set(raw) != set(study.screen["ids"]):
        raise ValueError("Missing linkage decisions")
    external = []
    for row in study.availability:
        waves = {wave for s in row["by_sex"] for wave in s["waves"]}
        if waves and not waves & {"I-1971", "II-1976", "III", *list("ABCDEFGHIJ")}:
            external.append(row)

    def test(k, name):
        return f"[{cell(name)}]({reader(info, 'test/' + str(k))})"

    content = [
        "# Where we looked for linked measurements",
        f"Finding a distribution by age is much easier than finding the same people again years later. We found at least one linked reading for {study.survivors[10]} of {len(raw)} candidates. For {len(external)} of these we had to go outside the US National Health and Nutrition Examination Surveys. [See the populations and their roles](cohorts.md).",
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
