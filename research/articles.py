"""Reader chapters. The mechanism, the example and both decision tables share the same results."""

from collections import Counter

from paper.steps import TITLES

from .passages import DOCUMENTS
from .records import SEX, interval, percent, probability, signed
from .review import QUESTION

OPENING = f"# {TITLES['screen']}\n\n"


def ending(e, step):
    c = e.count(step)
    suffix = f"**[{c['either']} biomarkers]({e.url}#step-{step}/kept) remain.**"
    what = "linked readings" if step == 12 else "a mortality association"
    return f"""We started with {e.count(step - 1)["either"]} biomarkers with {what}. We kept [{c["men"]} in men]({e.url}#step-{step}/kept?sex=men) and [{c["women"]} in women]({e.url}#step-{step}/kept?sex=women). {c["both"]} passed in both.

{suffix}"""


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
    ldl = e.both(93)
    apob = e.both(98)
    assert all(r["p"] is not None and not r["predicts"] for r in ldl + apob)
    assert all(r["mc"][0] < 0.05 < r["mc"][1] for r in ldl)

    def pair(rows, key):
        return " and ".join(probability(r[key]) for r in rows)

    examples = [
        (2489, "ApoB divided by ApoA-I"),
        (97, "Fasting triglycerides"),
        (1235, "Triglycerides without a required fast"),
        (7080, "Triglycerides divided by HDL"),
        (119, "ALT"),
        (120, "AST"),
        (138, "Total testosterone"),
        (6888, "Calculated free testosterone"),
        (139, "Estradiol"),
        (136, "Thyroid-stimulating hormone"),
        (71, "Wrist-estimated sleep duration"),
        (73, "Time awake after falling asleep"),
        (6480, "Night-to-night variation in sleep duration"),
        (6481, "Variation in sleep onset"),
        (7066, "Variation in sleep midpoint"),
        (911, "Five rapid chair rises"),
        (6472, "Six-minute walk distance"),
        (165, "Reaction time"),
        (7479, "Variation in reaction time"),
        (884, "Mini-Mental State Examination"),
        (866, "Animal naming"),
        (867, "Delayed word recall"),
        (868, "Immediate word recall"),
    ]
    hrv = [
        (13, "SDNN"),
        (6462, "RMSSD"),
        (6463, "pNN50"),
        (6465, "High-frequency power"),
        (6466, "Low-frequency power"),
        (7113, "Low-to-high frequency ratio"),
    ]
    split = [
        (7074, "Sum of the best grip in each hand"),
        (7085, "Triglyceride–glucose index × waist-to-height ratio"),
        (85, "Fasting glucose"),
        (951, "Fasting insulin"),
        (6603, "Insulin resistance (HOMA-IR)"),
        (966, "Two-hour glucose"),
        (7084, "Triglyceride–glucose index"),
        (131, "Vitamin B12"),
        (1222, "Apolipoprotein A-I"),
        (1226, "Cholesterol ratio"),
    ]

    def table(title, pairs, one=False):
        lines = [f"| {title} | Men | Women |", "|---|---:|---:|"]
        for k, label in pairs:
            rows = e.both(k)
            assert all(r and r["p"] is not None for r in rows) and sum(
                r["predicts"] for r in rows
            ) == int(one), k
            cells = [("Pass · " if r["predicts"] else "") + probability(r["q"]) for r in rows]
            lines.append(f"| {e.mark(k, label)} | {cells[0]} | {cells[1]} |")
        return "\n".join(lines)

    m, w = [r["winning"] for r in e.both(6472)]
    fast = e.both(6860)
    assert all(r["p"] is None for k in (6860, 1096) for r in e.both(k))
    assert ldl[0]["p"] == ldl[1]["p"]
    transfer = e.both(1454)
    assert transfer[0]["p"] is None and not transfer[1]["predicts"]
    return f"""**{e.mark(93, "Calculated LDL cholesterol")} came close.** After accounting for the search over follow-up times, its p-value was {probability(ldl[0]["p"])} in each sex. After accounting for the other biomarkers too, the values were {pair(ldl, "q")} in men and women, respectively. Both missed 0.05. The [uncertainty from the shuffles]({e.url}#test/93) spans that cutoff in both sexes.

**{e.mark(98, "Apolipoprotein B")} fell well short.** Even before the second correction the p-values were {pair(apob, "p")}. After it they were {pair(apob, "q")}. This test concerns survival from all causes. It cannot settle the value of either blood test for assessing cardiovascular risk.

The tables show the adjusted p-values (*q*). Smaller values mean stronger evidence. None of these measurements reached 0.05 in either sex.

{table("Measurement", examples)}

For the **six-minute walk**, the best-supported follow-up time left just {m["n"]} men with {m["deaths"]} deaths and {w["n"]} women with {w["deaths"]} death. That gives us very little information about how walking distance relates to survival.

**Heart rate variability.** We tested six ways of measuring the variation between heartbeats. None passed. RMSSD came closest in men and low-frequency power in women.

{table("Measure of heart rate variability", hrv)}

**One sex only.** Maximum grip passed in both sexes, but adding the best readings from the two hands passed only in men. The reverse happened with several measures of glucose metabolism. A difference in the strength of evidence does not establish a difference between the sexes.

{table("Measurement", split, True)}

In women, {e.mark(1454, "transferrin")} and the triglyceride–glucose index multiplied by waist-to-height ratio each had *q* = {transfer[1]["q"]:.5f}. Both narrowly missed the cutoff. In men, only the second test had enough data to run.

**Too little information to run the test.** We had only {ill} people with {e.mark(1096, "cortisol")} measurements. For {e.mark(6860, "fast walking speed")}, follow-up began after the walk for {sum(r["delayed"] for r in fast)} of {sum(r["n"] for r in fast)} people. Including them from the day of the walk would credit them with time they had to survive to enter follow-up.

[All results, including tests we couldn’t estimate](../research/decisions.md)"""


def conflicts(e):
    def point(k, s):
        return e.reviews[k, s]["profile"]["point"]

    def pair(k):
        return f"{point(k, 1)} in men and {point(k, 2)} in women"

    def cite(k, s, doc, label):
        source = e.reviews[k, s]["source"]
        assert source["doc"] == doc
        return f"[{label}]({source['url']})"

    rows = [
        (
            19,
            "Body weight",
            "Both",
            f"Survival rose with weight up to {pair(19)}. This includes gains from a healthy weight that {cite(19, 1, 58, 'WCRF advises avoiding')}.",
        ),
        (
            27,
            "Body mass index",
            "Both",
            f"Survival rose across the healthy BMI range toward {pair(27)}. {cite(27, 1, 58, 'WCRF')} advises staying near the lower end of 18.5–24.9.",
        ),
        (
            95,
            "Total cholesterol",
            "Both",
            f"Survival rose above 200 mg/dL, up to {pair(95)}. The {cite(95, 1, 41, 'Alzheimer’s Association')} promotes untreated levels below 200 in prevention counseling.",
        ),
        (
            96,
            "Non-HDL cholesterol",
            "Both",
            f"Survival rose toward {pair(96)}. {cite(96, 1, 30, 'Japanese prevention guidance, Step 4C')} aims below 170 at moderate risk and below 150 at high risk.",
        ),
        (
            20,
            "Waist circumference",
            "Men",
            f"Survival rose as waist size increased past the {cite(20, 1, 31, 'Brazilian guideline’s')} 102 cm limit toward {point(20, 1)}.",
        ),
        (
            31,
            "Waist-to-height ratio",
            "Men",
            f"The rise continued past {cite(31, 1, 32, 'half one’s height')} to {point(31, 1)}.",
        ),
        (
            6636,
            "Relative fat mass",
            "Men",
            f"Another way to express waist relative to height. In men, {cite(6636, 1, 32, 'a ratio of 0.50')} converts to 24%. Survival rose beyond it to {point(6636, 1)}.",
        ),
        (
            126,
            "Ferritin",
            "Women",
            f"Survival rose as ferritin fell to {point(126, 2)}, well into the [iron deficiency range]({DOCUMENTS[7]['url']}). {cite(126, 2, 8, 'ESPEN')} advises correcting deficiency in older adults. In men the evidence stopped at {point(126, 1)}.",
        ),
    ]
    actual = {(k, s) for (k, s), r in e.reviews.items() if r["judgment"] == "opposite"}
    covered = {(k, s) for k, _, group, _ in rows for s in (1, 2) if group in ("Both", SEX[s])}
    assert actual == covered, actual ^ covered
    lines = ["| Biomarker | Excluded in | Where the directions disagree |", "|---|---|---|"]
    for k, label, group, reason in rows:
        side = "women" if group == "Women" else "men"
        lines.append(f"| [{label}]({e.url}#review/{k}/{side}) | {group} | {reason} |")
    return "\n".join(lines)


def direction(e):
    total = len(e.reviews)
    tallies = Counter(r["judgment"] for r in e.reviews.values())
    men, women = (e.reviews[31, s] for s in (1, 2))
    assert men["judgment"] == "opposite" and women["judgment"] == "aligned"
    assert all(e.reviews[109, s]["judgment"] == "silent" for s in (1, 2))
    assert men["context"]["age"] == women["context"]["age"] == 60
    return f"""# {TITLES["direction"]}

[NICE advises adults to keep their waist below half their height]({men["source"]["url"]}). For men aged 60, our fitted curve predicted longer survival at a waist-to-height ratio of {men["profile"]["point"]} than at 0.50. For a man 180 cm tall, that’s a waist of about {round(float(men["profile"]["point"]) * 180)} cm versus 90 cm.

**{QUESTION}**

We dropped the [men’s result]({e.url}#review/31/men). In [women]({e.url}#review/31/women), a smaller waist went with longer survival down to a ratio of {women["profile"]["point"]}. Below that, the evidence was too weak to tell. We kept the women’s result.

A recommendation to measure [creatinine]({e.url}#review/109/men) helped it pass Step 9. We found no advice to change it in the opposite direction, so it also passed here. That doesn’t make lower creatinine a treatment goal.

### Painful losses

{conflicts(e)}

These comparisons use the fitted curves at age 60. They compare different people. They cannot tell us what would happen if one person changed a measurement.

We checked {total} relationships separately by sex. We found [opposing advice in {tallies["opposite"]}]({e.url}#step-13/opposite), [support in {tallies["aligned"]}]({e.url}#step-13/aligned) and [no applicable direction in {tallies["silent"]}]({e.url}#step-13/silent). Some [source texts](../research/sources.md) were incomplete. A second reading agreed on {e.agreement["overall"]["same_decision"]} of {total} decisions.

[Compare the two readings](../research/agreement.md) · [See the passages and decisions](../research/medical.md)

{ending(e, 13)}

The [published equations]({e.source}) use the [screening that produced them]({e.source.replace("/tree/", "/blob/")}/docs/direction.md).

[Continue with the published clock → {e.clock}, Step 14]({e.source.replace("/tree/", "/blob/")}/docs/model.md)
"""
