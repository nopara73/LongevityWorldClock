"""Generate the person-free selection supplement from the frozen evidence chain."""

import re
from html import escape
from pathlib import Path

from lwc.files import lines
from lwc.trace import Ledger

from .steps import FILTERS
from .study import SIDES, dataset, fixed, interval, value


def criteria(study):
    """Print counts from the same screening records as the reader and manuscript."""
    screen = study.screen
    totals = screen["rounds"]
    tests = study.screening["tests"]
    extra = study.supplement["counts"]
    values = {
        **screen,
        **screen["decisions"],
        **{f"corrected_{k}": v for k, v in screen["corrections"].items()},
        **study.screening["summary"],
        **{f"n{i}": n for i, n in enumerate(totals)},
        **{f"drop{i}": totals[i - 1] - totals[i] for i in range(2, 8)},
        **{f"tests_{s}": sum(t["sex"] == i for t in tests) for i, s in enumerate(SIDES, 1)},
        "catalogue": study.catalogue_additions,
        "sources": len(lines("sources")),
        "omitted": totals[0] - screen["backfilled"] - screen["represented_seeds"],
        "measured": sum(r["status"] == "Measured" for r in dataset("availability")),
        "n8": study.phases["summary"]["r8"]["either"],
        "tests": len(tests),
        "failed": sum(extra[s]["failed"] for s in SIDES),
        "hits": sum(len(extra[s]["nonlinear_hits"]) for s in SIDES),
    }
    template = Path(__file__).with_name("criteria.md.in").read_text(encoding="utf8")
    values["sensitivity"] = age_checks(study)
    hits = [
        row
        for row in study.supplement["shapes"]
        if row["metric"] in extra[SIDES[row["sex"] - 1]]["nonlinear_hits"]
    ]
    if len(hits) != values["hits"]:
        raise ValueError("Unreconciled nonlinear results")
    values["curve_comparisons"] = "\n".join(
        [
            "| Sex | Excluded measurement | Original C | Curve C | Adjusted p vs chance | Adjusted p vs original |",
            "|---|---|---:|---:|---:|---:|",
            *[
                f"| {SIDES[r['sex'] - 1].title()} | {r['label']} | {r['directional']['c']:.3f} | "
                f"{r['nonlinear']['c']:.3f} | {r['nonlinear']['q']:.5f} | {r['gain']['q']:.5f} |"
                for r in hits
            ],
        ]
    )
    return re.sub(
        r"@@(\w+)@@",
        lambda match: format(values[match[1]], "" if isinstance(values[match[1]], str) else ","),
        template,
    )


def age_checks(study):
    old = study.history
    ages = [
        "| Measurement | Sex | Former bracket | New bracket | Outcome |",
        "|---|---|---:|---:|---|",
    ]

    def bracket(profile):
        return "–".join(map(str, profile["bracket"]))

    for row in old["prior_phases"]:
        k, sex = row["metric"], row["sex"]
        new = study.phase[sex, k]
        ages.append(
            f"| {cell(study.names[k])} | {SIDES[sex - 1].title()} | {bracket(row)} | {bracket(new)} | {new['reason']} |"
        )
    a = old["prior_screening"][0]
    b = study.single[a["sex"], a["metric"]]
    if (
        b["metric"] != 529
        or not b["pass"]
        or any(t["metric"] == b["metric"] for t in study["women"]["formula"]["terms"])
    ):
        raise ValueError("Revisit the interpretation of the second pressure reading")
    rows = [
        "| Measurement | Sex | Removed / measured | Largest shift in fitted median |",
        "|---|---|---:|---:|",
    ]
    for r in study.supplement["profile_sensitivity"]:
        k, sex = r["metric"], r["sex"]
        unit = study.phase[sex, k]["unit"]
        rows.append(
            f"| {cell(study.names[k])} | {SIDES[sex - 1].title()} | {r['removed']:,} / {r['n']:,} | {value(r['max_delta'])} {unit} |"
        )
    return "\n\n".join(
        [
            "Extra surveys shifted some five-year brackets. These are descriptive references. An apparent shift of a decade in the fitted low point of QT can leave the decision unchanged.",
            "\n".join(ages),
            f"For the second systolic reading in women, eligibility widened from {a['n']:,} participants and {a['deaths']:,} deaths in [{old['edition']}](https://github.com/nopara73/LongevityWorldClock/tree/{old['edition']}) to {b['n']:,} participants and {b['deaths']:,} deaths. C went from {a['c']:.5f} to {b['c']:.5f}. We use the visit average in the equation.",
            "We also checked unusual readings in two ECG fields and two calculated measures. The main profiles used the recorded values after protocol checks. In a separate sensitivity analysis we removed observations below the 0.1st or above the 99.9th percentile in each development sex stratum. We used unweighted percentiles for this exclusion and refitted the weighted median at each age. The table reports the largest absolute change over the ages covered by both fits.",
            "\n".join(rows),
            "This is a check on the influence of extreme records. It cannot verify the accuracy of an individual measurement. [Calculation](../lwc/supplement.py) · [Results](../results/supplement.json)",
        ]
    )


def cell(x):
    return escape(str(x), quote=False).replace("|", "&#124;").replace("\n", " ")


def disposition(item):
    if item["exit"] is None:
        return f"**Term {item['term']}**"
    if item["exit"] == "joint":
        return item["reason"]
    if item["exit"] == "selection":
        return "Full panel only"
    if item["exit"] == 11:
        return "Mortality ranking"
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
            routes[x["route"]] = ledger.routing[x["route"]]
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


def appendix(study):
    rows = Ledger()
    content = [
        "# Measurement decisions and individual results",
        "The first two tables give all development mortality tests. The "
        "[disposition table](#disposition) follows every measurement that reached the data search. "
        "For earlier exclusions, use [the inventory lookup](../provenance/README.md).",
        "The first age is the start of the reference bracket. An open end means there was no "
        "further phase restriction on baseline age. All observed follow-up is retained. A reference "
        "is the fitted or external level in its reported units. It is descriptive. An asterisk "
        "indicates a separate reference. The reported C-index compares people of the same age, "
        "sex and wave with the indicated measurement observed. The people and pairs can differ "
        "between rows.",
        "Within each sex we adjusted the two-sided P values for all tests in that table. See "
        "[the screen](screen.md), [machine-readable results](../results/screening.json) and "
        "[descriptive age brackets](../results/phases.json). A term number refers to the "
        "selected equation. The [source comparison](cohorts.md) shows which samples entered. "
        "We list why each alternative representation was set aside.",
    ]
    for i, side in enumerate(SIDES, 1):
        tests = sorted((v for v in study.screening["tests"] if v["sex"] == i), key=keytext)
        kept = sum(t["pass"] for t in tests)
        content.append(f"## {side.title()} · {kept} of {len(tests)} passed")
        table = [
            "| ID | Test | Baseline ages | Reference | People / deaths / pairs | C (95% CI) | Adjusted P | Decision |",
            "|--:|---|---|---|---:|---|---:|---|",
        ]
        for t in tests:
            k = t["metric"]
            a = study.phase[i, k]
            window = f"{a['first_age']}–{a['last_age']}" if a["last_age"] else f"{a['first_age']}+"
            ref = f"{value(a['level'], 4)} {cell(a['unit'])}" + (" ∗" if a["external"] else "")
            counts = " / ".join(f"{t[field]:,}" for field in ("n", "deaths", "pairs"))
            p = "&lt;0.0001" if t["q"] < 0.0001 else fixed(t["q"], 4)
            verdict = disposition(rows.metric(k)[side])
            if not t["pass"]:
                verdict = "Out"
            est = interval(t) if t["c"] is not None else "—"
            table.append(
                f"| {k} | {cell(t['name'])} | {window} | {ref} | {counts} | {est} | {p} | {verdict} |"
            )
        content.append("\n".join(table))
    content.append("## Disposition")
    content.append(
        "Each row names the first failed check. A data failure reflects the study archive. "
        "It says nothing about the value of the biomarker in another population. Links open "
        "the systematic reviews we found. Their topics need not include mortality."
    )
    table = ["| ID | Measurement | Men | Women | Review |", "|---:|---|---|---|---|"]
    reviews = {r["metric"]: r for r in lines("reviews")}
    for item in sorted(rows.data.values(), key=keytext):
        k = item["metric"]
        detail = rows.metric(k)
        sides = " | ".join(disposition(detail[side]) for side in SIDES)
        review = reviews[k]["reference"]
        record = study.review_titles[review]
        label = cell(f"{record['journal']} · {record['year']}")
        review = review.replace("(", "%28").replace(")", "%29")
        table.append(f"| {k} | {cell(item['name'])} | {sides} | [{label}]({review}) |")
    content.extend(
        [
            "\n".join(table),
            "[Measurement budgets](performance.md) · [Back to the project](../README.md)",
        ]
    )
    return "\n\n".join(content) + "\n"
