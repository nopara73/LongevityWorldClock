"""Edition and protocol comparisons. Never subtract incomparable stages."""

from collections import Counter

from lwc.files import RESULTS, ROOT, read_json, sha256

from .labels import FIELDS
from .metadata import BASE
from .routes import caption
from .steps import FILTERS
from .study import SIDES, interval


def report(study, c, link, *, complete=True):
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
            71,
            77,
            "Someone can remove an early alarm to sleep longer. They cannot choose how many of those minutes to spend in deep sleep.",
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
            f"{link('step-6/exposure', str(len(study.exposures)) + ' intake and dose readings excluded')} · {link('step-6/incidental', str(len(study.incidental)) + ' involuntary exposure readings kept')} · {link('inventory/grouped', 'Grouped assays')}"
            if complete
            else link("step-6/lost", "All exclusions at Step 6"),
            "## Speed, timing and technique",
            f"A runner can lengthen their {t(6550, 'stride')} or reduce their {t(42, 'vertical movement')} just by changing technique. We kept {t(6879, 'stride length variability at a constant walking pace')}. Choosing the intended pace does not guarantee that a person can reproduce the same stride each time.",
            "## What an alarm can change",
            f"Suppose you fall asleep at 11 pm every night and sleep through to 7 am on weekdays and 9 am on weekends. You never nap. The {t(75, 'Sleep Regularity Index')} compares whether you’re asleep or awake at the same minute on successive days. Use the weekday alarm on weekends too and those mornings now match. You’ve lost four hours of sleep a week and earned a perfect score.",
            f"The same choice eliminates variation in {t(6480, 'sleep duration')} and {t(7066, 'sleep midpoint')}. Eight and ten hours become eight every night. The midpoint moves from 4 am to 3 am on weekends. A different choice affects {t(6481, 'sleep onset variability')}. Someone who falls asleep promptly but sometimes stays up late to watch a film can watch it earlier.",
            f"An alarm can also cut short {t(71, 'sleep duration')} and reduce the {t(7285, 'fraction of monitored time spent asleep')}. Dropping that alarm can raise both readings. Going to bed later can shorten the {t(72, 'wait to fall asleep')} and raise {t(74, 'sleep efficiency')} even if sleep starts at the same time.",
            f"Suppose you wake at 6 am, spend 20 minutes awake and sleep again until 7. Those 20 minutes count toward {t(73, 'wake after sleep onset')}. If you decide to get up at 6, they disappear from the score because the count ends at the final awakening.",
            f"People can’t always sleep when they want to. The question is whether a choice alone can improve the reading. We kept {t(7478, 'breathing rate during sleep')} and {t(77, 'minutes of deep sleep')} at this step because the sleeper cannot choose their breathing rate or sleep stage.",
            f"{link('step-6/uncertain', 'See the close calls and their sources')} · [Return to Step 6](behavior.md)",
        ]
    )


def current_identities(earlier, retired):
    """Compare quantities. A retired method can refer to an unchanged target."""
    return {item for k in earlier for item in retired.get(k, {"metrics": [k]})["metrics"]}


def history(study, info):
    """Separate historical design changes from the paired comparison of access rules."""
    from .steps import STEPS

    prior = study.editions["current"]
    version = "v2026-12-25.5"
    review = read_json(ROOT / "provenance/rms-comparison.json")
    shape = read_json(ROOT / "provenance/shape-comparison.json")
    new = info["version"] if info["version"] not in {version, review["prior"]} else "Preview"
    older = [*prior["counts"], *[r["either"] for r in prior["sex"]]]
    stages = [
        f"| End of step | {version} | {new} | Difference across editions |",
        "|---|---:|---:|---:|",
    ]
    removed = ["| Step | Entered | Removed here | Remain |", "|---|---:|---:|---:|"]
    for i, (a, b) in enumerate(zip(older, study.survivors[:13], strict=True), 1):
        name, slug = STEPS[i - 1]
        label = f"[{i}. {name}]({slug}.md)"
        stages.append(f"| {label} | {a:,} | {b:,} | {b - a:+,} |")
        if i > 2:
            entered = study.survivors[i - 2]
            removed.append(f"| {label} | {entered:,} | {entered - b:,} | {b:,} |")
    title, slug = STEPS[13]
    total, kept = study.repeat_counts["total"], study.repeat_counts["retain"]
    removed.append(f"| [14. {title}]({slug}.md) | {total:,} | {total - kept:,} | {kept:,} |")
    results = [
        "# Screening and clock archive",
        f"[{version} and earlier releases]({BASE}/blob/{version}/docs/screen-history.md) · [Screening evidence for this fit]({study.evidence.url}) · [Source access](../research/sources.md)",
        "## Between releases",
        "The first row counts individual names, excluding the family rows. Step 2 counts distinct measurements after splitting and merging. Steps 11–13 count the union of the two sex-specific sets.",
        "\n".join(stages),
        f"## Filtering within {new}",
        "Step 14 pools the sexes. The extra input checks can eliminate combinations without adding candidates.",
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
    if review["revised_lock"] != sha256(RESULTS / "lock.json") or review[
        "revised_reference"
    ] != sha256(RESULTS / "years-lock.json"):
        raise ValueError("Comparison and current equations or age conversion differ")
    results[2:2] = rms_revision(review, new, study)
    repeat = read_json(ROOT / "provenance/repeatability-comparison.json")
    previous = read_json(ROOT / "provenance/reliability-comparison.json")
    change = read_json(ROOT / "provenance/readout-comparison.json")
    if (
        shape["revised_lock"] != review["prior_lock"]
        or shape["revised_reference"] != review["prior_reference"]
        or shape["screening"] != review["prior_screening"]
        or repeat["revised_lock"] != shape["prior_lock"]
        or repeat["revised_reference"] != shape["prior_reference"]
        or previous["revised_lock"] != repeat["prior_lock"]
        or previous["revised_reference"] != repeat["prior_reference"]
        or change["revised_lock"] != previous["prior_lock"]
    ):
        raise ValueError("The archived comparisons must cover consecutive fits")
    results.append(
        f"[{previous['prior']} to {repeat['prior']}](../provenance/reliability-comparison.json) · "
        f"[{repeat['prior']} to {shape['prior']}](../provenance/repeatability-comparison.json) · "
        f"[{shape['prior']} to {review['prior']}](../provenance/shape-comparison.json) · "
        f"[How the shape restriction affected both clocks]({BASE}/blob/{review['prior']}/docs/screen-history.md) · "
        "[Changes to Steps 2–13](../research/changes.md)"
    )
    results.extend(access_revision(change, "v2026-12-27.6"))
    return "\n\n".join(results) + "\n"


def rms_revision(change, version, study):
    prior = change["prior"]
    counts = [
        "| Sex | Step 12 | Step 13 | Step 14 | Full panel terms | Equation terms | Inputs | Example age (years) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    differences = [
        "| Sex | Where the list changed | Added | Removed |",
        "|---|---|---|---|",
    ]
    for side in SIDES:
        r = change[side]
        a, b = r["example_years"]
        pairs = [
            f"{x['before']} → {x['after']}"
            for x in (
                r["step_12"],
                r["step_13"],
                r["step_14"],
                r["full_panel"],
                r["primary"]["terms"],
                r["primary"]["readings"],
            )
        ]
        counts.append(f"| {side.title()} | " + " | ".join(pairs) + f" | {a:.1f} → {b:.1f} |")
        sex = SIDES.index(side) + 1
        for label, batch, marker in [
            ("Step 12", r["step_12"], True),
            ("Step 13", r["step_13"], True),
            ("Step 14", r["step_14"], True),
            ("Required readings", r["primary"]["readings"], False),
            ("Equation terms", r["primary"]["terms"], True),
        ]:
            if not (batch["added"] or batch["removed"]):
                continue
            cells = []
            for key in ("added", "removed"):
                names = [
                    study.evidence.mark(k, sex=sex) if marker else FIELDS[k][0] for k in batch[key]
                ]
                cells.append(", ".join(names) or "—")
            differences.append(f"| {side.title()} | {label} | " + " | ".join(cells) + " |")
        if (
            r["step_14"]["after"] != len(study.eligible[side])
            or abs(study[side]["demo"]["years"] - b) > 1e-8
        ):
            raise ValueError("Comparison differs from the release")
    complete = []
    for side in SIDES:
        row = change[side]["audit"]["both_complete"]
        if not row["pairs"]:
            complete.append(
                f"{side.title()} · {row['n']:,} participants with all readings for both equations. No comparable pairs."
            )
        else:
            complete.append(
                f"{side.title()} · {row['n']:,} participants, C {row['prior']:.4f} → {row['revised']:.4f}. "
                f"Difference {interval(row['difference'], 'diff', 4)} (95% CI)."
            )

    def paired_table(baseline):
        timing = [
            f"| Sample | Sex | Common participants | Pairs | {baseline['prior']} C | {version} C | Difference (95% CI) |",
            "|---|---|---:|---:|---:|---:|---:|",
        ]
        for split, name in (("audit", "Internal"), ("later", "Later")):
            for side in SIDES:
                row = baseline[side][split]["same_people"]
                timing.append(
                    f"| {name} | {side.title()} | {row['n']:,} | {row['pairs']:,} | {row['prior']:.4f} | {row['revised']:.4f} | {interval(row['difference'], 'diff', 4)} |"
                )
        return "\n".join(timing)

    overall = change["overall"]
    return [
        f"## From {prior} to {version}",
        f"The [Step 12 test]({BASE}/blob/{prior}/docs/screen.md) and its shuffles stayed the same. "
        "We now show how uncertainty affects the score for each biomarker. "
        "We also distinguished measurements below the detection limit from measured concentrations. "
        "The same biomarkers passed Steps 12 and 13 in each sex. "
        "We refitted both clocks with a new restriction. Each term can fall and then rise once, "
        "stay flat or run in one direction. [See the changes for each biomarker](../research/changes.md).",
        f"Step 14 retained {change['step_14']['after']} of {study.repeat_counts['total']} biomarkers. "
        f"Of the {change['repeatability']['shared_tests']} candidates and ingredients checked in both editions, "
        f"{change['repeatability']['shared_with_pairs']} had repeat measurements. Their prediction errors "
        "and repeatability decisions were identical.",
        "The arrows compare editions. The example ages use the same two [fictional profiles](../examples/synthetic.json) and each edition’s own age conversion. "
        "A single reading can appear in several terms. For instance, the lymphocyte count also entered the nutritional index.",
        "\n".join(counts),
        "\n".join(differences) if len(differences) > 2 else "The lists were unchanged.",
        "### Comparing the same participants",
        "We estimated missing readings using the other eligible measurements in each edition. We applied the same age weights to both scores on the same pairs. The intervals describe uncertainty in the difference on these test samples. We had seen results from both samples during development.",
        paired_table(change),
        "### Internal comparison with every input measured in both editions",
        "\n".join("- " + row for row in complete),
        f"### Both curve changes together, starting from {overall['prior']}",
        "The first comparison starts after we changed the individual biomarker tests. "
        "Here we go back to the equations in use before either change. We compare the predictions directly on the same people. "
        "The small gain in women on the internal sample was less certain in the later sample.",
        paired_table(overall),
        "[Paired results, changes in coverage and complete cases](../provenance/rms-comparison.json) · [Reproduction](reproduce.md#compare-editions)",
    ]


def access_revision(change, version):
    prior = change["prior"]
    steps = change["step_14"]
    levels = [
        f"| Sex | Readings in {prior} | Readings in {version} | Added | Removed |",
        "|---|---:|---:|---|---|",
    ]
    for side in SIDES:
        fields = change[side]["primary"]["readings"]
        added, removed = (
            ", ".join(FIELDS[k][0] for k in fields[op]) or "None" for op in ("added", "removed")
        )
        levels.append(
            f"| {side.title()} | {fields['before']} | {fields['after']} | {added} | {removed} |"
        )
    rows = [
        f"| Test | Sex | People | Pairs | {prior} C | {version} C | Difference (95% CI) |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for split, period in (("audit", "Internal"), ("later", "Later")):
        for side in SIDES:
            q = change[side][split]["same_people"]
            rows.append(
                f"| {period} | {side.title()} | {q['n']:,} | {q['pairs']:,} | {q['prior']:.4f} | "
                f"{q['revised']:.4f} | {interval(q['difference'], 'diff', 4)} |"
            )
    changes = [
        change[side][split]["same_people"]["difference"]
        for side in SIDES
        for split in ("audit", "later")
    ]
    complete = [change[side]["audit"]["both_complete"]["n"] for side in SIDES]
    precision = (
        "All four 95% intervals for the change include zero. "
        if all(q["lo"] <= 0 <= q["hi"] for q in changes)
        else ""
    )
    return [
        f"## Access to the exact reading in {prior} and {version}",
        f"At Step 8 we removed [{len(change['excluded_at_step_8'])} measurements]({BASE}/blob/{version}/research/changes.md) for which we could not establish routine access to the required result. Mid-expiratory flow and FEV₁/FEV₆ left the full panels in both sexes. Apolipoprotein A-I left the women’s full panel.",
        f"The two lung measurements also left the [repeatability list]({BASE}/blob/{version}/studies/variation/decisions-14.md), which went from {steps['before']} to {steps['after']}. Both clocks used Step 13 for candidate selection in both editions.",
        "We reran the search with the smaller candidate sets. The table counts the readings a person needs to supply.",
        "\n".join(levels),
        "We compared both equations on the same people and pairs. Each model estimated its missing readings. Both used the same age weights for this comparison. The difference subtracts the earlier C-index from the revised one. We had already seen these test samples.",
        "\n".join(rows),
        f"{precision}In the internal test, {complete[0]:,} men and {complete[1]:,} women had all the readings their equation required in both editions.",
        f"[Full paired results and complete records](../provenance/readout-comparison.json) · [Reproduce the comparison](reproduce.md#compare-editions) · [Archive through {prior}]({BASE}/blob/{prior}/docs/screen-history.md)",
    ]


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
    finalists = {k for k in retained if c["metrics"][k]["exit"] is None}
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
