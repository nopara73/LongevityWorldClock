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
    y = doc.begin(
        "Step 20   /   Worked examples",
        "Calculating two example ages",
        "We convert the score to years by comparing it with the distribution of scores at "
        "each age in a same-sex reference population. The two examples below use every "
        "required reading, with no estimates.",
    )
    y = doc.para(
        y,
        "Both urine samples contain 9 mg/L of albumin and 120 mg/dL of creatinine. Converting "
        "units gives 100 × 9 ÷ 120 = 7.5 mg/g. A dash marks a term absent from that equation.",
    )
    y = doc.table_title(y + 13, "Two fictional profiles from the calculator")
    rows = []
    keys = sorted(set.union(*(set(s[side]["demo"]["contributions"]) for side in SIDES)))
    names = {
        81: "Air exhaled in 1 second",
        84: "Peak expiratory flow",
        118: "Urine albumin / creatinine",
        106: "Red cell distribution width",
        135: "Sedimentation rate",
        7048: "Waist / thigh",
    }
    for k in sorted(keys, key=lambda k: (k not in s["men"]["demo"]["contributions"], k)):
        _, label, unit = LABELS[k]
        row = [names.get(k, label), unit]
        for side in SIDES:
            d = s[side]
            if k in d["demo"]["contributions"]:
                row.extend(
                    [
                        value(compute(k, d["example"], d["formula"]["sex"]), 6),
                        signed(d["demo"]["contributions"][k], 6),
                    ]
                )
            else:
                row.extend(["—", "—"])
        rows.append(row)
    m, w = (s[side]["demo"] for side in SIDES)
    rows.append(["Sum of contributions", "", "", signed(m["score"], 6), "", signed(w["score"], 6)])
    y = doc.table(
        y - 3,
        ["Quantity", "Unit", "Man", "Add", "Woman", "Add"],
        rows,
        [149, 66, 64, 86, 68, 87],
        fs=8.55,
        rh=13.9,
        emphasis=[len(keys)],
        right=[2, 3, 4, 5],
    )
    data = s["women"]["example"]
    y = doc.note(
        y + 14,
        f"Her waist of {data['waist']} cm enters four terms. Thigh circumference is {data['thigh']} cm. "
        f"His arm estimate uses {s['men']['example']['arm']} cm around the arm and a {s['men']['example']['triceps']} mm skinfold. "
        "Sums use unrounded contributions.",
    )
    y = doc.heading(y + 8, "How each age contributes to the total")
    y = doc.para(
        y,
        "Start at 18. For ages 18 to 79 add the fraction scoring lower at each age. If 40% of "
        "50-year-olds score lower, age 50 adds 0.40 years. Then add the projection for 80 and above.",
    )
    y = doc.table_title(
        y + 10, "Clock age in years, including the contribution from ages 80 and above"
    )
    rows = []
    for sex, side in zip(("Man", "Woman"), SIDES, strict=True):
        t = s[side]["reference"]["synthetic"]
        rows.append(
            [
                sex,
                signed(t["score"], 6),
                "18",
                f"+{t['observed_years']:.5f}",
                f"+{t['projected_years']:.5f}",
                f"{t['published']:.1f} y",
            ]
        )
    y = doc.table(
        y - 3,
        ["Profile", "Score", "Start", "Ages 18–79", "Ages 80+", "Clock"],
        rows,
        [84, 101, 62, 102, 92, 79],
        rh=20,
    )
    bottom(
        doc,
        y + 9,
        ("Each age group   /   Man", reader(doc.info, "distribution/men")),
        ("Each age group   /   Woman", reader(doc.info, "distribution/women")),
    )


def reference_years(doc, s):
    m, w = (s[side]["reference"] for side in SIDES)
    y = doc.begin(
        "Step 20   /   Interpreting a reading",
        "From mortality rank to years",
        f"At age 20 the median clock reading was {m['annual'][2]['median']:.1f} years in men "
        f"and {w['annual'][2]['median']:.1f} in women. Scores overlap across ages. A young adult "
        "can outrank many older adults, so older groups contribute to the total too.",
    )
    y = doc.para(
        y,
        "We used US surveys from 1988 to 2018 to keep the mix of countries constant across ages. "
        "The dashed diagonal marks agreement with chronological age.",
    )
    y = doc.figure(y + 11, "Typical clock reading at each survey age, in years")
    y = annual_plot(doc, s, y)
    y = doc.note(
        y,
        "Solid lines show medians. Bands are pointwise 95% intervals from "
        f"{s.reference['resamples']:,} survey resamples. Open circles show ages 80–84 and 85–89, "
        "held out of the conversion. The shaded region marks the projection.",
    )
    y = doc.heading(y + 12, "Age enters the reference calculation")
    y = doc.para(
        y,
        f"We drew {s.reference['draws_per_person']:,} possible profiles for each reference participant, "
        "using age and available measurements to fill gaps. Every woman in this reference needed an "
        "estimate of sedimentation rate. A person using the clock gives every reading and no age.",
    )
    y = doc.heading(y + 11, "Projection beyond age 79")
    y = doc.para(
        y,
        "We fitted a line to median scores at ages 55–79. We used its annual rise b to shift "
        "each distribution from ages 70–79 to age 80 and combined them with equal weight. "
        "We assumed that scores keep rising at b per year with no upper limit.",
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
    y = doc.note(
        y + 46,
        "F(a, S) is the weighted fraction scoring below S at age a. X(80) is a score in the age-80 mixture. "
        f"The annual increases are {m['slope']:.5f} in men and {w['slope']:.5f} in women. "
        "The projected contribution depends on this assumed rate.",
    )
    checks = [r for side in SIDES for r in s[side]["reference"]["all_pairs"].values()]
    y = doc.para(
        y + 7,
        f"Before display rounding, the conversion preserved the ordering of all {sum(r['pairs'] for r in checks):,} "
        "test pairs. Changing the reference can shift ages without changing concordance.",
    )
    doc.jump(L, y + 7, "correction", "Building the reference")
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
    panels = [
        (
            f"{side.title()} · {len(s[side]['reference']['recovery'][side]['fields'])} inputs",
            s[side]["reference"]["recovery"][side],
        )
        for side in SIDES
    ]
    names = ("original", "basic", "corrected")
    y = doc.begin(
        "Appendix   /   Age reference",
        "Recovering a reference distribution",
        "We used complete records to check how accurately the conversion to years could "
        "be reconstructed after hiding some readings. The comparison was with the conversion "
        "based on the original measurements.",
    )
    y = doc.para(
        y,
        f"We used all {s.n_inputs('men')} inputs for men and "
        f"{len(s['women']['reference']['recovery']['women']['fields'])} for women, omitting "
        "sedimentation rate and blood cadmium. For each participant, we copied a pattern of missing "
        "tests from a development participant of the same age and sex. We hid related ratios too.",
    )
    y = doc.para(
        y + 5,
        "We compared one expected score per person (Single) with multiple profiles based on "
        "the measured tests alone (Tests) or on tests and age (With age). Both multiple-profile "
        "methods used 128 profiles per person in each of 32 repetitions.",
    )
    y = doc.table_title(y + 12, "Mean absolute error in the years contributed by observed ages")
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
        ["Panel", "People", "Hidden", "Single", "Tests", "With age"],
        rows,
        [154, 64, 65, 72, 66, 99],
        rh=20,
    )
    y = doc.note(
        y + 15,
        "At 100 development score percentiles we compared the summed fractions below each score across "
        "ages 20–79. The average absolute error describes the conversion table before projection.",
    )
    y = doc.para(
        y + 7,
        "The age-informed draws gave the lowest error in both groups. All 32 repetitions improved "
        "on single estimates. We introduced the age correction after seeing results on these samples. "
        "The comparison remains exploratory.",
    )
    y = doc.heading(y + 11, "Projection error at high scores")
    y = doc.para(
        y,
        "For men we used the score that single estimates convert to 100 years. For women we used "
        "the 99.5th percentile of the partial development score. The two errors therefore refer "
        "to different cutoffs.",
    )
    y = doc.table_title(
        y + 10, "Projection error and agreement with measured scores in older people"
    )
    rows = []
    for label, d in panels:
        old = d["older_cdf_error"]
        rows.append(
            [
                label,
                *[f"{d[key]['projected_mae']:.2f}" for key in names],
                old["n"],
                f"{old['original']:.1%}",
                f"{old['corrected']:.1%}",
            ]
        )
    y = doc.table(
        y - 4,
        ["Panel", "Single", "Tests", "With age", "80–89 n", "Gap, single", "Gap, age"],
        rows,
        [145, 52, 52, 66, 66, 71, 68],
        fs=8.8,
        hs=8.2,
        rh=19,
    )
    y = doc.note(
        y + 14,
        "The first three errors are years at a high score. Gaps are mean absolute differences between "
        "predicted and measured fractions below the 100 scores at ages 80–89. Smaller is better.",
    )
    y = doc.para(
        y + 6,
        f"The age-informed method still missed by {panels[0][1]['corrected']['projected_mae']:.1f} years in men "
        f"and {panels[1][1]['corrected']['projected_mae']:.1f} in women in these tests. We have no comparable "
        "check for the women’s equation with sedimentation rate and blood cadmium.",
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
    n_men, n_women = (d["checks"]["older"]["complete_in_range"] for d in (m, w))
    y = doc.begin(
        "Appendix    /    Reference checks",
        "Evidence at ages 18–19 and 80–89",
        f"At ages 80–89, {n_men} men and {n_women} women had every input within its training range. "
        "We assessed survival outside the fitting range of 20–79 and varied the projection beyond age 79.",
    )
    y = doc.para(
        y,
        "For the age reference we used NHANES III and 1999–2018, including the test samples. "
        f"Of {m['n']:,} men and {w['n']:,} women aged 18–79, {m['complete']:,} men and {w['complete']:,} "
        f"women had complete records. We estimated {m['missing_term_fraction']:.1%} and "
        f"{w['missing_term_fraction']:.1%} of terms, respectively. Within age we scaled examination "
        "weights by the survey and sex mean.",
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
        "• All inputs observed within training ranges. Estimated gives the weighted share of terms "
        "reconstructed. We matched within survey, sex and age, using all follow-up. The intervals "
        "describe uncertainty in ordering.",
    )
    y = doc.para(
        y + 6,
        "At ages 18–19 every interval includes chance. At 80–89 all three lie above chance, "
        "but there were no complete records for women. We excluded grouped ages such as "
        "“80 or older.” NHANES III reported exact ages through 89 and 1999–2006 through 84.",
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
