"""Post-audit reference years. The plotted data are aggregate survey estimates."""

from .layout import LIGHT, PALE, SB, SEA, SEX, SLATE, TEAL, WHITE, B, L, R, S
from .study import SIDES, interval


def annual_plot(doc, s, y):
    """Use the same axes for both strata. Distinguish grouped older checks."""
    for i, side in enumerate(SIDES):
        ref = s[side]["reference"]
        color = SEX[side]
        left = L + 21 + 267 * i
        right = left + 224
        top = y + 13
        bottom = y + 141

        def x(age, left=left, right=right):
            return left + (age - 18) * (right - left) / 72

        def v(years, bottom=bottom, top=top):
            return bottom - (years - 15) * (bottom - top) / 80

        doc.text(left - 20, y, side.title(), SB, 10.6, color)
        at18 = ref["annual"][0]["median"]
        at20 = ref["annual"][2]["median"]
        doc.text(right, y, f"At 18   {at18:.1f}      At 20   {at20:.1f}", SB, 8.45, color, "right")
        doc.box(x(80), top, right - x(80), bottom - top, PALE)
        for t in (20, 40, 60, 80):
            doc.line(left, v(t), right, v(t), LIGHT, 0.55)
            doc.text(left - 6, v(t) + 2.7, str(t), S, 7.9, SLATE, "right")
        doc.line(left, bottom, right, bottom, SLATE)
        for age in (18, 30, 40, 50, 60, 70, 80, 90):
            doc.line(x(age), bottom, x(age), bottom + 3, SLATE)
            doc.text(x(age), bottom + 13, str(age), S, 7.9, SLATE, "center")
        doc.text((left + right) / 2, bottom + 27, "Survey age (years)", S, 8.1, SLATE, "center")
        annual = ref["annual"]
        area = [(x(t["age"]), v(t["lo"])) for t in annual]
        area.extend((x(t["age"]), v(t["hi"])) for t in reversed(annual))
        doc.path(area, color, 0, "#b8e0d7" if i == 0 else "#dfd3ed")
        doc.line(x(18), v(18), x(90), v(90), SLATE, 0.85, dash=[3, 2])
        doc.path([(x(t["age"]), v(t["median"])) for t in annual], color, 1.45)
        for point in [annual[0], annual[-1]]:
            doc.dot(x(point["age"]), v(point["median"]), 2.45, color, WHITE, 0.6)
        for age, key in [(82, "early80s"), (87, "late80s")]:
            doc.dot(x(age), v(ref["checks"][key]["median"]), 2.75, WHITE, color, 1.45)
    return bottom + 44


def reference_years(doc, s):
    y = doc.begin(
        "Appendix    /    Reference years",
        "How a score becomes years",
        "Imagine equal groups at every adult age. If 40% of one group have a lower score than yours, "
        "that group contributes 0.4 years. Sum those fractions and add 18.",
    )
    y = doc.para(
        y,
        "A reading of 45 means the fractions add to 27. Those fractions can come from many ages. "
        "Even the median 18-year-old scores above some older adults, so the youngest group’s "
        "median exceeds the floor. Your own age never enters the calculation.",
    )
    y = doc.kicker(y + 10, "Figure 6   /   Median clock reading in years by survey age")
    y = annual_plot(doc, s, y)
    y = doc.note(
        y,
        "The solid line shows annual medians. Bands are pointwise 95% intervals from "
        f"{s.reference['resamples']:,} survey bootstrap replicates. The dashed diagonal marks equality. "
        "Open circles show separate checks at 80–84 and 85–89, excluded from fitting the scale.",
    )
    y = doc.heading(y + 12, "An open upper end")
    y = doc.para(
        y,
        "Let F(a, S) be the weighted fraction of same-sex scores below S at completed age a. "
        "We fit a straight line to the 25 annual median scores at ages 55–79. With its slope b, "
        "shift every score at ages 70–79 from its year’s midpoint to age 80. Give each year a "
        "tenth of the weight. Call this distribution X(80).",
    )
    doc.box(L, y, B, 31, SEA)
    doc.text(
        (L + R) / 2,
        y + 20,
        "Years  =  18  +  sum of F(a, S) for ages 18–79  +  mean of max(0, S − X(80)) / b",
        SB,
        10.45,
        TEAL,
        "center",
        B - 16,
    )
    m, w = (s[side]["reference"] for side in SIDES)
    y = doc.para(
        y + 49,
        "We move this distribution upward by b each year, keeping its spread fixed. The final term "
        "counts how long each projected score stays below S, averaged over the group. It can contribute "
        f"below age 80 too. The annual slopes are {m['slope']:.5f} in men and {w['slope']:.5f} in women.",
    )
    y = doc.kicker(y + 9, "Table 10   /   From unitless scores to reference years")
    probes = [-0.22, 0.0, 0.85, 1.0, 1.2, 1.5]
    y = doc.table(
        y - 5,
        ["Score S", *[f"{z:.2f}".replace("-", "−") for z in probes]],
        [
            [side.title() + ", years", *[f"{s[side]['scale'](z):.1f}" for z in probes]]
            for side in SIDES
        ],
        [106] + [69] * len(probes),
        rh=18,
    )
    doc.note(
        y + 15,
        "Compare scores only within an equation. Projected readings can exceed 100. "
        "The scale has no upper cutoff and gives no estimate of life expectancy.",
    )


def boundary_checks(doc, s):
    m, w = (s[side]["reference"] for side in SIDES)
    fully_measured = w["checks"]["older"]["complete_in_range"]
    y = doc.begin(
        "Appendix    /    Reference checks",
        "How much can we trust the extremes?",
        f"In their 80s, only {fully_measured} women and no men had every measurement. "
        "We could not establish how well the complete equations rank people in this age group.",
    )
    y = doc.para(
        y,
        "We reused all study partitions for a descriptive reference and added ages 18–19. "
        f"Of {m['n']:,} men and {w['n']:,} women aged 18–79, no man and {w['complete']:,} women "
        f"had every input. We estimated {m['missing_term_fraction']:.1%} and "
        f"{w['missing_term_fraction']:.1%} of terms, respectively. Within each age we used "
        "examination weights scaled by the original wave and sex mean. Each age counts equally.",
    )
    y = doc.kicker(
        y + 8, "Table 11   /   Same-age mortality ranking outside the original 20–79 fit"
    )
    rows = []
    for label, group in [("18–19", "young"), ("80–89", "older")]:
        for side in SIDES:
            g = s[side]["reference"]["checks"][group]
            for direct in (False, True):
                r = g["supported_survival" if direct else "survival"]
                if r["n"] == 0:
                    continue
                rows.append(
                    [
                        side.title() + " " + label + ("   •" if direct else ""),
                        f"{r['n']:,}",
                        f"{r['deaths']:,}",
                        f"{r['pairs']:,}",
                        "0%" if direct else f"{g['missing_term_fraction']:.1%}",
                        interval(r["estimates"]["years"]),
                    ]
                )
    y = doc.table(
        y - 5,
        ["Group", "People", "Deaths", "Pairs", "Estimated", "C-index (95% CI)"],
        rows,
        [102, 58, 56, 60, 75, 169],
        rh=18.5,
    )
    y = doc.note(
        y + 15,
        "• Fully measured subset of the preceding row. Estimated refers to the weighted share of "
        "terms reconstructed. Nobody aged 18–19 had all inputs. We matched within survey, sex "
        "and age, with all observed follow-up. These intervals describe uncertainty in ordering.",
    )
    y = doc.para(
        y + 6,
        "We excluded grouped ages such as “80 or older.” NHANES III supplied exact ages 80–89, "
        "and 1999–2006 supplied 80–84, so the mix of surveys changes. The middle half of readings "
        f"at ages 80–89 spanned {m['checks']['older']['q25']:.1f}–{m['checks']['older']['q75']:.1f} years "
        f"in men and {w['checks']['older']['q25']:.1f}–{w['checks']['older']['q75']:.1f} in women. "
        "We have no comparable check at 90 or older.",
    )
    y = doc.para(
        y + 5,
        f"At 80–84 the median reading was {m['checks']['early80s']['median']:.1f} years for men and "
        f"{w['checks']['early80s']['median']:.1f} for women. At 85–89 the medians were "
        f"{m['checks']['late80s']['median']:.1f} and {w['checks']['late80s']['median']:.1f}. "
        "Reconstructing missing tests can narrow the spread of scores. The public calculator "
        "requires actual readings, so its distribution may differ.",
    )
    y = doc.kicker(y + 8, "Table 12   /   Sensitivity of reference years at a fixed score of 1.00")
    keys = ("published", "start_at_50", "start_at_65", "half_slope", "one_and_half_slope")
    rows = []
    for side in SIDES:
        sens = s[side]["reference"]["sensitivity"]
        j = sens["scores"].index(1.0)
        values = [sens["published"][j]] + [sens[k]["years"][j] for k in keys[1:]]
        rows.append([side.title(), *[f"{v:.1f}" for v in values]])
    y = doc.table(
        y - 5,
        ["Trend", "55–79 fit", "50–79 fit", "65–79 fit", "Half slope", "1.5 × slope"],
        rows,
        [76, 87, 87, 87, 87, 96],
        rh=18.5,
    )
    y = doc.note(
        y + 15,
        "The first three estimates vary the ages used to fit the trend. The last two deliberately "
        "change the fitted slope while rebuilding the age-80 distribution. They are stress tests.",
    )
    y = doc.para(
        y + 7,
        "We resampled survey clusters within strata [19] and refitted the reference, holding the mortality "
        f"models fixed. The 95% intervals for b were {m['slope_interval'][0]:.5f}–{m['slope_interval'][1]:.5f} "
        f"for men and {w['slope_interval'][0]:.5f}–{w['slope_interval'][1]:.5f} for women. These intervals "
        "omit model selection and uncertainty about the assumed shape after 79.",
    )
    pairs = sum(r["checks"][j]["pairs"] for r in (m, w) for j in ("audit", "later"))
    y = doc.note(
        y + 4,
        f"Full-precision readings preserved the ordering of all {pairs:,} internal and later holdout pairs. "
        "This check cannot independently validate a reference built using the same people.",
    )
    doc.text(
        L,
        y + 7,
        "Reference definition and source ages",
        SB,
        8.65,
        TEAL,
        url=doc.source("docs/years.md"),
    )
    doc.text(
        R,
        y + 7,
        "Annual estimates and checks",
        SB,
        8.65,
        TEAL,
        "right",
        url=doc.source("results/reference.json"),
    )
