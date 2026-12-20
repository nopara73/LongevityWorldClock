"""Generate the person-free selection supplement from the frozen evidence chain."""

from html import escape

from lwc.files import lines
from lwc.trace import Ledger

from .study import SIDES, fixed, interval, value


def cell(x):
    return escape(str(x), quote=False).replace("|", "&#124;").replace("\n", " ")


def disposition(item):
    if item["exit"] is None:
        return f"**Term {item['term']}**"
    if item["exit"] == "joint":
        return "Joint exclusion"
    if item["exit"] == "selection":
        return "Full panel only"
    if item["exit"] == 11:
        return "11 · Rank test"
    return f"{item['exit']} · {item['reason']}"


def keytext(row):
    return (row["name"].casefold(), row["metric"])


def appendix(study):
    rows = Ledger()
    content = [
        "# Measurement decisions and individual results",
        "Use Find to search a measurement. The first two tables give all development tests in "
        "Round 11. The [full disposition table](#disposition) below follows every Round 7 survivor. "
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
        "selected equation. A joint exclusion includes redundant representations and one "
        "earlier cohort. Read the [exact decisions](../lwc/inputs.py).",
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
        "Numbers 8–11 indicate the first failed round. A data failure reflects the study archive. "
        "It says nothing about the value of the biomarker in another population. Links open "
        "the earlier review evidence used for Round 6. Review topics need not be mortality."
    )
    table = ["| ID | Measurement | Men | Women | Review |", "|---:|---|---|---|---|"]
    reviews = {r["metric"]: r for r in lines("reviews")}
    for item in sorted(rows.data.values(), key=keytext):
        k = item["metric"]
        detail = rows.metric(k)
        sides = " | ".join(disposition(detail[side]) for side in SIDES)
        review = reviews[k]["reference"]
        review = review.replace("(", "%28").replace(")", "%29")
        table.append(f"| {k} | {cell(item['name'])} | {sides} | [Source]({review}) |")
    content.extend(
        [
            "\n".join(table),
            "[Measurement budgets](performance.md) · [Back to the project](../README.md)",
        ]
    )
    return "\n\n".join(content) + "\n"
