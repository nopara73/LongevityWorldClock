"""Reader chapters. The mechanism, the example and both decision tables share the same results."""

from paper.steps import TITLES
from paper.text import DIRECTION

from .notes import agreement_table, review_card
from .records import interval, percent, probability, signed
from .review import DISPLAY_MODEL, EFFORT

# Author's six paragraphs. The publication test compares them to the source edition.
OPENING = """# Require predictive value for mortality

Given two people, can this biomarker help predict who dies first?

A biomarker could do that simply by telling us who’s older. So we control for age.

But why not control for smoking as well?

Because we want our biomarkers to capture the effects of smoking.

Don’t we want them to capture the effects of aging as well?

We control for how old you are chronologically. If that also controls for how old you are biologically, we might as well wrap up this entire research project.

"""


def ending(e, step):
    c = e.count(step)
    suffix = f"**[{c['either']} biomarkers]({e.url}#step-{step}/kept) remain.**"
    what = "linked readings" if step == 12 else "a mortality association"
    return f"""We started with {e.count(step - 1)["either"]} biomarkers with {what}. We kept [{c["men"]} in men]({e.url}#step-{step}/kept?sex=men) and [{c["women"]} in women]({e.url}#step-{step}/kept?sex=women). {c["both"]} passed in both.

{suffix}"""


def no_signal(e, k, label):
    m, w = e.both(k)
    assert m["p"] is not None and w["p"] is not None and not m["predicts"] and not w["predicts"]
    return f"- {e.mark(k, label)}. The adjusted p-values were {probability(m['q'])} in men and {probability(w['q'])} in women."


def sleep(e):
    m, w = e.both(75)

    if m["predicts"] and w["predicts"]:
        return f"[Sleep regularity]({e.url}#test/75) also passed in both sexes (*q* = {probability(m['q'])} in men and {probability(w['q'])} in women)."

    def result(r):
        return ("passed" if r["predicts"] else "fell short") + f" (q = {probability(r['q'])})"

    return f"[Sleep regularity]({e.url}#test/75) {result(m)} in men and {result(w)} in women."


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
3. **{HEADINGS[2]}** to discover the relationship between the biomarker and survival time, allowing U-shaped and J-shaped relationships.
4. **{HEADINGS[3]}**
5. **{HEADINGS[4]}** Shuffle the biomarker readings, repeat the entire analysis thousands of times and see how often randomness produces an equally convincing relationship.
6. **{HEADINGS[5]}**

"""


def screening(e):
    from .results import SHARED

    r = e.rows[53, 1]
    w = r["winning"]
    t = w["month"]
    g = e.grip
    top = g["counts"][str(t)]
    younger, older = g["examples"]
    by_month = {v["month"]: v for v in e.series(53, 1)}
    assert t == 58 and older["months"] < 56 < younger["months"]
    assert r["predicts"] and e.rows[53, 2]["predicts"]
    sums = g["groups"]
    m = r["model"]
    x = g["thresholds"]
    cells = "\n".join(
        f"| {signed(int(k), 0)} | {signed(y['delta'])} | {interval(y) if int(k) else 'Reference'} |"
        for k, y in x.items()
    )
    search = "\n".join(
        f"| {j} | {a['n']:,} | {a['deaths']:,} | {percent(a['partial'])} | {a['stat']:.2f} |"
        for j in (t - 2, t - 1, t, t + 1, 81, 82, max(by_month))
        for a in [by_month[j]]
    )
    maybe = e.study["answered"]
    ill = e.rows[1096, 1]["n"] + e.rows[1096, 2]["n"]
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

A grip of 45 kgf is below average at 40 and above average at 70. The number of months a man can expect to live out of the next {t} also depends on his age.

We estimated both averages by fitting a smooth curve through the individual observations.

![Average grip and months lived by age, with ages 40 and 70 marked](../research/figures/grip-age.png)

Imagine two men who both squeezed 45 kgf and lived 56 months. Subtract the average for each man’s age.

| Age | Grip compared with average | Months compared with average |
|---:|---:|---:|
| 40 | 45 − {younger["grip"]:.2f} = **{signed(45 - younger["grip"])} kgf** | 56 − {younger["months"]:.2f} = **{signed(56 - younger["months"])}** |
| 70 | 45 − {older["grip"]:.2f} = **{signed(45 - older["grip"])} kgf** | 56 − {older["months"]:.2f} = **{signed(56 - older["months"])}** |

The 40-year-old was weaker than average and lived fewer months than average. The 70-year-old was stronger than average and lived more months than average.

We did this for all {w["n"]:,} men. To see the pattern, sort them by how strong they were for their age and split the list into fifths.

![Average extra months lived in five groups ordered by relative grip strength](../research/figures/grip-fifths.png)

The weakest fifth lived **{abs(sums[0]["months"]):.2f} months less** than expected. The strongest fifth lived **{sums[-1]["months"]:.2f} months more**. The last two groups look almost identical.

### {HEADINGS[2]}

A straight line adds {m["straight"] * 10:.2f} months for every extra 10 kgf. That seems like a poor description of what happens at the strong end.

A spline is a smooth curve. We allowed it to flatten or change direction once. We used all {w["n"]:,} individual readings, keeping age in the calculation. The five groups above only help us see the pattern.

![Months relative to average grip, fitted line and smooth curve with an uncertainty band](../research/figures/grip-curve.png)

| Grip relative to average (kgf) | Difference in months lived | Approximate 95% interval |
|---:|---:|---:|
{cells}

We compared each grip strength with the average grip for that age. The shaded band allows for looking along the curve and trying different follow-up durations.

Going from 10 kgf below average to average was associated with **{abs(x["-10"]["delta"]):.2f} more months**. From 10 to 20 kgf above average, the difference was {signed(g["tail"]["delta"])} months ({interval(g["tail"])}). That small downturn gives us little reason to believe stronger grip is harmful.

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

At {highest["month"]} months, grip explained {percent(highest["partial"], 1)} of the variation left after age. Only **{highest["n"]} men** were still eligible. A curve can fit a handful of observations remarkably well by chance.

We chose the duration with the strongest evidence of an association. Our [test statistic](../research/methods.md#testing-the-curve) measures how far the curve departs from a flat line relative to the uncertainty. It accounts for people sampled together.

At each month we started again with the eligible men, fitted both age curves and fitted the grip curve.

![Test statistic and number of men at every follow-up duration](../research/figures/grip-months.png)

| Month | Men | Deaths by then | Partial R² | Test statistic |
|---:|---:|---:|---:|---:|
{search}

Month {t} won by a narrow margin over month {t - 1}. One US survey wave dropped out after month {t}, taking {w["n"] - by_month[t + 1]["n"]:,} men with it. Another dropped out after month 81. The jumps reflect who we could still include.

[See all {r["tested"]} months](../research/grip.md)

### {HEADINGS[4]}

We gave chance the same {r["tested"]} opportunities to find a convincing curve.

Each man kept his age and survival record. We shuffled how strong he was **relative to other men his age**. This kept the usual relationship between age and grip.

Surveys often recruit whole groups of people from the same neighborhood. We kept their readings together. A group of five could trade with any other group of five, even in a different study. A group without a partner stayed put.

Of the {a["n"]:,} men eligible for at least one month, {a["movable"]:,} had readings we could move. On average {percent(a["cross"] / (a["n"] * r["draws"]), 1)} of all readings crossed survey waves or studies per shuffle. Just {percent(a["between"] / (a["n"] * r["draws"]), 2)} moved between [different study programs](../research/exchanges.md). That limits how well this test can assess differences between populations.

We repeated the entire search for each shuffle. We used the same shuffled readings at every month, refitted every curve and kept the largest test statistic.

![Strongest result in each shuffled dataset compared with the observed result](../research/figures/grip-null.png)

**{r["exceed"]:,} of {r["draws"]:,} shuffles** reached or exceeded {w["stat"]:.2f}. Counting the observed result as well gives a p-value of ({r["exceed"]} + 1) ÷ {r["draws"] + 1:,} = **{probability(r["p"])}**.

[How the shuffle works](../research/methods.md#shuffling-the-readings) · [How often the test found a signal in simulated data](../research/checks.md)

### {HEADINGS[5]}

We had {e.count(11)["men"]} biomarkers in men but only {n} tests. Within each sex, you can calculate relative fat mass from waist-to-height ratio and vice versa. We tested that information once. We counted tests with insufficient data as p = 1 for this correction.

Even if none of the biomarkers mattered, we’d expect a few small p-values by chance. We used the Benjamini–Hochberg correction separately in men and women. We aimed to keep false positives to 5% of the discoveries on average.

We sorted the p-values from smallest to largest. {rank} The last result to qualify was number {cutoff}. Its p-value of {probability(order[cutoff - 1])} was at or below 0.05 × {cutoff} ÷ {n} = {0.05 * cutoff / n:.5f}. Everything up to that point passed. The {cutoff} qualifying tests account for {e.count(12)["men"]} biomarkers because the shared test passed.

**Grip passed in both sexes.** The adjusted p-value (*q*) was {probability(r["q"])} in men and {probability(e.rows[53, 2]["q"])} in women. {sleep(e)}

These associations come from the people we used to fit the curves. They can reflect differences between study populations and incomplete follow-up. They tell us neither how well we can predict survival in new people nor how much longer someone would live if they trained their grip.

[Results for every biomarker](../research/decisions.md) · [Study dates and follow-up](../research/follow-up.md)

### Painful losses

{exclusions(e, ill)}

We could estimate a test for {maybe["men"]} of {e.count(11)["men"]} biomarkers in men and {maybe["women"]} of {e.count(11)["women"]} in women. The rest had insufficient data for this test.

{ending(e, 12)}

[Next → {TITLES["direction"]}](direction.md)
"""
    )


def exclusions(e, ill):
    rows = []
    for k, label in [(911, "Five rapid chair rises"), (6462, "Heart rate variability (RMSSD)")]:
        if all(r and r["p"] is not None and not r["predicts"] for r in e.both(k)):
            rows.append(no_signal(e, k, label))
    assert all(d["p"] is None for d in e.both(1096))
    rows.append(
        f"- {e.mark(1096, 'Cortisol')}. We had only {ill} people across both sexes. We couldn’t estimate a curve in either."
    )
    return "\n".join(rows)


def direction(e):
    n = e.count(12)
    total = len(e.reviews)
    changed = e.agreement["overall"]["changed"]
    counts = {
        choice: sum(r["judgment"] == choice for r in e.reviews.values())
        for choice in ("yes", "no", "controversial")
    }
    waist = e.reviews[20, 1]
    assert waist["profile"]["kind"] == "peak" and waist["context"]["bounds"][0] < 90 < float(
        waist["profile"]["point"].split()[0]
    )
    assert [e.reviews[20, s]["judgment"] for s in (1, 2)] == ["no", "yes"]
    assert all(
        e.reviews[95, s]["judgment"] == "no" and e.reviews[109, s]["judgment"] == "controversial"
        for s in (1, 2)
    )
    return f"""# {TITLES["direction"]}

According to the [fitted curve]({e.url}#test/20/men), men aged {waist["context"]["age"]:g} with a {waist["profile"]["point"]} waist lived longer on average than men of the same age with a 90 cm waist.

Should a man with a 90 cm waist try to make it larger? Step 12 compared different men. It can’t tell us what would happen if one man gained weight.

{DIRECTION}

### How we judged the direction

We translated each curve into a short description. When both sexes passed Step 12, we showed the two results together. We asked {DISPLAY_MODEL} to judge each sex separately. Here is the complete example, followed by the model’s answers.

{review_card(e, 20, question=True)}

The numbers illustrate the [fitted curves](../research/methods.md#translating-the-curve-into-readings), usually at age 60. They don’t establish personal targets.

Only **Yes** passed. Of the {total} judgments across {n["either"]} biomarkers, {counts["yes"]} were Yes, {counts["no"]} were No and {counts["controversial"]} were Controversial.

### How often did the answer change?

We fixed every prompt before the first run. Then we asked twice, starting each call with an empty history and no tools. We kept the model and its {EFFORT} reasoning setting the same. We decided in advance to use the first answer for selection.

{agreement_table(e)}

A switch between No and Controversial changes the verdict but leaves the decision unchanged. In **{len(changed)} of {total} cases**, using the second answer would have changed which associations passed.

[See every disagreement](../research/agreement.md#every-disagreement) · [Read both answers for every biomarker](../research/medical.md)

This measures how often the model repeated itself. No clinician independently reviewed the decisions. We knew some of the associations when we chose the wording.

### Painful losses

{review_card(e, 95, repeat=False)}

{review_card(e, 109, repeat=False)}

{ending(e, 13)}

This screening ends here. The [published equations]({e.source}) use the [screening that produced them]({e.source.replace("/tree/", "/blob/")}/docs/direction.md).

[Continue with the published clock → {e.clock}, Step 14]({e.source.replace("/tree/", "/blob/")}/docs/model.md)
"""
