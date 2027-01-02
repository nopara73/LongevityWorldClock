"""Reader chapters. The mechanism, the example and both decision tables share the same results."""

from collections import Counter

from paper.steps import TITLES

from .records import SEX, interval, percent, probability, signed

OPENING = f"# {TITLES['screen']}\n\n"


def ending(e, step):
    c = e.count(step)
    suffix = f"**[{c['either']} biomarkers]({e.url}#step-{step}/kept) remain.**"
    what = "linked readings" if step == 12 else "a mortality association"
    return f"""We started with {e.count(step - 1)["either"]} biomarkers with {what}. We kept [{c["men"]} in men]({e.url}#step-{step}/kept?sex=men) and [{c["women"]} in women]({e.url}#step-{step}/kept?sex=women). {c["both"]} passed in both.

{suffix}"""


PURPOSE = """Even if we replaced every biomarker with random numbers, some would appear to be excellent predictors of mortality simply because of how many we tested.

Before building a clock out of these apparent relationships, we need to establish which ones we have good reason to believe are real.

This step therefore favors strong evidence over strong predictions. A weak predictor can pass if sufficiently studied. A powerful predictor can fail if insufficiently studied.

"""

HEADINGS = (
    "Pool the data",
    "Adjust for chronological age",
    "Fit a spline",
    "Find the most informative follow-up duration.",
    "Test whether the relationship could have arisen by chance.",
    "Correct for testing multiple biomarkers.",
)

PLAN = f"""### How we test each biomarker

1. **{HEADINGS[0]}** from all studies.
2. **{HEADINGS[1]}** continuously.
3. **{HEADINGS[2]}** to estimate how survival time varies with the reading. Mortality risk can rise at either end or both, as in a J-shaped or U-shaped curve.
4. **{HEADINGS[3]}**
5. **{HEADINGS[4]}** Shuffle the biomarker readings, repeat the entire search thousands of times and see how often randomness produces an equally convincing relationship.
6. **{HEADINGS[5]}**

"""


def screening(e, *, current=False):
    from .results import SHARED
    from .rms_report import worked

    score, (loss, se) = worked(e)
    r = e.rows[53, 1]
    w = r["winning"]
    t = w["month"]
    g = e.grip
    top = g["counts"][str(t)]
    younger, older = g["examples"]
    by_month = {v["month"]: v for v in e.series(53, 1)}
    assert t == 58 and older["weaker"] < younger["weaker"]
    delta = younger["stronger"] - younger["weaker"]
    assert r["predicts"] and e.rows[53, 2]["predicts"]
    sums = g["groups"]
    m = r["model"]
    x = g["thresholds"]
    cells = "\n".join(
        f"| {k} | {signed(y['delta'])} | {interval(y) if int(k) != g['reference'] else 'Reference'} |"
        for k, y in x.items()
    )
    search = "\n".join(
        f"| {j} | {a['n']:,} | {a['deaths']:,} | {percent(a['partial'])} | {a['stat']:.2f} |"
        for j in (t - 2, t - 1, t, t + 1, 81, 82, max(by_month))
        for a in [by_month[j]]
    )
    maybe = e.study["answered"]
    ill = 0 if current else e.rows[1096, 1]["n"] + e.rows[1096, 2]["n"]
    order = sorted(
        row["p"] or 1.0 for row in e.primary if row["sex"] == 1 and row["metric"] not in SHARED
    )
    n = len(order)
    first = 1 + sum(p < r["p"] for p in order)
    last = sum(p <= r["p"] for p in order)
    rank = (
        f"Grip ranked {first}."
        if first == last
        else f"Grip tied with {'one other test' if last - first == 1 else str(last - first) + ' other tests'} at {probability(r['p'])}, taking places {first}–{last}."
    )
    cutoff = max(j for j, p in enumerate(order, 1) if p <= 0.05 * j / n)
    highest = max(by_month.values(), key=lambda a: a["partial"])
    a = r["exchange"]
    assert last <= cutoff and highest["month"] == max(by_month)
    assert SHARED == {6636: 31} and e.rows[31, 1]["predicts"] and cutoff + 1 == e.count(12)["men"]
    return (
        OPENING
        + PURPOSE
        + PLAN
        + f"""### {HEADINGS[0]}

Take [grip strength]({e.url}#test/53/men). We combined readings from {r["n"]:,} men in the United States, Costa Rica and Belgium. We’ll follow those men through the calculation. We did the same analysis separately for women.

Each dot represents one man. The orange dots show when {r["deaths"]:,} men died. The others show when we last knew each man was alive.

![Grip and months of follow-up, separating deaths from last contact](../research/figures/grip-records.png)

We used each man’s best valid grip, measured in kilograms of force (kgf). For privacy, the dots are scattered around rounded group averages. We used the original readings for the calculations.

Some studies followed people for much longer than others. To compare the men fairly, we counted how many months each one lived **out of the same number of months**.

We tried every whole month the records could support. For grip in men, **{t} months** gave the strongest evidence. We’ll use that example first, then show how we chose it.

| What we know about a man | Months lived out of {t} |
|---|---:|
| He died after 24 months. | 24 |
| He died after 70 months. | {t} |
| He was still alive after 70 months. | {t} |
| We lost contact after 24 months. | Unknown. Leave him out. |
| His study ended 36 months after his test. | Leave him out even if he died in month 24. |

The last rule keeps short studies from contributing only deaths. It leaves out {top["early"]} known deaths in this example.

We left out {r["delayed"]} men whose grip tests preceded entry into follow-up, {r["insufficient"]} whose studies ended too soon and {r["lost"]} with unknown outcomes. That left **{w["n"]:,} men**. Of the {w["deaths"]} deaths by month {t}, {top["equal"]} were recorded in month {t} itself. Those men get the full {t} months.

### {HEADINGS[1]}

Older men tend to have weaker grips. If we ignored age, grip could appear to predict survival simply because it tells us something about a man’s age.

We fitted two curves together. One describes how survival varies with age. The other describes how it varies with grip, measured in kgf. Every man’s reading goes on the same grip curve.

![Predicted months lived at grips of 30 and 45 kgf across ages](../research/figures/grip-age.png)

What does a difference of 15 kgf mean over those {t} months? The model predicts fewer months lived at age 70 than at age 40. The gap between the two grips stays the same.

| Age | Months lived at 30 kgf | Months lived at 45 kgf | Difference |
|---:|---:|---:|---:|
| 40 | {younger["weaker"]:.1f} | {younger["stronger"]:.1f} | +{delta:.1f} |
| 70 | {older["weaker"]:.1f} | {older["stronger"]:.1f} | +{delta:.1f} |

That common difference is an assumption of the model. We haven’t established that grip matters equally at every age.

To see the pattern in the data, we sorted the men by grip strength and split them into five equal groups. We removed the fitted age effect from each man’s time lived before comparing the averages.

![Age-adjusted months lived relative to the overall mean, by fifth of grip strength](../research/figures/grip-fifths.png)

The weakest fifth lived **{abs(sums[0]["months"]):.2f} months less** than the overall average after adjustment. The strongest fifth lived **{sums[-1]["months"]:.2f} months more**. The top three groups look similar.

### {HEADINGS[2]}

A straight line adds {m["straight"] * 10:.2f} months for every extra 10 kgf. That seems like a poor description of what happens at the strong end.

A spline joins short stretches of a curve smoothly. We gave it room to bend at each of the {m["smooth"]["knots"]:,} distinct grip readings. We chose how much to smooth it by five-fold cross-validation. We divided the sampling groups into five sets, fitted the curve on four and tested it on the fifth, taking turns until each set had been left out once.

We allowed survival to rise, fall, level off or reach one peak. We ruled out a dip followed by a recovery. That restriction keeps a chance wiggle from turning into a second apparent advantage. It could also hide a real pattern. We used all {w["n"]:,} observations for the final fit.

![Months relative to the median grip of {g["reference"]:g} kgf, with a straight line and a fitted curve](../research/figures/grip-curve.png)

| Grip (kgf) | Difference in months lived | Approximate 95% interval |
|---:|---:|---:|
{cells}

Each row compares a grip with the median of {g["reference"]:g} kgf. The shaded band shows uncertainty along the curve at the chosen follow-up and smoothing setting. It cannot pinpoint an ideal grip strength.

Men with a grip of {g["reference"]:g} kgf lived an estimated **{abs(x["30"]["delta"]):.2f} months longer** than men with a grip of 30 kgf. Comparing 65 with 55 kgf, the difference was {signed(g["tail"]["delta"])} months ({interval(g["tail"])}). That small downturn gives us little reason to believe stronger grip is harmful.

**How much did grip explain?** Age alone explained {percent(w["r2_age"])} of the variation in months lived. Age and grip together explained {percent(w["r2"])}. We call that fraction *R²*.

Of the variation left after accounting for age, the grip curve explained **{percent(w["partial"])}**. That’s the *partial R²*. The straight line explained {percent(w["line"])}.

<details>
<summary>Check the arithmetic</summary>

Subtract the fitted months from each man’s actual months. Square each difference so positive and negative errors don’t cancel. Add up the squares.

| Calculation | Sum of squared errors (months²) |
|---|---:|
| Same average for everyone | {m["sst"]:,.2f} |
| Age alone | {m["sse0"]:,.2f} |
| Age and grip | {m["sse"]:,.2f} |

The grip curve removed {m["sse0"] - m["sse"]:,.2f} of the {m["sse0"]:,.2f} left after accounting for age. Dividing those numbers gives {percent(w["partial"], 3)}.

</details>

### {HEADINGS[3]}

At {highest["month"]} months only **{highest["n"]} men** were still eligible. A curve can fit a handful of observations remarkably well by chance.

We chose the duration with the strongest evidence of an association. Our [test statistic](../research/methods.md#testing-the-curve) measures how far the curve departs from a flat line relative to the uncertainty. It accounts for people sampled together.

We started again at each month with the men still eligible. We adjusted for age and tested for a broad trend or a single peak in survival. The [test](../research/methods.md#testing-the-curve) uses a straight line and one bend. We fitted the more flexible curve above only after choosing the month. It has no say in which month wins.

![Test statistic and number of men at every follow-up duration](../research/figures/grip-months.png)

| Month | Men | Deaths by then | Partial R² of the two-term fit | Test statistic |
|---:|---:|---:|---:|---:|
{search}

Months {t} and 81 gave nearly the same evidence. Month {t} had the larger statistic. One US survey wave dropped out after month {t}, taking {w["n"] - by_month[t + 1]["n"]:,} men with it. Another dropped out after month 81. The jumps reflect who we could still include.

[See all {r["tested"]} months](../research/grip.md)

### {HEADINGS[4]}

We gave chance the same {r["tested"]} opportunities to find a convincing curve.

Each man kept his age and survival record. For the shuffle only, we calculated how far each grip was from the average for that age and scaled it by the spread at that age. We exchanged these differences in groups, then converted them back to kgf using each recipient’s age.

Surveys often recruit whole groups of people from the same neighborhood. We kept their readings together. A group of five could trade with any other group of five, even in a different study. A group without a partner stayed put.

Of the {a["n"]:,} men eligible for at least one month, {a["movable"]:,} had readings we could move. On average {percent(a["cross"] / (a["n"] * r["draws"]), 1)} of all readings crossed survey waves or studies per shuffle. Just {percent(a["between"] / (a["n"] * r["draws"]), 2)} moved between [different study programs](../research/exchanges.md). That limits how well this test can assess differences between populations.

We used the same shuffled readings at every month. We repeated the age adjustment and the same restricted test at each duration, then kept the largest statistic.

![Strongest result in each shuffled dataset compared with the observed result](../research/figures/grip-null.png)

**{r["exceed"]:,} of {r["draws"]:,} shuffles** reached or exceeded {w["stat"]:.2f}. Counting the observed result as well gives a p-value of ({r["exceed"]} + 1) ÷ {r["draws"] + 1:,} = **{probability(r["p"])}**.

[How the shuffle works](../research/methods.md#shuffling-the-readings) · [How often the test found a signal in simulated data](../research/checks.md)

### {HEADINGS[5]}

We had {e.count(11)["men"]} biomarkers in men but only {n} tests. Within each sex, you can calculate relative fat mass from waist-to-height ratio and vice versa. We tested that information once. We counted tests with insufficient data as p = 1 for this correction.

Even if none of the biomarkers mattered, we’d expect a few small p-values by chance. We used the Benjamini–Hochberg correction separately in men and women. We aimed to keep false positives to 5% of the discoveries on average.

We sorted the p-values from smallest to largest. {rank} The last result to qualify was number {cutoff}. Its p-value of {probability(order[cutoff - 1])} was at or below 0.05 × {cutoff} ÷ {n} = {0.05 * cutoff / n:.5f}. Everything up to that point passed. The {cutoff} qualifying tests account for {e.count(12)["men"]} biomarkers because the shared test passed.

**Grip passed in both sexes.** The adjusted p-value (*q*) was {probability(r["q"])} in men and {probability(e.rows[53, 2]["q"])} in women.

{near_cutoff(e)}

These associations come from the people we used to fit the curves. They can reflect differences between study populations and incomplete follow-up. They tell us neither how well we can predict survival in new people nor how much longer someone would live if they trained their grip.

[Results for every biomarker](../research/decisions.md) · [Study dates and follow-up](../research/follow-up.md)

#### Hazard ratios

For another way to read the [grip results](https://nopara73.github.io/LongevityWorldClock/curves/#m53/hr), compare each reading with the median for that sex. The [interactive guide](https://nopara73.github.io/LongevityWorldClock/curves/#hazards) shows age-adjusted hazard ratios and 95% confidence intervals wherever we could estimate them. We fit these [separately](../research/selection/methods.md#hazard-ratios). They play no part in deciding which biomarkers pass.

#### Scoring uncertain estimates

The survival curve gives us an estimate and a measure of its uncertainty. Two grip readings could have the same estimated loss of time, but one might be based on much less information.

We score **months lost** out of {t}. We average the predictions for each grip across the ages of the same {w["n"]:,} men. We then allow for uncertainty in that average, keeping possible losses between zero and {t}. We square the losses to give more weight to large ones, take the average and then the square root.

For a grip of 45 kgf, the estimated loss was {float(loss):.2f} months with a standard error of {float(se):.2f}. The score was **{float(score.at(45)):.2f}**. Lower scores are better. We allow the score to fall and rise once, so a small change in precision can’t create a second dip.

![Fitted loss with one standard error on either side, and the bounded single-minimum score](../research/figures/grip-score.png)

The lowest score was near {score.minimum()[0]:.1f} kgf. The data leave considerable uncertainty about differences between strong men. Only the association with survival enters the test and the comparison with recommendations.

Beyond the measured range, even the shape of the curve is uncertain. We allow more room for it to bend as we move farther from the last quantified reading. The [RDW and CRP examples](../research/rms.md#what-happens-beyond-the-last-measurement) show why a low score outside that range can be misleading. We report minima within the measured range.

[See the scores, limits of the assays and examples for both sexes](../research/rms.md) · [How we calculate the score](../research/methods.md#scoring-uncertain-estimates)

{"### Calculated LDL cholesterol" if current else lipid_results_and_losses(e, ill)}

We could estimate a test for {maybe["men"]} of {e.count(11)["men"]} biomarkers in men and {maybe["women"]} of {e.count(11)["women"]} in women. The rest had insufficient data for this test.

{ending(e, 12)}

[Next → {TITLES["direction"]}](direction.md)
"""
    )


def near_cutoff(e):
    # Pick the closest affected decision from the actual screen. Only report
    # simulation sensitivity when the interval really crosses the boundary.
    misses = [v for v in e.primary if v["p"] is not None and not v["predicts"]]
    if not misses:
        return ""
    row = min(misses, key=lambda r: (r["q"], r["metric"], r["sex"]))
    marker = e.mark(row["metric"], sex=row["sex"])
    detail = (
        " The uncertainty from the finite number of shuffles spans 0.05."
        if row["mc"][0] < 0.05 < row["mc"][1]
        else ""
    )
    return (
        f"One of the closest misses was {marker} in {SEX[row['sex']].lower()}. "
        f"After searching the follow-up durations, *p* was {probability(row['p'])}. "
        f"After accounting for the other biomarkers, *q* was {probability(row['q'])}."
        f"{detail}"
    )


def lipid_results_and_losses(e, ill):
    def table(title, pairs, *, include=()):
        lines = [f"| {title} | Men | Women |", "|---|---:|---:|"]
        for k, label in pairs:
            rows = e.both(k)
            if k not in include and not any(r and not r["predicts"] for r in rows):
                continue
            cells = [
                "No data"
                if r is None
                else "Insufficient"
                if r["p"] is None
                else ("Pass · " if r["predicts"] else "") + probability(r["q"])
                for r in rows
            ]
            lines.append(f"| {e.mark(k, label)} | {cells[0]} | {cells[1]} |")
        return "\n".join(lines) if len(lines) > 2 else ""

    estimates = [
        (93, "LDL · Friedewald"),
        (1229, "LDL · Martin–Hopkins"),
        (1230, "LDL · Sampson"),
    ]
    calculated = {k for k, _ in estimates}
    lipids = [
        (1224, "LDL · direct assay"),
        (98, "Apolipoprotein B"),
        (97, "Fasting triglycerides"),
        (1235, "Triglycerides without a required fast"),
        (7080, "Triglycerides divided by HDL"),
    ]
    hrv = [
        (13, "SDNN"),
        (6462, "RMSSD"),
        (6463, "pNN50"),
        (6465, "High-frequency power"),
        (6466, "Low-frequency power"),
        (7113, "Low-to-high frequency ratio"),
    ]
    examples = [
        (119, "ALT"),
        (120, "AST"),
        (138, "Total testosterone"),
        (6888, "Calculated free testosterone"),
        (139, "Estradiol"),
        (136, "Thyroid-stimulating hormone"),
        (1104, "Sex hormone-binding globulin"),
        (506, "Prostate-specific antigen"),
        (1454, "Transferrin"),
        (911, "Five rapid chair rises"),
        (6472, "Six-minute walk distance"),
        (165, "Reaction time"),
        (7479, "Variation in reaction time"),
        (884, "Mini-Mental State Examination"),
        (866, "Animal naming"),
        (867, "Delayed word recall"),
        (868, "Immediate word recall"),
    ]

    if not all(r["predicts"] for k in calculated for r in e.both(k)) or any(
        r["predicts"] for k in (1224, 98) for r in e.both(k)
    ):
        raise ValueError("Recheck the contrast between measured and calculated LDL and ApoB")
    apob = e.both(98)
    assert all(r["p"] is not None for r in apob)
    spread = " and ".join(probability(r["q"]) for r in apob)
    m, w = [r["winning"] for r in e.both(6472)]

    def deaths(row):
        n = row["deaths"]
        return f"{n:,} {'death' if n == 1 else 'deaths'}"

    fast = e.both(6860)
    assert all(r["p"] is None for k in (6860, 1096) for r in e.both(k))
    magnesium = e.rows[133, 1]
    last = e.series(133, 1)[-1]
    assert not magnesium["predicts"] and e.rows[133, 2]["predicts"]
    assert all(
        r["tested"] == 0 and set(r["unavailable"]) == {"No distinct measurement knots"}
        for k in (967, 7205, 7483)
        for r in e.both(k)
    )
    covered = {k for k, _ in lipids + hrv + examples}
    split = [
        (k, e.name(k))
        for k in e.order
        if k not in covered
        and all(r and r["p"] is not None for r in e.both(k))
        and sum(r["predicts"] for r in e.both(k)) == 1
    ]
    return f"""### Calculated LDL cholesterol

All three estimates passed in both sexes. In men, all three curves associated higher calculated LDL with longer survival. In women, only the Martin–Hopkins estimate showed that direction with statistical support. [Step 13](direction.md) checks these findings against recommendations.

{table("LDL estimate · adjusted p-value", estimates, include=calculated)}

### Painful losses

**Directly measured LDL and {e.mark(98, "ApoB")}** fell out in both sexes. For ApoB the adjusted p-values were {spread} in men and women respectively.

We had direct LDL readings for {sum(r["n"] for r in e.both(1224)):,} people and enough information to calculate Friedewald LDL for {sum(r["n"] for r in e.both(93)):,}. This difference in coverage matters. Passing a test of association with all-cause mortality doesn’t establish which assay is better for assessing cardiovascular risk.

The tables show *q*. Each result above 0.05 fell short after both corrections. “Insufficient” means we couldn’t run the test.

{table("Blood lipids", lipids)}

**Heart rate variability.** We had five-minute ECG recordings from people with chronic heart failure. The six measures describe different aspects of the time between heartbeats.

{table("Measure of heart rate variability", hrv)}

**The six-minute walk** illustrates how little follow-up we had for some physical and cognitive tests. The selected durations left {m["n"]:,} men with {deaths(m)} and {w["n"]:,} women with {deaths(w)}.

{table("Other measurements", examples)}

**Evidence in one sex only.** A difference in how much evidence we have for men and women doesn’t establish a difference in the underlying biology.

{table("Other results that differed by sex", split)}

**{e.mark(133, "Magnesium in men", 1)}** looked persuasive at {magnesium["winning"]["month"]} months, with {magnesium["winning"]["n"]:,} men. We also tested later months, when a handful of people could produce a strong pattern by chance. At month {last["month"]}, we knew the outcomes of only {last["n"]} men. Across all months, {magnesium["exceed"]:,} of {magnesium["draws"]:,} shuffles matched or beat the strongest result in the real data.

**Too many identical readings.** We had {sum(r["n"] for r in e.both(967)):,} people with an {e.mark(967, "absolute basophil count")}. Yet the three percentiles needed to fit the curve never gave us three distinct values in either sex. The same problem prevented us from testing {e.mark(7483, "the CONUT nutrition score")} and {e.mark(7205, "the distance from the back of the head to a wall")}.

**Too little information to run the test.** We had only {ill} people with {e.mark(1096, "cortisol")} measurements. For {e.mark(6860, "fast walking speed")}, follow-up began after the walk for {sum(r["delayed"] for r in fast)} of {sum(r["n"] for r in fast)} people. Including them from the day of the walk would credit them with time they had to survive to enter follow-up.

[All results, including tests we couldn’t estimate](../research/decisions.md)"""


def conflicts(e):
    rows = [
        (k, s, e.reviews[k, s])
        for k in e.order
        for s in SEX
        if (k, s) in e.reviews and e.reviews[k, s]["judgment"] == "opposite"
    ]
    if not rows:
        return "We found no opposing recommendation for a supported comparison."
    lines = ["| Biomarker | Excluded in | Where the directions disagree |", "|---|---|---|"]
    for k, s, row in rows:
        src = row["source"]
        name = e.name(k)
        reason = row["reason"].replace("|", "&#124;")
        if k == 6636 and src["doc"] == 32:
            equiv = 24 if s == 1 else 36
            reason = (
                "NICE recommends a waist-to-height ratio below 0.5. "
                f"That translates to {equiv}% in this formula. The fit favors going higher."
            )
        source = f"[Source {src['doc']}]({src['url']})"
        lines.append(
            f"| [{name}]({e.url}#review/{k}/{SEX[s].lower()}) | {SEX[s]} | {reason} {source} |"
        )
    return "\n".join(lines)


def direction(e, *, integrated=False):
    total = len(e.reviews)
    tallies = Counter(r["judgment"] for r in e.reviews.values())
    assert all(e.reviews[k, 1]["judgment"] == "opposite" for k in (93, 1229, 1230))
    assert e.reviews[1229, 2]["judgment"] == "opposite"
    assert all(
        e.reviews[k, 2]["judgment"] == "silent"
        and not any(arm["resolved"] for arm in e.reviews[k, 2]["changes"])
        for k in (93, 1230)
    )
    article = f"""# {TITLES["direction"]}

Just because people with higher readings lived longer doesn’t mean raising yours would help.

We checked the [{len(e.early.catalogue["docs"])} sources from Step 9](recognition.md#guidelines-and-recommendations) separately for men and women. We excluded a finding only when a source recommended the opposite direction over the same range of values.

We don’t have to decide who’s right. The disagreement itself is enough to exclude the finding.

In women, the [Friedewald]({e.url}#review/93/women) and [Sampson]({e.url}#review/1230/women) estimates of LDL passed the mortality test, but neither curve established which direction was better. We kept both. That decision gives no reason to raise LDL.

### Painful losses

{conflicts(e)}

Of {total} relationships, we found [opposing advice in {tallies["opposite"]}]({e.url}#step-13/opposite), [support in {tallies["aligned"]}]({e.url}#step-13/aligned) and [no applicable direction in {tallies["silent"]}]({e.url}#step-13/silent). A second reading agreed on {e.agreement["overall"]["same_decision"]} of {total} decisions.

[Compare the two readings](../research/agreement.md) · [See the passages and decisions](../research/medical.md)

{ending(e, 13)}
"""
    if integrated:
        return article.rstrip() + f"\n\n[Next → {TITLES['repeatability']}](repeatability.md)\n"
    return (
        article.rstrip()
        + f"""

The [published equations]({e.source}) use the [screening that produced them]({e.source.replace("/tree/", "/blob/")}/docs/direction.md).

[Continue with the published clock → {e.clock}, {TITLES["repeatability"]}]({e.source.replace("/tree/", "/blob/")}/docs/repeatability.md)
"""
    )
