"""The released investigation, using the same numerical examples as the chapters."""

import re
from copy import copy

import numpy as np

from research import paper as rp

from . import manuscript as ms
from . import screening
from .combined_chapters import YOUNG_ADULT_LIMIT, charts, draw
from .composition import STAGES
from .layout import INK, SB, SEX, SLATE, TB, TEAL, B, L, R, S
from .metadata import PDF, TOOL, download
from .steps import CLOCK_GROUPS as GROUPS
from .study import LABELS


def clean(s):
    return (
        re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        .replace("**", "")
        .replace("’", "’")
        .replace("₁", "1")
        .replace("₂", "2")
        .replace("₅", "5")
        .replace("₇", "7")
    )


def contents(doc):
    doc.begin("Research article", "Contents")
    doc.text(R, 77, "Select a step to open its evidence.", S, 9, SLATE, "right")
    y = 110
    for i, (title, slug) in enumerate(STAGES, 1):
        if i in GROUPS:
            doc.text(L, y, GROUPS[i], TB, 14, INK)
            doc.line(L, y + 6, R, y + 6)
            y += 22
        page = KEYS[i - 1]
        doc.text(L, y, f"{i:02}", SB, 9, TEAL, url=doc.source("docs/" + slug + ".md"))
        doc.text(L + 25, y, title, S, 10, INK, limit=B - 55, url="#" + page)
        doc.text(R, y, doc.sections[page], SB, 9, TEAL, "right", url="#" + page)
        y += 16 if i + 1 not in GROUPS else 27
    for key, label in [
        ("discussion", "Interpretation and limits"),
        ("men", "All curves and worked contributions"),
        ("references", "References and study materials"),
    ]:
        y += 20
        doc.text(L, y, label, SB, 10, TEAL, url="#" + key)
        doc.text(R, y, doc.sections[key], SB, 10, TEAL, "right", url="#" + key)


def cohort(doc, s):
    y = doc.begin(
        "Step 11   /   Linked records",
        "From an examination to a death record",
        "A study can report that grip strength predicts mortality without releasing the data needed to check it alongside another measurement.",
    )
    y = doc.para(
        y,
        "For each measurement, we needed individual records giving the reading, age at measurement, sex, duration of follow-up and whether the person died. We checked compatibility of the measurement and follow-up separately for each sex.",
    )
    y = doc.heading(y + 14, "What we could acquire")
    y = doc.para(
        y,
        f"Of {s.survivors[9]} biomarkers with a dedicated review, we obtained linked records for {s.survivors[10]}. The US National Health and Nutrition Examination Surveys contributed repeated survey waves. Two Costa Rican cohorts and population and clinical studies in other countries extended the range of tests.",
    )
    y = doc.para(
        y + 5,
        "We used follow-up from the examination, respecting the date observation began. Where a hospital recorded only death or discharge, observation ended at discharge. People lost before a given horizon may differ from those we could follow.",
    )
    y = doc.heading(y + 16, "Which records trained the score?")
    y = doc.para(
        y,
        f"The final panels had at least one usable result in the groups below. Development records came from {s.survey_count} samples in {s.country_count} countries. We kept people from the same study back for testing and reserved the 2015–18 US surveys for a later test.",
    )
    y = doc.table(
        y + 5,
        ["Panel", "Development", "Internal test", "Later test"],
        [
            [
                c.sexes,
                f"{c.model['training']:,}",
                f"{c.perf['audit']['n']:,}",
                f"{c.perf['later']['n']:,}",
            ]
            for c in s.clocks
        ],
        [138, 126, 128, 128],
        rh=25,
    )
    y = doc.para(
        y + 26,
        "A single examination can link a measurement to survival. We need a second examination to see how much that measurement varies over a few days.",
    )
    screening.sex_counts(doc, s.early, 11, y + 22)
    screening.bottom(
        doc,
        y + 48,
        ("Databases and follow-up", doc.source("docs/surveys.md")),
        ("Protocols and access", doc.source("docs/data-search.md")),
    )


def checks(doc, s, files):
    y = doc.begin(
        "Step 13   /   Scoring the evidence",
        "Where the evidence runs thin",
        "A statistically convincing relationship can still give its best score to a very unusual reading. The far end of a curve may rest on a handful of observations.",
    )
    y = doc.para(
        y,
        "We estimated how the slope changes between nearby readings. A longer gap between observations leaves more room for the curve to bend. We allowed a valley, a steady trend or a plateau. Age enters the analysis, but the same reading receives the same score at every age.",
    )
    y = doc.heading(y + 13, "Give uncertain advantages less credit")
    y = doc.para(
        y,
        "For each reading, take the difference between its estimated months lost and the lowest estimate inside the measured range. Square that difference, add the variance of the fitted loss relative to the sample average, then take the square root. We keep the closest curve with at most one minimum.",
    )
    y = doc.para(
        y + 6,
        "We calculate the best point among measured readings. Extensions beyond them can affect an extreme score but cannot move that best point. For tests of capacity, such as grip strength, greater ability must never make a person worse off.",
    )
    t = s.m.terms_by_id[53]
    y = doc.heading(y + 14, "The better end of a capacity test")
    y = doc.para(
        y,
        f"Men’s grip strength is measured in kilograms of force. At {t['minimum'][0]:.1f} kgf the adjusted curve levels off. A stronger performance gets the same score. The curve enters the weighting analysis with this plateau. The men’s fit later gives grip zero weight.",
    )
    y = doc.table(
        y + 3,
        ["Maximum grip", "30 kgf", "40 kgf", "50 kgf", "60 kgf"],
        [
            [
                "Months above minimum",
                *[f"{s.m.raw(53, k) * t['month'] / 365.25:.3f}" for k in (30, 40, 50, 60)],
            ]
        ],
        [192, 82, 82, 82, 82],
        rh=26,
    )
    y = doc.note(
        y + 20,
        "Step 13 tests for an association. Its fitted score can still point in a direction that conflicts with health recommendations. We check those conflicts next.",
    )
    screening.sex_counts(doc, s.early, 13, y + 16)
    screening.bottom(
        doc,
        y + 40,
        ("Grip and every test", doc.source("docs/screen.md")),
        ("Uncertainty and capacity rules", doc.source("research/selection/methods.md")),
    )


def filter_page(doc, s, files, i):
    slug = STAGES[i - 1][1]
    body = files[f"docs/{slug}.md"]
    y = doc.begin(f"Step {i}   /   Screening", STAGES[i - 1][0])
    paragraphs = body.split("\n\n")[1:7]
    for text in paragraphs:
        text = clean(text)
        if text.startswith("### "):
            y = doc.heading(y + 6, text[4:])
        else:
            y = doc.para(y, text, size=11.9, lead=15.7) + 9
    y = doc.heading(y + 5, "Painful losses")
    for row in body.split("## Painful losses\n\n")[1].split("\n\n")[0].splitlines():
        y = doc.para(y, clean(row.removeprefix("- ")), size=10.2, lead=12) + 5
    screening.sex_counts(doc, s.early, i, y + 20)
    screening.bottom(
        doc,
        y + 47,
        ("Painful losses", doc.source(f"docs/{slug}.md#painful-losses")),
        ("Every decision", doc.source("research/selection/decisions.md")),
    )


def plot(doc, y, spec):
    texts, lines, bars = draw(spec)
    k = B / 800
    doc.box(L, y, B, 306 * k, "#f8faf9")
    for x, t, w, h, color in bars:
        doc.box(L + k * x, y + k * t, k * w, k * h, color)
    for points, color, sw in lines:
        doc.path([(L + k * x, y + k * t) for x, t in points], color, sw * k)
    for x, t, v, a, col, b in texts:
        doc.text(
            L + k * x,
            y + k * t,
            v,
            SB if b else S,
            11 if t == 31 else 9.2,
            col,
            {"start": "left", "middle": "center", "end": "right"}[a],
        )
    return y + 306 * k + 19


def comparison(doc, s, spec):
    y = doc.begin(
        "Step 16   /   Combining curves",
        "How far does a simple average get?",
        "The curves already describe how mortality varied across each measurement. We wanted to know how much a more complex clock could add.",
    )
    y = doc.para(
        y,
        "We looked up each reading on its curve, divided by its follow-up in months and multiplied by 365.25. We averaged those annualized scores, including estimated contributions where tests were missing. Every curve had the same weight.",
    )
    y = doc.para(
        y + 7,
        "Then we used the survival records to estimate how much weight to give each curve. We discounted overlap, optimized repeatability and distributed influence. All three approaches faced exactly the same people and pairs.",
    )
    y = doc.para(
        y + 7,
        "The C-index counts the fraction of comparable pairs ranked correctly, giving ties half credit. A coin toss scores 0.50. Each bar starts at that point, shown as 50%.",
    )
    y = plot(doc, y + 3, spec)
    m, w = [c.comparison["audit"]["models"]["16"] for c in s.clocks]
    y = doc.para(
        y,
        f"The final weighting changed the C-index by {100 * m[3]:.2f} percentage points in men (95% interval {100 * m[4]:.2f} to {100 * m[5]:.2f}) and {100 * w[3]:.2f} in women ({100 * w[4]:.2f} to {100 * w[5]:.2f}). Much of the predictive information survived even the simplest combination.",
    )
    y = doc.para(
        y + 7,
        "Each curve keeps the shape we checked against recommendations. A larger coefficient increases its influence without changing which readings get the best scores.",
    )
    screening.bottom(
        doc,
        y,
        ("All comparisons", doc.source("docs/full-results.md")),
        ("Measurements", doc.source("docs/measurements.md")),
    )


def race(doc, s):
    y = doc.begin(
        "Step 16   /   Comparison",
        "How the approaches compare",
        "The first two columns use the internal test. The last two use later US surveys. Compare methods within a column. The populations and follow-up differ across samples.",
    )
    y = doc.table(
        y,
        ["Approach", "Men", "Women", "Men, later", "Women, later"],
        list(s.methods()),
        [216, 66, 68, 79, 91],
        fs=8.5,
        rh=19,
        emphasis=[0, len(list(s.methods())) - 1],
    )
    y = doc.note(
        y + 16,
        "C-indices adjusted for age. All methods used the same eligible pool. We saw the test comparisons while choosing the approach. They are exploratory.",
    )
    y = doc.heading(y + 14, "From biomarkers to readings")
    y = doc.para(
        y,
        "Urine albumin contributes both on its own and in the albumin-to-creatinine ratio. We measure it once.",
    )
    y = doc.table(
        y + 3,
        ["Panel", "Eligible", "Nonzero terms", "Direct readings", "Auxiliary"],
        [
            [
                c.sexes,
                len(c.terms),
                len(c.direct),
                len(c.direct_fields),
                len(c.fields) - len(c.direct_fields),
            ]
            for c in s.clocks
        ],
        [91, 90, 120, 119, 100],
        rh=21,
    )
    y = doc.note(
        y + 15,
        "Few people supplied every reading. Even the simple average needs a way to estimate missing contributions.",
    )
    screening.bottom(
        doc,
        y,
        ("Detailed comparison", doc.source("docs/model.md")),
        ("Paired intervals", doc.source("docs/full-results.md")),
    )


def final_lists(doc, s):
    y = doc.begin(
        "Step 15   /   Finalists",
        STAGES[14][0],
        f"Of the {s.survivors[13]} eligible biomarkers, {s.step15['count'][2]} kept positive weight when we optimized repeatability in years (Step 20). The lists below show the {s.finalists['count'][2]} that contribute after we distribute influence (Step 21).",
        display=False,
    )
    doc.text(L, 79, STAGES[14][0], TB, 21, INK, limit=B)
    sets = [{t["metric"] for t in c.direct} for c in s.clocks]
    a, b = sets
    names = {t["metric"]: clean(t["name"]) for c in s.clocks for t in c.direct}
    for title, group in [("Both clocks", a & b), ("Men only", a - b), ("Women only", b - a)]:
        y = doc.heading(y + 7, f"{title}   /   {len(group)}")
        y = doc.para(
            y,
            ", ".join(sorted((names[k] for k in group), key=str.casefold)) + ".",
            size=10,
            lead=13,
        )
    y = doc.heading(y + 7, "Painful losses")
    zero = s.step15["zero"]
    for c, i in zip(s.clocks, (1, 2), strict=True):
        lost = ", ".join(clean(c.terms_by_id[k]["name"]) for k, j in zero if j == i)
        y = doc.para(y, f"{c.sexes}, Step 20. Zero weight for {lost}.", size=10, lead=13) + 4
    y = doc.para(
        y + 4,
        f"Step 21 redistributed influence across the same terms. Vitamin B12 has almost no influence in men. The men’s equation uses {len(a)} contributions and the women’s uses {len(b)}. They require {len(s.m.direct_fields)} and {len(s.w.direct_fields)} distinct readings respectively. Other readings can help estimate missing values.",
        size=10.4,
        lead=13.5,
    )
    screening.bottom(
        doc,
        y,
        ("Step 20 · Repeatability", doc.source("docs/stability.md")),
        ("The final lists", doc.source("docs/finalists.md")),
    )


def repeat_checks(doc, s):
    y = doc.begin(
        "Step 23   /   Repeat visits",
        "How far did the clock move?",
        f"We scored {s.m.visits['people']} men and {s.w.visits['people']} women who returned for a second examination. Neither visit contributed to fitting the weights. We kept only readings available on both visits for that person.",
    )

    def rows(period):
        for c in s.clocks:
            v = c.visits["timing"][period]
            for key, title in (
                ("Individual", "Individual"),
                ("Years", "Step 20"),
                ("Spread", "Step 21"),
            ):
                row = v["methods"][key]["values"]
                yield [
                    c.sexes,
                    title,
                    v["n"],
                    f"{row['rms_years'][0]:.2f}",
                    f"{row['median'][0]:.2f}",
                    f"{row['over10'][0]:.1f}%",
                ]

    for label, period in [
        ("All repeat visits", "all"),
        ("1 to 16 days apart", "early"),
        ("17 to 48 days apart", "late"),
    ]:
        y = doc.heading(y + 6, label)
        y = (
            doc.table(
                y,
                ["Panel", "Weighting", "People", "RMS years", "Median", "Over 10 years"],
                list(rows(period)),
                [65, 135, 65, 92, 60, 103],
                fs=8.4,
                rh=15,
                emphasis=[2, 5],
            )
            + 12
        )
    y = doc.para(
        y + 4,
        f"The root mean square (RMS) gives large swings more weight. It rose for both sexes at Step 21. Both paired intervals include zero. In the blood-only check, the men’s increase was {s.m.visits['blood']['methods']['Spread']['vs_years']['rms_years'][0]:.2f} years. Neither visit included a grip test.",
        size=10,
        lead=12.2,
    )
    screening.bottom(
        doc,
        y,
        ("Paired uncertainty", doc.source("docs/full-results.md#repeat-visits")),
        ("Scores and checks", doc.source("studies/scoring/README.md")),
    )


def chapter(doc, files, spec, i):
    _title, slug = STAGES[i - 1]
    short = {
        17: "When a reading is missing",
        18: "One scale for different curves",
        19: "How much does each curve add?",
        20: "Optimize the clock for repeatability",
        21: "Distribute influence across biomarkers",
        22: "How uncertain is a partial score?",
        23: "Tests on held-out participants",
        24: "From a mortality score to years",
    }
    y = doc.begin(f"Step {i}   /   Building the clock", short[i])
    body = files[f"docs/{slug}.md"].split("\n\n")[1:-1]
    widths = {
        17: [145, 138, 237],
        22: [217, 148, 155],
        23: [64, 64, 62, 58, 84, 188],
        24: [160, 165, 195],
    }
    for item in body:
        if i == 23 and item.startswith("### How much did the age"):
            break
        if item.startswith("- "):
            for label in item.splitlines():
                y = doc.para(y, "• " + label.removeprefix("- "), size=10.4, lead=12.35)
            y += 4
            continue
        if item.startswith("!["):
            y = plot(doc, y - 4, spec)
        elif item.startswith("|"):
            cells = [[v.strip() for v in row.strip("|").split("|")] for row in item.splitlines()]
            y = (
                doc.table(
                    y - 4,
                    cells[0],
                    cells[2:],
                    widths[i],
                    rh=16 if slug == "years" else 18.5,
                    fs=8.2,
                    hs=7.7,
                )
                + 19
            )
        elif item.startswith("### "):
            y = doc.heading(y + 2, item[4:])
        elif not item.startswith("["):
            y = doc.para(
                y,
                clean(item),
                size=10.4 if i in (17, 20, 21, 22, 23, 24) else 11.0,
                lead=12.35 if i in (17, 20, 21, 22, 23, 24) else 13.75,
            ) + (3 if slug == "years" else 5.5)
    screening.bottom(
        doc,
        y - 3,
        ("Step " + str(i) + "   /   Method and evidence", doc.source("docs/" + slug + ".md")),
        ("Worked equations", doc.source("docs/men.md")),
    )


def discussion(doc, s):
    y = doc.begin(
        "Discussion",
        "What the score can tell us",
        "The age on the calculator expresses a mortality ranking in years. It cannot tell an individual how many years they have left.",
    )
    y = doc.heading(y, "Incomplete panels")
    y = doc.para(
        y,
        "The equation uses the same curves for a full examination and for a single test. A partial score relies on assumptions about the missing measurements. The reported range covers missing data alone. A clinic without local measurements for comparison may see systematic errors. Restoring measurements can change a score even if health is unchanged.",
    )
    y = doc.heading(y + 9, "Young adults and extrapolation")
    y = doc.para(
        y,
        f"{YOUNG_ADULT_LIMIT} At ages 18–19 the median reading was "
        f"{s.m.ref['checks']['young']['median']:.1f} years for men and {s.w.ref['checks']['young']['median']:.1f} for women. A gap from someone’s calendar age cannot be read as years of accelerated aging. Beyond 79 we rely on a projection.",
    )
    y = doc.heading(y + 9, "What the comparison leaves open")
    y = doc.para(
        y,
        "The comparison isolates the effect of combining scores in different ways. It cannot isolate the contributions of screening, fitting the shapes and estimating missing values. The holdouts have influenced development. A new population with the full panel would supply a stronger test.",
    )
    y = doc.heading(y + 9, "Checking the annual scale")
    y = doc.para(
        y,
        "Each respondent contributed equal total weight across up to 128 possible profiles. We resampled survey units 2,000 times. The intervals describe sampling variation conditional on the score and the reconstruction model.",
    )
    y = doc.table(
        y + 4,
        ["Panel", "People aged 18–79", "Score trend per year", "95% interval"],
        [
            [
                c.sexes,
                f"{c.ref['n']:,}",
                f"{c.model['scale']['slope']:.5f}",
                f"{c.ref['interval'][0]:.5f}–{c.ref['interval'][1]:.5f}",
            ]
            for c in s.clocks
        ],
        [95, 135, 142, 148],
    )
    y = doc.note(
        y + 15,
        "The trend uses median scores at ages 55–79. The age reference includes participants used for testing. Converting to years has no independent validation.",
    )
    screening.bottom(
        doc,
        y,
        ("Annual estimates", doc.source("docs/reference.md")),
        ("Offline calculator", download(doc.info, TOOL)),
    )


def curve_pages(count):
    """Distribute pairs of plots across pages. Only the last row can be incomplete."""
    rows = (count + 1) // 2
    pages = (rows + 4) // 5
    for i in range(pages):
        yield 2 * (i * rows // pages), min(count, 2 * ((i + 1) * rows // pages))


def atlas(doc, c, start, end):
    y = doc.begin(
        "Equations   /   " + c.sexes,
        f"{c.sexes}   ·   Curve contributions",
        "Horizontal axes show the measured range. The vertical scale runs from zero to the largest contribution in each chart. Dots mark the fictional profile.",
    )
    color = SEX[c.side]
    row_height = 575 / ((end - start + 1) // 2)
    for j, t in enumerate(c.direct[start:end]):
        a, b = t["bounds"]
        u = L + (j % 2) * 267
        top = y + row_height * (j // 2)
        name = clean(LABELS[t["metric"]][1])
        doc.text(u, top + 2, f"{start + j + 1}. {name}", SB, 8.3, INK, limit=250)
        doc.text(u, top + 16, clean(LABELS[t["metric"]][2]), S, 8, SLATE)
        x = np.unique(
            np.r_[a, np.asarray(t["x"])[(np.asarray(t["x"]) >= a) & (np.asarray(t["x"]) <= b)], b]
        )
        v = c.effect(t["metric"], x)
        mx = v.max()

        def pt(z, q, u=u, top=top, a=a, b=b, mx=mx):
            return (u + 8 + 232 * (z - a) / (b - a), top + 79 - 50 * q / mx)

        doc.line(u + 8, top + 79, u + 240, top + 79)
        doc.path([pt(z, q) for z, q in zip(x, v, strict=True)], color, 1.45)
        k = t["metric"]
        doc.dot(*pt(c.x[list(c.terms_by_id).index(k)], c.contribution(k, c.full)), 2.7, INK)
        doc.text(u + 8, top + 93, f"{a:.4g}", S, 8, SLATE)
        doc.text(u + 240, top + 93, f"{b:.4g}", S, 8, SLATE, "right")
        doc.text(u + 240, top + 16, f"Maximum {mx:.5g}", S, 8, SLATE, "right")
    doc.text(
        L,
        735,
        "All inputs, curve points and coefficients",
        SB,
        9,
        TEAL,
        url=doc.source(f"docs/{c.side}.md"),
    )


def terms(doc, c, start):
    y = doc.begin(
        "Worked equation   /   " + c.sexes,
        c.sexes + "   ·   Adding the contributions",
        "Each row uses the same fictional profile. Multiply the annualized score by the final coefficient. It includes calibration, the overlap discount and the final influence factor.",
    )
    rows = []
    for j, t in enumerate(c.direct[start : start + 24], start):
        ix = list(c.terms_by_id).index(t["metric"])
        rows.append(
            [
                str(j + 1) + ". " + clean(LABELS[t["metric"]][1]),
                f"{c.x[ix]:.5g}",
                f"{c.raw(t['metric'], c.x[ix]):.5g}",
                f"{t['final_coefficient']:.6g}",
                f"{c.full['contributions'][ix]:.6g}",
            ]
        )
    y = doc.table(
        y + 4,
        ["Biomarker", "Value", "Annualized", "Coefficient", "Contribution"],
        rows,
        [200, 65, 78, 87, 90],
        fs=7.9,
        rh=19,
    )
    y = doc.para(
        y + 23,
        f"Summing all {len(c.direct)} contributions before rounding gives {c.full['score']:.7f}. The reference scale maps that score to {c.full['years']:.1f} years. The online example lists the {len(c.direct_fields)} direct readings and their units.",
    )
    screening.bottom(
        doc,
        y,
        ("Check this example", doc.source(f"docs/{c.side}.md")),
        ("Reference years", doc.source("docs/years.md")),
    )


KEYS = [
    "discovery",
    "definitions",
    "age",
    "age",
    "progression",
    "progression",
    "access",
    "access",
    "literature",
    "literature",
    "cohort",
    "repeatability",
    "peers",
    "direction",
    "finalists",
    "choice",
    "missing",
    "calibrate",
    "discount",
    "stability",
    "influence",
    "spread",
    "tests",
    "reference_years",
]


def render(folder, info, s, old, files):
    pdf = folder / PDF
    early = copy(s.early)
    for key in ("catalogues", "catalogue_additions", "variant_ids", "cpg_sites"):
        setattr(early, key, getattr(old, key))
    early.first_exclusion = {
        k: m["exit"] + 1 for k, m in early.catalogue["metrics"].items() if m["exit"] < 11
    }
    plots = charts(s)
    pages = [
        ("front", lambda d: ms.front(d, s)),
        ("clock_comparison", lambda d: ms.clock_comparison(d, s)),
        ("contents", contents),
    ]
    for i, func in [
        (1, ms.discovery),
        (2, ms.definitions),
        (3, ms.age_and_history),
        (5, ms.progression_and_behavior),
        (7, ms.practical),
        (9, ms.literature),
    ]:
        pages.append((KEYS[i - 1], lambda d, f=func: f(d, early)))
    pages.append(("cohort", lambda d: cohort(d, s)))
    pages.append(("repeatability", lambda d: filter_page(d, s, files, 12)))
    from .integrated import step12_evidence

    active = copy(old)
    active.evidence = step12_evidence(old.evidence, s.selection)
    for page in (rp.peers, rp.adjusted, rp.single, rp.duration):
        pages.append((page.__name__, lambda d, p=page: screening.illustration(p)(d, active)))
    pages.extend(
        [
            ("scoring", lambda d: checks(d, s, files)),
            ("direction", lambda d: filter_page(d, s, files, 14)),
            ("finalists", lambda d: final_lists(d, s)),
            ("choice", lambda d: comparison(d, s, plots[16])),
            ("comparison", lambda d: race(d, s)),
        ]
    )
    for i in range(17, len(STAGES) + 1):
        pages.append((KEYS[i - 1], lambda d, i=i: chapter(d, files, plots[i], i)))
        if i == 23:
            pages.append(("repeat_visits", lambda d: repeat_checks(d, s)))
    pages.append(("discussion", lambda d: discussion(d, s)))
    for c in s.clocks:
        for start, end in curve_pages(len(c.direct)):
            pages.append(
                (
                    c.side if start == 0 else c.side + str(start),
                    lambda d, c=c, j=start, k=end: atlas(d, c, j, k),
                )
            )
        for start in range(0, len(c.direct), 24):
            pages.append(("terms" + c.side + str(start), lambda d, c=c, j=start: terms(d, c, j)))
    pages.append(("references", lambda d: ms.references(d, old)))
    authors = ms.credits(info)
    doc = rp.Report(pdf, info, len(pages) + len(authors), [key for key, _ in pages])
    for _, page in pages:
        page(doc)
    for i, group in enumerate(authors, 1):
        ms.contributors_page(doc, group, i, len(authors))
    doc.end()
    return pdf, doc.total
