"""Read the scoring investigation in order or follow one calculation to its inputs."""

from html import escape

import numpy as np

from research.selection.guide import SITE

from .composition import DERIVATIONS, STAGES, band, number
from .explorer import input_groups
from .labels import FIELDS, LABELS
from .metadata import BASE, CALCULATOR
from .text import equation, letter


def table(head, rows):
    return "\n".join(
        "| " + " | ".join(map(str, line)) + " |"
        for line in [head, ["---"] + ["---:"] * (len(head) - 1), *rows]
    )


def chart(title, items, labels=None, *, bars=False, base=0):
    return dict(title=title, items=items, labels=labels, bars=bars, base=base)


def charts(s):
    m, w = s.clocks
    hand = m.terms_by_id[53]
    xx = np.linspace(*hand["bounds"], 130)
    z = m.raw(53, xx)
    masks = [t for t in s.masks if t["mask"] == "Random half"]
    a, b = [list(c.terms_by_id).index(i) for c, i in [(m, 53), (m, 7074)]]
    return {
        15: chart(
            "How often did the score rank the pair correctly?",
            [
                ("Men", [m.comparison["audit"]["models"][i][0] * 100 for i in ("1", "16", "13")]),
                ("Women", [w.comparison["audit"]["models"][i][0] * 100 for i in ("1", "16", "13")]),
            ],
            ["Simple average", "Our formula", "Joint refit"],
            bars=True,
            base=50,
        ),
        16: chart(
            "What the second hand adds to the score",
            [("Combined grip contribution", [(i, m.effect(7074, 50 + i)) for i in range(5, 51)])],
            "Weaker hand (kgf), with the stronger hand at 50 kgf",
        ),
        17: chart(
            "Men’s grip strength · score before calibration",
            [("Annualized score", list(zip(xx, z, strict=True)))],
            "Best grip (kgf)",
        ),
        18: chart(
            "How much influence does each grip curve keep?",
            [
                ("Before discount", [1, 1]),
                ("After discount", [m.terms[a]["discount"], m.terms[b]["discount"]]),
            ],
            ["Stronger hand", "Both hands combined"],
            bars=True,
        ),
        19: chart(
            "C-index by number of readings supplied",
            [(c.sexes, list(enumerate(c.budget["c"], 1))) for c in s.clocks],
            "Number of readings allowed",
            base=0.5,
        ),
        20: chart(
            "How often did the model’s 95% range include the hidden contribution?",
            [("Expected", [95, 95]), ("Observed", [t["coverage_95_pct"] for t in masks])],
            ["Men", "Women"],
            bars=True,
            base=75,
        ),
        21: chart(
            "C-index on the two test samples",
            [
                (c.sexes, [c.perf[k]["estimates"]["score"]["c"] for k in ("audit", "later")])
                for c in s.clocks
            ],
            ["Internal test", "Later US surveys"],
            bars=True,
            base=0.5,
        ),
        22: chart(
            "What fraction at each age scored below the example?",
            [("Men", list(enumerate(m.ref["worked"][1]["fractions"], 18)))],
            "Age in the reference population",
        ),
    }


def draw(plot):
    colors = ["#107165", "#69498a"]
    texts = []
    lines = []
    bars = []

    def txt(x, y, label, anchor="start", color="#324d61", bold=0):
        texts.append((x, y, str(label), anchor, color, bold))

    def line(points, ink, weight):
        lines.append((points, ink, weight))

    txt(28, 31, plot["title"], "start", "#103547", 1)
    values = plot["items"]
    floor = plot["base"]
    for j, (name, _) in enumerate(values):
        color = colors[j]
        line([(29 + j * 245, 58), (50 + j * 245, 58)], color, 4)
        txt(59 + j * 245, 63, name, color=color)
    if plot["bars"]:
        n = len(plot["labels"])
        top = max(max(q) for _, q in values)
        for i, name in enumerate(plot["labels"]):
            x = 74 + 685 * (i + 0.5) / n
            txt(x, 278, name, "middle")
            for j, (_, vals) in enumerate(values):
                v = vals[i]
                y = 247 - (v - floor) / (top - floor) * 139
                u = x + (j - 0.5) * 73
                bars.append((u - 34, y, 68, 247 - y, colors[j]))
                txt(u, y - 9, f"{v:.2f}%" if v > 1 else f"{v:.3f}", "middle", colors[j], 1)
        txt(68, 252, f"{floor:g}%" if floor > 1 else floor, "end")
        line([(74, 247), (759, 247)], "#92acb6", 1)
    else:
        points = np.vstack([p for _, p in values])
        left, right = min(points[:, 0]), max(points[:, 0])
        high = max(points[:, 1])
        for t in (0, 0.5, 1):
            y = 232 - t * 140
            txt(70, y + 5, f"{floor + t * (high - floor):.3g}", "end")
            line([(80, y), (761, y)], "#cfdddf", 1)
        for t in (0, 0.25, 0.5, 0.75, 1):
            txt(80 + 681 * t, 254, f"{left + t * (right - left):.3g}", "middle")
        txt(421, 286, plot["labels"], "middle")
        for j, (_, series) in enumerate(values):
            line(
                [
                    (
                        80 + 681 * (x - left) / (right - left),
                        232 - (y - floor) / (high - floor) * 140,
                    )
                    for x, y in series
                ],
                colors[j],
                3,
            )
    return texts, lines, bars


def svg(plot):
    texts, lines, bars = draw(plot)
    s = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 306" width="800" height="306" font-family="Arial,sans-serif">',
        '<rect width="800" height="306" fill="#f8faf9"/>',
    ]
    for x, y, w, h, fill in bars:
        s.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w}" height="{h:.2f}" fill="{fill}"/>')
    for p, col, sw in lines:
        path = " ".join(f"{x:.2f},{y:.2f}" for x, y in p)
        s.append(
            f'<polyline points="{path}" stroke="{col}" stroke-width="{sw}" fill="none" stroke-linejoin="round"/>'
        )
    for x, y, v, a, c, b in texts:
        s.append(
            f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{a}" fill="{c}" font-weight="{700 if b else 400}" font-size="{19 if y == 31 else 15}">{escape(v)}</text>'
        )
    return "\n".join(s + ["</svg>", ""])


def budget_rows(c):
    top = c.budget["c"][-1]
    for i, (key, v) in enumerate(zip(c.budget["order"], c.budget["c"], strict=True), 1):
        yield [i, FIELDS[key][0], f"{v:.4f}", f"{(v - 0.5) / (top - 0.5):.1%}"]


def receipts(c):
    for t, x, a in zip(c.terms, c.x, c.full["contributions"], strict=True):
        k = t["metric"]
        yield [
            f"[{t['name']}]({SITE}#m{k})",
            number(x),
            LABELS[k][2],
            f"{c.raw(k, x):.5f}",
            f"{t['calibration_pairs']:,}",
            f"{t['multiplier']:.7g}",
            f"{t['discount']:.5f}",
            f"{a:.7f}",
        ]


def inputs(c):
    return [
        [FIELDS[k][0], number(c.values[k]), FIELDS[k][1]]
        for keys in input_groups(c.fields).values()
        for k in keys
    ]


def specification(c):
    scale = c.model["scale"]
    ticks = scale["ticks_per_score"]
    a = int(c.full["score"] * ticks)
    pos = a - scale["first_tick"]
    lo, hi = scale["years"][pos : pos + 2]
    return f"""# {c.sexes} · {len(c.fields)} readings and {len(c.terms)} curves

The [calculator]({CALCULATOR}?sex={c.side}) uses this fictional profile for **Load example**. Its score is **{c.full["score"]:.6f}**, equivalent to **{c.full["years"]:.1f} reference years**.

## Input readings

{table(["Measurement", "Example", "Unit"], inputs(c))}

## Calculated values

{table(["Biomarker", "Calculation in the units above"], [[t["name"], DERIVATIONS[t["metric"]]] for t in c.terms if t["metric"] in DERIVATIONS])}

## How the curves add up

Each link opens the curve. “Pairs” counts the training comparisons in which both people had the measurement. We used those pairs to learn the multiplier. Multiply the annualized score by the multiplier and discount, then divide by the sum of all discounts ({sum(t["discount"] for t in c.terms):.6f}). Add the final column before rounding.

{table(["Biomarker", "Reading", "Unit", "Annualized", "Pairs", "Multiplier", "Discount", "Contribution"], receipts(c))}

The contributions sum to **{c.full["score"]:.6f}**. See [how we handle missing readings](missing.md).

## From the score to years

The [reference table](../studies/scoring/{c.side}.json) gives {lo:.4f} years at a score of {a / ticks:.4f} and {hi:.4f} years at {(a + 1) / ticks:.4f}. Our example lies {c.full["score"] * ticks - a:.1%} of the way between them. Interpolating gives **{c.full["years"]:.1f} reference years**. [How we built the table](years.md)

The list $\\mathbf{{x}}$ contains each reading once. Function ${letter(c.side)}_i$ uses the readings it needs to [calculate](#calculated-values) the contribution in row $i$ of the [curve table](#how-the-curves-add-up).

{equation(c.side, c.model)}

Each dot shows the example profile. Each horizontal axis spans the measured range. The vertical axis runs from zero to the largest contribution in that range, separately for each curve.

![{c.sexes} · All weighted curves](assets/{c.side}.svg)

Each function includes its final coefficient. [Numerical coefficients](../studies/scoring/weights.json) · [Every curve point](../research/selection/curves.jsonl) · [Reference scale and correlations](../studies/scoring/{c.side}.json)
"""


def chapters(s):
    m, w = s.clocks
    plots = charts(s)
    out = {f"docs/assets/step-{i}.svg": svg(v) for i, v in plots.items()}

    def add(i, body):
        title, slug = STAGES[i - 1]
        body = body.strip().replace("{{plot}}", f"![{plots[i]['title']}](assets/step-{i}.svg)")
        onward = (
            f"[Next → {STAGES[i][0]}]({STAGES[i][1]}.md)"
            if i < len(STAGES)
            else f"[Try the calculator]({CALCULATOR}) · [Men’s equation](men.md) · [Women’s equation](women.md)"
        )
        out[f"docs/{slug}.md"] = f"# {title}\n\n{body}\n\n{onward}\n"

    header = ["Approach", "Men", "Women", "Men, later", "Women, later"]
    add(
        15,
        f"""
We have a curve for every biomarker that survived [Step 14](repeatability.md). Each tells us which readings went with shorter survival. How much work is left for the clock to do?

### Try the simplest possible clock

Look up each reading on its curve. Divide the score by the months of follow-up and multiply by 365.25 to express it in days per year. Then take the average. Every biomarker gets one vote.

That last operation is simple. The numbers we average already account for how the relationship bends, how uncertain it is and where a capacity test stops giving extra credit. A straight average of the original measurements would mix litres, kilograms and blood concentrations.

### Let a more flexible model start again

Give a second model exactly the same biomarkers. Let it fit all the curves together, changing their shapes to make better predictions. Test both approaches on the same people and the same pairs.

The **C-index** is the fraction of comparable pairs ranked correctly, with half credit for ties. Chance scores 0.50. The simple average reached **{m.comparison["audit"]["models"]["1"][0]:.4f} in men and {w.comparison["audit"]["models"]["1"][0]:.4f} in women**.

{{{{plot}}}}

Refitting every curve together gained **{m.comparison["audit"]["models"]["13"][3] * 100:.2f} percentage points in men and {w.comparison["audit"]["models"]["13"][3] * 100:.2f} in women**. The paired 95% intervals were {m.comparison["audit"]["models"]["13"][4] * 100:.2f} to {m.comparison["audit"]["models"]["13"][5] * 100:.2f} and {w.comparison["audit"]["models"]["13"][4] * 100:.2f} to {w.comparison["audit"]["models"]["13"][5] * 100:.2f} points respectively.

We decided to keep the curves. Much of the predictive information survives even the simplest combination, and changing a curve could reverse the very relationship we checked against recommendations in Step 13. We can still change how much influence each curve gets.

### How the alternatives compared

The first two columns use the internal test. The last two use later US surveys. Within each column every approach faced the same comparisons. The prior clock used a different panel. The joint refit just above it is the direct test of changing the shapes.

{table(header, [["**" + row[0] + "**", *row[1:]] if row[0] == "Calibration and overlap discount" else row for row in s.methods()])}

The simple average includes estimated contributions. Dropping missing readings instead gives the second row. We’ve seen these test results while deciding how to combine the curves. The comparison is exploratory and cannot isolate how much any single upstream decision contributed. [Methods and paired comparisons](full-results.md) · [Who was tested](performance.md)

### How many measurements does that take?

A man’s best grip is 50 kgf in one hand and 40 kgf in the other. Two tests give us a maximum of **50 kgf** and a combined grip of **90 kgf**. The maximum also enters the sum. A third test would add nothing to that calculation.

{table(["Panel", "Biomarker curves", "Distinct readings", "Complete development records"], [[c.sexes, len(c.terms), len(c.fields), c.perf["complete"]] for c in s.clocks])}

[See every reading](measurements.md). Nobody in development had a complete record. Even a simple average needs a way to handle the blanks.
""",
    )
    add(
        16,
        f"""
Suppose we know the man’s stronger hand managed 50 kgf. We’re missing the second hand. His maximum is known, but we can’t add the two results.

We could drop the combined grip curve. Then two men with identical readings on every other test could get different weights for all those readings simply because one man skipped a test.

### Keep the same equation

We learned how readings vary together in the development sample. When we know only the maximum grip, some values of combined grip become more likely than others.

{{{{plot}}}}

Here are three possible results for the other hand. The curve gives each sum a contribution to the same final score.

{table(["Other hand", "Two hands", "Combined grip contribution"], [[f"{x} kgf", f"{50 + x} kgf", f"{m.effect(7074, x + 50):.7f}"] for x in (30, 40, 50)])}

### Average the contributions

We average the contributions across the whole range of possible readings, giving more weight to likely results. The order matters. On a U-shaped curve, two readings can both score poorly even if their average sits at the best point.

For this man the estimated contribution of combined grip is **{m.contribution(7074, m.hand):.7f}**. With the second hand actually measured at 40 kgf, we’d use **{m.effect(7074, 90):.7f}** instead.

We repeat that calculation for each missing biomarker. We use the readings available to us, without asking for the person’s age or how long they lived. The statistical model estimates missing terms together but cannot guarantee every reconstructed combination is physically exact.

[How we calculate the average](fitting.md#partial-records) · [What happened when we hid real readings](risk-curves.md)
""",
    )
    g = m.terms_by_id[53]
    a, b = 30, 50
    gap = m.raw(53, a) - m.raw(53, b)
    mult = g["multiplier"]
    add(
        17,
        f"""
The men’s grip curve covers {g["month"]} months. The men’s red cell distribution width curve covers {m.terms_by_id[106]["month"]} months. Expressing both as days per year gives them the same units. It doesn’t tell us whether a difference of one unit on each curve is equally informative.

### Start with a pair of readings

{{{{plot}}}}

At 30 kgf the grip curve gives {m.raw(53, a):.3f}. At 50 kgf it gives {m.raw(53, b):.3f}. The gap is **{gap:.3f}**. If the man with weaker grip dies first, the curve ranks this pair correctly. If he outlives the stronger man, it gets the pair wrong.

### Learn how much to trust the gap

If we estimate grip from lung function, a good prediction could just tell us that lung function matters. To learn how much to trust grip itself, we used only the **{g["calibration_pairs"]:,} comparisons** where both men took the grip test.

A small multiplier makes the prediction close to a coin toss. A large one makes it more confident and costs us more when we’re wrong. We chose the multiplier that best balanced those bets.

For grip the fitted multiplier is **{mult:.6f}**. Our gap becomes {gap:.3f} × {mult:.6f} = **{gap * mult:.4f}**. In the model used for calibration, this corresponds to {1 / (1 + np.exp(-gap * mult)):.1%} for the predicted order of this pair. It says nothing about either man’s absolute probability of dying.

### Repeat for each curve

We fit each multiplier separately for men and women using pairs with that measurement. The multiplier changes the size of the gap while preserving every bend and plateau. Expressing the curve in hours instead of days would make the multiplier 24 times smaller and leave the result unchanged.

[The fitting calculation](fitting.md#calibration) · [Every multiplier for men](men.md#how-the-curves-add-up) · [Every multiplier for women](women.md#how-the-curves-add-up)
""",
    )
    t = m.terms_by_id[7074]
    idx = list(m.terms_by_id)
    r = m.model["overlap"][idx.index(53)][idx.index(7074)]
    d = sum(v["discount"] for v in m.terms)
    add(
        18,
        f"""
Imagine copying the grip result into a second column. A simple average would give grip twice the influence. We learned nothing from the copy.

### Give identical information one vote

Start each curve with one vote. Two identical curves that share no information with the rest should get half a vote each. Three copies should get a third each.

For men, the correlation between the scores for maximum grip and combined grip was **{r:.3f}** after accounting for age and study wave. Squaring it gives **{r * r:.3f}**. Either sign of correlation can indicate shared information.

We include estimated scores when calculating overlap. That can make two tests look more alike if one helped us estimate the other.

### Count the overlap with every curve

For each curve we add up its squared correlations with all the curves, including itself. Its correlation with itself is one. Divide one by that sum to get the share it keeps.

{{{{plot}}}}

Maximum grip keeps **{g["discount"]:.3f}** of a vote and combined grip keeps **{t["discount"]:.3f}**. The discount includes their overlap with all the other scores. The discount limits double counting. Some dependence can remain.

### Take the weighted average

The men’s shares add up to {d:.3f}. For the 30 kgf result alone the contribution is

**{m.raw(53, 30):.4f} × {g["multiplier"]:.6f} × {g["discount"]:.4f} ÷ {d:.4f} = {m.effect(53, 30):.6f}.**

Add the contributions. Higher totals predict earlier death. We keep the same shares when readings are missing.

The discount changed the internal C-index by {m.perf["audit"]["deltas"]["score-calibrated"]["diff"] * 100:+.2f} percentage points in men and {w.perf["audit"]["deltas"]["score-calibrated"]["diff"] * 100:+.2f} in women. Both [95% intervals](full-results.md) include zero.
""",
    )

    def crossing(c):
        v = c.budget["c"]
        goal = 0.5 + 0.95 * (v[-1] - 0.5)
        k = c.budget["targets"]["95"]
        return [c.sexes, f"{v[-1]:.4f}", f"{goal:.4f}", k, f"{v[k - 1]:.4f}"]

    add(
        19,
        f"""
A shorter list of tests is useful if it tells us nearly as much. We can try shorter lists without removing a single curve from the equation.

### Decide which reading to ask for next

We start with no results. At each turn we add the reading that lets us recover the most variation in the full score by a linear estimate. A new reading can also unlock a calculation that requires two ingredients. We repeat until every reading is available.

### Test each length

We used five-fold cross-validation. Four groups taught us which readings to request and how to combine them. We tested each length on the remaining group and rotated that role through all five.

The individual mortality curves had already been learned from the development sample. This tests the choice of readings given those curves. The separate test samples are in [Step 21](performance.md).

{{{{plot}}}}

### Measure the gain over chance

For men the full score reached {m.budget["c"][-1]:.4f}. Random guessing gives 0.5000. Keeping 95% of the gain means reaching **0.50 + 0.95 × ({m.budget["c"][-1]:.4f} − 0.50) = {crossing(m)[2]}**.

{table(["Panel", "Full C-index", "Goal", "First length", "C-index there"], [crossing(c) for c in s.clocks])}

This is the first crossing along the tested order. A different combination could do better. We kept the same people in every comparison, including people missing all the requested tests. They receive a common estimate in this exercise. The calculator requires at least one usable result.

[Which readings entered at each length](full-results.md#reading-order). The full equation stays in place at every length. An individual’s uncertainty depends on which readings are missing.
""",
    )
    add(
        20,
        f"""
Two people can both skip ten tests. If one skips ten tests that closely track their other results, we should know more about that person’s score.

### Fill the gaps many ways

For each partial profile we draw 10,000 possible sets of missing readings. We draw related measurements together. We score each set using the same curves, including their U-shaped portions and plateaus.

The standard deviation of those totals is our estimate of uncertainty from missing readings. The more the totals spread out, the less sure we are of the full score.

{table(["Fictional man", "Estimated score", "Missing-data SD"], [[label, f"{p['score']:.5f}", f"{p['sd']:.5f}"] for label, p in [("Maximum grip alone", m.hand), (f"First {m.budget['targets']['95']} readings", m.short), ("Complete profile", m.full)]])}

The last zero means that we know the score exactly. We still don’t know when this person will die.

### Hide readings we actually have

We hid half the available groups of measurements at random. We then compared the estimated contributions of just the hidden readings with the contributions we could calculate from the actual results. Nobody had every reading, so the test can’t tell us how well we recover the entire score.

{{{{plot}}}}

The nominal 95% range covered **{masks_text(s)}**. Higher uncertainty consistently went with larger errors, but the ranges missed too often. We show the model’s spread directly and make no promise of 95% coverage.

[All masking experiments](../studies/scoring/uncertainty.md) · [How we kept the curves intact](curves.md)
""",
    )

    def testrow(c, k):
        p = c.perf[k]
        return [
            c.sexes,
            "Internal" if k == "audit" else "Later",
            f"{p['n']:,}",
            f"{p['deaths']:,}",
            f"{p['observed']:.1%}",
            band(p["estimates"]["score"]),
        ]

    add(
        21,
        f"""
The score is meant to rank people by mortality risk. For each pair we need to know who died first. If we lose contact with one person while both are alive, the pair can’t settle the question.

### Count the comparisons we can settle

A higher score for the person who died first earns one point. Equal scores earn half a point. We compare within sex and study wave, use the sampling weights and give less credit to comparisons where age already makes the order easy to predict.

We kept {m.perf["audit"]["pairs"]:,} comparable pairs of men and {w.perf["audit"]["pairs"]:,} pairs of women in the internal test. People appear in many pairs. Our intervals account for that dependence and for the sampling design.

### Try the score on two groups

We reserved people within the contributing studies and set aside the 2015–18 US surveys as a later test. Neither group trained the score. We have seen both sets of results while developing the method, so both comparisons are exploratory.

{table(["Panel", "Test", "People", "Deaths", "Terms observed", "C-index (95% CI)"], [testrow(c, k) for k in ("audit", "later") for c in s.clocks])}

{{{{plot}}}}

The later surveys have shorter follow-up and fewer deaths. Their higher C-indices don’t establish that the score has improved. The two groups faced different comparisons.

**No one in either test supplied every reading.** These results apply to records with estimated contributions. Performance with every test measured is unknown.

[Paired differences, shorter records and age checks](full-results.md)
""",
    )
    p = m.ref["worked"][1]
    total = sum(p["fractions"])
    add(
        22,
        f"""
Take a score near the middle of the men’s reference sample, **{p["score"]:.6f}**. How many years does it represent?

### Compare him with men at each age

We used {m.ref["n"]:,} men and {w.ref["n"]:,} women examined in US health surveys. For each age from 18 through 79, we count the fraction of the reference group with a lower score.

{table(["Reference age", "Fraction below his score", "Years contributed"], [[a, f"{p['fractions'][a - 18]:.1%}", f"{p['fractions'][a - 18]:.3f}"] for a in (25, 40, 55, 70, 79)])}

{{{{plot}}}}

If his score is higher than everyone’s at one age, that age contributes a full year. If it is lower than everyone’s, it contributes nothing. Adding all 62 fractions gives **{total:.3f} years**.

### Continue past the oldest reference age

The public data group many older ages together. Starting at 80, we project the distributions observed in the seventies using the trend in median scores from 55 to 79. This adds {p["tail"]:.3f} years for this score. The farther the projection extends, the less certain it becomes.

**18 + {total:.3f} + {p["tail"]:.3f} = {18 + total + p["tail"]:.1f} years.**

### Whose age enters the calculation?

Age helps us estimate missing readings for the reference population. Each survey participant represents 1,024 possible profiles. A visitor’s own score uses measurements alone. Two people of the same sex with the same readings receive the same result at any adult age.

These are reference years. They do not estimate years left to live. The reference includes test participants and the conversion has no independent validation. [All annual estimates](reference.md) · [Limits of interpretation](interpretation.md)
""",
    )
    out.update(supplement(s))
    for c in s.clocks:
        out[f"docs/{c.side}.md"] = specification(c)
    return out


def masks_text(s):
    return " and ".join(
        f"{m['coverage_95_pct']:.1f}% of {int(m['people']):,} {m['sex'].lower()}"
        for m in s.masks
        if m["mask"] == "Random half"
    )


def supplement(s):
    m, w = s.clocks

    def deltas(c):
        for label, key in [("Internal", "audit"), ("Later", "later")]:
            for test, b in c.perf[key]["deltas"].items():
                yield [
                    c.sexes,
                    label,
                    test.split("-")[1],
                    f"{100 * b['diff']:+.2f} ({100 * b['lo']:+.2f} to {100 * b['hi']:+.2f})",
                ]

    detail = []
    for i, name in ((1, "Internal test"), (2, "Later surveys")):
        key = ("audit", "later")[i - 1]
        rows = []
        from .composition import METHODS

        for j, label in METHODS:
            row = [label]
            for c in s.clocks:
                a, b, d, e, f, g = c.comparison[key]["models"][str(j)]
                row.extend(
                    [
                        f"{a:.4f} ({b:.4f}–{d:.4f})",
                        f"{100 * e:+.2f} ({100 * f:+.2f} to {100 * g:+.2f})" if j != 1 else "—",
                    ]
                )
            rows.append(row)
        detail.append(
            "### "
            + name
            + "\n\n"
            + table(
                ["Method", "Men · C (95% CI)", "Δ points", "Women · C (95% CI)", "Δ points"], rows
            )
        )

    def control(c, key):
        v = c.perf[key]
        return [
            c.sexes,
            "Internal" if key == "audit" else "Later",
            f"{v['n']:,}",
            f"{v['median_followup']:.1f}",
            f"{v['estimates']['age']['c']:.4f}",
            band(v["estimates"]["short"]),
            v["empty_short"],
            f"{v['refitted_age_adjustment']:.4f}",
        ]

    full = f"""# Comparing the mortality scores

[Why we kept the individual curves](model.md) · [Tests and limitations](performance.md)

Each difference is relative to the simple average, in percentage points with a paired 95% interval. Intervals account for shared participants, sampling clusters and strata. They describe uncertainty conditional on the fitted equations. They omit selection and imputation uncertainty and have no correction for comparing methods. Both test groups informed research decisions.

{detail[0]}

{detail[1]}

### What differed

- We averaged the annualized scores, averaged only observed scores, took the square root of their mean square, and averaged the negative log fraction of measured development scores at least as adverse (with one added to numerator and denominator).
- We also tried discounting overlap alone, calibrating curves separately, and doing both. Both calibrated models learn each multiplier from measured pairs only. The overlap calculation and personal scoring include estimated contributions.
- Cox regression weights were nonnegative. We allowed different baseline hazards by wave and accounted for entry, tied deaths, sampling weights and age. We tried the individual scores, principal components, multiple factor analysis, elastic net, ridge and lasso. Five development folds selected tuning settings with the individual curves held fixed.
- Joint pairwise weights let the curves compete for weight. The joint spline refit also let their shapes change. It used the full eligible panel with shared smoothing. The [prior equation]({BASE}/tree/v2026-12-29.1) started from a different pool and used its own reconstruction.
- The [complete numerical comparison](../studies/scoring/comparison.json) uses the same age adjustment and pairs for every method. Later surveys had few deaths and different follow-up.

### What the two adjustments bought us

Our score minus the comparison score, in C-index percentage points. “Short” allows only the readings up to the first 95% crossing. “Calibrated” omits the overlap discount.

{table(["Panel", "Sample", "Comparison", "Difference (95% CI)"], [r for c in s.clocks for r in deltas(c)])}

### Checks on age and coverage

Follow-up is the median in years. The age column uses age alone as a predictor after adjustment. Empty counts people with none of the shorter list available. We assigned them the unconditional estimate for this comparison. The last column repeats evaluation of the full score with the age adjustment re-estimated from this panel’s development records.

{table(["Panel", "Sample", "People", "Follow-up", "Age", "Short list C (95% CI)", "Empty", "Refitted adjustment"], [control(c, k) for c in s.clocks for k in ("audit", "later")])}

An age-only C-index of 0.50 would indicate perfect balance on that check. The later male sample shows the largest departure. Age adjustment cannot make populations interchangeable.

## Reading order

The list is the order chosen on all development records. C-indices use separate orders learned in the training portion of each fold. Gain is (C − 0.5) divided by the corresponding full-list difference. These averages need not improve at every single addition.

### Men

{table(["Readings", "Added", "C-index", "Gain kept"], budget_rows(m))}

### Women

{table(["Readings", "Added", "C-index", "Gain kept"], budget_rows(w))}
"""
    years = """# Annual reference distributions

The score column is the weighted median after drawing 1,024 possible profiles per respondent with age known. The years column instead converts the weighted median of personal scores calculated without age. Intervals resample survey units 2,000 times and hold the fitted score fixed. A reading in years need not equal chronological age even at the median.

"""
    for c in s.clocks:
        years += (
            f"## {c.sexes}\n\n"
            + table(
                ["Age", "Respondents", "Median score", "Median in years", "95% interval"],
                [
                    [
                        v["age"],
                        v["n"],
                        f"{v['median']:.5f}",
                        f"{v['typical']:.1f}",
                        f"{v['lo']:.1f}–{v['hi']:.1f}",
                    ]
                    for v in c.ref["annual"]
                ],
            )
            + f"\n\nProjection slope {c.model['scale']['slope']:.6f} score units per year (95% interval {c.ref['interval'][0]:.6f}–{c.ref['interval'][1]:.6f}).\n\n"
        )
        years += (
            "| Example score | Sum of ages 18–79 | Projected contribution | Reference years |\n|---|---:|---:|---:|\n"
            + "".join(
                f"| {p['score']:.7f} | {sum(p['fractions']):.4f} | {p['tail']:.4f} | {p['years']:.2f} |\n"
                for p in c.ref["worked"]
            )
            + "\n"
        )
    groups = input_groups(set(m.fields) | set(w.fields))
    fields = [k for keys in groups.values() for k in keys]
    measurements = f"""# Measurements behind the equations

The full panels need **{len(m.fields)} readings for men and {len(w.fields)} for women**. A reading may enter more than one calculation. Only enter tests you have, in the stated units.

{table(["Reading", "Unit", "Men", "Women"], [[FIELDS[k][0], FIELDS[k][1], *["✓" if k in c.fields else "—" for c in s.clocks]] for k in fields])}

Use the best valid effort across hands for maximum grip and the best effort of the other hand for the weaker hand. Record fasting and random samples separately. Enter volume in litres and peak flow in litres per minute. Use the average of resting blood pressure readings. The [guide]({SITE}#step-14/kept) gives the measurement context.

[Men’s calculations](men.md) · [Women’s calculations](women.md)
"""
    fitting = """# How the calculation works

## Calibration

For a measured reading x, interpolate the [Step 13 score grid](../research/selection/curves.jsonl) linearly. Keep the endpoint value beyond its outermost grid point. Subtract the lowest fitted score within measured support and multiply by 365.25 divided by the selected follow-up in months. We keep the uncertainty penalty and every capacity plateau. Call the resulting number f.

For each biomarker, use only development pairs where both people have a measured result or a value calculated from measured ingredients. Apply the same rule inside every training fold. People with other missing tests still qualify. We require overlapping follow-up. The shorter interval must end in death before the other interval ends. Set D equal to f for the earlier death minus f for the other person. We fit each nonnegative multiplier w separately by minimizing the weighted average of log(1 + exp(−wD)). There is no intercept.

Within a study wave, each examination weight is divided by the wave average. Multiply both weights and then multiply by twice the modeled probability of the reverse order given age alone. The age model uses a continuous age spline estimated from development records. We use all usable follow-up here. The earlier duration search determined the shape, not which deaths could teach us its multiplier.

## Shared information

On the training sample, remove age and wave trends from the completed scores. Compute weighted correlations r. Each curve’s discount d is one divided by the sum of its squared correlations, including its correlation with itself. Its final coefficient is w × d divided by the sum of the discounts. Multiply that coefficient by the original annualized score. The analysis adjusts for age while learning these constants. Personal scoring uses the constants alone.

## Partial records

Transform each known biomarker to the development scale, using its logarithm where specified, and limit its influence on estimation to the fitted robust range. Direct contributions still use the original reading. Let O and M denote the known and missing positions in the correlation matrix R. With standardized known readings z, the missing part has mean and covariance

$$
B=(R_{OO}+0.05 I)^{-1}R_{OM},\\qquad \\mu=zB,\\qquad V=R_{MM}-R_{MO}B.
$$

The diagonal addition stabilizes the solve for related measurements. Average each missing contribution using 13 normal quadrature points, transforming back and limiting estimated readings to development support. For the spread, jointly draw 10,000 vectors with that mean and covariance. This models relationships between terms, including derived ones. A lone ingredient that completes no term supplies no conditioning information. A simulated pair of terms need not agree exactly on a shared ingredient. See [what we could check](../studies/scoring/uncertainty.md).

## Number of readings

Given the covariance matrix of weighted contributions and their covariances with the total, take the subset unlocked by a proposed collection of readings. Regress the full score on this subset. At each step add the field that maximizes explained variance, breaking ties by field key. Relearn the order, estimation, multipliers, age adjustment and discounts in each development fold. Pool C-indices by comparable-pair weight. The original eligibility decisions and curve shapes stay fixed.

## Conversion to years

We place the score in the survey-weighted distribution for each completed age. Include ages 18–79 from NHANES III and continuous waves through 2018. Fit age trends in development and use them in the reference only. Draw related missing terms together, keeping measurements fixed, enforcing shared formulas where ingredients are available and rejecting incompatible draws. This step uses respondent ages. Individual scoring never does.

Sum the 62 fractions strictly below the score and add 18. From age 80, advance each distribution from ages 70–79 at the fitted median-score slope from ages 55–79. Integrate the projected fraction below the score and average the ten projections. The calculator interpolates the resulting scale at 0.0005 score intervals. Its upper continuation is linear.

[Equations and numerical evidence](../studies/scoring/README.md) · [Reproduce the calculation](../studies/scoring/reproduce.md)
"""
    limits = f"""# What the result means

The score ranks mortality risk in comparisons adjusted for age. The number in years describes where that score sits in the reference population. Neither tells you how long you will live or how much longer you would live after changing a result.

**Young adults.** For 18–19-year-olds the median reading was {m.ref["checks"]["young"]["median"]:.1f} years in men and {w.ref["checks"]["young"]["median"]:.1f} in women. A large gap between the displayed number and your calendar age need not mean unusually poor health. The [annual results](reference.md) show substantial compression even beyond age 20.

**Older adults.** The conversion projects beyond age 79. It assumes the median score continues rising at the same rate. Extreme readings can move a result far beyond observed ages.

**Partial records.** Estimates tend toward typical values. Adding a test can change your result even if your health is unchanged. The uncertainty shown covers missing measurements only. The calculation has no validation on complete panels, in pregnancy, or as an individual treatment goal.

[Study performance](performance.md) · [Missing readings](risk-curves.md)
"""
    curves = (
        """# From one biomarker to its contribution

The [interactive guide]("""
        + SITE
        + """#step-14/kept) shows the measured range, fitted shape and extensions. We keep the uncertainty adjustment and flatten the better end of capacity curves. Multiplying the curve by a positive constant preserves all turning points, flat stretches and orderings.

The calculator displays the contribution after calibration and the overlap discount. Beyond the fitted grid, it uses the last grid value. This limits extrapolation. A fitted minimum is an observational finding and cannot establish a treatment target.

[How we screened the curves](../research/selection/methods.md) · [Men’s coefficients](men.md#how-the-curves-add-up) · [Women’s coefficients](women.md#how-the-curves-add-up)
"""
    )
    return {
        "docs/" + name + ".md": body.strip() + "\n"
        for name, body in [
            ("reference", years),
            ("fitting", fitting),
            ("curves", curves),
            ("measurements", measurements),
            ("interpretation", limits),
            ("full-results", full),
        ]
    }
