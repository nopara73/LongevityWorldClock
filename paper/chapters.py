"""The investigation after screening. Every number comes from the fitted panels."""

from . import exclusions
from .curve_checks import bands_table, performance, settings_table
from .metadata import reader
from .steps import NUMBER, SCREEN_STEPS, STEPS, TITLES, VIEWS
from .study import SIDES, interval


def repeat_example(rows):
    rdw = rows[106]
    fit = rdw["pooled"]

    def gain(k, digits=1):
        return f"{rows[k]['pooled']['reduction']:.{digits}%}"

    return f"""# {TITLES["repeatability"]}

If your health hasn’t changed, your biological age shouldn’t either.

A single measurement mixes two things. People differ from one another, and the same person can get different results on different days. We wanted to know whether a reading tells us something about you that we can still detect on a second visit.

**Does your first result predict your next one better than the population median does?**

Take red cell distribution width (RDW), for example.

In NHANES III, {rdw["reference_n"]:,} people had their RDW measured. The median was {rdw["median"]:.2f}%.

Of those {rdw["reference_n"]:,} people, **{fit["n"]:,} had their RDW measured again** between {rdw["minimum_days"]} and {rdw["maximum_days"]} days later.

We tried predicting the second result for each of these {fit["n"]:,} people in two ways.

| Prediction | Average error |
|---|---:|
| Everyone gets {rdw["median"]:.2f}%, the population median | {fit["population_mae"]:.3f} percentage points |
| Everyone gets their own previous result | {fit["personal_mae"]:.3f} percentage points |

Knowing someone’s previous result reduced our prediction error by **{gain(106)}**.

## How do we know the improvement is real?

For each person, we checked which prediction came closer and by how much. We then tested whether the first reading reduced the average error. We pooled men and women and corrected for the number of biomarkers we tested.

A small improvement can still tell us something about you. For resting heart rate, for instance, knowing the previous reading reduced the average error from {rows[9]["pooled"]["population_mae"]:.1f} to {rows[9]["pooled"]["personal_mae"]:.1f} beats per minute. That was enough to distinguish the improvement from chance.

Here’s how some familiar biomarkers performed.

| Biomarker | Reduction in prediction error |
|---|---:|
| Combined grip strength | {gain(7074)} |
| Grip strength | {gain(53)} |
| Red cell distribution width | {gain(106)} |
| Fasting plasma glucose | {gain(85)} |
| Random blood glucose | {gain(958)} |
| HDL cholesterol | {gain(94, 2)} |
| Urine albumin-to-creatinine ratio | {gain(118, 2)} |
| C-reactive protein | {gain(1125)} |
| Resting heart rate | {gain(9)} |"""


def selection_chapters(result, site, source_count):
    """Generate the data and recommendation chapters from the active screen."""
    m, w, n = result["steps"]["14"]["count"]
    a, b, total = result["steps"]["12"]["count"]
    decisions = "../research/selection/decisions.md"
    cases = [r["first"] for r in result["comparisons"]]
    combined = [r for r in cases if "parts" in r]
    extra = sum(r["verdict"] != r["whole"]["verdict"] for r in combined)
    direction = f"""# {TITLES["direction"]}

If your lungs lose capacity, your score shouldn’t improve.

Take [FEV₁/FVC]({site}#m83). It measures how much of a full forced breath you can blow out in the first second. Suppose you still blow out 3 litres in that second, but the total falls from 4.5 to 4 litres. The ratio rises from 67% to 75%. Both the men’s and women’s curves give you a better score.

That’s why **we check the combination and each of its inputs**.

We compare every improvement on the curve with the [{source_count} sources](../research/selection/sources.md). Direct advice against the change rules it out. A proposed healthy range or a personal preference needs a second finding against the same change, such as crossing a risk boundary. A flat score gives no incentive either way.

For each participant, we hold the other inputs fixed and vary one across its measured range. If the score can improve anywhere by going against those recommendations or losing capacity, we exclude the combination for that sex. We only count improvements inside the measured range of the combination.

We checked [all {len(combined)} sex-specific combinations]({site}#step-14/combined). The input check alone ruled out [another {extra} curves]({site}#step-14/inputs). These are possible changes. We didn’t observe people making them.

**[{n} biomarkers]({site}#step-14/kept) remain**, {m} for men and {w} for women.

[Each input and its result]({decisions}#one-input-at-a-time) · [All conflicts]({decisions}#step-14-conflicts) · [How we interpret recommendations](../research/selection/methods.md)

## Painful losses

- **[Pulse pressure]({site}#m7414)** fell out for both sexes. At a systolic pressure of 135 mmHg, raising diastolic pressure from 80 to 85 mmHg narrowed the gap and improved the score.
- **[Waist-to-hip ratio]({site}#m32)** fell out for women. With hips at 100 cm, increasing the waist from 70 to 75 cm improved the score. The men’s result fell out at Step 13.
- **[Triglyceride-to-HDL ratio]({site}#m7080)** fell out for women. Raising HDL above 100 mg/dL could improve the score even where the recommendations caution against going higher.
- **[Calculated LDL cholesterol]({site}#m93)** fell out for both sexes. All three formulas could give a better score for raising LDL against direct advice.
- **[Resting heart rate]({site}#m9)** fell out for women. The two readings disagreed about applying a low-pulse example without knowing heart rate variability. We used the first reading as planned.
- **[Albumin-adjusted calcium]({site}#m7235)** fell out for both sexes. With calcium held fixed, raising albumin beyond the upper reference limit could improve the score.

[Next → Eliminate biomarkers that undermine clock repeatability](finalists.md)
"""
    rows = {r["metric"]: r for r in result["tests"]["rows"]}
    rdw, hands = rows[106], rows[7074]
    retest = f"""# {SCREEN_STEPS[11][0]}

If your health hasn’t changed, your biological age shouldn’t either.

How much does a measurement change when you take it again? To find out, we need people who took the same test twice, on different days.

For [red cell distribution width]({site}#m106), {rdw["n"]:,} people in NHANES III had two blood counts. Of those, {rdw["early"]} returned within 16 days and {rdw["late"]} returned after 17–48 days. We use both groups together and check the two intervals separately.

### What if the biomarker is a calculation?

[Combined grip strength]({site}#m7074) adds the best effort of each hand. We need repeat measurements of both hands to check how much each hand and their sum changed. Two studies supplied {hands["n"]} such pairs, all 3–14 days apart.

At this step we ask whether comparable retests exist for the biomarker and every input. At [Step 20](stability.md) we use the changes between visits to find weights that keep the mortality score steady.

**[{total} biomarkers]({site}#step-12/kept) remain**, {a} for men and {b} for women. [All retest counts and gaps]({decisions}#step-12-retests) · [Timing and sources](../research/selection/methods.md#repeatability)

## Painful losses

- **[ApoB]({site}#m98), [magnesium]({site}#m133) and [testosterone]({site}#m138)** lacked a matching second blood test. We can’t tell from that how stable they are.
- **[Neutrophil count]({site}#m974)** was missing from the repeat automated blood count. Selected manual smears couldn’t reproduce the original test.
- **[Heart rate variability]({site}#m13)** needs a second five-minute recording of the intervals between beats. A second pulse reading won’t do.
- **[Five rapid chair rises]({site}#m911)** require standing up as fast as possible. The repeat exam allowed the person’s usual pace. We also lacked retests for the [six-minute walk]({site}#m6472) and [fast walking speed]({site}#m6860).
- **[Memory]({site}#m867) and [verbal fluency]({site}#m866)** lacked a second comparable assessment.
- **[Two-hour glucose]({site}#m966)** needs a timed sample after a glucose drink. The second file lacked the timing needed to verify that comparison.

[Next → {TITLES["screen"]}](screen.md)
"""
    return {"docs/direction.md": direction, "docs/repeatability.md": retest}


def repeatability(info, study):
    """Apply the pooled repeat-visit test to both lists before fitting."""
    counts, rows = study.repeat_counts, study.retest
    extra = {r["metric"]: r for r in study.repeats["auxiliary"]}
    url = reader(info, VIEWS["repeatability"])

    def gain(k, digits=1):
        return f"{rows[k]['pooled']['reduction']:.{digits}%}"

    def link(path, name):
        return f"[{name}]({reader(info, path)})"

    losses = exclusions.markdown(exclusions.repeatability_losses(rows), link)
    index_sexes = [side for side in SIDES if 7077 in study.eligible[side]]
    if not index_sexes:
        raise ValueError("Replace the repeatability example with an eligible combination")
    index_scope = ""
    if len(index_sexes) == 1:
        other = next(s for s in SIDES if s not in index_sexes)
        earlier = study.evidence.rows[7077, SIDES.index(other) + 1]
        failed = "Step 13" if earlier["predicts"] else "Step 12"
        index_scope = (
            f" It remained eligible only for {index_sexes[0]} because it had already fallen out "
            f"for {other} at [{failed}]({reader(info, 'test/7077/' + other)})."
        )
    input_result = (
        f"[{counts['inputs']} combinations failed on an input]({url}/inputs)."
        if counts["inputs"]
        else "Every combination that passed its own test also passed the input check."
    )

    return f"""{repeat_example(rows)}

We had comparable repeat readings for [{counts["tested"]} of {counts["total"]} biomarkers]({url}/tested). The first reading beat the median for {counts["above"]}. The improvement was statistically significant for {counts["nominal"]} before correction and {counts["supported"]} after it.

## What if we combine several measurements?

**The combination and every reading it uses must pass.**

The Fatty Liver Index uses waist circumference, weight, height, fasting triglycerides and a liver enzyme called GGT. Knowing the previous index reduced the error by {gain(7077)}. Each of the five inputs also beat its own median, including fasting triglycerides at {extra[97]["pooled"]["reduction"]:.1%}. The index passed the repeatability test.{index_scope}

We checked [every combination](../studies/variation/decisions-14.md#required-readings), including [{len(extra)} readings]({url}/readings) that appeared only as inputs. {input_result}

[Statistical methods and calculations](../studies/variation/step-14.md#how-the-test-works) · [Does the interval matter?](../studies/variation/step-14.md#does-the-interval-matter)

**[{counts["retain"]} biomarkers]({url}/kept) remain.**

{losses}

We lacked comparable readings for [{counts["untested"]} biomarkers]({url}/untested). Among the rest, [{counts["below"]} were better predicted by the median]({url}/below) and [{counts["insufficient"]} had inconclusive results]({url}/insufficient).

[All {counts["total"]} decisions]({url}/all) · [Breakdown of exclusions](../studies/variation/step-14.md#breakdown-of-exclusions) · [Data and reproduction instructions](../studies/variation/README.md#reproduce-step-14)

We applied the pooled results to each sex’s [Step 13 list](direction.md). That leaves [**{len(study.eligible["men"])} candidates for men**]({url}/kept?sex=men) and [**{len(study.eligible["women"])} for women**]({url}/kept?sex=women).

[Next → {TITLES["model"]}](model.md)
"""


def panel_variation(study):
    notes = []
    for side in SIDES:
        terms = [
            study.names[r["metric"]]
            for r in study[side]["path"]["stability"]
            if r["selected"] and not r["n"]
        ]
        if terms:
            listed = ", ".join(terms)
            notes.append(
                f"{listed} entered the final {side}’s equation. "
                f"None of the five training panels at the same budget included "
                f"{'it' if len(terms) == 1 else 'these terms'}."
            )
    return notes


def joint(info, study):
    files = {}

    def chapter(slug, blocks):
        title = TITLES[slug]
        nxt, url = STEPS[NUMBER[slug]]
        view = VIEWS[slug]
        links = " · ".join(f"[{side.title()}]({reader(info, view + '/' + side)})" for side in SIDES)
        files[f"docs/{slug}.md"] = (
            "\n\n".join(
                [
                    f"# {title}",
                    *blocks,
                    "Explore the evidence · " + links,
                    f"[Next → {nxt}]({url}.md)",
                ]
            )
            + "\n"
        )

    def table(title, rows):
        return "\n".join(
            [
                "| " + title + " |",
                "|---|" + "---:|" * title.count("|"),
                *["| " + " | ".join(str(v) for v in row) + " |" for row in rows],
            ]
        )

    men, women = (study[k] for k in SIDES)
    pools = []
    for side in SIDES:
        p = study[side]["path"]["panels"]["full"]
        pools.append(
            [
                side.title(),
                len(study.eligible[side]),
                len(p["ids"]),
                len(p["fields"]),
                p["complete_train"],
            ]
        )
    chapter(
        "model",
        [
            "How many readings would we need to calculate every biomarker that passed [Step 14](repeatability.md)?",
            "A woman with an 80 cm waist and a height of 160 cm has a waist-to-height ratio of **0.50**. From the same two numbers we can estimate her relative fat mass at **76 − 20 ÷ 0.50 = 36%**.",
            f"Those two indices always put women in the same order. We used the waist-to-height ratio to represent both. That’s why [relative fat mass]({reader(info, 'test/6636/women')}) has no separate term. Waist circumference itself can still tell us something different.",
            "The reverse happens too. To calculate a waist-to-thigh ratio you need two tape measurements.",
            "**We count the numbers you have to supply.** If several calculations use your height, it counts once.",
            table(
                "Sex | Passed Step 14 | Distinct terms | Readings needed | People with all readings in training",
                pools,
            ),
            "Nobody supplied every reading in the full set. If we required complete records, we couldn’t even start comparing panels.",
            "[Follow each measurement into the model](eligibility.md) · [Units and protocols](measurements.md)",
        ],
    )

    fg = women["factors"]
    i, j, k = (fg["ids"].index(x) for x in (53, 29, 28))
    assert not fg["overlap"][i][j]
    hidden = []
    for side in SIDES:
        item = study[side]
        for scheme, label in (
            ("random", "Individual correlations"),
            ("block", "Links between groups"),
        ):
            r = item["hidden"][scheme]
            hidden.append(
                [
                    side.title(),
                    label,
                    r["n"],
                    *(f"{r[method]['mae']:.3f}" for method in ("zero", "psd", "conditional")),
                ]
            )
    grip = next(r for r in men["audit"]["one_test"] if r["metric"] == 53)
    c = grip["performance"]["estimates"]
    chapter(
        "missing",
        [
            "We had grip strength for some women and thigh circumference for others. No woman in the training sample had both readings.",
            f"We had **{fg['overlap'][i][k]:,}** women with both grip strength and upper arm circumference, and **{fg['overlap'][j][k]:,}** with both thigh and upper arm circumference. The arm measurement gave us a link between the groups. Combining all the links, we estimated a correlation of **{fg['completed'][i][j]:.2f}** between grip strength and thigh circumference.",
            "### How close did we get?",
            "We hid correlations we could measure, then tried three ways to recover them. We assumed zero, made the smallest adjustments needed to fit the correlations together, or used links through shared tests. The table gives the average absolute error. Smaller is better.",
            table("Sex | Hidden | Entries | Assume zero | Adjust together | Shared tests", hidden),
            "For a missing test, we estimated a range of plausible readings from the tests that person did have. We averaged the score contributions across that range. On a U-shaped curve, a single average reading can hide risk at both ends.",
            "### What an estimate can borrow",
            f"We hid the men’s grip results. The estimates correlated **{grip['corr']:.2f}** with the measured values. Grip strength ranked **{c['small']['c']:.1%}** of comparable pairs correctly when measured and **{c['hidden']['c']:.1%}** when estimated. The other readings used to estimate grip can carry survival information of their own.",
            "That is why we report results on complete records separately. **The calculator requires every input.**",
            "[How we estimate missing values](fitting.md#fit-two-correlation-matrices-on-each-training-sample)",
        ],
    )
    groups = []
    for side in SIDES:
        f = study[side]["factors"]
        h, r = (f["ids"].index(k) for k in (7, 7414))
        if not any({7, 7414} <= set(group) for group in f["groups"]):
            raise ValueError("Review the blood pressure example against the fitted groups")
        groups.append(
            [
                side.title(),
                len(f["ids"]),
                len(f["groups"]),
                f"{f['age_adjusted'][h][r]:.3f}",
                f"{f['weights'][h]:.3f}",
            ]
        )
    chapter(
        "groups",
        [
            "If we added ten copies of the same blood test, the test shouldn’t become ten times as important.",
            "To spot less obvious copies, we compared readings after allowing for age and differences between studies. Two measurements can look similar simply because both rise with age.",
            "We grouped tests when every pair in the group had a correlation of at least 0.707 in either direction. That amounts to sharing about half their variation or more.",
            "For example, a blood pressure of 120/80 mmHg gives us a systolic pressure of 120 and a pulse pressure of 120 − 80 = 40 mmHg. Both numbers use that same 120. Here’s how closely they tracked one another.",
            table("Sex | Terms | Groups | Systolic vs pulse pressure | Group multiplier", groups),
            "We used multiple factor analysis to reduce the influence of very similar readings. Four identical copies would each get a multiplier of ½. Their squared multipliers would add up to one, just like a single reading.",
            "**We kept all the terms.** The grouping changes how much the model relies on each one. It doesn’t yet save you any measurements.",
            "[How the multipliers work](fitting.md#use-multiple-factor-analysis-to-control-redundancy)",
        ],
    )
    chapter(
        "ranking",
        [
            "We need a single score for each person. We add up the contributions from their measurements. A higher score predicts earlier death.",
            "Step 12 tested each biomarker separately. Now we want to know what each one adds to the others. At 120/80 and 120/70, systolic pressure is identical. Pulse pressure distinguishes the two readings, 40 and 50 mmHg.",
            "### What counts as a correct prediction?",
            "Within each study wave we compared people of the same sex. If one died while the other was still under observation, we knew the order. We gave one point for the correct order, half for a tie and zero for the reverse. The weighted fraction of points earned is the **C-index**. Guessing scores 0.50.",
            "### How we account for chronological age",
            "Suppose age alone gives one person an 80% chance of dying first. If they did, we multiply that comparison’s weight by 0.4. If the other died first, we multiply by 1.6. The expected weights then balance, since **0.80 × 0.4 = 0.20 × 1.6**.",
            "That reasoning depends on how well the age model works. We estimated it in training and [tested what age alone could still predict](sensitivity.md). You never enter your age into the calculator.",
            "### How we fit the curves",
            "Each contribution can fall and then rise. Once it rises, it cannot turn back down. In training, a wrong prediction costs more the further apart the scores are. We also penalize sharp bends, large coefficients and reliance on imprecise estimates. We chose the penalties by testing on different fifths of the training sample.",
            "[Training details](fitting.md) · [Where the comparisons came from](cohorts.md)",
        ],
    )
    rows = []
    for side in SIDES:
        path = study[side]["path"]
        rows.append(
            [
                side.title(),
                f"{path['full_oof']:.5f}",
                *(path["thresholds"][str(k)] for k in (90, 95, 99)),
                f"{path['oof']:.5f}",
                f"{(path['oof'] - 0.5) / (path['full_oof'] - 0.5):.2%}",
            ]
        )
    path = men["path"]
    omitted = []
    for side in SIDES:
        alternatives = sorted(
            (x for x in study[side]["path"]["stability"] if x["n"] and not x["selected"]),
            key=lambda x: (-x["n"], study.names[x["metric"]]),
        )
        links = [
            f"[{study.names[r['metric']]}]({reader(info, 'test/' + str(r['metric']) + '/' + side)}) ({r['n']}/5)"
            for r in alternatives
        ]
        if links:
            omitted.append(f"**{side.title()}** · " + ", ".join(links))

    grip_rows = [
        next(r for r in study[side]["path"]["stability"] if r["metric"] == 53) for side in SIDES
    ]
    if all(not row["n"] and not row["selected"] for row in grip_rows):
        grip_note = (
            "Grip strength passed every filter. At the chosen budgets, none of the five panels "
            "fitted for each sex included it. Both final equations also left it out."
        )
    else:
        grip_note = "Grip strength passed every filter. " + " ".join(
            f"In {side}, {row['n']} of five folds selected it. "
            + ("It entered the final equation." if row["selected"] else "It missed the final cut.")
            for side, row in zip(SIDES, grip_rows, strict=True)
        )

    target = 0.5 + 0.95 * (path["full_oof"] - 0.5)
    chapter(
        "panel",
        [
            "If a panel ranks 70% of pairs correctly, it improves on chance by 20 percentage points. Keeping 95% of that gain means ranking at least **69%** correctly.",
            "We searched for the smallest panel to clear that bar. We used five-fold cross-validation. Each fifth of the development sample took a turn as the test group while the other four supplied the fitted panels.",
            "At each budget we compared panels on the same participants, estimating missing readings. The 90%, 95% and 99% columns give the first budget that reached each target.",
            table("Sex | Full C | 90% | **95%** | 99% | Selected C | Gain kept", rows),
            f"For men, the full panel scored {path['full_oof']:.5f}, so the target was 0.50 + 0.95 × ({path['full_oof']:.5f} − 0.50) ≈ **{target:.5f}**. We chose the first budget to reach the target before rounding.",
            "The search tried promising combinations and swaps. A smaller combination may exist. We also used the development records to screen individual biomarkers, so we checked the chosen panels again on people held out from the start.",
            "[Every budget and input list](full-results.md) · [Selected readings](measurements.md)",
            "### How stable was the selection?",
            grip_note,
            *panel_variation(study),
            "The following biomarkers appeared in at least one training panel at that budget but missed the final cut. The counts show how often they appeared.",
            *omitted,
        ],
    )
    turns = []
    for side in SIDES:
        d = study[side]["curves"]
        n = len(d["shapes"])
        changed = sum(bool(r["turns"]) for r in d["shapes"])
        turns.append(
            [
                side.title(),
                n,
                changed,
                sum(any(r["flat"]) for r in d["shapes"]),
                sum(r["chosen"] != 0 for r in d["settings"]),
            ]
        )
    chapter(
        "risk-curves",
        [
            "In [Step 12](screen.md) we studied each biomarker on its own. Here we fit the measurements together. A curve can change when we take the other readings into account. We fit each term again, allowing its contribution to fall and then rise, to go in just one direction or to flatten out. Once it rises, it cannot turn back down.",
            "We held the selected measurements fixed. For each curve we tried five degrees of smoothing. A change near the middle of the distribution would affect many more people than a change at either end. To give the ends a fair test, we gave equal importance to comparisons at the low end, in the middle and at the high end where all three were available.",
            table(
                "Sex | Curves | Changed direction | Flat at one or both ends | Less smoothing selected",
                turns,
            ),
            "A turn can shift or disappear if we change the training sample. We repeated each fit five times, each time leaving out a different fifth of participants. The [curve tables](curves.md) show how often each turn reappeared.",
            "One measurement may enter several curves. To see the total change in a person’s age, change that reading in the [calculator](https://nopara73.github.io/LongevityWorldClock/) and let it recompute all affected terms. A fitted minimum does not establish a treatment target.",
        ],
    )
    measured = []
    all_tests = []
    for side in SIDES:
        d = study[side]
        for which, label in (("audit", "Internal"), ("later", "Later")):
            v = d[which]["measured"]
            measured.append(
                [
                    side.title(),
                    label,
                    study.n_inputs(side),
                    f"{v['n']:,}",
                    f"{v['deaths']:,}",
                    f"{v['pairs']:,}",
                    interval(v["estimates"].get("small")),
                ]
            )
        for key, label in [("audit", "Internal"), ("later", "Later surveys")]:
            a = d[key]
            v = a["all"]
            all_tests.append(
                [
                    side.title(),
                    label,
                    f"{v['n']:,}",
                    f"{a['coverage']['small']['missing_fraction']:.1%}",
                    interval(v["estimates"].get("small")),
                    interval(v["estimates"].get("full")),
                ]
            )

    def retention(side):
        r = study[side]["audit"]["all"]["retained"]
        return f"{r['fraction']:.1%} ({r['lo']:.1%} to {r['hi']:.1%})"

    partial = []
    sparse = []
    for side in SIDES:
        group = study.participation[side]["direct"]
        tested = group["results"]
        missing = ", ".join(
            f"[{study.names[j]}]({reader(info, f'test/{j}/{side}')})" for j in group["omitted"]
        )
        if group["omitted"]:
            partial.append(
                [
                    side.title(),
                    len(group["fields"]),
                    missing or "None",
                    f"{tested['n']:,}",
                    f"{tested['deaths']:,}",
                    interval(tested["estimates"].get("observed_sum")),
                    interval(tested["estimates"].get("reconstructed")),
                ]
            )
        k, observed, t = study.least_observed(side)
        win = t["winning"]
        sparse.append(
            [
                side.title(),
                f"[{study.names[k]}]({reader(info, f'test/{k}/{side}')})",
                f"{observed:,}",
                f"{win['deaths']:,} of {win['n']:,}",
                win["month"],
            ]
        )
    chapter(
        "performance",
        [
            "We set aside people before fitting the equations. The most direct test uses only those who supplied every reading the calculator asks for.",
            "### With every input measured",
            table("Sex | Sample | Inputs | People | Deaths | Pairs | C (95% interval)", measured),
            f"A dash means there were no usable comparisons. [Inspect the complete records for men]({reader(info, 'direct/men')}) or [women]({reader(info, 'direct/women')}).",
            *(
                [
                    "### How much can we check directly?",
                    "We took the largest part of each equation measured together in development. On held-out people with those readings, we compared that sum with the result after estimating the missing terms. We kept the fitted coefficients fixed.",
                    table(
                        "Sex | Measured inputs | Terms omitted | People | Deaths | Measured part C (95% interval) | With estimates C (95% interval)",
                        partial,
                    ),
                    "The partial sums have no conversion to years.",
                ]
                if partial
                else []
            ),
            "### The least observed term in each equation",
            "Some terms rely on far fewer readings than others. The middle column counts people with a reading in the joint training sample. The last two refer to the follow-up window selected in Step 12.",
            table(
                "Sex | Biomarker | Measured at joint training visit | Deaths in Step 12 | Months",
                sparse,
            ),
            "### With missing readings estimated",
            "We could compare the selected panel with the full panel on the same people by using their other tests to fill gaps. The percentage estimates how many contributions to the selected equation came from missing readings.",
            table(
                "Sex | Sample | People | Estimated | Selected C (95% interval) | Full C (95% interval)",
                all_tests,
            ),
            f"In the internal test the selected panel retained **{retention('men')}** of the full panel’s gain over chance in men and **{retention('women')}** in women. These are estimates with 95% confidence intervals. The 95% target was a selection rule in development.",
            "The later US surveys had shorter follow-up. Neither test provides independent confirmation. Earlier results from both groups informed the design. The intervals account for participants appearing in multiple comparisons and for the sampling design. They leave uncertainty about missing measurements and panel selection unresolved.",
            "[Sensitivity to age and study mix](sensitivity.md) · [Performance at every budget](full-results.md) · [Individual curves](curves.md)",
        ],
    )
    files["docs/sensitivity.md"] = sensitivity(study, table)
    files["docs/curves.md"] = curves(study)
    return files


def sensitivity(study, table):
    age = []
    pairs = []
    comparisons = []
    unavailable = []
    for side in SIDES:
        for split, sample in (("audit", "Internal"), ("later", "Later")):
            row = study.age_checks[side][split]
            adjusted = row["adjusted"]
            age.append(
                [
                    side.title(),
                    sample,
                    f"{row['age_raw']:.3f}",
                    *(interval(adjusted[k]) for k in ("age", "quadratic", "cyclic")),
                ]
            )
            exact = row["matched"]
            pairs.append(
                [
                    side.title(),
                    sample,
                    f"{exact['pairs']:,}",
                    interval(exact["estimate"]),
                    f"{row['pairs']:,}",
                    interval(adjusted["clock"]),
                ]
            )
        for key, label in (("us", "US only"), ("community", "Without clinical cohorts")):
            a = study.participation[side]["refit_" + key]
            if a["unsupported"]:
                unavailable.append(
                    f"**{side.title()} · {label}.** We couldn't refit the same panel without "
                    + ", ".join(study.names[k] for k in a["unsupported"])
                    + "."
                )
                continue
            r = a["tests"]["pooled"]
            comparisons.append(
                [
                    side.title(),
                    label,
                    f"{r['n']:,}",
                    interval(r["estimates"]["all"]),
                    interval(r["estimates"]["same"]),
                    interval(r["estimates"][key]),
                    interval(r["deltas"]["same-" + key], "diff", 4),
                ]
            )
    sections = [
        "# How much can age alone predict?",
        "A useful check on our adjustment is to enter age itself as a prediction. Before adjustment, the older person often dies first. After adjustment, predictions based on age alone should score close to 0.50. We also tried two nonlinear functions of age, squared distance from 45 and the sine of age divided by five.",
        table(
            "Sex | Sample | Age alone, unadjusted | Age, adjusted | Squared distance, adjusted | Sine, adjusted",
            age,
        ),
        "Values are weighted C-indices. Parentheses give 95% confidence intervals. A departure from 0.50 signals that some age information may still affect the ranking. A result close to 0.50 overall can hide differences between studies.",
        "## Comparing people of exactly the same recorded age",
        "We kept each prediction fixed and counted only pairs of people the same age in completed years. That changes who can be compared. The intervals reflect shared participants and sampling units. A larger pair count alone does not establish a gain in precision.",
        table(
            "Sex | Sample | Same-age pairs | Same-age C | All eligible pairs | Continuously adjusted C",
            pairs,
        ),
        "[Age adjustment and training](fitting.md) · [Results for each wave](../results/age-checks.json)",
        "## How much the training population matters",
        "We kept the selected terms and smoothing settings, then refitted coefficients and estimated correlations using only US records or leaving out clinical cohorts. The internal test compares the same people within a row. We also hid auxiliary measurements that were unavailable to the restricted fit.",
        table(
            "Sex | Restricted training | People | Published C | Same information C | Restricted C | Same information minus restricted (95% CI)",
            comparisons,
        ),
        *unavailable,
        "These comparisons cannot tell us what a separate search would have selected from each population. Missing readings were estimated. People recruited through hospitals can differ from those recruited through community surveys.",
        "[Study populations and follow-up](cohorts.md) · [Return to validation](performance.md)",
    ]
    return "\n\n".join(sections) + "\n"


def curves(study):
    sections = [
        "# Checking the shape of each contribution",
        "We compared a common smoothing penalty with separate penalties for each curve. In each row the first and second models score the same people. Positive differences favor separate penalties. A dash means there was no comparable pair.",
        performance(study),
        "The internal test includes people with estimated measurements except where indicated. The 95% intervals condition on the selected curves. Tail comparisons can be especially imprecise.",
        "## Choices made in development",
        "For every term we split comparisons into three groups. Low and high compare a reading beyond the corresponding outer knot with one in the middle. Middle compares two central readings. We required the term to be observed in both people. When a group had comparisons in fewer than two folds, we retained the shared penalty. Otherwise each group had equal weight.",
        "The final column records interior turning points and flat tails. We also counted how many of five refits had a turn. Those refits overlap and a turn can move or change direction.",
        "[Details of the fitting procedure](fitting.md#let-each-selected-term-choose-how-much-to-bend)",
    ]
    for side in SIDES:
        d = study[side]
        sections.extend([f"## {side.title()}", settings_table(d["curves"])])
        for split, name in (("audit", "Internal test"), ("later", "Later surveys")):
            for isolated, title in (
                (False, "all curves together"),
                (True, "changing one contribution at a time"),
            ):
                sections.append(
                    f"<details>\n<summary>{name} · {title}</summary>\n\n"
                    + bands_table(d, split, isolated)
                    + "\n\n</details>"
                )
    sections.append("[Back to the curves](risk-curves.md) · [Test results](performance.md)")
    return "\n\n".join(sections) + "\n"
