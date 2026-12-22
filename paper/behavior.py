"""The previous exposure rule, its exceptions and their actual later decisions."""

from collections import Counter

from .metadata import BASE
from .steps import FILTERS, STEPS
from .study import SIDES


def comparison_rows(study):
    for split, series in (("audit", "Internal"), ("later", "Later US surveys")):
        for group, suffix in (("all", "estimates allowed"), ("both_measured", "fully measured")):
            for side in SIDES:
                r = study.revision[side][split][group]
                a = r["estimates"]
                if not a:
                    continue
                v = r["deltas"]["current-prior"]
                yield (
                    f"| {side.title()} | {series}, {suffix} | {r['n']:,} | {r['deaths']:,} | {r['pairs']:,} | "
                    f"{a['prior']['c']:.4f} | {a['current']['c']:.4f} | "
                    f"{v['diff']:+.4f} ({v['lo']:+.4f} to {v['hi']:+.4f}) |"
                )


def report(study, c, link):
    previous = study.behavior
    baseline = previous["edition"]
    d = c["metrics"]
    before = previous["prior_stops"]
    ids = study.exposures
    excluded = Counter(d[k]["exit"] for k in ids)
    extra = previous["reconsidered_outside_exposures"]
    merged = {int(k): v for k, v in previous["aliases"].items()}
    restored = sorted(set(extra) - merged.keys())
    new = previous["now_behavior"]
    old_count = previous["counts"][3]
    retained = len(ids) - excluded[3]

    def test(k, label=None):
        return link(f"test/{k}", label or d[k]["name"].replace("|", "&#124;"))

    def where(k, side):
        m = d[k]
        step = m["exit"]
        if step is not None and step < 8:
            return f"{step + 1} · {FILTERS[step]}"
        r = m[side]
        i = r["exit"]
        if i in range(8, 12):
            return f"{i + 1} · {r['reason']}"
        return "Selected" if i is None else "Passed · full panel"

    def decisions(keys):
        table = ["| Reading | Men | Women |", "|---|---|---|"]
        for k in sorted(keys, key=lambda i: d[i]["name"].casefold()):
            table.append(f"| {test(k)} | {where(k, 'men')} | {where(k, 'women')} |")
        return "\n".join(table)

    def both(base):
        return " / ".join(f"{base[v]:,}" for v in (*SIDES, "either"))

    def aged(i):
        return study.screening["summary"] if i == 11 else study.phases["summary"][f"r{i}"]

    stages = ["| Step | Earlier | Revised |", "|---|---:|---:|"]
    for i, name in enumerate(FILTERS):
        a = f"{previous['counts'][i]:,}" if i < 8 else both(previous["sex"][i - 8])
        b = f"{study.survivors[i]:,}" if i < 8 else both(aged(i))
        stages.append(f"| [{i + 1}. {name}]({STEPS[i][1]}.md) | {a} | **{b}** |")

    groups = {
        "biomonitoring": "Biomonitoring",
        "chemical": "Chemical measurements",
        "environment": "Environmental monitors",
        "prior_exposure": "Other exposure records",
    }
    tables = [
        "| Previous classification | Rechecked | Kept at Step 4 | Excluded at Step 4 |",
        "|---|---:|---:|---:|",
    ]
    for group, label in groups.items():
        items = before[group]
        out = sum(d[k]["exit"] == 3 for k in items)
        tables.append(f"| {label} | {len(items)} | {len(items) - out} | {out} |")
    tables.append(f"| **Total** | **{len(ids)}** | **{retained}** | **{excluded[3]}** |")
    downstream = ["| Step where the measurement dropped out | Count |", "|---|---:|"]
    for i in range(3, 12):
        downstream.append(f"| {i + 1}. {FILTERS[i]} | {excluded[i]} |")
    downstream.append(f"| **Passed Step 12 in at least one sex** | **{excluded[None]}** |")

    budgets = [
        "| Group | Previous readings | Previous gain kept | Revised search at that size | New readings | Revised gain kept |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for side in SIDES:
        old = previous["development"][side]
        path = study[side]["path"]
        earlier, revised = old["budget"], path["chosen_budget"]
        curve = path["curve"]
        budgets.append(
            f"| {side.title()} | {earlier} | {old['retained']:.1%} | "
            f"{curve[earlier - 1]['retained']:.1%} | {revised} | {curve[revised - 1]['retained']:.1%} |"
        )

    lines = [
        "# Fluoride in water and fluoride in urine",
        f"In [{baseline}]({BASE}/tree/{baseline}) we excluded both {test(804, 'water fluoride')} and {test(1530, 'urinary fluoride')} as exposures. Only the urine sample measures something in the person. We reopened the {link('r3/exposure', f'{len(ids)} exposure decisions')} and followed each human measurement through the remaining filters.",
        "\n".join(tables),
        f"The {excluded[3]} exclusions cover water samples, readings of light and air pollution, neighborhood characteristics and time spent around smoke. We kept concentrations in human specimens, even when the lab used them to estimate exposure.",
        "## How far the measurements got",
        "\n".join(downstream),
        "From Step 9 we count a measurement as lost only once it has failed in both sexes. Open any name below for its source, protocol and decision.",
        decisions([k for k in ids if d[k]["exit"] is None or d[k]["exit"] >= 8]),
        f"{test(1517, 'Serum cotinine')} fell with age. Keeping it would have treated higher nicotine exposure as a favorable youthful trait. {test(2145, 'Blood mercury')} illustrates a different problem. In men the mortality association ran in the opposite direction to our prediction.",
        f"{test(1512, 'Blood lead')} and {test(2125, 'blood cadmium')} passed the mortality screen in both sexes. The women’s equation includes cadmium. [Smoking can raise blood cadmium](https://pubmed.ncbi.nlm.nih.gov/24002489/). We matched on age and survey within sex, leaving smoking, occupation and birth cohort as possible explanations for part of the signal.",
        "## What else changed",
        f"Outside those {len(ids)} decisions we rechecked {len(extra)} more entries. We restored {len(restored) - 2} internal readings, {test(6510, 'the count of filled teeth')} and {test(6547, 'a watch estimate of six-minute walking distance')}. We merged {link('entry/2362', 'a second name for spot urine sodium')} with {test(1436, 'the same concentration')} in Step 2.",
        f"The old list combined different walking protocols. We separated {test(7197, 'pace on everyday walks')} from {test(64, 'speed on a timed 20-foot course')} and {test(7198, 'preferred speed on a treadmill')}. The first stops at Step 4. The treadmill protocol lacks a qualifying review. Its [young reference group]({previous['retired_reference']['source']}) no longer supplies young ages for the overground walk. The latter now stops at Step 9.",
        f"We also moved {len(new)} measurements of pace, power or cadence to Step 4. A speed chosen while cycling at a prescribed load, for example, cannot tell us the fastest speed someone can sustain. All changes are shown below.",
        decisions([*new, *previous["first_decisions"], 64, 39, 911]),
        "<details>\n<summary>All additional readings restored outside the exposure list</summary>\n\n"
        + decisions(restored)
        + "\n\n</details>",
        "## Counts before and after",
        "Step 1 counts names. New labels point back to their readings. Step 2 counts distinct measurements. From Step 9 the columns show men / women / either.",
        "\n".join(stages),
        f"Step 4 started from {old_count:,} previously retained measurements. Restoring {retained} internal exposure readings and {len(restored)} others, moving {len(new)} behaviors out and admitting the separate treadmill test gives **{study.survivors[3]:,}**. The new ordinary walking entry stops at Step 4. The duplicate sodium reading no longer has a separate decision.",
        "## Why the equations need more readings",
        f"We repeated the search at each size. The goal was to retain 95% of the full panel’s improvement over chance. Both the full panel and the combinations available at a given size changed. Compare the [earlier search]({BASE}/blob/{baseline}/docs/full-results.md) with [the new one](panel.md).",
        "\n".join(budgets),
        "At the old sizes, both revised panels fell short of 95% during development. The search could choose different tests at the same size. We then checked how the revised equations compared with the originals on the same people.",
        "## The equations on the same people",
        "We refitted both equations. Within each row both versions rank exactly the same comparable pairs. Each difference is revised minus earlier. The women’s full equations never had every reading observed together. People in the internal and later tests had already contributed to earlier research.",
        "\n".join(
            [
                "| Group | Test | People | Deaths | Pairs | Earlier C | Revised C | Difference (95% CI) |",
                "|---|---|---:|---:|---:|---:|---:|---:|",
                *comparison_rows(study),
            ]
        ),
        "Every interval for the change includes zero. We can’t attribute a change to one test. The available predictors, the estimates of missing readings and the selected combinations all changed.",
        "[Back to Step 4](behavior.md) · [Check the current test results](performance.md) · [Earlier changes in screening order](screen-history.md)",
    ]
    return "\n\n".join(lines)
