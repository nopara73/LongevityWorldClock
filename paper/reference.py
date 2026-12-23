"""Post-audit reference years. The plotted data are aggregate survey estimates."""

from lwc.inputs import compute

from .layout import LIGHT, PALE, SB, SEA, SEX, SLATE, TEAL, WHITE, B, L, R, S
from .metadata import reader
from .screening import bottom
from .study import LABELS, SIDES, interval, signed, value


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


def scorecard(doc, s):
    worked(doc, s, "men")


def scorecard_women(doc, s):
    worked(doc, s, "women")


def worked(doc, s, side):
    m = side == "men"
    profile = "man" if m else "woman"
    person = "his" if m else "hers"
    d = s[side]
    data = d["example"]
    t = d["reference"]["synthetic"]
    share = d["reference"]["annual"][50 - 18]["synthetic_fraction"]
    code = "f" if m else "g"
    y = doc.begin(
        "Step 19   /   Worked examples",
        "From readings to years   /   " + ("Men" if m else "Women"),
        f"This fictional {profile} supplied {len(data)} readings. The equation turns them into "
        f"{len(d['formula']['terms'])} terms. The last column adds them up. "
        + (
            f"Urine albumin of {data['urine_albumin']} mg/L and creatinine of {data['urine_creatinine']} mg/dL "
            f"give a ratio of {compute(118, data, 1):.2f} mg/g."
            if m
            else f"Dividing a waist of {data['waist']} cm by a height of {data['height']} cm "
            f"gives a waist-to-height ratio of {compute(31, data, 2):.3f}."
        ),
    )
    y = doc.table_title(y + 4, "The calculator example with every input measured")
    rows = []
    total = 0.0
    for j, term in enumerate(d["formula"]["terms"], 1):
        k = term["metric"]
        _, label, unit = LABELS[k]
        amount = d["demo"]["contributions"][k]
        total += amount
        raw = compute(k, data, d["formula"]["sex"])
        rows.append(
            [code + str(j), label, unit, value(raw, 6), signed(amount, 5), signed(total, 5)]
        )
    if abs(total - t["score"]) > 1e-10:
        raise ValueError("The worked example and the reference distributions disagree")
    height = min(18.7, (559 - y - 18) / len(rows))
    y = doc.table(
        y - 3,
        ["Term", "Measurement", "Unit", "Value", "Add", "Sum"],
        rows,
        [44, 171, 71, 64, 85, 85],
        fs=8.6,
        hs=8.1,
        rh=height,
        emphasis=[len(rows) - 1],
        right=[3, 4, 5],
    )
    y = doc.note(
        y + 13,
        f"The running sum uses full precision. Weight ({data['mass']} kg) and height ({data['height']} cm) "
        "enter through calculated terms. GNRI is the Geriatric Nutritional Risk Index.",
    )
    y = doc.heading(y + 11, "Converting the sum to years")
    y = doc.para(
        y,
        "Start at 18. For each age through 79, add the fraction of "
        + side
        + " whose score is lower than "
        f"{person}. At age 50 that fraction is {share:.3f}. Add a projection for ages 80 and up.",
        size=11.2,
        lead=14,
    )
    doc.box(L, y + 2, B, 29, SEA)
    doc.text(
        (L + R) / 2,
        y + 21,
        f"18   +   {t['observed_years']:.5f}   +   {t['projected_years']:.5f}   ≈   {t['published']:.1f} years",
        SB,
        11,
        SEX[side],
        "center",
    )
    bottom(
        doc,
        y + 34,
        ("Every age group", reader(doc.info, "distribution/" + side)),
        ("Inputs, units and equation", doc.source(f"docs/{side}.md")),
    )


def reference_years(doc, s):
    m, w = (s[side]["reference"] for side in SIDES)
    y = doc.begin(
        "Step 19   /   Interpreting a score",
        "From a mortality score to years",
        "Some people score below the median at every age. Matching them to the age group "
        "with the nearest median would give nearly all of them the same answer.",
    )
    y = doc.para(
        y,
        "We start at 18. Each year of age contributes up to one more year. We add the fraction of "
        "people of the same sex at that age who scored lower. Being above 50% of a group adds half a year. "
        "A higher score indicates greater risk.",
    )
    y = doc.heading(y + 8, "The reference population")
    y = doc.para(
        y,
        f"We used NHANES III and 1999–2018 to represent US adults aged 18–79. Each person "
        f"contributes {s.reference['draws_per_person']:,} possible profiles. We kept the recorded readings and "
        "estimated the missing ones from other measurements and age. We had to estimate sedimentation "
        "rate for every woman. The calculator requires every measurement and never asks for age.",
    )
    y = doc.heading(y + 9, "After age 79")
    y = doc.para(
        y,
        "We fitted a line to median scores at ages 55–79. Using its annual rise b, we shifted "
        "the score distributions at 70–79 to age 80 and averaged them with equal weight. We assumed "
        "that scores keep rising at b per year. The resulting scale has no upper limit.",
    )
    doc.box(L, y, B, 29, SEA)
    doc.text(
        (L + R) / 2,
        y + 19,
        "Years  =  18  +  sum of F(a, S) for ages 18–79  +  mean of max(0, S − X(80)) / b",
        SB,
        10.45,
        TEAL,
        "center",
        B - 16,
    )
    y = doc.note(
        y + 44,
        "F(a, S) is the weighted fraction scoring below S at age a. X(80) is a score in the age-80 "
        f"distribution. The annual rises b were {m['slope']:.5f} for men and {w['slope']:.5f} for women.",
    )
    y = doc.figure(y + 11, "Median clock reading by age in the US surveys")
    y = annual_plot(doc, s, y)
    y = doc.note(
        y,
        f"Each person has one score here, with gaps estimated without age. Bands show pointwise 95% "
        f"intervals from {s.reference['resamples']:,} survey resamples. The diagonal marks agreement with age. "
        "Open circles show groups aged 80–84 and 85–89, outside the fitted reference.",
    )
    y = doc.para(
        y + 7,
        f"At age 20 the median reading was {m['annual'][2]['median']:.1f} years for men and "
        f"{w['annual'][2]['median']:.1f} for women. Some much older adults scored lower. Their "
        "contribution pushes young adults’ readings up. The reverse happens at older ages.",
    )
    doc.jump(L, y + 7, "scorecard", "Two worked examples")
    doc.jump(R, y + 7, "boundary_checks", "Checks at the extremes", "right")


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
            "Single estimate (years)",
            S,
            8.2,
            SLATE,
            "center",
        )
    return bottom + 43


def correction(doc, s):
    previous = {side: s[side]["reference"]["point_reference"] for side in SIDES}
    panels = {side: {v["before"]: v for v in previous[side]["readings"]} for side in SIDES}
    y = doc.begin(
        "Appendix   /   Age reference",
        "How missing tests affect clock age",
        "Replacing a missing result with a single estimate compresses the spread of scores. "
        "Two people with the same estimated peak flow could have very different measured values. "
        "This matters most near the ends of the scale.",
    )
    y = doc.para(
        y,
        f"We gave each reference participant {s.reference['draws_per_person']:,} profiles sharing one "
        "survey weight. We held measured values fixed and drew missing values together using the "
        "participant’s other tests and age. Complete records have the same score in every draw.",
    )
    y = doc.para(
        y + 5,
        "We compared two conversions of the same score. The horizontal axis gives the age obtained "
        "using one estimate per participant. The vertical axis gives the change when we used "
        "the full set of profiles instead. Negative values mean a younger reading.",
    )
    y = doc.figure(y + 10, "Change in years when each survey record can represent many profiles")
    y = changes_plot(doc, panels, y)
    y = doc.note(
        y,
        "Lines join selected readings. Shading shows pointwise 95% intervals for the change "
        "from paired survey resampling. Intervals exclude the choice of model for missing tests "
        "and the assumption that the upward trend continues.",
    )
    y = doc.table_title(y + 11, "Clock ages and paired differences in years for the same scores")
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
        ["Single", "Men", "Change (95% CI)", "Women", "Change (95% CI)"],
        rows,
        [64, 61, 166, 63, 166],
        rh=17.5,
    )
    m, w = (previous[side] for side in SIDES)
    y = doc.para(
        y + 19,
        f"A score corresponding to 100 years with single estimates converted to "
        f"{panels['men'][100]['after']:.2f} years for men and {panels['women'][100]['after']:.2f} for women. "
        "The median reference score rises faster at ages 55–79 with the added profiles, so "
        "the projection reaches a high score earlier.",
    )
    y = doc.note(
        y + 4,
        f"With equal weight per age, the median absolute shift was {m['median_absolute_change']:.2f} "
        f"years for men and {w['median_absolute_change']:.2f} for women. When several scores gave "
        "the same initial reading, we used the highest score for the comparison.",
    )
    doc.text(
        L,
        y + 8,
        "Reference distributions and age trends",
        SB,
        8.65,
        TEAL,
        url=doc.source("docs/years.md"),
    )
    doc.text(
        R,
        y + 8,
        "Paired resampling",
        SB,
        8.65,
        TEAL,
        "right",
        url=doc.source("docs/scale.md#reproduce-the-conversion"),
    )


def recovery(doc, s):
    panels = [(side, s[side]["reference"]["recovery"][side]) for side in SIDES]
    names = ("original", "basic", "corrected")
    if panels[0][1]["omitted"] or panels[1][1]["omitted"] != [135]:
        raise ValueError("Identify which terms could be observed together for the age check")
    y = doc.begin(
        "Appendix   /   Age reference",
        "How well did we recover missing scores?",
        "We can test the conversion by starting with measured scores, hiding readings and "
        "rebuilding the scale. This lets us check how many years the missing values cost us in accuracy.",
    )
    y = doc.para(
        y,
        "We used the complete men’s equation. For women we left out sedimentation rate to obtain "
        "a set of readings observed together. We copied patterns of missing tests from development "
        "participants of the same age and sex. Hiding a reading also hid the ratios containing it.",
    )
    y = doc.para(
        y + 5,
        "We compared a single score estimate with multiple profiles based on tests alone or tests "
        f"and age. Each of the {panels[0][1]['masks']} repetitions used "
        f"{panels[0][1]['profiles_per_mask']} profiles per person for each multiple-profile method.",
    )
    y = doc.table_title(y + 11, "Average absolute error in the years contributed by ages 20–79")
    rows = []
    for side, d in panels:
        rows.append(
            [
                f"{side.title()} · {len(d['fields'])} inputs",
                f"{d['n']:,}",
                f"{d['hidden_fraction']:.1%}",
                *[f"{d[key]['mae']:.3f}" for key in names],
            ]
        )
    y = doc.table(
        y - 4,
        ["Panel", "People", "Hidden", "Single", "Tests", "With age"],
        rows,
        [154, 64, 65, 72, 66, 99],
        rh=19,
    )
    y = doc.note(
        y + 15,
        "At 100 percentiles of the development scores we compared the summed fractions below each score "
        "with the answers from measured values. Hidden is the weighted percentage of terms masked.",
    )
    male, female = (d for _, d in panels)
    y = doc.para(
        y + 7,
        f"Using age and tests improved on a single estimate in {male['corrected']['improved_masks']} of "
        f"{male['masks']} repetitions for men and {female['corrected']['improved_masks']} of "
        f"{female['masks']} for women. Multiple profiles using tests alone had the smallest average "
        "error across these percentiles.",
    )
    y = doc.heading(y + 10, "Is the projection accurate at the upper end?")
    y = doc.para(
        y,
        f"We observed the corresponding panels in {male['older_cdf_error']['n']} men and "
        f"{female['older_cdf_error']['n']} women aged 80–89. We compared projected and measured fractions "
        "below each score. Separately, we repeated the masking test at one high score per sex, "
        "this time refitting the projection.",
    )
    y = doc.table_title(y + 9, "Average absolute errors with the projection")
    rows = []
    for side, d in panels:
        rows.extend(
            [
                [
                    side.title() + " · fraction below",
                    *[f"{d['older_cdf_error'][k]:.1%}" for k in names],
                ],
                [
                    side.title() + " · years at high score",
                    *[f"{d[k]['projected_mae']:.2f}" for k in names],
                ],
            ]
        )
    y = doc.table(
        y - 3, ["Comparison", "Single", "Tests", "With age"], rows, [210, 96, 96, 118], rh=17.5
    )
    y = doc.note(
        y + 15,
        "For men we used the score corresponding to 100 years with a single estimate. For women we used "
        "the 99.5th percentile of the reduced development score. These errors measure sensitivity to "
        "missing readings. They cannot establish the accuracy of extrapolation beyond 89.",
    )
    y = doc.para(
        y + 6,
        "Using age in the reference gave the smallest errors on these high-end checks. The results "
        "depend on which readings we could hide and test. Reusing these people makes the comparison exploratory.",
    )
    doc.text(
        L,
        y + 10,
        "How profiles are drawn",
        SB,
        8.65,
        TEAL,
        url=doc.source("docs/scale.md#how-we-reconstruct-the-population"),
    )
    doc.text(
        R,
        y + 10,
        "Masking protocol",
        SB,
        8.65,
        TEAL,
        "right",
        url=doc.source("docs/scale.md#recovery-when-observations-are-hidden"),
    )


def boundary_checks(doc, s):
    m, w = (s[side]["reference"] for side in SIDES)
    y = doc.begin(
        "Appendix    /    Reference checks",
        "Evidence at ages 18–19 and 80–89",
        "We tested the mortality ranking just below and above the age range used to fit it. "
        "We also checked how much the projected years depend on the assumed rate of change.",
    )
    y = doc.para(
        y,
        "In the US reference at ages 18–79 we had complete readings for "
        f"{m['complete']:,} of {m['n']:,} men and {w['complete']:,} of {w['n']:,} women. We estimated "
        f"{m['missing_term_fraction']:.1%} of men’s terms and "
        f"{w['missing_term_fraction']:.1%} of women’s. These surveys include both test samples.",
    )
    y = doc.table_title(y + 8, "Same-age mortality ranking outside the original 20–79 fit")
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
        "•  All terms measured and inside the training ranges. Other rows include estimated terms, weighted by "
        "participant. Pairs share survey, sex and year of age. We used the full follow-up.",
    )
    y = doc.para(
        y + 6,
        f"At 18–19, {m['checks']['young']['over_80']:.1%} of men and {w['checks']['young']['over_80']:.1%} of women scored above 80 years, "
        "yet intervals for the ranking included chance. At 80–89 the intervals lay above chance. "
        "We excluded grouped ages. Exact ages extended to 89 in NHANES III and 84 in 1999–2006.",
    )
    y = doc.para(
        y + 5,
        f"At 80–84 the median clock reading was {m['checks']['early80s']['median']:.1f} for men and "
        f"{w['checks']['early80s']['median']:.1f} for women. At 85–89 the medians were "
        f"{m['checks']['late80s']['median']:.1f} and {w['checks']['late80s']['median']:.1f} years. "
        "These checks use a single score per person estimated without age. We have no "
        "comparable observations after 89.",
    )
    y = doc.table_title(y + 8, "Reference age at a fixed score of 2.00 under different projections")
    keys = ("published", "start_at_50", "start_at_65", "half_slope", "one_and_half_slope")
    rows = []
    readings = {}
    for side in SIDES:
        sens = s[side]["reference"]["sensitivity"]
        j = sens["scores"].index(2.0)
        values = [sens["published"][j]] + [sens[k]["years"][j] for k in keys[1:]]
        readings[side] = values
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
        "The first three columns vary the ages used to fit the trend. The last two change the "
        "slope and rebuild the age-80 distribution. Slope changes leave survival rankings intact.",
    )
    y = doc.para(
        y + 7,
        f"For a woman scoring 2.00, halving the slope raised the reading from {readings['women'][0]:.1f} "
        f"to {readings['women'][3]:.1f} years. At this extreme the assumed trend dominates the age estimate.",
    )
    y = doc.para(
        y + 7,
        "We resampled survey clusters within strata [19] and refitted the scale, fixing the scores "
        f"and draws. The 95% intervals for b were {m['slope_interval'][0]:.5f}–{m['slope_interval'][1]:.5f} "
        f"for men and {w['slope_interval'][0]:.5f}–{w['slope_interval'][1]:.5f} for women. These intervals "
        "omit model selection and uncertainty about the assumed shape after 79.",
    )
    rankings = [t for r in (m, w) for t in r["all_pairs"].values()]
    pairs = sum(t["pairs"] for t in rankings)
    changed = sum(t["changed"] for t in rankings)
    ties = sum(t["display_changed"] for t in rankings)
    if changed:
        raise ValueError("Revise the description of the score-to-age ordering")
    y = doc.note(
        y + 4,
        f"Converting scores to years preserved the order of all {pairs:,} internal and later test pairs. "
        f"Rounding to one decimal added {ties:,} ties. The projection beyond 79 remains an assumption.",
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
        "Projection method",
        SB,
        8.65,
        TEAL,
        "right",
        url=doc.source("docs/scale.md#projecting-from-age-80"),
    )
