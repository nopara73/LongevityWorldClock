"""Edition and protocol comparisons. Never subtract incomparable stages."""

from collections import Counter

from lwc.inputs import FIELDS

from .metadata import BASE
from .routes import caption
from .steps import FILTERS
from .study import SIDES, interval


def report(study, c, link):
    data = c["metrics"]

    def t(k, label=None):
        return link(f"test/{k}", label or data[k]["name"].replace("|", "&#124;"))

    def contrast(left, right, why):
        if data[left]["decisions"][5]["allow"] or not data[right]["decisions"][5]["allow"]:
            raise ValueError(f"Step 6 comparison needs review for {left} and {right}")
        return f"| {t(left)} | {t(right)} | {why} |"

    rows = [
        "| Excluded | Kept at Step 6 | What distinguishes them |",
        "|---|---|---|",
        contrast(64, 6860, "Both walks use a stopwatch. Only one asks for the fastest safe pace."),
        contrast(
            6865,
            6540,
            "A walker can improve the last lap relative to the first by redistributing effort, even at the same best total time.",
        ),
        contrast(
            6547,
            6472,
            "The watch uses everyday trips. The measured walk asks for maximum distance in six minutes.",
        ),
        contrast(
            11,
            7478,
            "A person can slow their breathing during an examination. The overnight reading covers actual sleep.",
        ),
        contrast(
            74,
            71,
            "Going to bed an hour later can raise the fraction of time in bed spent asleep, without adding a minute of sleep.",
        ),
        contrast(
            7043,
            7041,
            "The person chooses how many cigarettes to smoke. Other people can expose them to smoke at home.",
        ),
        contrast(
            7008,
            111,
            "Food choices determine intake. The kidneys and other systems regulate the blood concentration.",
        ),
    ]
    return "\n\n".join(
        [
            "# What can a person change by choice alone?",
            "We take the test instructions seriously. Someone who gives their best effort twice may improve through practice. The issue here is whether they could obtain a better result simply by choosing a different effort, dose or technique.",
            "\n".join(rows),
            f"We excluded the {t(6833, 'number of current medications')}. Someone could change the count by skipping a medicine. That could harm them. The number of {t(6886, 'past antibiotic courses')} already fell out at [Step 4](personal-history.md).",
            "## When the source of an exposure matters",
            f"A smoker can lower {t(1517, 'cotinine')} or {t(2292, 'NNAL')} by abstaining. Neither assay in this inventory isolates secondhand exposure. We kept {t(7041, 'hours exposed to other people’s smoke at home')}, since a person might share their home with a smoker.",
            f"We also kept {t(1512, 'blood lead')}, {t(6901, 'microplastics in blood')}, {t(2474, 'urinary BPA')} and {t(1540, 'a breakdown product of malathion')}. A person can encounter these substances in the environment without knowing it. Applying {t(1545, 'DEET repellent')} directly is a closer call. We excluded this reading because skipping an application can change the result.",
            f"A single specimen can be hard to interpret. Seafood can raise {t(2097, 'total urinary arsenic')}. {t(2125, 'Blood cadmium')} can reflect recent exposure, while {t(2475, 'urinary cadmium')} generally tells us more about long-term accumulation. We kept the separate measurements. Step 7 considers whether a person can change them in practice.",
            f"A wrist monitor measures {t(6956, 'light reaching the sensor')}. It cannot tell us how much the wearer’s skin would redden. We kept the {t(7556, 'instrumental reading of skin redness')} here. It requires specialist testing and fell out at Step 8.",
            f"{link('step-6/exposure', str(len(study.exposures)) + ' intake and dose readings excluded')} · {link('step-6/incidental', str(len(study.incidental)) + ' involuntary exposure readings kept')} · {link('inventory/grouped', 'Grouped assays')}",
            "## Speed, timing and technique",
            f"A runner can lengthen their {t(6550, 'stride')} or reduce their {t(42, 'vertical movement')} just by changing technique. We kept {t(6879, 'stride length variability at a constant walking pace')}. Choosing the intended pace does not guarantee that a person can reproduce the same stride each time.",
            f"We excluded {t(72, 'time to fall asleep')} because someone can delay the attempt until they feel sleepy. The {t(75, 'Sleep Regularity Index')} depends on when sleep actually occurs across days, including naps and awakenings. A regular bedtime alone cannot ensure regular sleep.",
            f"{link('step-6/uncertain', 'See the close calls and their sources')} · [Return to Step 6](behavior.md)",
        ]
    )


def current_identities(earlier, retired):
    """Compare quantities. A retired method can refer to an unchanged target."""
    return {item for k in earlier for item in retired.get(k, {"metrics": [k]})["metrics"]}


def history(study, info):
    """Compare against the last clock, not an interim screening tag."""
    from .steps import STEPS

    prior = study.editions["current"]
    version = "v2026-12-25.5"
    new = info["version"] if info["version"] != version else "Preview"
    older = [*prior["counts"], *[r["either"] for r in prior["sex"]]]
    stages = [
        f"| End of step | {version} | {new} | Difference across editions |",
        "|---|---:|---:|---:|",
    ]
    removed = ["| Step | Entered | Removed here | Remain |", "|---|---:|---:|---:|"]
    for i, (a, b) in enumerate(zip(older, study.survivors, strict=True), 1):
        name, slug = STEPS[i - 1]
        label = f"[{i}. {name}]({slug}.md)"
        stages.append(f"| {label} | {a:,} | {b:,} | {b - a:+,} |")
        if i > 2:
            entered = study.survivors[i - 2]
            removed.append(f"| {label} | {entered:,} | {entered - b:,} | {b:,} |")
    results = [
        "# Screening and clock archive",
        f"[{version} and earlier releases]({BASE}/blob/{version}/docs/screen-history.md) · [Screening evidence for this fit]({study.evidence.url}) · [Source access](../research/sources.md)",
        "## Between releases",
        "The first row counts individual names, excluding the family rows. Step 2 counts distinct measurements after splitting and merging. Steps 11–13 count the union of the two sex-specific sets.",
        "\n".join(stages),
        f"## Filtering within {new}",
        "\n".join(removed),
        "## Inputs and validation",
        "The two studies used different screening rules and risk comparisons. The older model used completed-year matches. The current model uses continuous age adjustment. Differences between their reported C-indices cannot be attributed to the new equations alone.",
    ]
    for side in SIDES:
        old = prior[side]
        row = study[side]

        def caption(fields):
            return ", ".join(FIELDS[k][0] for k in sorted(fields)) or "None"

        previous, current = set(old["fields"]), set(row["formula"]["fields"])
        results.extend(
            [
                f"### {side.title()}",
                f"{version} used {len(previous)} readings. {new} uses {len(current)}.",
                "**Added.** " + caption(current - previous),
                "**No longer required.** " + caption(previous - current),
                "| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |\n|---|---:|---:|---:|---:|---|\n"
                + f"| {version} | "
                + " | ".join(str(old["training"][k]) for k in ("90", "95", "99"))
                + f" | {old['audit']['measured']['n']:,} | {interval(old['audit']['all']['c'])} |\n"
                + f"| {new} | "
                + " | ".join(str(row["path"]["thresholds"][k]) for k in ("90", "95", "99"))
                + f" | {row['audit']['measured']['n']:,} | {interval(row['audit']['all']['estimates']['small'])} |",
            ]
        )
    return "\n\n".join(results) + "\n"


def examples(study, info):
    rows = [
        "# Two fictional people",
        "The examples in the paper, calculator and scoring guide use these readings. Each person supplied all the inputs for their equation.",
    ]
    for side in SIDES:
        inputs = study[side]["example"]
        table = ["| Measurement | Unit | Value |", "|---|---|---:|"]
        for key, v in inputs.items():
            name, unit, _ = FIELDS[key]
            table.append(f"| {name} | {unit} | {v} |")
        demo = study[side]["demo"]
        rows.extend(
            [
                f"## {side.title()}",
                "\n".join(table),
                f"[Add up the contributions]({side}.md) to get **{demo['score']:+.5f}**, corresponding to **{demo['years']:.1f} years**.",
            ]
        )
    return "\n\n".join(rows) + "\n"


def rechecks(c, link, study):
    data = {k: r for k, r in c["raw"].items() if r.get("resolution", {}).get("review") == "Recheck"}
    counts = Counter(r["resolution"]["resolution"] for r in data.values())
    if counts != study.editions["rechecks"] or len(data) != 67:
        raise ValueError("Check all 67 original rechecks")
    merged = sum(
        any(t.get("method") for t in r["choices"])
        for r in data.values()
        if r["resolution"]["resolution"] == "Screened"
    )
    out = [
        "# What happened to the unresolved entries?",
        f"Of 68 historical notes, one already had a definition for {link('entry/1221', 'combined grip strength')}. The other {len(data)} names had no direct definition in v2026-12-22.12.",
        f"We screened {counts['Screened']} under their original names, including {merged} that now share a target with another method. We found {counts['Equivalent']} equivalents, split one entry into two, identified a response record and found one machine setting. These counts describe source entries. They cannot be added to the number of distinct biomarkers.",
        "The [inventory](inventory.md) preserves the source wording. The right column links to the actual screening decisions, including where the test stopped.",
    ]
    for label in counts:
        out.append("## " + label)
        t = ["| Source entry | What we found | Measurement history |", "|---|---|---|"]
        for k, r in sorted(data.items()):
            item = r["resolution"]
            if item["resolution"] != label:
                continue
            refs = (
                " · ".join(
                    link("test/" + str(key), caption(c["metrics"][key]["name"]))
                    for key in item.get("metrics", [])
                )
                or "No participant measurement"
            )
            src = f" [Protocol]({item['reference']})" if item.get("reference") else ""
            t.append(
                f"| {link('entry/' + str(k), caption(r['name']))} | {caption(item['note'])}{src} | {refs} |"
            )
        out.append("\n".join(t))
    leads = set(study.decision_history["initial_leads"].values())
    added = leads & set(study.editions["changes"][0]["added"])
    choices = [x for k in leads for x in c["raw"][k]["choices"]]
    retained = {x["metric"] for x in choices if x["decision"] == "retain"}
    aliases = [x for x in choices if x["decision"] == "alias"]
    if len(retained) + len(aliases) != len(leads):
        raise ValueError("Reconcile candidates from the wider search")
    entered = study.evidence.set(11) & retained
    finalists = study.evidence.set(13) & retained
    out.extend(
        [
            "## Discoveries from the wider source search",
            f"The wider search turned up {len(leads)} leads. We added {len(added)} inventory entries. "
            f"Another {len(leads - added)} already had names in the inventory. "
            f"Step 2 left {len(retained)} distinct quantities after merging {len(aliases)} "
            f"{'alias' if len(aliases) == 1 else 'aliases'}. Only the frozen documents could support an adult use at Step 9.",
            f"Of those {len(retained)}, **{len(entered)} reached mortality testing** and **{len(finalists)} reached panel selection**.",
        ]
    )
    t = ["| Entry | Inventory | Disposition |", "|---|---|---|"]
    for raw in sorted(leads):
        x = c["raw"][raw]
        result = []
        for choice in x["choices"]:
            if not (k := choice.get("metric")):
                continue
            if choice["decision"] == "alias":
                result.append(
                    "Step 2 · Merged with "
                    + link("test/" + str(k), caption(c["metrics"][k]["name"]))
                )
                continue
            stop = c["metrics"][k]["exit"]
            result.append(
                link(
                    "test/" + str(k), f"Step {stop + 1} · {FILTERS[stop]}" if stop else "Qualified"
                )
            )
        if not result:
            raise ValueError(f"Missing disposition for guideline discovery {raw}")
        origin = "Added" if raw in added else "Already listed"
        t.append(
            f"| {link('entry/' + str(raw), caption(x['name']))} | {origin} | {' · '.join(result)} |"
        )
    out += ["\n".join(t), "[All additions, splits and method choices](coverage.md)"]
    return "\n\n".join(out)
