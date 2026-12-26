"""Render compact GitHub math and the linked numerical specifications."""

import math

from lwc.inputs import DERIVED, FIELDS, compute, ingredients
from lwc.score import contribution
from lwc.years import FLOOR

from .metadata import CALCULATOR, FULL, PDF, TOOL, download, reader
from .steps import GROUPS, NUMBER, STEPS, VIEWS
from .study import LABELS, SIDES, fixed, interval, signed, value

DIRECTION = "We exclude a relationship if any of our 99 sources recommends moving in the opposite direction."

# Author-approved Markdown shared verbatim by the paper and README.
ABSTRACT = (
    "Siim Land, perhaps the healthiest human being alive, came up with his own set of health "
    "targets. Bryan Johnson, a longevity influencer, came up with his own. So did Michael "
    "Lustgarten, the most meticulous self-experimenter. Even Siim’s wife, Inka Land, has her "
    "own set of targets. XPRIZE Healthspan put $101 million behind yet another set. From "
    "individual researchers to the World Health Organization, there is little consensus on "
    "what constitutes optimal human health.",
    "What are they all trying to measure? Health. And what are biological aging clocks "
    "supposed to measure? Health. Biological aging clocks are academia’s attempt to put a "
    "single number on the very thing everyone else is trying to optimize. So why isn’t "
    "everyone just picking a biological aging clock and trying to beat it? What’s with all "
    "the individual lab targets, fitness tests and whatnot? **There’s a remarkable disconnect "
    "between academia and practice. The Longevity World Clock aims to close this gap.**",
    "Whereas most biological aging clocks start with the biomarkers available in a particular "
    "dataset, we approach biological age estimation as a biomarker discovery problem. We set "
    "out to inventory *all the ways a human being can be measured.* "
    "We systematically evaluate their individual and combined predictive value for "
    "all-cause mortality.\\\n"
    "**Our ultimate ambition is to develop a biological aging clock worth optimizing for.**",
)


def letter(side):
    return "f" if side == "men" else "g"


def equation(side, form):
    """Display the complete mapping from measured inputs to biological age."""
    # With the outer integral, two names of up to 49 characters combined
    # fit the current equations in an 808 px GitHub README.
    rows = []
    pending_length = None
    for i, term in enumerate(form["terms"], 1):
        name = LABELS[term["metric"]][0]
        item = rf"{letter(side)}_{{{i}}}(\text{{{name}}})"
        if pending_length is not None and pending_length + len(name) <= 49:
            rows[-1] += " + " + item
            pending_length = None
        else:
            rows.append((r"&{}+ " if rows else "&") + item)
            pending_length = len(name)
    sex = rf"\mathrm{{{side}}}"
    return "\n".join(
        [
            "```math",
            rf"\underbrace{{\mathrm{{LWC}}_{{{sex}}}}}"
            r"_{\substack{\text{Biological age}\\\text{in years}}}",
            rf"= {FLOOR} + \int_{{{FLOOR}}}^{{\infty}} \widehat{{F}}_{{{sex},a}}\!\left(",
            r"\begin{aligned}",
            (" " + r"\\" + "\n").join(rows),
            r"\end{aligned}",
            r"\right)\,\mathrm{d}a",
            "```",
        ]
    )


INDIVIDUALIZATION = """\
## Opportunities for individualization

Three steps in particular lend themselves to personalization.

- **[Step 8 — Accessibility](docs/access.md).** If you already get an annual DEXA scan, you have little reason to exclude it.
- **[Step 9 — Recommendations](docs/recognition.md).** You may be familiar with guidelines and recommendations we overlooked.
- **[Step 11 — Databases](docs/surveys.md).** If you have access to better data, you might be able to identify better targets.

Just point your clanker at this repository, tell it what you’d change and let it get to work."""


def readme(info, study):
    parts = [
        "# " + FULL,
        f"Status: Seeking Feedback · [Download Paper (PDF, {info['version']})]({download(info, PDF)})"
        f" · [Open Calculator]({CALCULATOR})",
        "## Abstract",
        *ABSTRACT,
    ]
    for side in SIDES:
        form = study[side]["formula"]
        label = f"{side.title()} · {len(form['fields'])} inputs"
        parts.extend([f"## [{label}](docs/{side}.md)", equation(side, form)])
    parts.append("## Steps to reproduce")
    steps = [f"{i}. [{title}](docs/{slug}.md)" for i, (title, slug) in enumerate(STEPS, 1)]
    steps[0] += (
        f"<br>We consider ~{study.dna_scale} possible ways a human being can be described. "
        f"Of these, we identify [{study.screen['raw']:,}]({reader(info, 'inventory/individual')}) as relevant."
    )
    descriptions = {
        2: (
            "We eliminate duplicates, remove subjective assessments and replace qualitative "
            "concepts with measurable quantities wherever possible."
        ),
        3: (
            "Most second-generation aging clocks we reviewed use chronological age as an input. "
            "If we’re trying to measure how old you are biologically, telling the clock how old you "
            "are chronologically gives it part of the answer. We therefore exclude age-dependent biomarkers."
        ),
        4: "We want to know what shape you’re in, regardless of how you got there.",
        5: "We want to know what shape you’re in, regardless of whether you’re getting better or worse.",
        6: (
            "You can walk faster simply by deciding to. You cannot increase your maximum walking "
            "speed the same way. We exclude measurements that can be improved by an act of will alone."
        ),
        7: "We want targets we can actually do something about.",
        8: (
            "We want measurements that are widely available. "
            "To make this less arbitrary, we use routine bloodwork as our benchmark for "
            "accessibility."
        ),
        9: "We excluded measurements with no documented recommendation for their use.",
        10: (
            "We want well-researched biomarkers. We use the existence of a dedicated "
            "systematic review or meta-analysis as a proxy for that."
        ),
        11: "We need to know each person’s age and sex at the time of measurement, how long they were followed and whether they died during that period.",
        12: "We can argue endlessly about what constitutes good health. Death leaves considerably less room for interpretation.",
        13: DIRECTION,
    }
    for number, description in descriptions.items():
        url = reader(info, f"step-{number}/kept")
        steps[number - 1] += (
            f"<br>{description} [{study.survivors[number - 1]:,} biomarkers]({url}) remain."
        )
    kept = reader(info, VIEWS["repeatability"] + "/kept")
    steps[NUMBER["repeatability"] - 1] += (
        "<br>We predict your next reading using either your first result or the population median. "
        "Your first result must cut the mean absolute error by more than half, with statistical "
        "support after correcting for multiple tests. "
        f"[{study.repeat_counts['retain']:,} biomarkers]({kept}) remain."
    )
    for first, end in zip(GROUPS, [*list(GROUPS)[1:], len(steps) + 1], strict=True):
        parts.append("### " + GROUPS[first])
        if first == NUMBER["model"]:
            parts.append("We fitted the published equations using the candidates from Step 13.")
        parts.append("\n".join(steps[first - 1 : end - 1]))
    parts.append(INDIVIDUALIZATION)
    return "\n\n".join(parts) + "\n"


def screening_readme(original, clock, screening):
    """Publish the active results alongside the release that supplied the equations."""
    tag = clock["version"]
    heading = "## Steps to reproduce"
    if original.count(heading) != 1 or f"PDF, {tag}" not in original:
        raise ValueError("Use the README from the pinned clock")
    note = (
        f"[Steps 1–13]({screening.url}#inventory) report the current screening "
        f"([PDF]({screening.url}paper.pdf)). "
        f"The equations above and Steps 14–22 use the "
        f"[{tag} screening]({screening.source.replace('/tree/', '/blob/')}/docs/screen.md)."
    )
    current = original.replace(heading, heading + "\n\n" + note)
    for step in range(1, 14):
        title, slug = STEPS[step - 1]
        before = next(line for line in original.splitlines() if line.startswith(f"{step}. ["))
        description = DIRECTION if step == 13 else before.split("<br>", 1)[1].rsplit(" [", 1)[0]
        count = screening.count(step)["either"]
        updated = (
            f"{step}. [{title}](docs/{slug}.md)<br>{description} "
            f"[{count:,} biomarkers]({screening.url}#step-{step}/kept) remain."
        )
        if step == 1:
            updated = (
                before.rsplit(" [", 1)[0]
                + f" [{count:,}]({screening.url}#inventory/individual) as relevant."
            )
        if current.count(before) != 1:
            raise ValueError(f"Check the retained list at Step {step}")
        current = current.replace(before, updated)
    return current


def calculations(formula, example):
    """Show the actual arithmetic for every derived quantity in the public score."""
    expressions = {
        **{k: "{0} ÷ {1}" for k in (32, 1226, 2489, 6629, 7075)},
        36: "{1} × (1 − ("
        + ("64" if formula["sex"] == 1 else "76")
        + " − 20 × {2} ÷ {0}) ÷ 100) ÷ ({2} ÷ 100)²",
        545: "{0} ÷ √(60 ÷ {1})",
        105: "100 × {0} ÷ {1}",
        129: "100 × {0} ÷ {1}",
        1276: "100 × {0} ÷ {1}",
        6603: "{0} × {1} ÷ 405",
        6610: "100 × ({0} ÷ 40) ÷ {1}",
        6626: "ln({0} × {1} ÷ 2)",
        6628: "{0} − π × {1} ÷ 10",
        6640: "{0} ÷ ("
        + ("39.68 + 1.88" if formula["sex"] == 1 else "36.58 + 1.89")
        + " × {1} ÷ ({2} ÷ 100)²) × "
        + ("1.31 ÷ 1.03" if formula["sex"] == 1 else "1.52 ÷ 0.81")
        + " × (0.01129 × {3}) ÷ (0.02586 × {4})",
        7074: "{0} + {1}",
        7077: "100 ÷ (1 + exp(15.745 − 0.953 ln({3}) − 0.139 × {1} ÷ ({2} ÷ 100)² − 0.718 ln({4}) − 0.053 × {0}))",
        7079: "({0} − "
        + ("65" if formula["sex"] == 1 else "58")
        + " if positive, else 1) × 0.01129 × {1}",
        7082: "{0} ÷ ({1} ÷ 100)² × ln(2 × {2} + {3}) ÷ ln({4})",
        7083: "ln({2} × {3} ÷ 2) × {0} ÷ ({1} ÷ 100)²",
        7084: "{0} × ln({1} × {2} ÷ 2)",
        7085: "ln({2} × {3} ÷ 2) × {0} ÷ {1}",
        7088: "{0} ÷ ({1} ÷ 100)^1.5 − 18",
        7152: "10 × {0} + 5 × {1}",
        7483: "Add 2 points per threshold above {0} (3.5, 3, 2.5), plus 1 each above {1} (1.6, 1.2, 0.8) and above {2} (180, 140, 100).",
        27: "{0} ÷ ({1} ÷ 100)²",
        31: "{0} ÷ {1}",
        6638: "({0} ÷ 100) ÷ (({1} ÷ ({2} ÷ 100)²)^(2/3) × √({2} ÷ 100))",
        6639: "({0} ÷ 100) ÷ (0.109 × √(100 × {1} ÷ {2}))",
        7482: "14.89 × {0} + 41.7 × min(1, {1} ÷ ({2} − 100 − ({2} − 150) ÷ "
        + ("4" if formula["sex"] == 1 else "2.5")
        + "))",
        83: "{0} ÷ {1}",
        103: "10 × {0} ÷ {1}",
        104: "10 × {0} ÷ {1}",
        118: "100 × {0} ÷ {1}",
        6641: "{0} ÷ {1}",
        7048: "{0} ÷ {1}",
        7052: "{0} ÷ √{1}",
        7235: "{0} + 0.8 × (4 − {1})",
        7414: "{0} − {1}",
    }
    rows = [
        "| Derived measurement | Calculation in the units above | Example | Result |",
        "|---|---|---|---:|",
    ]
    for term in formula["terms"]:
        k = term["metric"]
        if k in DERIVED:
            names = ingredients(k)
            expr = expressions[k]
            title, unit = LABELS[k][1:]
            symbols = expr.format(*(FIELDS[name][0] for name in names))
            numbers = expr.format(*(example[name] for name in names))
            result = compute(k, example, formula["sex"])
            rows.append(f"| {title} | {symbols} | {numbers} | {value(result, 5)} {unit} |")
    return "\n".join(rows)


def spec(info, study, side):
    d = study[side]
    f = d["formula"]
    test = d["audit"]
    n = test["verified"]["complete"]
    direct = interval(test["measured"]["estimates"].get("small"))
    intro = (
        f"{n:,} holdout participants had every measurement. On these people the C-index was "
        f"**{direct}**. The interval is a 95% confidence interval."
        if n
        else "**No participant had every measurement.** The performance of the complete equation is unknown."
    )
    if side == "women":
        intro += " **[Unsuitable during pregnancy](interpretation.md#pregnancy).**"
    parts = [
        f"# {side.title()} · {len(f['fields'])} inputs, {len(f['terms'])} curves",
        f"[Follow a complete example]({reader(info, 'years/' + side)}) · "
        f"[Explore every curve]({reader(info, 'bends/' + side)}) · [Input definitions](measurements.md)",
        f"{intro} Across the whole internal holdout, estimating missing tests from auxiliary data "
        f"gave a C-index of **{interval(test['all']['estimates']['small'])}**.",
        "The expression in parentheses adds the measured contributions to form a unitless "
        "mortality score. A larger sum predicts earlier death in a comparable pair. "
        r"At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. "
        "Adding these fractions to 18 gives [biological age in years](years.md). "
        f"We use each survey respondent’s age to simulate {study.reference['draws_per_person']:,} "
        "profiles when tests are missing. Each age has equal weight, with an upward projection "
        "from 80 onward. Your own age never enters the calculation.",
        equation(side, f),
        f"[Open latest calculator]({CALCULATOR}) · [Download this version]({download(info, TOOL)}) · "
        f"[Full-precision functions](../results/formula-primary-{side}.json) · "
        f"[Years table](../results/years-{side}.json) · "
        "[Measurement protocols](measurements.md) · [Curve checks](curves.md)",
        "## Worked example",
        f"The example in the calculator gives a score of **{signed(d['demo']['score'], 7)}** "
        f"and a reading of **{d['demo']['years']:.1f} years**. "
        f"[Follow every step]({reader(info, 'years/' + side)}) from the readings below to the result.",
    ]
    fields = ["| Measurement | Unit | Example |", "|---|---|---:|"]
    for key in f["fields"]:
        label, unit, _ = FIELDS[key]
        fields.append(f"| {label} | {unit} | {d['example'][key]} |")
    parts.extend(
        [
            "\n".join(fields),
            "## How the curves add up",
            calculations(f, d["example"]),
            "Each row below adds one value to the score. The last column counts the development "
            "folds in which that term appeared at the chosen budget.",
        ]
    )
    rows = [
        "| Term | Measurement | Unit | Example | Contribution | Folds |",
        "|---|---|---|---:|---:|---:|",
    ]
    gridrows = [
        "| Term | Transform | Center | Scale | Training range | Knot positions in original units |",
        "|---|---|---:|---:|---|---|",
    ]
    curve_table = [
        "| Term | Ordinates in knot order | Outward slopes (low, high) |",
        "|---|---|---|",
    ]
    counts = {r["metric"]: r["n"] for r in d["path"]["stability"]}
    for i, t in enumerate(f["terms"], 1):
        k = t["metric"]
        term = f"{letter(side)}{i}"
        lab, unit = LABELS[k][1:]
        x = compute(k, d["example"], f["sex"])
        rows.append(
            f"| {term} | {lab} | {unit} | {value(x, 5)} | {signed(contribution(t, x), 6)} | {counts[k]}/5 |"
        )
        u = [t["center"] + t["scale"] * z for z in t["knots"]]
        knots = ", ".join(value(math.exp(z) if t["log"] else z, 5) for z in u)
        support = " to ".join(value(z, 6) for z in t["support"])
        typ = "ln" if t["log"] else "identity"
        gridrows.append(
            f"| {term} | {typ} | {value(t['center'], 7)} | {value(t['scale'], 7)} | {support} | {knots} |"
        )
        heights = ", ".join(fixed(z, 6) if abs(z) > 5e-7 else "0" for z in t["heights"])
        slopes = ", ".join(fixed(z, 6) for z in t["outward"])
        curve_table.append(f"| {term} | {heights} | {slopes} |")
    parts.extend(
        [
            "\n".join(rows),
            f"![All {side}’s component curves](assets/{side}.svg)",
            "## Numerical definition",
            "For each term, transform the raw input as shown and standardize it with "
            "$z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. "
            "Outside the first or last knot $b$, use the boundary height and the "
            "corresponding nonnegative outward slope $a_b$.",
            r"```math" + "\n" + r"h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)" + "\n```",
            "The same bounded curve continues beyond the training range. Its accuracy there "
            "is unknown. Values below are rounded for inspection. "
            "Use the linked JSON for calculation. Each interval stores four polynomial "
            "coefficients in descending powers of distance from the left knot in $z$. "
            "The sum has no additional intercept."
            + (
                " For a measured sedimentation rate of 0 mm/h, the limiting value from above is the left boundary height plus its outward slope. This is an extrapolation."
                if any(t["metric"] == 135 and t["log"] for t in f["terms"])
                else ""
            ),
            "\n".join(gridrows),
            "\n".join(curve_table),
            "## Alternative with more measured cases",
            f"The separate [common panel](../results/formula-common-{side}.json) uses "
            f"{len(d['common']['panels']['small']['fields'])} readings. "
            f"The score could be evaluated in {test['common_small']['n']:,} internal "
            f"holdout participants, with C = {interval(test['common_small']['estimates']['small'])}. "
            "These participants differ from those in the full comparison. "
            "Only the primary equation has a reference in years.",
            "[Run either equation locally](reproduce.md)",
            "[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)",
        ]
    )
    return "\n\n".join(parts) + "\n"


def performance(study):
    parts = [
        "# Performance at every measurement budget",
        "This table reports the budget search with one smoothing setting per sex. "
        "For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). "
        "Each row describes a budget "
        "in distinct readings. Derived terms sharing a measurement pay for it once. A larger "
        "budget may reuse an earlier panel. The first 95% crossing in development is bold.",
        "The five-fold column selected the budget. The internal holdout column uses the same "
        "people for every budget within sex, estimating absent measurements. The final columns "
        "restrict each panel to people with all its terms measured. Changes in population make "
        "the last column unsuitable for choosing a winner. A dash means no comparable pairs.",
        "Both the research code and the calculator use the same bounded curves beyond the "
        "training range. The calculator flags extrapolations. "
        "The supported column counts measured cases inside all training ranges.",
    ]
    for side in SIDES:
        d = study[side]
        p = d["path"]
        a = d["audit"]
        parts.extend(
            [
                f"## {side.title()}",
                f"{a['all']['n']:,} participants · {a['all']['deaths']:,} deaths · "
                f"{a['all']['pairs']:,} comparable pairs. "
                f"[Panel definitions and weights](../results/path-primary-{side}.json) · "
                f"[Matched estimates and paired differences](../results/audit-{side}.json)",
            ]
        )
        rows = [
            "| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |",
            "|---:|---:|---:|---|---:|---:|---:|---:|---:|---|",
        ]
        menu = ["| Budget | Measurements used by final fit |", "|---:|---|"]
        for row, v, step in zip(p["curve"], a["budgets"], p["development_path"], strict=True):
            assert row["budget"] == v["budget"] == step["budget"]
            b = row["budget"]
            label = str(b) if b != p["chosen_budget"] else f"**{b}**"
            full = v["all"]["estimates"]["small"]
            actual = v["measured"]
            c = interval(actual["estimates"].get("small"))
            rows.append(
                f"| {label} | {v['n_fields']} | {row['c']:.4f} | {interval(full)} | "
                f"{v['fraction_missing']:.1%} | {actual['n']:,} | {v['n_supported']:,} | "
                f"{actual['deaths']:,} | {actual['pairs']:,} | {c} |"
            )
            menu.append(f"| {label} | " + ", ".join(step["fields"]) + " |")
        parts.extend(
            [
                "\n".join(rows),
                "<details>\n<summary>Inputs at each budget</summary>\n\n"
                + "\n".join(menu)
                + "\n\n</details>",
            ]
        )
    parts.append("[Model details](model.md) · [Reproduce the study](reproduce.md)")
    return "\n\n".join(parts) + "\n"


def vector(side, form):
    from html import escape

    terms = form["terms"]
    height = 110 + math.ceil(len(terms) / 2) * 186 + 45
    accent = "#006d64" if side == "men" else "#764797"
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="940" height="{height}" viewBox="0 0 940 {height}">',
        f"<title>Fitted curves for {side}</title>",
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<g font-family="DejaVu Sans, Arial, sans-serif" fill="#182c34">',
    ]

    def text(x, y, s, size=15, fill="#172e36", bold=False, align="start"):
        out.append(
            f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" '
            f'fill="{fill}" text-anchor="{align}">{escape(s)}</text>'
        )

    text(25, 36, side.title() + "  /  Contributions to the score", 25, accent, True)
    text(
        25,
        65,
        "Higher means a higher score. Each plot has its own vertical scale. Dots mark fitted knots.",
        16,
    )
    text(
        25,
        87,
        "Horizontal axes are in the printed units. A log label indicates logarithmic spacing.",
        15,
        "#425b64",
    )
    for j, t in enumerate(terms):
        from .study import grid

        i = j + 1
        x, y = 27 + (j % 2) * 464, 110 + j // 2 * 186
        series = list(grid(t))
        a, b = series[0][0], series[-1][0]
        low, high = min(u[2] for u in series), max(u[2] for u in series)
        diff = max(0.000001, high - low)

        def point(z, h, x=x, y=y, a=a, b=b, high=high, diff=diff):
            return f"{x + 60 + 341 * (z - a) / (b - a):.2f},{y + 39 + 95 * (high - h) / diff:.2f}"

        text(x, y + 19, letter(side) + str(i) + "   " + LABELS[t["metric"]][1], 17, bold=True)
        text(
            x + 415,
            y + 19,
            ("log " if t["log"] else "") + LABELS[t["metric"]][2],
            14,
            "#526770",
            align="end",
        )
        for u in [low, high]:
            text(x + 51, y + 44 + 95 * (high - u) / diff, signed(u), 13, "#4c5f66", align="end")
        out.append(
            f'<polyline points="{point(a, 0)} {point(b, 0)}" stroke="#adbbbe" stroke-dasharray="5,4" />'
        )
        path = " ".join(point(z, h) for z, _, h in series)
        out.append(f'<polyline points="{path}" fill="none" stroke="{accent}" stroke-width="3"/>')
        for z, h in zip(t["knots"], t["heights"], strict=True):
            cx, cy = point(z, h).split(",")
            out.append(f'<circle cx="{cx}" cy="{cy}" r="3.7" fill="{accent}"/>')
        for z, u, _ in [series[0], series[len(series) // 2], series[-1]]:
            text(point(z, 0).split(",")[0], y + 157, value(u, 4), 14, "#425b64", align="middle")
        out.append(f'<path d="M{x} {y + 171} h422" stroke="#d9e1e2"/>')
    text(
        25,
        height - 20,
        "Shown to 0.75 scale units beyond the outer knots where supported. See the table for the full range.",
        15,
    )
    return "\n".join([*out, "</g>", "</svg>", ""])
