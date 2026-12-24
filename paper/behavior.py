"""Edition and protocol comparisons. Never subtract incomparable stages."""

from collections import Counter

from lwc.catalogue import SOURCE_SPAN
from lwc.inputs import FIELDS

from .contrasts import conclusion
from .metadata import BASE
from .routes import caption
from .steps import FILTERS
from .study import SIDES, interval


def report(study, c, link):
    data = c["metrics"]

    def t(k, label=None):
        return link(f"test/{k}", label or data[k]["name"].replace("|", "&#124;"))

    def contrast(left, right, why):
        if data[left]["decisions"][3]["allow"] or not data[right]["decisions"][3]["allow"]:
            raise ValueError(f"Step 4 comparison needs review for {left} and {right}")
        return f"| {t(left)} | {t(right)} | {why} |"

    rows = [
        "| Excluded | Kept at Step 4 | What distinguishes them |",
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
        contrast(7043, 7044, "Stopping now changes the daily count. It cannot undo past smoking."),
        contrast(
            7008,
            111,
            "Food choices determine intake. The kidneys and other systems regulate the blood concentration.",
        ),
        contrast(
            6883,
            6885,
            "A person can choose to go to work sick. The injury protocol counts days when full participation was impossible.",
        ),
        contrast(
            6833,
            6953,
            "The first counts medicines someone takes now. The second counts completed operations.",
        ),
    ]
    return "\n\n".join(
        [
            "# What can a person change by choice alone?",
            "We take the test instructions seriously. Someone who gives their best effort twice may improve through practice. The issue here is whether they could obtain a better result simply by choosing a different effort, dose or technique.",
            "\n".join(rows),
            f"A person could lower the {t(6886, 'number of antibiotics taken in the past three months')} by declining treatment, even with just as many infections. We excluded that count. It gives no reason to change a prescription. An adult cannot change the {t(7555, 'courses they received as a child')}. That history passed here and fell out at Step 5.",
            "## When the source of an exposure matters",
            f"A smoker can lower {t(1517, 'cotinine')} or {t(2292, 'NNAL')} by abstaining. Neither assay in this inventory isolates secondhand exposure. We kept {t(7041, 'hours exposed to other people’s smoke at home')}, since a person might share their home with a smoker.",
            f"We also kept {t(1512, 'blood lead')}, {t(6901, 'microplastics in blood')}, {t(2474, 'urinary BPA')} and {t(1540, 'a breakdown product of malathion')}. A person can encounter these substances in the environment without knowing it. Applying {t(1545, 'DEET repellent')} directly is a closer call. We excluded this reading because skipping an application can change the result.",
            f"A single specimen can be hard to interpret. Seafood can raise {t(2097, 'total urinary arsenic')}. {t(2125, 'Blood cadmium')} can reflect recent exposure, while {t(2475, 'urinary cadmium')} generally tells us more about long-term accumulation. We kept the separate measurements. Step 5 considers whether a person can change them in practice.",
            f"A wrist monitor measures {t(6956, 'light reaching the sensor')}. It cannot tell us how much the wearer’s skin would redden. We kept the {t(7556, 'instrumental reading of skin redness')} here. It requires specialist testing and fell out at Step 6.",
            f"{link('step-4/exposure', str(len(study.exposures)) + ' intake and dose readings excluded')} · {link('step-4/incidental', str(len(study.incidental)) + ' involuntary exposure readings kept')} · {link('inventory/grouped', 'Grouped assays')}",
            "## Speed, timing and technique",
            f"A runner can lengthen their {t(6550, 'stride')} or reduce their {t(42, 'vertical movement')} just by changing technique. We kept {t(6879, 'stride length variability at a constant walking pace')}. Choosing the intended pace does not guarantee that a person can reproduce the same stride each time.",
            f"We excluded {t(72, 'time to fall asleep')} because someone can delay the attempt until they feel sleepy. The {t(75, 'Sleep Regularity Index')} depends on when sleep actually occurs across days, including naps and awakenings. A regular bedtime alone cannot ensure regular sleep.",
            f"{link('step-4/uncertain', 'See the close calls and their sources')} · [Return to Step 4](behavior.md)",
        ]
    )


def current_identities(earlier, retired):
    """Compare quantities. A retired method can refer to an unchanged target."""
    return {item for k in earlier for item in retired.get(k, {"metrics": [k]})["metrics"]}


def sensitivity(study, c, link):
    obj = study.editions
    full = obj["current"]
    out = [
        "# How much do the data sources matter?",
        "A clock trained in hospitals might pick up signs of acute illness that matter much less in healthy adults. The sources we chose for the recommendation filter can also decide which readings get a chance to compete.",
        "We fitted two alternative clocks for each sex. We repeated selection, tuning and conversion to years for each. We did not choose between them by comparing test scores.",
        "## How many measurements had evidence?",
    ]
    groups = {
        "current": "Main study",
        "community": "Without clinical cohorts",
        "documents": f"Without recommendations from sources {SOURCE_SPAN}",
    }
    flow = [
        "| Analysis | Linked examinations | Recommended use | Dedicated review | Linked data | Mortality signal | Medical agreement |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for k, label in groups.items():
        result = obj[k]
        numbers = [*result["counts"][6:], *(a["either"] for a in result["sex"])]
        flow.append(f"| {label} | {result['linked']:,} | " + " | ".join(map(str, numbers)) + " |")
    out.extend(
        [
            "\n".join(flow),
            "The first number counts examinations with follow-up. Each subsequent column counts distinct measurements that passed that step in at least one sex. A person could contribute several measurements. Each comparison below requires both equations to rank the very same pairs.",
            "## What each analysis selected",
        ]
    )
    rows = [
        "| Analysis | Finalists · men / women | Men · inputs | Women · inputs | Example man · years | Example woman · years |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for k, label in groups.items():
        r = obj[k]
        rows.append(
            f"| {label} | {len(r['finalists']['men'])} / {len(r['finalists']['women'])} | {len(r['men']['fields'])} | {len(r['women']['fields'])} | {r['men']['example']['years']:.2f} | {r['women']['example']['years']:.2f} |"
        )
    out += [
        "\n".join(rows),
        "Each equation uses its own scale and draws inputs from [the same two fictional profiles](examples.md). A difference in reference years can come from the score, the conversion or both.",
        "## Comparisons on the same people",
        conclusion(obj)
        + " These are exploratory comparisons. The intervals make no adjustment for comparing two alternatives in each sex and sample.",
        "A positive difference favors the main study. Intervals account for paired comparisons and hold the fitted equations fixed. Where no comparison was possible, we show a dash. A comparison with estimates can use other measurements to supply missing terms. The calculator requires every reading.",
    ]

    def measurements(keys):
        return (
            ", ".join(
                link("test/" + str(j), caption(c["metrics"][j]["name"])) for j in sorted(keys)
            )
            or "none"
        )

    def labels(keys):
        return ", ".join(FIELDS[j][0] for j in sorted(keys)) or "none"

    for k in ("community", "documents"):
        alt = obj[k]
        out.extend(
            [
                "### " + groups[k],
                "We removed all patient cohorts marked clinical in the [study list](surveys.md), including hospital stays ending at live discharge. Only the remaining populations can contribute to a paired comparison."
                if k == "community"
                else f"We removed support credited to {link('step-7/added', 'this group of sources')} at Step 7. The inventory stayed the same. A measurement could have another valid use among the other sources. This tests reliance on the cited recommendation and does not repeat a search for alternatives.",
                paired_rows(alt, "Alternative C", "Main C"),
            ]
        )
        lost = set(full["with_linkage"]) - set(alt["with_linkage"])
        if lost:
            out.append(
                f"<details>\n<summary>{len(lost)} measurements that would no longer reach mortality testing</summary>\n\n{measurements(lost)}.\n\n</details>"
            )
        for side in SIDES:
            f0, f1 = (set(r["finalists"][side]) for r in (full, alt))
            i0, i1 = (set(r[side]["fields"]) for r in (full, alt))
            t0, t1 = (set(r[side]["ids"]) for r in (full, alt))
            lines = [f"**{side.title()}**\n"]
            for label, more, fewer, show in (
                ("Finalists", f0 - f1, f1 - f0, measurements),
                ("Terms", t0 - t1, t1 - t0, measurements),
                ("Inputs", i0 - i1, i1 - i0, labels),
            ):
                if not more and not fewer:
                    lines.append(f"- {label} stayed the same.")
                if more:
                    lines.append(f"- {label} only in the main study — {show(more)}.")
                if fewer:
                    lines.append(f"- {label} only in the alternative — {show(fewer)}.")
            if 7414 in t1 - t0 and "dbp" in i1 - i0 and 7 in t0 & t1 and 8 not in f0 | f1:
                lines.append(
                    "\nThe alternative uses pulse pressure, the difference between systolic and "
                    "diastolic pressure. Both equations already use systolic pressure. That makes "
                    "diastolic pressure one extra reading, even though it failed as a target on its own."
                )
            out.append("\n".join(lines))
    strict = study.robustness["strict_turns"]
    out.extend(
        [
            "## Uncertain tails",
            "A test can warn us reliably about one extreme even if we have little information about the other. At [Step 11](direction.md), we kept such readings only when the well-supported direction was a concern in its own right, covered at least half the distribution and agreed with the ordering between the endpoints.",
            "Here we required evidence on **both sides of every fitted turn**. A curve with no turn faced the same rule as before. This check changes the list of finalists only. We didn’t use it to choose or refit the equations.",
        ]
    )
    table = ["| Rule | Men | Women | Either sex | Both |", "|---|---:|---:|---:|---:|"]
    for title, numbers in (
        ("Step 11", study.screening["summary"]),
        ("Both sides required", strict["clinical"]),
    ):
        table.append(
            "| "
            + title
            + " | "
            + " | ".join(str(numbers[j]) for j in (*SIDES, "either", "both"))
            + " |"
        )
    out.append("\n".join(table))
    for sex, side in enumerate(SIDES, 1):
        affected = [r for r in strict["tests"] if r["sex"] == sex and r["changed"]]
        rows = [
            "| Measurement | Uncertain side | Clear side · pairs | Clear side · C (adjusted interval) | Fitted term |",
            "|---|---|---:|---:|---|",
        ]
        for test in affected:
            k = test["metric"]
            origin = study.single[sex, k]
            if (
                not origin["pass"]
                or test["kept"]
                or sum(bool(a and a["supported"]) for a in origin["arms"]) != 1
            ):
                raise ValueError("Review the one-sided sensitivity analysis")
            j = next(i for i, a in enumerate(origin["arms"]) if a and a["supported"])
            a = origin["arms"][j]
            name = link(f"test/{k}/{side}", caption(c["metrics"][k]["name"]))
            omitted = "High" if j == 0 else "Low"
            selected = "Yes" if k in full[side]["ids"] else "No"
            rows.append(f"| {name} | {omitted} | {a['pairs']:,} | {interval(a)} | {selected} |")
        out.append(
            f"<details>\n<summary>{side.title()} · {len(affected)} measurements that depended on one side</summary>\n\n"
            + "\n".join(rows)
            + "\n\n</details>"
        )
    out.append(
        "High and low refer to the measurement. The intervals allow for checking multiple splits. A fitted term means the index itself entered the published equation. Its raw ingredients may contribute separately."
    )
    out.append(
        "[Study populations](cohorts.md) · [Test results](performance.md) · [Reference years](years.md)"
    )
    return "\n\n".join(out)


def changed_lists(study, catalogue, link, names, returned, excluded):
    """Link the source and volition comparisons to the underlying decisions."""
    check = study.source_check
    additions = check["changes_from_97"]
    readings = catalogue["metrics"]

    def destination(k):
        stop = readings[k]["exit"]
        if stop is None:
            return "Finalist"
        return f"Step {stop + 1} · {FILTERS[stop]}"

    def details(title, lines):
        return "\n".join(["<details>", f"<summary>{title}</summary>", "", *lines, "", "</details>"])

    articles = {catalogue["docs"][n]["url"]: n for n in (98, 99, 100)}
    discoveries = {}
    for raw in additions[0]["added"]:
        item = catalogue["raw"][raw]
        doc = articles[item["urls"][0]]
        name = link(f"entry/{raw}", caption(item["name"]))
        (choice,) = item["choices"]
        k = choice.get("metric")
        if choice["decision"] == "rating":
            status, outcome = "Subjective rating", f"Step 2 · {FILTERS[1]}"
        elif choice["decision"] == "alias":
            status, outcome = "Same quantity as " + names({k}), "Merged at Step 2"
        elif choice["decision"] == "retain":
            status = "Distinct measurement" if k in additions[1]["added"] else "Additional method"
            outcome = destination(k)
        else:
            raise ValueError(f"Explain how the new entry {raw} was handled.")
        discoveries.setdefault(doc, []).append(f"| {name} | {status} | {outcome} |")
    listing = [
        "The articles can suggest candidates even when the author does not recommend tracking them. The last column follows each entry through the current screen. A measurement can qualify in either sex."
    ]
    for n, rows in sorted(discoveries.items()):
        doc = catalogue["docs"][n]
        listing.extend(
            [
                "",
                f"**[{caption(doc['source'])}]({doc['url']}) · {len(rows)} entries**",
                "",
                "| Inventory name | At Step 2 | Outcome |",
                "|---|---|---|",
                *rows,
            ]
        )
    yield details(
        f"Explore the {len(additions[0]['added'])} entries from the three articles", listing
    )

    new = study.entered_volition - set(check["entered4"])
    table = [
        "We compared decisions on the same measurements. The last group entered the inventory after the 100-source development run. Links open the evidence for each decision.",
        "",
        "| Change | Outcome in this edition | Count | Measurements |",
        "|---|---|---:|---|",
    ]
    for label, group in (
        ("Kept after review", returned),
        ("Removed after review", excluded),
        ("New to Step 4", new),
    ):
        stops = sorted({readings[k]["exit"] for k in group}, key=lambda i: i or len(FILTERS))
        for stop in stops:
            ids = {k for k in group if readings[k]["exit"] == stop}
            table.append(f"| {label} | {destination(min(ids))} | {len(ids)} | {names(ids)} |")
    yield details(
        f"See all {len(returned) + len(excluded)} changed decisions and {len(new)} new Step 4 entrants",
        table,
    )


def recent_history(study, version, names, catalogue, link):
    """Compare like-for-like screens. Keep the intermediate result out of the release count."""
    before = study.editions["guidelines97"]
    after = study.editions["current"]
    check = study.source_check
    base = before["edition"]
    phases = (before, check, after)
    labels = (base, "100 sources · original Step 4", version)
    t = [
        "| Step | " + " | ".join(labels) + " |",
        "|---|---:|---:|---:|",
    ]
    for j, title in enumerate(FILTERS):
        if j == 3:
            title = "Behavior and exposure / volition"
        if j < 8:
            cells = [f"{r['counts'][j]:,}" for r in phases]
        else:
            cells = [
                " / ".join(str(r["sex"][j - 8][k]) for k in ("men", "women", "either"))
                for r in phases
            ]
        t.append(f"| {j + 1}. {title} | " + " | ".join(cells) + " |")
    entrants = set(check["entered4"])
    state = study.passed_volition & entrants
    kept = set(check["step4"]) & study.entered_volition
    back = state - kept
    added = check["changes_from_97"]
    linked = set(check["with_linkage"]) - set(before["with_linkage"])
    previous_misses = set(added[6]["added"]) - set(added[5]["added"])
    new_methods = set(added[6]["added"]) - previous_misses - set(added[1]["added"])
    out = [
        "## Recommendations and volition",
        f"[{base}]({BASE}/tree/{base}) used 97 documents. Three articles by Lyle McDonald led to {len(added[0]['added'])} more inventory entries and {len(added[1]['added'])} new quantities. The middle column shows a [development run](../provenance/source-check.json) with all 100 documents and the original behavior and exposure rule. We also looked for repeated measurements linked to survival.",
        f"In {version} we asked whether a person could improve a reading by choice alone. We screened further candidates discovered during that review. The first row counts names. From Step 2 we count distinct measurements. Steps 9–11 show men / women / either.",
        "\n".join(t),
        f"**Recommendations.** The articles supplied an adult use for {len(previous_misses)} measurements that previously lacked one. These were {names(previous_misses)}. New methods allowed us to consider {names(new_methods)} at this step for the first time. The expanded search found linked data for {names(linked)}.",
        f"**Volition.** Among measurements considered under both rules, {len(back)} returned, including {names(back & {6953, 7044, 6510})}. We excluded {len(kept - state)} more, including {names((kept - state) & {11, 42, 65})}.",
        *changed_lists(study, catalogue, link, names, back, kept - state),
        "## Predictions on the same people",
        "We reran selection, fitting and conversion to years separately for each sex. The table compares the two public equations on their shared samples. Rows allowing estimates include missing measurements. A dash means there were no usable pairs. Both evaluations reuse data examined during development.",
        paired_rows(before, base, version),
    ]
    for side in SIDES:
        different = []
        for part, what in (("equation", "equation"), ("scale", "conversion to years")):
            if len({r[side][part] for r in phases}) > 1:
                different.append(what)
        answer = "All three runs produced the same equation and the same conversion to years."
        if different:
            answer = "The runs differed in the " + " and ".join(different) + "."
        years = [f"{r[side]['example']['years']:.1f}" for r in phases]
        example = (
            f"The [example](examples.md) scored {years[0]} years each time."
            if len(set(years)) == 1
            else "For the [same example](examples.md) the ages were "
            + " / ".join(years)
            + " years, in column order."
        )
        out.append(f"**{side.title()}.** {answer} {example}")
    return out


def history(study, c, link, info):
    obj = study.editions
    prev = obj["baseline"]
    older = study.changes["study"]
    older_access = older["counts"][5]
    before_access, passed_access = prev["counts"][4:6]
    v = prev["edition"]
    # Offline previews may still carry the checked-out release metadata.
    now = (
        "Unreleased preview"
        if info["version"] in (v, obj["guidelines97"]["edition"])
        else info["version"]
    )
    screen = study.screen

    def name(k):
        item = c["metrics"].get(k) or c["retired"].get(k)
        if item:
            return link("test/" + str(k), caption(item["name"]))
        return f"[Original record {k}]({BASE}/blob/{v}/docs/eligibility.md)"

    def names(keys):
        return ", ".join(name(k) for k in sorted(keys)) or "None"

    out = [
        "# How the study changed",
        *recent_history(study, now, names, c, link),
        "## The change from age trends to mortality",
        f"[{v}]({BASE}/tree/{v}) required an age trend, then judged its direction, then tested mortality. In {now} a flat age profile can still predict an earlier death among peers.",
        f"The study grew from {prev['linked']:,} to {obj['current']['linked']:,} examinations linked to mortality. The [study list](surveys.md) describes what each source contributed.",
        "## Comparing editions",
        "Each column describes a separate analysis. A count can increase between releases even though a filter only removes candidates within one release.",
    ]
    t = [f"| Result | {v} | {now} | Difference across editions |", "|---|---:|---:|---:|"]
    for i, prior in enumerate(prev["counts"]):
        val = screen["rounds"][i]
        delta = obj["changes"][i]
        if val - prior != len(delta["added"]) - len(delta["removed"]):
            raise ValueError("Inconsistent edition comparison")
        list_path = "inventory/individual" if i == 0 else f"r{i}/kept"
        t.append(f"| {link(list_path, FILTERS[i])} | {prior:,} | {val:,} | {val - prior:+,} |")
    added_entries = obj["changes"][0]["added"]
    assessed = [c["raw"][k] for k in added_entries if not c["raw"][k].get("backfill")]
    decisions = Counter(d["decision"] for r in assessed for d in r["choices"])
    if any(len(r["choices"]) != 1 for r in assessed):
        raise ValueError("Explain splits in this edition’s additions")
    retained = {
        r["choices"][0]["metric"] for r in assessed if r["choices"][0]["decision"] == "retain"
    }
    entrants = retained & set(obj["changes"][1]["added"])
    variants = retained - entrants
    finalists = set().union(*obj["current"]["finalists"].values())
    chosen = set().union(*(obj["current"][s]["ids"] for s in SIDES))
    out.extend(
        [
            "\n".join(t),
            f"Of the {link('inventory/edition', f'{len(added_entries):,} names added since {v}')}, "
            f"{len(added_entries) - len(assessed):,} refer to existing decisions. We assessed "
            f"{link('inventory/edition?from=screened', f'{len(assessed):,} candidates')} at Step 2, "
            f"merged {decisions['alias']} with existing quantities and excluded {decisions['rating']} ratings. "
            f"Of the remaining entries, {len(entrants)} introduced distinct measurements and {len(variants)} described methods for quantities already in the study. Rechecks of older names also changed the list.",
            f"**New entries in the final pool.** {names(entrants & finalists)}. "
            f"**New entries in the equations.** {names(entrants & chosen)}.",
            f"In {older['edition']}, {older_access:,} measurements passed the access filter. In {v} the figure was {passed_access:,}. "
            f"That difference of {passed_access - older_access:,} compares editions. Within {v}, Step 6 removed {before_access - passed_access:,} of {before_access:,} readings.",
            "[What changed at the access check](access-changes.md) · [What we did with the 67 unresolved names](rechecks.md) · [Which methods now count once](methods.md)",
            f"## Filtering within {now}",
            f"The inventory contains {screen['raw']:,} individual entries and {screen['family_rows']} additional families. Step 2 changed what we counted. It produced {study.survivors[1]:,} distinct readings after splits, combinations and exclusions. The next table starts with those readings. From Step 9 onward a reading leaves the combined count only when neither sex qualifies.",
        ]
    )
    rows = ["| Step | Entering | Removed here | Remaining |", "|---|---:|---:|---:|"]
    for i in range(2, len(FILTERS)):
        x, y = study.survivors[i - 1 : i + 1]
        rows.append(
            f"| {link('r' + str(i), str(i + 1) + '. ' + FILTERS[i])} | {x:,} | {link('r' + str(i) + '/lost', format(x - y, ','))} | {link('r' + str(i) + '/kept', format(y, ','))} |"
        )
    out += ["\n".join(rows), "## Which measurements qualified?"]
    t = ["| Edition and rule | Men | Women | Either | Both |", "|---|---:|---:|---:|---:|"]
    for edition, stages, labels in [
        (
            v,
            prev["sex"],
            ["Age and follow-up evidence", "Age trend", "Unfavorable age trend", "Mortality"],
        ),
        (
            now,
            list(study.sex_counts.values()),
            ["Linked records", "Mortality", "Medical consistency"],
        ),
    ]:
        for r, label in zip(stages, labels, strict=True):
            t.append(
                f"| {edition} · {label} | {r['men']} | {r['women']} | {r['either']} | {r['both']} |"
            )
    out.append("\n".join(t))
    out.append(
        "For the next lists we followed methods to their new identity first. A retired label alone does not imply loss of a measurement. A change in the protocol used to represent the same quantity can still change its estimate."
    )
    for side in SIDES:
        a = set(prev["finalists"][side])
        b = set(obj["current"]["finalists"][side])
        old = current_identities(a, c["retired"])
        out.extend(
            [
                "### " + side.title(),
                f"**New to the final pool.** {names(b - old)}.",
                f"**Left the final pool.** {names(old - b)}.",
                f"**Previous definitions combined or corrected.** {names(a & c['retired'].keys())}.",
            ]
        )
    out.extend(
        [
            "## The measurements behind each equation",
            "Each row gives the smallest number of readings we found that retained the stated fraction of the full model’s gain over chance in development. The last column counts the readings in the full panel. We used the 95% choice for publication.",
        ]
    )
    budget = ["| Edition | Sex | 90% | 95% | 99% | Full |", "|---|---|---:|---:|---:|---:|"]
    coverage = [
        "| Edition | Sex | Inputs | Internal test | Complete | Complete · deaths | Complete · pairs | C when complete (95% CI) |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    by_panel = []
    for label, edition in ((v, prev), (now, obj["current"])):
        for side in SIDES:
            run = edition[side]
            size = run["training"]
            budget.append(
                f"| {label} | {side.title()} | {size['90']} | {size['95']} | {size['99']} | {len(run['whole'])} |"
            )
            q = run["audit"]["measured"]
            total = run["audit"]["all"]["n"]
            coverage.append(
                f"| {label} | {side.title()} | {len(run['fields'])} | {total:,} | {q['n']:,} | {q['deaths']:,} | {q['pairs']:,} | {interval(q['c'], n=4)} |"
            )

    def field_names(fields):
        return ", ".join(FIELDS[k][0] for k in sorted(fields)) or "none"

    for side in SIDES:
        a, b = set(prev[side]["fields"]), set(obj["current"][side]["fields"])
        by_panel.append(
            f"### {side.title()}’s inputs\n\n- Both equations — {field_names(a & b)}.\n- {v} alone — {field_names(a - b)}.\n- {now} alone — {field_names(b - a)}."
        )
    out.extend(
        [
            "\n".join(budget),
            *by_panel,
            "### How many people had every reading?",
            "\n".join(coverage),
            "The group with a complete set of readings changes with the equation. These C-indices describe separate samples. A dash means there were no comparable pairs.",
        ]
    )
    out += [
        "## The equations on the same people",
        f"We recalculated the predictions from {v} on its own records. The comparisons below use the overlap with {now}. We kept the same age, sex, follow-up, survey wave and weights. Each equation can estimate missing terms in these research comparisons. The calculator requires all inputs.",
        paired_rows(obj["baseline"], v, now),
        "A positive difference favors the current equation. The intervals account for sharing the same people and pairs. They condition on the fitted equations. These samples had already been used to assess earlier designs.",
        "## What happens if we leave something out?",
        f"We reran the filters and selection separately by sex. One analysis removed every cohort recruited through the clinical settings marked in [the study list](surveys.md). Another removed all support credited to documents {SOURCE_SPAN}. It retained the two updated editions and the expanded inventory. A test with a second possible source may also disappear in that exercise. This is a stress test of the recorded citations.",
        "The access revision was an earlier development run with the old statistical design. It includes changes needed to process the revised measurements. It does not isolate the effect of a single decision.",
    ]
    t = [
        "| Analysis | Finalists in either sex | Men · inputs | C | Women · inputs | C |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    labels = {
        "baseline": v,
        "access": "Access revision · earlier design",
        "community": "Without clinical cohorts",
        "documents": f"Without support from documents {SOURCE_SPAN}",
        "current": now,
    }
    for key, caption_ in labels.items():
        r = obj[key]
        line = f"| {caption_} | {r['sex'][-1]['either']} |"
        for side in SIDES:
            line += f" {len(r[side]['fields'])} | {interval(r[side]['audit']['all']['c'], n=4)} |"
        t.append(line)
    out += [
        "\n".join(t),
        "Each estimate above uses its own internal test sample, which can change with eligibility. The next comparisons use only matched records.",
    ]
    for key in ("community", "documents", "access"):
        r = obj[key]
        out.extend(["### " + labels[key], paired_rows(r, "Alternative", now)])
        for side in SIDES:
            a, b = r[side], obj["current"][side]
            extra = set(b["fields"]) - set(a["fields"])
            absent = set(a["fields"]) - set(b["fields"])
            previous_pool = current_identities(r["finalists"][side], c["retired"])
            added = set(obj["current"]["finalists"][side]) - previous_pool
            lost = previous_pool - set(obj["current"]["finalists"][side])

            def labels_for(s):
                return ", ".join(FIELDS[k][0] for k in sorted(s)) or "none"

            out.extend(
                [
                    f"**{side.title()}** · Inputs exclusive to {now} — {labels_for(extra)}. Inputs exclusive to this alternative — {labels_for(absent)}.",
                    f"Finalists only in {now} after matching methods — {names(added)}. Finalists only in the alternative — {names(lost)}.",
                ]
            )
    out += [
        "## The same fictional people in each analysis",
        "We kept one [set of example measurements](../examples/synthetic.json) per sex, then used the inputs each equation calls for. Each equation has its own reference scale. A change here reflects both the weights and the conversion to years.",
    ]
    ages = ["| Equation | Man · years | Woman · years |", "|---|---:|---:|"]
    for k, label in labels.items():
        r = obj[k]
        ages.append(
            f"| {label} | {r['men']['example']['years']:.2f} | {r['women']['example']['years']:.2f} |"
        )
    out += [
        "\n".join(ages),
        "[Testing the equations](performance.md) · [Reference years](years.md) · [Reproduce these comparisons](reproduce.md)",
    ]
    return "\n\n".join(out)


def paired_rows(record, label, version):
    t = [
        f"| Group and data | People | Deaths | Pairs | {label} | {version} | Difference (95% CI) |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for split, group in (("audit", "internal"), ("later", "later US")):
        for side in SIDES:
            for key, kind in (("all", "estimates allowed"), ("both_measured", "fully measured")):
                q = record["paired"][side][split][key]
                a = q["estimates"]
                t.append(
                    f"| {side.title()} · {group}, {kind} | {q['n']:,} | {q['deaths']:,} | {q['pairs']:,} | {interval(a.get('prior'), n=4)} | {interval(a.get('current'), n=4)} | {interval(q['deltas'].get('current-prior'), 'diff', 4)} |"
                )
    return "\n".join(t)


def examples(study, info):
    out = [
        "# Two fictional people",
        "We used one man and one woman to compare our main equations with the two [alternative fits](sensitivity.md). Each column shows the readings the corresponding equation used. A dash means the equation did not need that measurement.",
    ]
    for s in SIDES:
        records = [
            study.editions[k][s]["example"]["readings"]
            for k in ("current", "community", "documents")
        ]
        all_values = {k: y for r in records for k, y in r.items()}
        if any(x != all_values[k] for row in records for k, x in row.items()):
            raise ValueError("The synthetic examples differ")
        labels = ["Main study", "No patient cohorts", f"Without sources {SOURCE_SPAN}"]
        out.append(f"## {s.title()}")
        t = [
            "| Measurement | Unit | " + " | ".join(labels) + " |",
            "|---|---|" + "---:|" * len(labels),
        ]
        for k in sorted(all_values):
            name, unit, _ = FIELDS[k]
            t.append(
                f"| {name} | {unit} | " + " | ".join([str(x.get(k, "—")) for x in records]) + " |"
            )
        out.append("\n".join(t))
        out.append(f"[Calculate the {s}’s score and age]({s}.md)")
    return "\n\n".join(out)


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
    full = study.editions["current"]
    entered = set(full["with_linkage"]) & retained
    finalists = retained & set().union(*full["finalists"].values())
    out.extend(
        [
            "## Discoveries from the wider source search",
            f"The wider search turned up {len(leads)} leads. We added {len(added)} inventory entries. "
            f"Another {len(leads - added)} already had names in the inventory. "
            f"Step 2 left {len(retained)} distinct quantities after merging {len(aliases)} "
            f"{'alias' if len(aliases) == 1 else 'aliases'}. Only the frozen documents could support an adult use at Step 7.",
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
