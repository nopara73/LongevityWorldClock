"""Read the scoring investigation in order or follow one calculation to its inputs."""

from html import escape

import numpy as np

from research.selection.guide import SITE

from .composition import DERIVATIONS, STAGES, band, number
from .explorer import input_groups
from .labels import FIELDS, LABELS
from .metadata import CALCULATOR
from .text import equation, letter

YOUNG_ADULT_LIMIT = (
    "In our reference sample, median clock scores were lowest around age 30. "
    "Adults around 20 typically scored older. We don’t know why. "
    "The scores alone can’t tell us at what age mortality is lowest."
)


def table(head, rows, *, center=False):
    align = ":---:" if center else "---:"
    return "\n".join(
        "| " + " | ".join(map(str, line)) + " |"
        for line in [head, ["---"] + [align] * (len(head) - 1), *rows]
    )


def chart(title, items, labels=None, *, bars=False, base=0, unit=""):
    return dict(title=title, items=items, labels=labels, bars=bars, base=base, unit=unit)


def difference(value):
    points = 100 * value
    return f"{points:+.2f}" if round(points, 2) else "0.00"


def overlap_effect(clock):
    change = clock.perf["audit"]["deltas"]["score-calibrated"]
    value = difference(change["diff"])
    if value == "0.00":
        return "less than 0.01"
    return value


def charts(s):
    m, w = s.clocks
    hand = m.terms_by_id[53]
    xx = np.linspace(*hand["bounds"], 130)
    z = m.raw(53, xx)
    masks = [t for t in s.masks if t["mask"] == "Random half"]
    a, b = [list(c.terms_by_id).index(i) for c, i in [(m, 53), (m, 7074)]]
    return {
        16: chart(
            "How often did the score rank the pair correctly?",
            [
                ("Men", [m.comparison["audit"]["models"][i][0] * 100 for i in ("1", "15", "16")]),
                ("Women", [w.comparison["audit"]["models"][i][0] * 100 for i in ("1", "15", "16")]),
            ],
            ["Simple average", "Calibrated", "Whole clock"],
            bars=True,
            base=50,
            unit="%",
        ),
        17: chart(
            "One urine albumin result, different concentrations",
            [("Ratio contribution", [(i, m.effect(118, 1500 / i)) for i in range(20, 251)])],
            "Urine creatinine (mg/dL), with urine albumin at 15 mg/L",
        ),
        18: chart(
            "Men’s grip strength · score before calibration",
            [("Annualized score", list(zip(xx, z, strict=True)))],
            "Best grip (kgf)",
        ),
        19: chart(
            "How much influence does each grip curve keep?",
            [
                ("Before discount", [1, 1]),
                ("After discount", [m.terms[a]["discount"], m.terms[b]["discount"]]),
            ],
            ["Stronger hand", "Both hands combined"],
            bars=True,
        ),
        20: chart(
            "RMS change in biological years · development visits",
            [(c.sexes, [c.constraint["original"], c.constraint["optimized"]]) for c in s.clocks],
            ["Optimize scores", "Optimize years"],
            bars=True,
            unit=" yr",
        ),
        21: chart(
            "Serum folate · average contribution gap in units of the whole score gap",
            [
                (c.sexes, [c.terms_by_id[132]["influence_" + k] for k in ("before", "after")])
                for c in s.clocks
            ],
            ["Step 20", "Step 21"],
            bars=True,
        ),
        22: chart(
            "How often did the model’s 95% range include the hidden contribution?",
            [("Expected", [95, 95]), ("Observed", [t["coverage_95_pct"] for t in masks])],
            ["Men", "Women"],
            bars=True,
            base=75,
            unit="%",
        ),
        23: chart(
            "C-index on the two test samples",
            [
                (c.sexes, [c.perf[k]["estimates"]["score"]["c"] for k in ("audit", "later")])
                for c in s.clocks
            ],
            ["Internal test", "Later US surveys"],
            bars=True,
            base=0.5,
        ),
        24: chart(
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
                txt(
                    u,
                    y - 9,
                    f"{v:.2f}{plot['unit']}" if plot["unit"] else f"{v:.3f}",
                    "middle",
                    colors[j],
                    1,
                )
        txt(68, 252, f"{floor:g}%" if plot["unit"] == "%" else floor, "end")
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


def receipts(c):
    for t, x, a in zip(c.terms, c.x, c.full["contributions"], strict=True):
        if not t["final_coefficient"]:
            continue
        k = t["metric"]
        yield [
            f"[{t['name']}]({SITE}#m{k})",
            number(x),
            LABELS[k][2],
            f"{c.raw(k, x):.5f}",
            f"{t['calibration_pairs']:,}",
            f"{t['multiplier']:.7g}",
            f"{t['discount']:.5f}",
            f"{t['spread_factor']:.5g}",
            f"{a:.7g}",
        ]


def inputs(c, direct=False):
    return [
        [FIELDS[k][0], number(c.values[k]), FIELDS[k][1]]
        for keys in input_groups(c.direct_fields if direct else c.fields).values()
        for k in keys
    ]


def specification(c):
    scale = c.model["scale"]
    ticks = scale["ticks_per_score"]
    a = int(c.full["score"] * ticks)
    pos = a - scale["first_tick"]
    lo, hi = scale["years"][pos : pos + 2]
    return f"""# {c.sexes} · {len(c.direct_fields)} readings and {len(c.direct)} curves

The [calculator]({CALCULATOR}?sex={c.side}) uses this fictional profile for **Load example**. Its score is **{c.full["score"]:.6f}**, equivalent to **{c.full["years"]:.1f} reference years**.

## Input readings

{table(["Measurement", "Example", "Unit"], inputs(c, True))}

The calculator also accepts {", ".join(FIELDS[k][0] for k in c.fields if k not in c.direct_fields)}. They can help estimate missing contributions. Once all {len(c.direct_fields)} readings above are known, these extra results cannot change the score.

## Calculated values

{table(["Biomarker", "Calculation in the units above"], [[t["name"], DERIVATIONS[t["metric"]]] for t in c.direct if t["metric"] in DERIVATIONS])}

## How the curves add up

Each link opens the curve. “Pairs” counts the training comparisons in which both people had the measurement. We used those pairs to learn the multiplier. Multiply the annualized score by the multiplier, discount and [final influence factor](influence.md), then divide by the sum of the discounts over the original {len(c.terms)} curves ({sum(t["discount"] for t in c.terms):.6f}). Add the final column before rounding.

{table(["Biomarker", "Reading", "Unit", "Annualized", "Pairs", "Multiplier", "Discount", "Final factor", "Contribution"], receipts(c))}

The contributions sum to **{c.full["score"]:.6f}**. See [how we handle missing readings](missing.md).

## From the score to years

The [reference table](../studies/scoring/{c.side}.json) gives {lo:.4f} years at a score of {a / ticks:.4f} and {hi:.4f} years at {(a + 1) / ticks:.4f}. Our example lies {c.full["score"] * ticks - a:.1%} of the way between them. Interpolating gives **{c.full["years"]:.1f} reference years**. [How we built the table](years.md)

The list $\\mathbf{{x}}$ contains each reading once. Function ${letter(c.side)}_i$ uses the readings it needs to [calculate](#calculated-values) the contribution in row $i$ of the [curve table](#how-the-curves-add-up).

{equation(c.side, c.formula)}

Each dot shows the example profile. Each horizontal axis spans the measured range. The vertical axis runs from zero to the largest contribution in that range, separately for each curve.

![{c.sexes} · All weighted curves](assets/{c.side}.svg)

Each function includes its final coefficient. [Numerical coefficients](../studies/scoring/weights.json) · [Every curve point](../research/selection/curves.jsonl) · [Reference scale and correlations](../studies/scoring/{c.side}.json)
"""


def screening_steps(s):
    """Use the same sex-specific decisions in the finalist tables and the full ledger."""
    return {
        **{i: set(map(tuple, s.selection["steps"][str(i)]["pairs"])) for i in (11, 12, 13, 14)},
        15: set(map(tuple, s.step15["pairs"])),
        21: set(map(tuple, s.finalists["pairs"])),
    }


def screening_outcome(steps, k, sex, kept):
    return next((f"Step {i}" for i, pairs in steps.items() if (k, sex) not in pairs), kept)


def finalist_tables(s):
    """Group the actual final terms. Show where a missing counterpart dropped out."""
    groups = {
        "Blood pressure and pulse": (7, 8, 9),
        "Body measurements": (21, 29, 28, 474, 6628, 7088),
        "Lung function, strength and reaction time": (81, 84, 82, 53, 7074, 165),
        "Blood count": (100, 101, 102, 106, 107, 108, 972, 1022),
        "Blood sugar and lipids": (85, 958, 87, 951, 847, 94, 1235),
        "Kidney function and urine tests": (109, 110, 864, 1239, 118),
        "Liver tests, proteins and inflammation": (119, 121, 125, 122, 123, 124, 1125),
        "Electrolytes and minerals": (111, 112, 113, 114, 115, 850),
        "Iron, vitamins and homocysteine": (126, 127, 128, 129, 132, 131, 130, 960),
    }
    short = {
        81: "Forced expiratory volume in one second (FEV₁)",
        84: "Peak expiratory flow (before bronchodilator)",
        87: "Hemoglobin A1c (HbA1c)",
        1235: "Serum triglycerides (fasting optional)",
    }
    stages = screening_steps(s)
    terms = {t["metric"]: t["name"] for c in s.clocks for t in c.direct}
    listed = []
    for title, keys in groups.items():
        rows = []
        for k in keys:
            if k in terms:
                listed.append(k)
                name = short.get(k, terms[k])
                rows.append(
                    [
                        f"[{name}]({SITE}#m{k})",
                        *(screening_outcome(stages, k, sex, "✓") for sex in (1, 2)),
                    ]
                )
        if rows:
            yield table([title, "Men", "Women"], rows, center=True)
    if sorted(listed) != sorted(terms):
        raise ValueError("Review the finalist groups. Each biomarker must appear exactly once.")


def finalists(s):
    m, w = s.clocks
    men, women, count = s.finalists["count"]
    both = men + women - count
    entered_m, entered_w, entrants = s.selection["steps"]["14"]["count"]
    kept_m, kept_w, retained = s.step15["count"]
    lost_m, lost_w = entered_m - kept_m, entered_w - kept_w
    fvc, flow = (w.terms_by_id[k]["repeatability"] for k in (82, 84))
    tables = "\n\n".join(finalist_tables(s))
    return f"""
In women, forced vital capacity gave more consistent scores than peak flow on repeat testing. Why did we keep peak flow and drop forced vital capacity?

A change in one test can offset a change in another. What matters is **how much your biological age changes** when you repeat the whole set.

We scored two visits independently for {m.visits["development"]} men and {w.visits["development"]} women. We looked for weights that kept each person’s two ages close without making everyone look the same age or losing accuracy in predicting mortality. [Step 20 shows how](stability.md).

**A weight of zero meant elimination.** We dropped [{lost_m} of {entered_m} biomarkers in men]({SITE}#step-15/lost?sex=men) and [{lost_w} of {entered_w} in women]({SITE}#step-15/lost?sex=women). Most stayed in the other clock.

## The finalists

**[{retained} of {entrants} biomarkers]({SITE}#step-15/kept) remain.** The clocks share **{both}**. Another **{men - both}** appear only in the men’s clock and **{women - both}** only in the women’s.

**✓** means the clock uses the biomarker directly. A step number shows where it dropped out.

{tables}

[Step 21](influence.md) changed the weights and kept every finalist. Some biomarkers share a measurement, so the number of readings can differ from the number of biomarkers.

| Equation | Biomarkers | [Readings](measurements.md) |
| --- | ---: | ---: |
| [Men](men.md) | [{men}]({SITE}#step-21/kept?sex=men) | {len(m.direct_fields)} |
| [Women](women.md) | [{women}]({SITE}#step-21/kept?sex=women) | {len(w.direct_fields)} |

For example, we use the same hip measurement for hip circumference and the [body adiposity index](women.md#calculated-values). [All weights](../studies/scoring/weights.json)

## Painful losses

### Out of both clocks

- **[Forced vital capacity]({SITE}#m82)** measures how much air you can blow out in total. In women its [repeatability](fitting.md#repeatability) was {fvc:.2f}, compared with {flow:.2f} for peak flow, where 1 means perfect agreement. Both clocks gave it zero weight and kept peak flow and the volume exhaled in the first second.
- **[Combined grip strength]({SITE}#m7074)** adds the best effort of each hand. It fell out here in men and at [Step 13](screen.md) in women. Only the women’s clock kept maximum grip. The [grip studies](fitting.md#repeatability) were separate, so we had to estimate grip at both visits.

### Out of one clock

- **[Hemoglobin]({SITE}#m100) and [hematocrit]({SITE}#m101)** both fell out in men. Red blood cell count and red cell distribution width stayed in both clocks.
- **[Total iron-binding capacity]({SITE}#m128)** dropped out as a separate predictor in women. We still need the reading to calculate [transferrin saturation](women.md#calculated-values).
"""


def chapters(s):
    m, w = s.clocks
    plots = charts(s)
    out = {f"docs/assets/step-{i}.svg": svg(v) for i, v in plots.items()}

    def add(i, body):
        title, slug = STAGES[i - 1]
        body = body.strip()
        if i in plots:
            body = body.replace("{{plot}}", f"![{plots[i]['title']}](assets/step-{i}.svg)")
        onward = (
            f"[Next → {STAGES[i][0]}]({STAGES[i][1]}.md)"
            if i < len(STAGES)
            else f"[Try the calculator]({CALCULATOR}) · [Men’s equation](men.md) · [Women’s equation](women.md)"
        )
        out[f"docs/{slug}.md"] = f"# {title}\n\n{body}\n\n{onward}\n"

    add(15, finalists(s))
    men_terms, women_terms, distinct = s.finalists["count"]
    development_note = (
        f"In development, {m.perf['complete']} men and {w.perf['complete']} women had all the direct readings."
        if m.perf["complete"] or w.perf["complete"]
        else "Nobody in development had all the direct readings."
    )
    header = ["Approach", "Men", "Women", "Men, later", "Women, later"]
    add(
        16,
        f"""
We have a curve for every biomarker that survived [Step 14](direction.md). Each tells us which readings went with shorter survival. How much work is left for the clock to do?

### Try the simplest possible clock

Look up each reading on its curve. Divide the score by the months of follow-up and multiply by 365.25 to express it in days per year. Then take the average. Every biomarker gets one vote.

That last operation is simple. The numbers we average already account for how the relationship bends, how uncertain it is and where a capacity test stops giving extra credit. A straight average of the original measurements would mix litres, kilograms and blood concentrations.

### Does learning the weights help?

A blood test and a grip test can give the same score difference and still have very different predictive value. We tried learning how much each difference matters, then reducing the influence of measurements that tell us similar things.

The **C-index** is the fraction of comparable pairs ranked correctly, giving ties half credit. Chance scores 0.50. The simple average reached **{m.comparison["audit"]["models"]["1"][0]:.4f} in men and {w.comparison["audit"]["models"]["1"][0]:.4f} in women**.

{{{{plot}}}}

Combining the curves with the final weights changed that by **{m.perf["audit"]["deltas"]["score-mean"]["diff"] * 100:+.2f} percentage points in men and {w.perf["audit"]["deltas"]["score-mean"]["diff"] * 100:+.2f} in women**. We keep all the bends and plateaus we checked against recommendations in Step 14.

### How the alternatives compared

The first two columns use the internal test. The last two use later US surveys. Within each column every approach faced the same comparisons. Each approach used the same eligible curves.

{table(header, [["**" + row[0] + "**", *row[1:]] if row[0] == "Distributed influence" else row for row in s.methods()])}

The simple average includes estimated contributions. Dropping missing readings instead gives the second row. We’ve seen these test results while deciding how to combine the curves. The comparison is exploratory and cannot isolate how much any single upstream decision contributed. [Methods and paired comparisons](full-results.md) · [Who was tested](performance.md)

### How many measurements does that take?

A urine sample gives us two readings, albumin and creatinine. Albumin enters the score both on its own and in the albumin-to-creatinine ratio. We measure it once.

{table(["Panel", "Eligible curves", "Nonzero terms", "Direct readings", "All available inputs"], [[c.sexes, len(c.terms), len(c.direct), len(c.direct_fields), len(c.fields)] for c in s.clocks])}

The simple average uses every Step 14 curve. The final clocks give some of them zero weight. [See which readings contribute directly and which only help fill gaps](measurements.md). {development_note} To compare people, we need a way to handle the blanks.
""",
    )
    add(
        17,
        f"""
A man’s urine albumin is 15 mg/L. We know what that reading contributes on its own. To calculate the albumin-to-creatinine ratio, we also need his urine creatinine.

### What might the missing result be?

Some urine samples are more dilute than others. With the same amount of albumin per litre, a higher creatinine concentration gives a lower ratio. Here are three possible results for this man.

{table(["Creatinine", "Albumin / creatinine", "Ratio contribution"], [[f"{x} mg/dL", f"{1500 / x:g} mg/g", f"{m.effect(118, 1500 / x):.7f}"] for x in (50, 100, 150)])}

{{{{plot}}}}

### Average the contributions

We learned from the development sample which creatinine readings are more likely given the albumin result. For each possible reading we calculate the ratio and look up its contribution. Then we take the probability-weighted average.

With just urine albumin, the estimated contribution of the ratio is **{m.contribution(118, m.spot):.7f}**. If creatinine comes back at 100 mg/dL, we use **{m.effect(118, 15):.7f}**.

We use the same albumin reading in both calculations. Every other combination shares its ingredients in the same way.

The research database uses age at examination. For a visitor we average over the possible ages given the submitted readings. The calculator never asks for age.

[How we calculate the average](fitting.md#partial-records) · [What happened when we hid real readings](risk-curves.md)
""",
    )
    g = m.terms_by_id[53]
    a, b = 30, 50
    gap = m.raw(53, a) - m.raw(53, b)
    mult = g["multiplier"]
    add(
        18,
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
    both = np.concatenate([c.overlap_counts[np.triu_indices(len(c.terms), 1)] for c in s.clocks])
    missing_pairs = int(np.sum(both == 0))
    t = m.terms_by_id[7074]
    idx = list(m.terms_by_id)
    r = m.model["overlap"][idx.index(53)][idx.index(7074)]
    add(
        19,
        f"""
Imagine copying the grip result into a second column. A simple average would give grip twice the influence. We learned nothing from the copy.

### Give identical information one vote

Start each curve with one vote. Two identical curves that share no information with the rest should get half a vote each. Three copies should get a third each.

For men, the correlation between the scores for maximum grip and combined grip was **{r:.3f}** after accounting for age and study wave. Squaring it gives **{r * r:.3f}**. Either sign of correlation can indicate shared information.

We used people who had both tests for {len(both) - missing_pairs:,} of {len(both):,} comparisons across the two panels. For the remaining {missing_pairs}, all involving grip, we estimated the overlap through [other measurements](../studies/reconstruction/overlap.md).

### Count the overlap with every curve

For each curve we add up its squared correlations with all the curves, including itself. Its correlation with itself is one. Divide one by that sum to get the share it keeps.

{{{{plot}}}}

Maximum grip keeps **{g["discount"]:.3f}** of a vote and combined grip keeps **{t["discount"]:.3f}**. The discount includes their overlap with all the other scores. These are starting weights. Both men’s grip curves received zero weight when we optimized repeatability in years.

[How the discounts were calculated](fitting.md#shared-information)
""",
    )

    def stability_row(c):
        v = c.visits
        meas = v["timing"]["all"]["methods"]
        return [
            c.sexes,
            v["people"],
            f"{meas['Years']['values']['rms_years'][0]:.2f}",
            f"{meas['Spread']['values']['rms_years'][0]:.2f}",
            f"{meas['Years']['values']['median'][0]:.2f}",
            f"{meas['Spread']['values']['median'][0]:.2f}",
            f"{meas['Spread']['values']['over10'][0]:.1f}%",
        ]

    add(
        20,
        f"""
Take the same test twice. A small change in mortality score might move your biological age by a few months in one part of the scale and several years in another. We want the age you see to be repeatable.

Three things matter when we decide how much weight to give a biomarker.

- How well each biomarker predicts mortality.
- How much information it shares with other biomarkers.
- How much it contributes to the instability of the entire clock.

### Measure the change in years

We had two visits for {m.visits["development"]} men and {w.visits["development"]} women in development. We scored each visit independently using the same set of tests. Each time we tried new weights, we rebuilt the [conversion to years](years.md). We converted each possible profile separately, then averaged the ages for that visit.

Suppose two people’s ages change by 2 and 6 years. Square those changes, average them and take the square root. That gives **√((4 + 36) / 2) = 4.47 years**. This root mean square (RMS) gives large swings more influence.

### Prevent an easy win

A clock that always says 50 would never change. We first built a benchmark that kept the mortality score steady. We required the new clock to do at least as well at ranking mortality and to keep at least as much variation between people’s average ages across the two visits.

{{{{plot}}}}

Within those limits we searched for weights that minimized RMS change in years. A weight could reach zero, as [Step 15](finalists.md) shows. It couldn’t reverse a curve. The limits apply in development. [Step 23](performance.md) shows what happened in the test samples.

[Exact objective and constraints](fitting.md#repeatability) · [Paired tests and timing](full-results.md#repeat-visits)
""",
    )

    folate = w.terms_by_id[132]

    def reduction(c):
        return 1 - c.spread["after"]["objective"] / c.spread["before"]["objective"]

    add(
        21,
        f"""
We want the clock to reflect your overall health without any single measurement having disproportionate influence.

### How much can one test matter?

Take two women at random from the {folate["gap_count"]:,} with a serum folate reading in development. Look up how much folate adds to each score and take the absolute difference. We averaged that difference across every possible pair.

To put it in perspective, we used the root mean square gap in the **whole score** between people in our mortality comparisons as one unit. With the Step 20 weights, the average folate difference alone was **{folate["influence_before"]:.3f}** units. With the final weights it was **{folate["influence_after"]:.3f}**.

{{{{plot}}}}

### Why square the differences?

One gap of 0.10 contributes 0.0100 to the sum of squares. Two gaps of 0.05 contribute only 0.0050 together. Minimizing this sum favors spreading influence across tests. The sum fell by **{reduction(m):.1%} in men and {reduction(w):.1%} in women**.

### What did we protect?

We required the person who died first to score at least as far above the other person on average, in the same units. The fraction of pairs ranked correctly can still change.

We rebuilt the age conversion for every trial. On the same development visits, RMS change in years could only stay the same or fall. The spread of ages between people had to stay at least as wide. The RMS changes held at **{m.spread["after"]["rms_years"]:.2f} years for men and {w.spread["after"]["rms_years"]:.2f} for women**. [Step 23](performance.md) checks both results on people outside the fit.

Every term kept a positive weight. [Vitamin B12 in men]({SITE}#m131) contributes almost nothing, with an average gap below one millionth of a unit.

**[{distinct} biomarkers]({SITE}#step-21/kept) remain**, [{men_terms} for men]({SITE}#step-21/kept?sex=men) and [{women_terms} for women]({SITE}#step-21/kept?sex=women). [Calculations and each biomarker’s influence](fitting.md#distributing-influence)
""",
    )

    add(
        22,
        f"""
Two people can both skip ten tests. If one skips ten tests that closely track their other results, we should know more about that person’s score.

### Fill the gaps many ways

We complete the same record up to 2,048 ways. Each possible version keeps the reported measurements and fills the blanks together. We score every complete version using the same curves.

The standard deviation of those totals is our estimate of uncertainty from missing readings. The more the totals spread out, the less sure we are of the full score.

{table(["Fictional man", "Estimated score", "Missing-data SD"], [[label, f"{p['score']:.5f}", f"{p['sd']:.5f}"] for label, p in [("Urine albumin alone", m.spot), ("Complete profile", m.full)]])}

The last zero means that we know the score exactly. We still don’t know when this person will die.

### Hide readings we actually have

We hid half the available groups of measurements at random. We then compared the estimated contributions of just the hidden readings with the contributions we could calculate from the actual results. Nobody in these later surveys had every reading, so this test can’t tell us how well we recover the entire score.

{{{{plot}}}}

The nominal 95% range covered **{masks_text(s)}**. These percentages describe the hidden contributions in the later US surveys. An individual result can move considerably when more tests arrive.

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

    def visit_change(c, metric, *, blood=False):
        sample = c.visits["blood"] if blood else c.visits["timing"]["all"]
        x, low, high = sample["methods"]["Spread"]["vs_years"][metric]
        return f"{x:+z.2f} years (95% CI {low:+z.2f} to {high:+z.2f})"

    evaluations = [c.perf[k] for c in s.clocks for k in ("audit", "later")]
    paired = [e["deltas"]["score-year_stability"] for e in evaluations]
    included = sum(d["lo"] <= 0 <= d["hi"] for d in paired)
    comparison_note = (
        "All four paired 95% intervals for the difference included zero."
        if included == len(paired)
        else f"{included} of the {len(paired)} paired 95% intervals for the difference included zero."
    )
    complete = sum(e["complete"] for e in evaluations)
    coverage_note = (
        f"Only {complete:,} test participants had every direct reading."
        if complete
        else "Everyone in the test samples had at least one missing reading."
    )
    unscored = sum(c.perf[k]["unscored"] for c in s.clocks for k in ("audit", "later"))
    gap = (
        "One eligible record lacked a compatible complete profile."
        if unscored == 1
        else f"We couldn’t score {unscored:,} eligible records because no compatible profile was available."
    )
    add(
        23,
        f"""
We can check a prediction only when we know which person in a pair died first.

### Count the comparisons we can settle

A higher score for the person who died first earns one point. Equal scores earn half a point. We compare within sex and study wave, give each participant equal weight and give less credit to comparisons where age already makes the order easy to predict.

We kept {m.perf["audit"]["pairs"]:,} comparable pairs of men and {w.perf["audit"]["pairs"]:,} pairs of women in the internal test. People appear in many pairs. Our intervals account for that dependence and for the sampling design.

### Try the score on two groups

We held out participants within studies and the 2015–18 US surveys. “Pool observed” is the average share of Step 14 biomarkers measured per person. We learned weights in development and interpreted local tests using other sampling units’ readings. Both tests are exploratory because we saw the results during development.

{table(["Panel", "Test", "People", "Deaths", "Pool observed", "C-index (95% CI)"], [testrow(c, k) for k in ("audit", "later") for c in s.clocks])}

{{{{plot}}}}

{gap} The later surveys had shorter follow-up and fewer deaths.

Compared with Step 20, distributing influence changed the internal C-index by {100 * m.perf["audit"]["deltas"]["score-year_stability"]["diff"]:+.3f} percentage points in men and {100 * w.perf["audit"]["deltas"]["score-year_stability"]["diff"]:+.3f} in women. [All paired comparisons](full-results.md#changes-in-mortality-ranking)

{comparison_note} {coverage_note}

### How much did the age change between visits?

We scored each visit independently. We compared the root mean square (RMS) change in years that we optimized with the median absolute change a typical person experienced. The last column shows how often the final age moved by more than ten years.

{table(["Panel", "Retested", "RMS at Step 20", "RMS at Step 21", "Median at Step 20", "Median at Step 21", "Over 10 years"], [stability_row(c) for c in s.clocks])}

Subtracting Step 20 from Step 21 gives **{visit_change(m, "median")}** for men and **{visit_change(w, "median")}** for women.

The root mean square gives larger swings more weight. It changed by {visit_change(m, "rms_years")} for men and {visit_change(w, "rms_years")} for women.

RMS change rose in both test groups. The 95% intervals include zero for both sexes. When we used only blood tests, the increase in men was **{visit_change(m, "rms_years", blood=True)}**. This was an exploratory comparison. The joint retests included no grip test. [Timing and paired intervals](full-results.md#repeat-visits)
""",
    )
    p = m.ref["worked"][1]
    total = sum(p["fractions"])
    add(
        24,
        f"""
Take a score near the middle of the men’s reference sample, **{p["score"]:.6f}**. How many years does it represent?

### Compare him with men at each age

We used {m.ref["n"]:,} men and {w.ref["n"]:,} women examined in US health surveys. We use their ages to complete their profiles. A personal score never takes age as an input. For each age from 18 through 79, we count the fraction of the reference group with a lower score.

{table(["Reference age", "Fraction below his score", "Years contributed"], [[a, f"{p['fractions'][a - 18]:.1%}", f"{p['fractions'][a - 18]:.3f}"] for a in (25, 40, 55, 70, 79)])}

{{{{plot}}}}

If his score is higher than everyone’s at one age, that age contributes a full year. If it is lower than everyone’s, it contributes nothing. Adding all 62 fractions gives **{total:.3f} years**.

### Continue past the oldest reference age

The public data group many older ages together. Starting at 80, we project the distributions observed in the seventies using the trend in median scores from 55 to 79. This adds {p["tail"]:.3f} years for this score. The farther the projection extends, the less certain it becomes.

**18 + {total:.3f} + {p["tail"]:.3f} = {18 + total + p["tail"]:.1f} years.**

### What happens with a partial record?

We convert each possible score to years first. We report the average and the middle 90% of those ages. [Restoring hidden panels](../studies/scoring/uncertainty.md) changed estimates by {s.masks[0]["years"]["all"]["mae"]:.1f} years in men and {s.masks[1]["years"]["all"]["mae"]:.1f} in women on average, ignoring the sign.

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
                if test not in (
                    "score-mean",
                    "score-calibrated",
                    "score-overlap",
                    "score-individual",
                    "score-year_stability",
                ):
                    continue
                yield [
                    c.sexes,
                    label,
                    test.split("-")[1].replace("year_stability", "repeatability in years"),
                    f"{difference(b['diff'])} ({difference(b['lo'])} to {difference(b['hi'])})",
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
                        f"{difference(e)} ({difference(f)} to {difference(g)})" if j != 1 else "—",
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
            f"{v['estimates']['score']['c']:.4f}",
        ]

    full = f"""# Comparing the mortality scores

[Why we kept the individual curves](model.md) · [Tests and limitations](performance.md)

Each difference is relative to the simple average, in percentage points with a paired 95% interval. Intervals account for shared participants, sampling clusters and strata. They describe uncertainty conditional on the fitted equations. They omit selection and imputation uncertainty and have no correction for comparing methods. Both test groups informed research decisions.

{detail[0]}

{detail[1]}

### What differed

The simple average gives each curve one vote. We checked what happens if we drop missing readings or give larger scores more emphasis by taking the root mean square. We also tested calibration, overlap discounts and repeatability weights, alone or in combination. The final approach distributes influence across biomarkers. The first and last rows use the same estimated readings. Only their weights differ. The [numerical results](../studies/scoring/comparison.json) include the paired intervals.

### Changes in mortality ranking

Our score minus the comparison score, in C-index percentage points. “Calibrated” uses only the mortality multipliers. “Overlap” adds the overlap discount. “Individual” weights each score by its own repeatability. “Repeatability in years” is the Step 20 result before distributing influence. A negative difference means the final clock ranked fewer pairs correctly.

{table(["Panel", "Sample", "Comparison", "Difference (95% CI)"], [r for c in s.clocks for r in deltas(c)])}

The Step 20 comparison isolates the effect of distributing influence. We examined these samples while choosing the method.

### Checks on age and coverage

Follow-up is the median in years. The age column uses age alone as a predictor after adjustment. The last column uses the biomarker score. Both columns use the same continuous age adjustment learned in development.

{table(["Panel", "Sample", "People", "Follow-up", "Age", "Biomarkers"], [control(c, k) for c in s.clocks for k in ("audit", "later")])}

An age-only C-index of 0.50 would indicate perfect balance on that check. Age adjustment cannot make populations interchangeable.
"""

    def visits(c):
        for period, label in (
            ("all", "All"),
            ("early", "1–16 days"),
            ("late", "17–48 days"),
            ("blood", "Blood only"),
        ):
            v = c.visits["blood"] if period == "blood" else c.visits["timing"][period]
            for k, method in [
                ("Base", "Before weighting"),
                ("Individual", "Individual"),
                ("C", "Score benchmark"),
                ("Years", "Step 20"),
                ("Spread", "Step 21"),
            ]:
                values = v["methods"][k]["values"]

                def ci(key, values=values):
                    x, low, h = values[key]
                    return f"{x:.3f} ({low:.3f} to {h:.3f})"

                yield [
                    c.sexes,
                    label,
                    v["n"],
                    method,
                    ci("rms_years"),
                    ci("between_years"),
                    ci("median"),
                    ci("over10"),
                    ci("standard"),
                ]

    def paired(c):
        for key, label in (("all", "All"), ("blood", "Blood only")):
            rows = c.visits["blood"] if key == "blood" else c.visits["timing"][key]
            delta = rows["methods"]["Spread"]["vs_years"]
            yield [
                c.sexes,
                label,
                *[
                    f"{x:+z.2f} ({lo:+z.2f} to {hi:+z.2f})"
                    for x, lo, hi in (delta[k] for k in ("rms_years", "median", "over10"))
                ],
            ]

    full += f"""
### Repeat visits

We scored the same measurements at both NHANES III visits, using only people outside weight fitting. Visits were a median of {m.visits["median_days"]:g} days apart for men and {w.visits["median_days"]:g} for women. We pooled all short intervals. The split at 16 days checks how much timing matters. It plays no part in selecting weights.

{table(["Panel", "Visits", "People", "Weighting", "RMS years", "Between-person SD", "Median absolute years", "Over 10 years (%)", "Score movement (SD)"], [row for c in s.clocks for row in visits(c)])}

RMS years is the root mean square change in displayed age. For the between-person SD we first average the two ages for each person. Score movement is the RMS change in mortality score divided by its pooled standard deviation. The blood-only check hides every other reading at both visits.

### What changed when we distributed influence?

Each difference below compares the same people at Step 21 versus Step 20. Negative differences mean smaller swings with the final clock. The 95% intervals resample survey units within strata 4,000 times, with weights and age maps fixed.

{table(["Panel", "Visits", "Δ RMS years", "Δ median absolute years", "Δ over 10 years (points)"], [r for c in s.clocks for r in paired(c)])}

Each weighting uses its own reference scores and the same conversion procedure. The published reference includes the test surveys, so these are checks of the fitted clocks using previously examined samples. No joint grip and laboratory retests were available. Estimated readings can move less than actual readings.

[Paired changes in men](../studies/scoring/visits-men.json) · [Paired changes in women](../studies/scoring/visits-women.json) · [Weighting rule](influence.md)
"""
    years = """# Annual reference distributions

Each respondent contributes equal total weight at their examination age, spread over up to 128 complete profiles. We report the median profile score. For the years column we first average each person’s scores, then convert the median of those averages. This checks the population scale. A partial personal submission uses a different calculation. We convert each possible score to years before averaging. Intervals resample survey units 2,000 times with the fit held fixed.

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

The equations use **{len(m.direct_fields)} readings for men and {len(w.direct_fields)} for women**. A check mark means a reading contributes directly. An auxiliary reading can help estimate other missing values. A reading may enter more than one calculation. Only enter tests you have, in the stated units.

{table(["Reading", "Unit", "Men", "Women"], [[FIELDS[k][0], FIELDS[k][1], *["✓" if k in c.direct_fields else "Auxiliary" if k in c.fields else "—" for c in s.clocks]] for k in fields])}

Use the best valid effort across hands for maximum grip and the best effort of the other hand for the weaker hand. Record fasting and random samples separately. Enter volume in litres and peak flow in litres per minute. Use the average of resting blood pressure readings. The [guide]({SITE}#step-21/kept) gives the measurement context.

[Men’s calculations](men.md) · [Women’s calculations](women.md)
"""
    fitting = f"""# How the calculation works

## Calibration

For a measured reading x, interpolate the [Step 13 score grid](../research/selection/curves.jsonl) linearly. Keep the endpoint value beyond its outermost grid point. Subtract the lowest fitted score within measured support and multiply by 365.25 divided by the selected follow-up in months. We keep the uncertainty penalty and every capacity plateau. Call the resulting number f.

For each biomarker, use only development pairs where both people have a measured result or a value calculated from measured ingredients. Apply the same rule inside every training fold. People with other missing tests still qualify. We require overlapping follow-up. The shorter interval must end in death before the other interval ends. Set D equal to f for the earlier death minus f for the other person. We fit each nonnegative multiplier w separately by minimizing the weighted average of log(1 + exp(−wD)). There is no intercept.

Each participant starts with equal weight. Within a study wave the pair weight is twice the modeled probability of the reverse order given age alone. The age model uses a continuous age spline estimated from development records. We use all usable follow-up here. The earlier duration search determined the shape, not which deaths could teach us its multiplier.

## Shared information

In development, remove age and wave trends from the available scores. Compute each correlation r on people with both readings. Estimate only those with zero joint observations from the other correlations. Each curve’s discount d is one divided by the sum of its squared correlations, including its correlation with itself. Before adjusting for repeatability, its coefficient is w × d divided by the sum of the discounts. Multiply that coefficient by the original annualized score. The analysis adjusts for age while learning these constants. Personal scoring uses the constants alone.

## Repeatability

For each curve and sex, score each visit separately. Let V be the variance of those scores over both visits together, dividing by the number of readings. Let D be the mean squared difference between visits. For the individual benchmark, multiply the coefficient by R = 1 − D/(2V), divided by the panel’s mean R. We use only measured pairs in development, removing the validation fold when fitting a training fold.

A negative estimate gets zero weight so the curve cannot reverse. When V is zero or comparable sex-specific pairs are unavailable we substitute the median estimable R in that sex. The grip file with men did not identify sex by row. We used this fallback for both male grip terms. The women’s estimate uses 32 participants. We can check the short grip interval only. [Retest coverage](../research/selection/decisions.md#step-12-retests)

### Two safeguards

We first fit a benchmark to the calibrated, overlap-discounted terms. COBYLA starts at the individual factors and minimizes the mean squared change in mortality score divided by twice its pooled variance. It must match or exceed the individual model’s age-adjusted development C-index.

We start the years search from those benchmark weights. At each trial we score each visit from the same available tests, taking no information from the other visit’s values. We rebuild the [age map](years.md) using US survey participants in development and the reference-only 18–19-year-olds. We exclude both test groups. For each visit we convert all 2,048 possible scores to years and average them.

Write A and B for the resulting ages on the two visits. Minimize **√mean((A − B)²)**. The population SD of **(A + B) / 2** across people must reach the benchmark’s SD. The C-index on the original development mortality pairs must reach the benchmark’s achieved C-index. Neither constraint applies to the held-out results.

{table(["Development", "Visit pairs", "Reference people", "RMS years", "Between-person SD", "C-index"], [[c.sexes, c.constraint["visits"], f"{c.constraint['reference_n']:,}", *[f"{c.constraint[k]:.{n}f} → {c.constraint[j]:.{n}f}" for k, j, n in (("original", "optimized", 4), ("spread_target", "spread", 4), ("target", "achieved", 8))]] for c in s.clocks])}

Both searches allow zero weights, forbid negative weights and normalize the factors to mean one. The SLSQP search uses approximate derivatives to propose weights. We check the fitted solution after removing numerical residue at zero, using the full empirical age lookup and exact concordance. The men’s search reached its evaluation budget. Both solutions are local and a better feasible fit may exist.

Call these Step 20 factors b. [Step 15](finalists.md) reports the positive terms. After fixing the weights we apply the full reference protocol, including the test surveys. This can change the ages and their spread. The results above refer to the development map.

## Distributing influence

Take the terms with positive b. For each, collect every development contribution from a recorded measurement or a calculation using measured ingredients. Include participants without mortality linkage. Sort these calibrated, overlap-discounted contributions u from smallest to largest. With n readings and indices starting at zero, their mean absolute gap across distinct people is **G = 2 Σᵢ (2i − n + 1) uᵢ / [n(n − 1)]**. Each value enters positively for every smaller partner and negatively for every larger one. Ties add nothing.

Use the same within-wave mortality comparisons and continuous age adjustment as in Step 20. Let D be the vector of pre-repeatability contributions for the earlier death minus the other participant’s vector, including the expected contributions of missing readings. Normalize the pair weights to sum to one. Compute **L = E[D]** and the uncentered second moment **M = E[DDᵀ]**. The size of each difference matters as well as its sign.

Start at **b₀ = b / √(bᵀMb)**. Minimize **Σⱼ (Gⱼ wⱼ)²** with nonnegative weights under the following conditions.

- **wᵀMw = 1** fixes the root mean square gap between mortality scores. Otherwise shrinking every weight would trivially reduce influence.
- **Lᵀw ≥ Lᵀb₀** preserves the mean signed gap on that scale. A few larger gaps can offset more mistakes. We report the C-index separately.
- Rebuild the same development age map for each trial, using the original mean-one normalization. Keep **RMS change in years no larger** than at Step 20.
- Keep the **between-person SD of two-visit mean ages at least as large**. A clock that clustered everyone more tightly could otherwise look more repeatable.

{table(["Development", "Step", "Sum of squared gaps", "Signed gap", "RMS years", "Between-person SD", "C-index"], [[c.sexes, step, *[f"{c.spread[key][k]:.6f}" for k in ("objective", "signed_gap", "rms_years", "between_years", "c_index")]] for c in s.clocks for step, key in ((20, "before"), (21, "after"))])}

The two searches use development records. We fit the individual weights and upstream calibrations within training folds for their checks. The two whole-score searches use the full development sample. We examined the test results while choosing this approach. Neither search guarantees a global optimum.

Step 21 uses a sequence of local SLSQP fits. Approximate year derivatives guide the search. Every accepted change must pass the empirical age checks. We clear numerical residue at zero and verify the constraints again. We restore the Step 20 zeros and scale the final factors to mean one across the full Step 14 panel. Multiply each original coefficient by the **Step 21 factor alone**. The two influence columns below use each solution’s own RMS score gap as one unit.

{table(["Panel", "Biomarker", "Measured", "G", "Step 20 factor", "Step 21 factor", "Influence before", "Influence after"], [[c.sexes, t["name"], f"{t['gap_count']:,}", *[f"{t[k]:.6g}" for k in ("mean_gap", "stability_factor", "spread_factor", "influence_before", "influence_after")]] for c in s.clocks for t in c.terms if t["stability_factor"] > 0])}

These averages measure how much a single term typically differs between people. They put no limit on extreme readings. One measurement can also affect several terms.

[Score benchmark](../lwc/stability.py) · [Years fit](../lwc/year_stability.py) · [Distribution of influence](../lwc/spread.py) · [Repeat visits](../lwc/visit_scores.py) · [Reproduction details](../studies/scoring/reproduce.md)

## Partial records

The [shared model](../studies/reconstruction/clock.py) ranks each underlying measurement within its procedure, accounts for age and fits a Gaussian mixture. Development cross-validation selected three components for men and five for women. We use the same fit for all stages. No survival outcomes determine which profiles to generate.

Where local readings exist, we combine their distribution with compatible development data. Study waves serve as lab proxies. A participant’s own sampling unit or family cannot supply their local comparison. The standalone calculator has no local sample. It uses the [development reference procedures](../studies/scoring/README.md#score-a-partial-record). Differences between labs can bias the estimates.

For personal estimates take 16 equally spaced probability midpoints in the conditional distribution over component and age given the submitted readings. At each midpoint generate 128 joint profiles. Where a joint development sample supplies a usable pattern, reorder missing inputs together by adjusted empirical ranks. With no available pattern retain the mixture ordering. Recalculate combinations in each profile. The calculator stores anonymous rank permutations for supported panel gaps and falls back to the mixture for other combinations.

Keep only complete, compatible profiles. For example, the weaker hand’s best grip cannot exceed the stronger hand’s. Give each remaining profile equal mass. If none qualify, report no score. Average the scores and calculate their standard deviation. Report the 2.5th and 97.5th percentiles for mortality scores. [Hidden-panel results](../studies/scoring/uncertainty.md)

## Conversion to years

Use NHANES III and continuous waves through 2018 at ages 18–79. Condition on each participant’s examination age and readings. Divide each participant’s weight equally across their valid profiles. The same reference applies to all submissions of that sex. Convert each personal profile separately and report the mean age and the 5th and 95th percentiles.

Sum the 62 fractions strictly below the score and add 18. From age 80, advance each distribution from ages 70–79 at the fitted median-score slope from ages 55–79. Integrate the projected fraction below the score and average the ten projections. The calculator interpolates the resulting scale at 0.0005 score intervals. Its upper continuation is linear.

[Equations and numerical evidence](../studies/scoring/README.md) · [Reproduce the calculation](../studies/scoring/reproduce.md)
"""
    limits = f"""# What the result means

The score ranks mortality risk in comparisons adjusted for age. The number in years describes where that score sits in the reference population. Neither tells you how long you will live or how much longer you would live after changing a result.

**Young adults.** {YOUNG_ADULT_LIMIT} [See the results at each age.](reference.md)

At ages 18–19 the median reading was {m.ref["checks"]["young"]["median"]:.1f} years in men and {w.ref["checks"]["young"]["median"]:.1f} in women. A large gap between the displayed number and your calendar age need not mean unusually poor health.

**Older adults.** The conversion projects beyond age 79. It assumes the median score continues rising at the same rate. Extreme readings can move a result far beyond observed ages.

**Partial records.** Estimates tend toward typical values. Adding a test can change your result even if your health is unchanged. The uncertainty shown covers missing measurements only. Across both test samples, {sum(m.perf[k]["complete"] for k in ("audit", "later")):,} men and {sum(w.perf[k]["complete"] for k in ("audit", "later")):,} women had every direct reading. We have no validation in pregnancy or as an individual treatment goal.

[Study performance](performance.md) · [Missing readings](risk-curves.md)
"""
    curves = (
        """# From one biomarker to its contribution

The [interactive guide]("""
        + SITE
        + """#step-21/kept) shows the measured range, fitted shape and extensions. We keep the uncertainty adjustment and flatten the better end of capacity curves. Multiplying the curve by a positive constant preserves all turning points, flat stretches and orderings.

The calculator displays the contribution after calibration, the overlap discount and whole-clock weighting. Beyond the fitted grid, it uses the last grid value. This limits extrapolation. A fitted minimum is an observational finding and cannot establish a treatment target.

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
