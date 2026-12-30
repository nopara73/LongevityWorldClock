"""The released investigation, using the same numerical examples as the chapters."""

import re
from copy import copy

import numpy as np

from research import paper as rp

from . import manuscript as ms
from . import screening
from .combined_chapters import charts, draw
from .composition import STAGES
from .layout import INK, SB, SEX, SLATE, TB, TEAL, B, L, R, S
from .metadata import PDF, TOOL, download
from .steps import GROUPS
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
        y += 18 if i + 1 not in GROUPS else 30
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
        "The next step uses the development records available for each individual biomarker. For example, only a subset of participants took a grip test. The number included can shrink further when a question requires several years of follow-up.",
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
        "Step 12   /   Scoring the evidence",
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
        f"Men’s grip strength is measured in kilograms of force. At {t['minimum'][0]:.1f} kgf the adjusted curve levels off. A stronger performance gets the same score. We keep this plateau when we combine the measurements.",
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
        "Step 12 tests for an association. Its fitted score can still point in a direction that conflicts with health recommendations. We check those conflicts next.",
    )
    screening.sex_counts(doc, s.early, 12, y + 16)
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
    if i == 13:
        paragraphs = body.split("\n\n")[1:8]
    else:
        rows = s.selection["tests"]["rows"]
        fits = [r["pooled"] for r in rows if r.get("pooled")]
        rdw = next(r["pooled"] for r in rows if r["metric"] == 106)
        paragraphs = [
            "If your health hasn’t changed, your biological age shouldn’t either.",
            "We tested whether a person’s first reading predicts their second reading better than the population median. The first reading is useful if it tells us something reproducible about this particular person.",
            "### A second blood count",
            f"For red cell distribution width, we compared two guesses for every person who returned. One guess was their own first result. The other was the median first result in development. We averaged the absolute errors separately. Using their own result reduced the average error by {rdw['reduction']:.1%}.",
            "We pooled men and women. We used a one-sided paired test and corrected for testing many biomarkers. Measurements without usable retests could not qualify.",
            f"We obtained retests for {len(fits)} of the {s.survivors[12]} biomarkers that reached this step. A calculation also had to pass for every ingredient. We separately checked {len(s.selection['tests']['auxiliary'])} additional inputs.",
            "### Both hands must pass",
            "For combined grip, the stronger hand, the weaker hand and their sum all beat their respective medians. All three passed the statistical check. Only the men’s sum reached this step.",
        ]
    for text in paragraphs:
        text = clean(text)
        if text.startswith("### "):
            y = doc.heading(y + 6, text[4:])
        else:
            y = doc.para(y, text, size=11.9, lead=15.7) + 9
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
        "Step 15   /   Combining curves",
        "How far does a simple average get?",
        "The curves already describe how mortality varied across each measurement. We wanted to know how much a more complex clock could add.",
    )
    y = doc.para(
        y,
        "We looked up each reading on its curve, divided by its follow-up in months and multiplied by 365.25. We averaged those annualized scores, including estimated contributions where tests were missing. Every curve had the same weight.",
    )
    y = doc.para(
        y + 7,
        "Then we let a model fit all the curves together from the same list of biomarkers. It could change the shape of any curve to improve the ranking. We compared both approaches on exactly the same people and pairs.",
    )
    y = doc.para(
        y + 7,
        "The C-index counts the fraction of comparable pairs ranked correctly, giving ties half credit. A coin toss scores 0.50. Each bar starts at that point, shown as 50%.",
    )
    y = plot(doc, y + 3, spec)
    m, w = [c.comparison["audit"]["models"]["13"] for c in s.clocks]
    y = doc.para(
        y,
        f"The joint refit gained {100 * m[3]:.2f} percentage points in men (95% interval {100 * m[4]:.2f} to {100 * m[5]:.2f}) and {100 * w[3]:.2f} in women ({100 * w[4]:.2f} to {100 * w[5]:.2f}). Much of the predictive information survived even the simplest combination.",
    )
    y = doc.para(
        y + 7,
        "We kept the original curves. A joint refit could reverse the relationship we checked against recommendations. We accepted a modest loss of predictive accuracy so that a change on an individual curve would retain its meaning in the equation.",
    )
    screening.bottom(
        doc,
        y,
        ("All comparisons", doc.source("docs/full-results.md")),
        ("Measurements", doc.source("docs/measurements.md")),
    )


def race(doc, s):
    y = doc.begin(
        "Step 15   /   Comparison",
        "Sixteen ways to rank the same people",
        "The first two columns use the internal test. The last two use later US surveys. Compare methods within a column. The populations and follow-up differ across samples.",
    )
    y = doc.table(
        y,
        ["Approach", "Men", "Women", "Men, later", "Women, later"],
        list(s.methods()),
        [216, 66, 68, 79, 91],
        fs=8.5,
        rh=19,
        emphasis=[0, 6, 14],
    )
    y = doc.note(
        y + 16,
        "C-indices adjusted for age. The prior clock used a different panel. The joint refit used the same candidates. We saw the test comparisons while choosing the approach. They are exploratory.",
    )
    y = doc.heading(y + 14, "From biomarkers to readings")
    y = doc.para(
        y,
        "A man’s best grip is 50 kgf on one side and 40 kgf on the other. His maximum is 50 and his combined grip is 90. We use the stronger hand twice, measuring it only once.",
    )
    y = doc.table(
        y + 3,
        ["Panel", "Biomarkers", "Readings", "Complete training records"],
        [[c.sexes, len(c.terms), len(c.fields), c.perf["complete"]] for c in s.clocks],
        [105, 100, 95, 220],
        rh=21,
    )
    y = doc.note(
        y + 15,
        "Nobody supplied every reading. Even the simple average needs a way to estimate missing contributions.",
    )
    screening.bottom(
        doc,
        y,
        ("Detailed comparison", doc.source("docs/model.md")),
        ("Paired intervals", doc.source("docs/full-results.md")),
    )


def chapter(doc, files, spec, i):
    _title, slug = STAGES[i - 1]
    short = {
        16: "When a reading is missing",
        17: "One scale for different curves",
        18: "How much does each curve add?",
        19: "How many readings are enough?",
        20: "How uncertain is a partial score?",
        21: "Tests on held-out participants",
        22: "From a mortality score to years",
    }
    y = doc.begin(f"Step {i}   /   Building the clock", short[i])
    body = files[f"docs/{slug}.md"].split("\n\n")[1:-1]
    widths = {
        16: [145, 138, 237],
        19: [92, 100, 95, 101, 132],
        20: [217, 148, 155],
        21: [64, 64, 62, 58, 84, 188],
        22: [160, 165, 195],
    }
    for item in body:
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
                    rh=16 if i == 22 else 18.5,
                    fs=8.2,
                    hs=7.7,
                )
                + 19
            )
        elif item.startswith("### "):
            y = doc.heading(y + 2, item[4:])
        elif not item.startswith("["):
            y = doc.para(
                y, clean(item), size=10.55 if i == 22 else 11.0, lead=12.6 if i == 22 else 13.75
            ) + (3 if i == 22 else 5.5)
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
        "The equation uses the same curves for a full examination and for a single test. A partial score relies on assumptions about the missing measurements. Its estimated spread omits both uncertainty about the curves and uncertainty about survival. Adding a test can change a score even if health is unchanged.",
    )
    y = doc.heading(y + 9, "Young adults and extrapolation")
    y = doc.para(
        y,
        "At ages 18–19 the median reading was "
        + f"{s.m.ref['checks']['young']['median']:.1f} years for men and {s.w.ref['checks']['young']['median']:.1f} for women. The scale compresses ages substantially. A gap from someone’s calendar age cannot be read as years of accelerated aging. Beyond 79 we rely on a projection.",
    )
    y = doc.heading(y + 9, "What the comparison leaves open")
    y = doc.para(
        y,
        "The simple average came close to a joint refit. That shows how much of the ranking is available in the individual scores. It cannot isolate the contributions of screening, fitting the shapes and estimating missing values. The holdouts have influenced development. A new population with the full panel would supply a stronger test.",
    )
    y = doc.heading(y + 9, "Checking the annual scale")
    y = doc.para(
        y,
        "Survey respondents contributed 1,024 possible profiles each. We resampled survey units 2,000 times. The intervals describe sampling variation conditional on the score and the reconstruction model.",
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


def atlas(doc, c, start):
    y = doc.begin(
        "Equations   /   " + c.sexes,
        f"{c.sexes}   ·   Curve contributions",
        "Horizontal axes show the measured range. The vertical scale runs from zero to the largest contribution in each chart. Dots mark the fictional profile.",
    )
    color = SEX[c.side]
    for j, t in enumerate(c.terms[start : start + 10]):
        a, b = t["bounds"]
        u = L + (j % 2) * 267
        top = y + 115 * (j // 2)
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
        doc.dot(*pt(c.x[start + j], c.full["contributions"][start + j]), 2.7, INK)
        doc.text(u + 8, top + 93, f"{a:.4g}", S, 8, SLATE)
        doc.text(u + 240, top + 93, f"{b:.4g}", S, 8, SLATE, "right")
        doc.text(u + 240, top + 16, f"Maximum {mx:.5f}", S, 8, SLATE, "right")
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
        "Each row uses the same fictional profile. Multiply the annualized score by the final coefficient. The coefficient includes both calibration and the normalized overlap discount.",
    )
    rows = []
    for j, t in enumerate(c.terms[start : start + 24], start):
        rows.append(
            [
                str(j + 1) + ". " + clean(LABELS[t["metric"]][1]),
                f"{c.x[j]:.5g}",
                f"{c.raw(t['metric'], c.x[j]):.5g}",
                f"{t['final_coefficient']:.6g}",
                f"{c.full['contributions'][j]:.7f}",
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
        f"Summing all {len(c.terms)} contributions before rounding gives {c.full['score']:.7f}. The reference scale maps that score to {c.full['years']:.1f} years. The online example lists the {len(c.fields)} input readings and their units.",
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
    "peers",
    "direction",
    "repeatability",
    "choice",
    "missing",
    "calibrate",
    "discount",
    "budget",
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
    for page in (rp.peers, rp.adjusted, rp.single, rp.duration):
        pages.append((page.__name__, lambda d, p=page: screening.illustration(p)(d, old)))
    pages.extend(
        [
            ("scoring", lambda d: checks(d, s, files)),
            ("direction", lambda d: filter_page(d, s, files, 13)),
            ("repeatability", lambda d: filter_page(d, s, files, 14)),
            ("choice", lambda d: comparison(d, s, plots[15])),
            ("comparison", lambda d: race(d, s)),
        ]
    )
    for i in range(16, 23):
        pages.append((KEYS[i - 1], lambda d, i=i: chapter(d, files, plots[i], i)))
    pages.append(("discussion", lambda d: discussion(d, s)))
    for c in s.clocks:
        for start in range(0, len(c.terms), 10):
            pages.append(
                (
                    c.side if start == 0 else c.side + str(start),
                    lambda d, c=c, j=start: atlas(d, c, j),
                )
            )
        for start in (0, 24):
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
