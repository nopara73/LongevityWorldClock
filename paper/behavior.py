"""Reconcile the preceding release with the current inventory and decisions."""

from collections import Counter

from lwc.inputs import FIELDS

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
    rec = study.changes["behavior"]
    data = c["metrics"]

    def t(k, label=None):
        return link(f"test/{k}", label or data[k]["name"].replace("|", "&#124;"))

    sample = (
        (47, "Strokes per lap describe how a person swam the lap."),
        (6510, "A filling records a prior treatment. A filling can replace another filling."),
        (
            6547,
            "The watch predicts a test result from ordinary activity. It never observes an assigned walk.",
        ),
        (
            6883,
            "An absence records time off work. The same illness can lead to different attendance decisions.",
        ),
        (6953, "The count records procedures received."),
        (7132, "Compares the most and least active periods of the day."),
        (7133, "Measures how closely activity schedules repeat from day to day."),
        (7134, "Counts changes in activity across intervals."),
        (
            7198,
            "The participant selected a comfortable treadmill speed. The recorded number was that choice.",
        ),
    )
    if sorted(k for k, _ in sample) != sorted(rec["activity"]):
        raise ValueError("Step 4 activity decisions changed")
    loss = [
        "| Excluded | What the number records |",
        "|---|---|",
        *(f"| {t(k)} | {note} |" for k, note in sample),
    ]
    kept = ", ".join(t(k) for k in rec["borderline"])
    original = study.behavior["edition"]
    return "\n\n".join(
        [
            "# What enters the body and what changes in response",
            f"A nonsmoker exposed to tobacco smoke may have measurable {t(1517, 'cotinine')}. Counting only deliberate acts would leave that result in. We now exclude measures of dose, even when the person had no say in the exposure.",
            f"In [{original}]({BASE}/tree/{original}) we kept measures taken inside the body. {t(2125, 'Blood cadmium')} even entered the women’s equation. We now exclude it alongside {t(1512, 'blood lead')}, {t(2376, 'PCB-153')} and {t(2377, 'its lipid-adjusted concentration')}. Time in the body and the choice of specimen do not decide the question.",
            f"We made {link('step-4/exposure', str(len(rec['dose'])) + ' new exclusions for dose and exposure')} in the individual list. Another {len(rec['dose_archived'])} distinct measurements now sit in {link('inventory/grouped', 'groups')} with the same decision. Each is searchable by name.",
            f"We excluded {t(804, 'fluoride in water')} and {t(1530, 'fluoride in urine')}. One concerns the water, the other exposure. We kept {t(81, 'lung function')}, {t(7, 'blood pressure')} and {t(117, 'cystatin C')} through Step 4. Many behaviors can affect those results.",
            "## Nine changes to activity and treatment records",
            "\n".join(loss),
            f"We kept {t(6472, 'the measured six-minute walk')} and {t(64, 'a timed 20-foot walk at usual pace')}. The examiner sets the task and records what the person completes. Neither the distance nor the time is equivalent to a freely chosen treadmill setting. A {t(39, '12-minute Cooper test')} specifically asks for maximum distance.",
            "## Five close calls we kept",
            kept + ".",
            "The sleep calculations summarize observed sleep timing. The running measurements describe movement during an effort. A person’s schedule and choice of speed can affect them. These are judgment calls, and passing Step 4 still leaves the other filters to clear.",
            f"{link('step-4', 'All Step 4 decisions')} · [Changes to the clock](screen-history.md)",
        ]
    )


def history(study, c, link):
    prev = study.behavior
    dif = study.changes
    m = c["metrics"]
    n = study.screen
    prior = prev["edition"]

    def test(k, label=None):
        return link(f"test/{k}", label or m[k]["name"].replace("|", "&#124;"))

    def count(i):
        now = study.phases["summary"][f"r{i}"] if i < 11 else study.screening["summary"]
        return " | ".join(f"{prev['sex'][i - 8][s]} → {now[s]}" for s in (*SIDES, "either"))

    def names(ids):
        return ", ".join(test(k) for k in sorted(ids)) or "None"

    def before_after(a, b):
        return f"{a:,} → **{b:,}**"

    early = ["| Step | Earlier | Now | Change |", "|---|---:|---:|---:|"]
    early.extend(
        f"| [{i + 1}. {FILTERS[i]}]({STEPS[i][1]}.md) | {a:,} | {b:,} | {b - a:+,} |"
        for i, (a, b) in enumerate(zip(prev["counts"], n["rounds"], strict=True))
    )
    later = [
        "| Step | Men | Women | Either |",
        "|---|---:|---:|---:|",
        *(f"| [{i + 1}. {FILTERS[i]}]({STEPS[i][1]}.md) | {count(i)} |" for i in range(8, 12)),
    ]
    behavior = dif["behavior"]
    restored = dif["access"]["returned"]
    lost = dif["access"]["lost"]
    dose = behavior["dose"]
    moved = n["grouped_names"]
    remaining = n["rounds"]
    activity = behavior["activity"]
    changes = dif["change"]
    reviews = set(study.new_reviews)
    stopped = set(prev["reviewed"]) - set(n["ids"])
    drops = Counter(m[k]["exit"] for k in stopped)
    add = set(n["ids"]) - set(prev["reviewed"])
    if add != reviews:
        raise ValueError("Additional data checks do not match the previous edition")
    extra = ["| Newly eligible measurement | Men | Women |", "|---|---|---|"]

    def exit_label(k, s):
        v = m[k][s]
        e = v["exit"]
        if e in (8, 9, 10):
            return f"Step {e + 1} · " + v["reason"]
        z = v["mortality"]
        q = "&lt;0.0001" if z["q"] < 0.0001 else f"{z['q']:.4f}"
        return f"{'Step 12' if e == 11 else 'Passed'} · C {z['c']:.3f}, q {q}"

    for k in sorted(add, key=lambda x: m[x]["name"].casefold()):
        extra.append(f"| {test(k)} | {exit_label(k, 'men')} | {exit_label(k, 'women')} |")
    finalists = []
    sizes = [
        "| Panel | Passed individually | Terms tried together | Readings chosen | Development gain retained |",
        "|---|---:|---:|---:|---:|",
    ]
    for side in SIDES:
        before = set(prev["finalists"][side])
        now = {k for k, r in m.items() if side in r and r[side]["exit"] not in range(8, 12)}
        p = prev["development"][side]
        cur = study[side]["path"]
        budget = cur["chosen_budget"]
        sizes.append(
            f"| {side.title()} | {len(before)} → {len(now)} | {len(p['joint'])} → {len(cur['panels']['full']['ids'])} | {p['budget']} → {budget} | {p['retained']:.1%} → {cur['curve'][budget - 1]['retained']:.1%} |"
        )
        oldfields = set(p["fields"])
        fields = set(cur["panels"]["small"]["fields"])

        def inputs(f):
            return ", ".join(FIELDS[key][0] for key in sorted(f)) or "None"

        finalists.extend(
            [
                f"### {side.title()}",
                f"**New finalists** · {names(now - before)}",
                f"**Lost finalists** · {names(before - now)}",
                f"**Added to the equation** · {inputs(fields - oldfields)}",
                f"**Removed from the equation** · {inputs(oldfields - fields)}",
            ]
        )
    stats = [
        "| Population | Test | People | Deaths | Pairs | Previous C | Revised C | Change (95% interval) |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
        *comparison_rows(study),
    ]
    hearing = [row for row in dif["hearing"] if row["metric"] == 6623]
    a, b = hearing
    loss4 = len(behavior["activity"]) + len(dose)
    early4 = len(behavior["prior"]) + len(dif["corrections"]["doppler"]["metrics"])
    if early4 - loss4 != remaining[3]:
        raise ValueError("Step 4 totals do not add up")
    return "\n\n".join(
        [
            "# What changed in the clock",
            f"We compared this edition with [{prior}]({BASE}/tree/{prior}). We changed how we count large families, which measurements qualify and how we check what a test costs. We then repeated the search and fitted both equations from the beginning.",
            "\n".join(early),
            "## Where the numbers changed",
            f"**Inventory.** We moved {moved:,} labels covering {n['grouped_metrics']:,} distinct measurements into {n['groups_with_archive']} groups. We also added {n['raw'] + moved - prev['counts'][0]} names. The number of family entries changed ({before_after(dif['original']['families'], n['family_rows'])}). You can still {link('inventory/grouped', 'find the original names and decisions')}. Family sizes never enter the count of individually screened measurements.",
            f"**Pressure readings.** The previous labels mixed a [supine Doppler exam](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LEXABPI.htm) with a [seated arm-cuff exam](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/BPX.htm). We separated the Doppler readings ({test(7199, 'first')}, {test(7200, 'second')}, {test(7201, 'average')}) from the seated readings ({test(528, 'first')}, {test(529, 'second')}, {test(7, 'average')}). Only the seated readings met the access rule. We use the average in place of individual trials in the joint model.",
            f"**Activity and exposure.** Applying the old rule to the revised list would leave {early4:,} after Step 4. We removed {len(activity)} measures of activity or treatment history and {len(dose)} exposure readings. [What changed and why](behavior-review.md)",
            f"**Ability to change.** Among the {remaining[3]:,} remaining, {len(changes['lost'])} previous passes now fail at the lipoprotein(a) threshold. We also restored {test(510, 'an aortic diameter')} because it changed in a [weight-loss study](https://pubmed.ncbi.nlm.nih.gov/36203934/). Its imaging protocol still fails at Step 6.",
            f"**Hearing.** Could clearing earwax make unaided hearing an ordinary target? Among people with {test(6623, 'a right-ear average')} above 25 dB HL in the previous development sample, examiners recorded impacted wax in {a['impacted']} of {a['elevated']} men and {b['impacted']} of {b['elevated']} women. Those unweighted counts [use the same ear](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/AUX_G.htm). They cannot tell us whether treatment would restore hearing in the others. We judged the exception too narrow.",
            f"**Practical access.** Of the {prev['counts'][5]} former passes, {prev['counts'][5] - remaining[5] + len(restored) - len(lost)} stopped before this step. Among those reconsidered here, {len(lost)} lost eligibility and {len(restored)} gained it. [Prices, fees and alternative budgets](costs.md)",
            f"**Evidence.** {len(stopped)} former candidates stopped before the data search ({', '.join(f'{v} at Step {i + 1}' for i, v in sorted(drops.items()))}). We checked {link('step-9/new', str(len(add)) + ' additional candidates')} for data. We also distinguished reviews of a spot urine concentration from daily excretion, and single voids from 24-hour urine volume. [Assays and protocols](assays.md)",
            "\n".join(later),
            "The same test can clear the screen in just one sex. “Either” counts it once.",
            "<details>\n<summary>Each additional candidate checked for data</summary>\n\n"
            + "\n".join(extra)
            + "\n\n</details>",
            "## Finalists and formula inputs",
            "\n".join(sizes),
            *finalists,
            "## The equations on the same people",
            "We applied each frozen model to the same test records. In the first comparison each model could estimate missing readings from its own auxiliary tests. The second requires all inputs for both equations. It was possible only for men in the internal test.",
            "\n".join(stats),
            "The estimates favor the prior equations, but every interval for the difference includes zero. These are comparisons of the entire revision. They cannot isolate the contribution of cadmium or any other single change. We had seen earlier results in both groups before revising the study.",
            f"[Previous filter order]({BASE}/blob/{prior}/docs/screen-history.md) · [All mortality comparisons](eligibility.md) · [How to reproduce the comparison](reproduce.md#compare-two-editions)",
        ]
    )
