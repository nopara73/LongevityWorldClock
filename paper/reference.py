"""Post-audit reference years. The plotted data are aggregate survey estimates."""

from .layout import LIGHT, PALE, SB, SEA, SEX, SLATE, TEAL, WHITE, B, L, R, S
from .metadata import BASE
from .study import SIDES, interval, signed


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
        "Lines show median readings for surveyed participants with the revised curves. Bands show pointwise "
        f"95% intervals from {s.reference['resamples']:,} survey resamples. Dashes mark equality. "
        "Open circles show ages 80–84 and 85–89, excluded from fitting the scale.",
    )
    y = doc.heading(y + 12, "An open upper end")
    y = doc.para(
        y,
        "Let F(a, S) be the weighted fraction of same-sex reference profiles below S at age a. "
        "We fit a line to the annual median profile scores at ages 55–79. With its slope b, "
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


def changes_plot(doc, panels, y):
    """Paired changes, including the uncertainty in refitting the projection."""
    top, bottom = y + 12, y + 124
    for i, side in enumerate(SIDES):
        color = SEX[side]
        left = L + 23 + i * 267
        right = left + 222
        data = [t for a, t in panels[side].items() if 18.1 <= a <= 120]

        def x(age, left=left, right=right):
            return left + (age - 18) / 102 * (right - left)

        def v(change):
            if not -20 <= change <= 3:
                raise ValueError("Check the plotted range of the reference change")
            return top + (3 - change) * (bottom - top) / 23

        doc.text(left - 22, y, side.title(), SB, 10.6, color)
        doc.text(right, y, "Change in years", S, 8.2, SLATE, "right")
        for t in (0, -5, -10, -15, -20):
            doc.line(left, v(t), right, v(t), SLATE if t == 0 else LIGHT, 0.65)
            doc.text(left - 5, v(t) + 2.6, str(t).replace("-", "−"), S, 7.7, SLATE, "right")
        area = [(x(t["before"]), v(t["change_interval"][0])) for t in data]
        area.extend((x(t["before"]), v(t["change_interval"][1])) for t in reversed(data))
        doc.path(area, color, 0, "#b8e0d7" if i == 0 else "#dfd3ed")
        doc.path([(x(t["before"]), v(t["after"] - t["before"])) for t in data], color, 1.65)
        for t in (20, 40, 60, 80, 100, 120):
            doc.dot(x(t), v(panels[side][t]["after"] - t), 2.6, color, WHITE, 0.55)
            doc.text(x(t), bottom + 12, str(t), S, 7.9, SLATE, "center")
        doc.line(left, bottom, right, bottom, SLATE, 0.65)
        doc.text(
            (left + right) / 2,
            bottom + 26,
            "Point estimate (years)",
            S,
            8.2,
            SLATE,
            "center",
        )
    return bottom + 43


def correction(doc, s):
    version = s.reference["previous_release"]
    previous = {side: s[side]["reference"]["point_reference"] for side in SIDES}
    panels = {side: {v["before"]: v for v in previous[side]["readings"]} for side in SIDES}
    y = doc.begin(
        "Appendix    /    Change of reference",
        "One score or many per participant?",
        f"A score labeled 100 years using one estimate per person reads {panels['men'][100]['after']:.2f} "
        f"in men and {panels['women'][100]['after']:.2f} in women using age-informed draws. "
        "Both calculations use this release’s fitted curves.",
    )
    y = doc.para(
        y,
        "Consider two people whose grip strength is missing. If their other tests are similar, "
        "substituting one expected contribution for each can make their scores look too similar. "
        "In the population reference, we allow each person a range of plausible results.",
    )
    y = doc.para(
        y + 4,
        f"Each respondent contributes {s.reference['draws_per_person']:,} profiles sharing one survey "
        "weight. We keep observed values and draw the missing ones together, conditional on the "
        "respondent’s tests and age. A complete panel gives the same score in every draw. "
        "The calculator requires all measurements and never asks for age.",
    )
    y = doc.kicker(y + 11, "Figure 7   /   Age-informed reference minus point estimate")
    y = changes_plot(doc, panels, y)
    y = doc.note(
        y,
        "Lines join selected readings. Shading shows pointwise 95% intervals for the change "
        "from paired survey resampling. Intervals exclude the choice of model for missing tests "
        "and the assumption that the upward trend continues.",
    )
    y = doc.kicker(y + 11, "Table 11   /   Reference years at fixed scores within each sex")
    rows = []
    for a in (20, 40, 60, 80, 100, 120):
        row = [str(a)]
        for side in SIDES:
            r = panels[side][a]
            lo, hi = r["change_interval"]
            row.extend(
                [
                    f"{r['after']:.2f}",
                    f"{signed(r['after'] - a, 2)}  ({signed(lo, 2)}, {signed(hi, 2)})",
                ]
            )
        rows.append(row)
    y = doc.table(
        y - 4,
        ["Point", "Men", "Change (95% CI)", "Women", "Change (95% CI)"],
        rows,
        [64, 61, 166, 63, 166],
        rh=17.5,
    )
    m, w = (previous[side] for side in SIDES)
    y = doc.para(
        y + 19,
        f"The median absolute change was {m['median_absolute_change']:.2f} years in men and "
        f"{w['median_absolute_change']:.2f} in women, with equal weight per age. The corrected "
        "median score rises faster at ages 55–79. The projected distribution therefore reaches "
        "a high score earlier. A lower label gives no evidence of longer life.",
    )
    y = doc.note(
        y + 4,
        "The comparison fixes a separate score for each sex. When several scores share a reading, "
        "we use the highest one. To track one person over time, recalculate both visits with "
        "the same release and the original measurements.",
    )
    doc.text(
        L,
        y + 8,
        "Earlier equations   /   " + version,
        SB,
        8.65,
        TEAL,
        url=BASE + "/releases/tag/" + version,
    )
    doc.text(
        R,
        y + 8,
        "Paired resampling",
        SB,
        8.65,
        TEAL,
        "right",
        url=doc.source("lwc/reference_ci.py"),
    )


def recovery(doc, s):
    men = s["men"]["reference"]["recovery"]
    women = s["women"]["reference"]["recovery"]["women"]
    panels = [
        ("Men, 11 terms", men["men11"]),
        ("Men, 13 terms", men["men13"]),
        ("Women, all 8 terms", women),
    ]
    names = ("original", "basic", "corrected")
    y = doc.begin(
        "Appendix    /    Missing measurements",
        "Can we recover a measured reference?",
        "We hid known tests, rebuilt the reference and compared it with the same people’s measured "
        "results. This checks how well we recover a distribution. It cannot reveal anyone’s true age.",
    )
    y = doc.heading(y, "Reconstructing missing survey tests")
    y = doc.para(
        y,
        "In development we fitted each standardized test to survey indicators and a natural cubic "
        "age curve with six knots from 20 to 79. We used the age-20 mean at 18 and 19. We drew "
        "missing residuals jointly from a conditional normal distribution, restored the age means "
        "and enforced shared ingredients and training ranges on simulated terms.",
    )
    y = doc.para(
        y + 4,
        "We used internal holdout participants with complete results for each panel. We hid tests "
        "in patterns drawn from development participants of the same sex and age. We also hid "
        "dependent ratios and related glucose or breathing tests. Only the women’s equation could "
        "be evaluated in full.",
    )
    y = doc.para(
        y + 5,
        "The original method used one expected score per respondent. The basic method drew "
        "missing tests jointly from their relationships with measured tests. The revised method "
        "also used age trends fitted in development. Both drew 128 profiles per person for each "
        "of 32 repetitions. The same people appear in every repetition.",
    )
    y = doc.kicker(
        y + 12, "Table 12   /   Mean absolute error in the years contributed by observed ages"
    )
    rows = [
        [
            label,
            f"{d['n']:,}",
            f"{d['hidden_fraction']:.1%}",
            *[f"{d[key]['mae']:.3f}" for key in names],
        ]
        for label, d in panels
    ]
    y = doc.table(
        y - 4,
        ["Panel", "People", "Hidden", "Original", "Basic", "Age-informed"],
        rows,
        [154, 64, 65, 72, 66, 99],
        rh=20,
    )
    y = doc.note(
        y + 15,
        "At 100 development score percentiles we summed the fractions below each score across "
        "represented ages. We averaged absolute differences over percentiles and repetitions. "
        "The 13-term subset covered 47 ages, the others all 60 ages from 20 to 79. The projection "
        "is excluded here. Compare across methods within each row.",
    )
    y = doc.para(
        y + 6,
        f"In women the measured score standard deviation was {women['measured_sd']:.3f}. "
        f"Hiding tests reduced it to {women['original']['score_sd']:.3f} with the original method. "
        f"The revised reference recovered a spread of {women['corrected']['score_sd']:.3f}. "
        "We added age after examining the basic method’s results. The comparison is exploratory.",
    )
    y = doc.heading(y + 11, "Where the upper projection disagrees")
    y = doc.para(
        y,
        "We repeated the masking test with the slope and projection refitted each time. At the "
        "women’s score labeled 100 by the point estimate, mean absolute error was "
        f"{women['original']['projected_mae']:.2f} years for that method, {women['basic']['projected_mae']:.2f} "
        f"with basic draws and {women['corrected']['projected_mae']:.2f} using age. Only one woman "
        "represented each of ages 78 and 79 in this comparison.",
    )
    male = men["men11"]
    y = doc.para(
        y + 4,
        "At the 99.5th development percentile of the men’s 11-term score, the respective errors were "
        f"{male['original']['projected_mae']:.2f}, {male['basic']['projected_mae']:.2f} and "
        f"{male['corrected']['projected_mae']:.2f} years. Here the basic method did best. "
        "This partial score cannot establish the error of the complete male equation.",
    )
    a, b = male["older_cdf_error"], women["older_cdf_error"]
    y = doc.para(
        y + 4,
        "We also compared projected and measured fractions below the same thresholds in people "
        f"aged 80–89. The mean absolute gap fell from {100 * a['original']:.2f} to {100 * a['corrected']:.2f} "
        f"percentage points in {a['n']} men with 11 terms and from {100 * b['original']:.2f} to "
        f"{100 * b['corrected']:.2f} in {b['n']} women with all terms. The groups are small and selected.",
    )
    doc.text(
        L,
        y + 10,
        "How profiles are drawn",
        SB,
        8.65,
        TEAL,
        url=doc.source("lwc/reference_draws.py"),
    )
    doc.text(
        R,
        y + 10,
        "Masking protocol",
        SB,
        8.65,
        TEAL,
        "right",
        url=doc.source("lwc/reference_checks.py"),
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
        y + 8, "Table 13   /   Same-age mortality ranking outside the original 20–79 fit"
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
        "These checks use a single age-free score per person. Only the separate reference "
        "distribution uses age to reconstruct missing tests.",
    )
    y = doc.kicker(y + 8, "Table 14   /   Sensitivity of reference years at a fixed score of 1.00")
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
        "We resampled survey clusters within strata [19] and refitted the scale, fixing the scores "
        f"and draws. The 95% intervals for b were {m['slope_interval'][0]:.5f}–{m['slope_interval'][1]:.5f} "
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
