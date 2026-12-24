"""The manuscript is typeset directly from the locked study and audit arrays."""

from .charts import budget_plot, curve_tile, dot_axis, paired_plot
from .clocks import CLINICAL, clock_comparison
from .contrasts import refits
from .layout import (
    GOLD,
    INK,
    SB,
    SEA,
    SEX,
    SLATE,
    TB,
    TEAL,
    B,
    Document,
    L,
    R,
    S,
    T,
    wrap,
)
from .metadata import APP, BASE, CALCULATOR, PDF, TOOL, download, reader
from .reference import (
    boundary_checks,
    correction,
    recovery,
    reference_years,
    scorecard,
    scorecard_women,
)
from .screening import (
    age_and_history,
    bottom,
    cohort,
    contents,
    definitions,
    direction,
    discovery,
    header,
    literature,
    peers,
    practical,
    progression_and_behavior,
    single,
)
from .sources import country_results, source_map
from .study import SIDES, dataset, fixed, interval, signed, term_name
from .text import ABSTRACT
from .turns import curve_comparison, shape_controls


def percent(x):
    return f"{100 * x:.1f}%"


def front(doc, s):
    doc.begin("Original research    /    Preprint", APP, display=False)
    doc.text(L, 89, APP, TB, 41, INK)
    doc.text(
        L, 121, f"Mortality prediction among peers in {s.country_count} countries", T, 16, SLATE
    )
    info = doc.info
    byline = "   ·   ".join(info["authors"])
    if len(wrap(byline, B - 145, SB, 10)) > 1:
        byline = "Longevity World Clock contributors   /   see byline at end"
    doc.text(L, 151, byline, SB, 10, TEAL, url=BASE + "/graphs/contributors")
    doc.text(R, 151, info["date"] + "     /     " + info["version"], S, 9, SLATE, "right")
    doc.line(L, 165, R, 165)
    y = doc.abstract(doc.kicker(188, "Abstract"), ABSTRACT)
    doc.line(L, y + 7, R, y + 7)
    y = doc.kicker(y + 26, "Introduction")
    y = doc.para(
        y,
        "For two people with identical blood results, the clinical PhenoAge equation assigns "
        "a 60-year-old an estimate 17.8 years higher than a 40-year-old [1]. Subtracting "
        "chronological age from each result still leaves a difference of 2.2 years.",
    )
    y = doc.para(
        y + 5,
        "Our design requires two people of the same sex with identical measurements to receive "
        "the same reading at any adult age. We used chronological age to match people in the "
        "study and excluded it from the personal equation.",
    )
    y = doc.para(
        y + 5,
        "We tested how well measurements from one examination ranked subsequent survival "
        "among peers. Estimating an individual’s rate of change would require repeated examinations.",
    )
    y = doc.para(
        y + 5,
        "The choice of data limits which measurements can compete. Clinical PhenoAge drew nine "
        "tests from 42 candidates in one survey. Table 1 compares where other clocks began and "
        "which require chronological age when scoring a new person.",
    )
    if y > 671:
        raise ValueError(f"Cover text leaves no room for navigation ({y:.1f})")
    doc.line(L, 674, R, 674)
    doc.jump(L, 695, "clock_comparison", "Published clocks")
    doc.jump((L + R) / 2, 695, "contents", "Contents", "center")
    doc.jump(R, 695, "reference_years", "Conversion to years", "right")
    doc.text(L, 723, "Measurement inventory", SB, 8.6, TEAL, url=reader(doc.info))
    doc.text((L + R) / 2, 723, "Open calculator", SB, 8.6, TEAL, "center", url=CALCULATOR)
    doc.jump(R, 723, "men", "Fitted curves", "right")


def ranking(doc, s):
    male, female = (s[side]["path"]["panels"]["full"] for side in SIDES)
    first, second = (s.single[2, k] for k in (31, 6636))
    if not (
        first["pass"]
        and second["pass"]
        and second.get("shared_test") == 31
        and all(first[key] == second[key] for key in ("pairs", "c", "q"))
    ):
        raise ValueError("Check the relative fat mass example")
    y = doc.begin(
        header(14),
        "Counting the required measurements",
        "We sought the fewest readings that would retain 95% of the full panel’s gain in "
        "concordance over chance. We counted each input once, even when several terms in "
        "the equation used it.",
    )
    y = doc.heading(y, "What belongs in the full panel")
    y = doc.para(
        y,
        "Consider a woman 160 cm tall with an 80 cm waist. Her waist-to-height ratio is "
        "0.50. Relative fat mass estimates her body fat at 76 − 20 / 0.50 = 36%. One "
        "number determines the other. We used the same mortality curve for both and gave "
        "the ratio one place in the model.",
    )
    y = doc.para(
        y + 5,
        f"That reduced {s.screening['summary']['men']} qualifying measurements to {len(male['ids'])} terms "
        f"in men and {s.screening['summary']['women']} to {len(female['ids'])} in women. The full panels "
        f"required {len(male['fields'])} distinct inputs in men and {len(female['fields'])} in women.",
    )
    y = doc.heading(y + 16, "Counting the measurements behind a formula")
    y = doc.para(
        y,
        "A formula using waist circumference and the waist-to-thigh ratio requires only two "
        "readings. Anyone with the tape measurements can calculate the ratio. The same two "
        "people can change places in a ranking when we use the ratio instead of waist alone.",
    )
    y = doc.table_title(y + 12, "Two hypothetical profiles with the opposite ordering")
    y = doc.table(
        y - 4,
        ["Profile", "Waist (cm)", "Thigh (cm)", "Waist / thigh"],
        [["A", 80, 50, "1.60"], ["B", 90, 60, "1.50"]],
        [107, 138, 138, 137],
        rh=21,
    )
    y = doc.para(
        y + 24,
        "The reverse is possible too. A single term for the urine albumin-to-creatinine "
        "ratio needs two concentrations from the same sample. We counted both. Our measure "
        "of burden is the number of readings. Several can come from the same blood draw.",
    )
    y = doc.heading(y + 13, "The obstacle to a direct comparison")
    y = doc.para(
        y,
        "No participant supplied the entire full panel. Requiring every measurement would "
        "leave nobody to study. Testing each smaller panel only on people with complete "
        "data would change both the tests and the population. We therefore report two "
        "comparisons, one that holds people fixed and one that requires measured inputs.",
    )
    bottom(
        doc,
        y,
        ("Input definitions", doc.source("docs/measurements.md")),
        ("Terms kept in the model", reader(doc.info, "joint/men")),
    )


def grouping(doc, s):
    y = doc.begin(
        header(16),
        "The influence of related measurements",
        "A waist measurement and a waist-to-height ratio often carry similar information. "
        "A scoring method that rewards having many versions of a measurement can give "
        "waist size disproportionate influence.",
    )
    y = doc.heading(y, "Why copies can matter")
    y = doc.para(
        y,
        "To limit overfitting, the model charges a cost for large coefficients. A coefficient "
        "of 1 has a squared cost of 1. Four copies of the reading can produce the same score "
        "with coefficients of 0.25 each. Their total squared cost is only 0.25. The fit would "
        "favor the duplicated measurement even though it contains no new information.",
    )
    y = doc.heading(y + 12, "Grouping after accounting for age")
    y = doc.para(
        y,
        "We fitted each reading’s usual age pattern using training data. We subtracted it "
        "and accounted for differences between surveys. Tests could then group together "
        "because they varied together among peers. The grouping never uses death records.",
    )
    y = doc.para(
        y + 6,
        "Starting with one group per test, we joined the closest groups until the weakest "
        "absolute correlation within the next proposed group would be below 0.707. Negative "
        "correlations count because changing the sign can preserve the same information.",
    )
    rows = []
    for side in SIDES:
        f = s[side]["factors"]
        i, j = (f["ids"].index(k) for k in (20, 31))
        rows.append(
            [
                side.title(),
                len(f["ids"]),
                len(f["groups"]),
                f"{f['age_adjusted'][i][j]:.3f}",
                f"{f['weights'][i]:.3f}",
            ]
        )
    y = doc.table_title(y + 12, "Group structure and the contribution of waist size")
    y = doc.table(
        y - 4,
        ["Sex", "Terms", "Groups", "Waist vs waist/height, r", "Group multiplier"],
        rows,
        [75, 74, 73, 181, 117],
        rh=20,
    )
    y = doc.note(
        y + 16,
        "The correlation r describes these two readings after adjustment. The multiplier applies "
        "to their entire group, which also includes other terms. Estimates use all development records.",
    )
    y = doc.heading(y + 13, "How the groups affect the equation")
    y = doc.para(
        y,
        "Multiple factor analysis [10] scales each group by the inverse square root of its "
        "largest eigenvalue, the variance in its strongest shared direction. Four identical "
        "copies receive a multiplier of ½ each. Their four squared weights then sum to one.",
    )
    y = doc.para(
        y + 6,
        "We retained every component. We used the resulting weights to discourage large "
        "coefficients on differences with little variation. Only the training procedure "
        "uses the age adjustment. The personal equation takes the original readings.",
    )
    bottom(
        doc,
        y,
        ("Groups in men", reader(doc.info, "groups/men")),
        ("Groups in women", reader(doc.info, "groups/women")),
    )


def fitting(doc, s):
    y = doc.begin(
        header(17),
        "Fitting the mortality score",
        "We add one contribution for each term. The fitting target is the order of deaths "
        "within comparable pairs. The score has no unit. A higher total predicts an earlier death.",
    )
    y = doc.heading(y, "How the survival records determine the coefficients")
    y = doc.para(
        y,
        "Suppose participant i died while j was still under observation. The C-index gives full "
        "credit whenever the score for i exceeds the score for j, whether by a hundredth of a point or a full point. "
        "For fitting we used a smooth loss [11] that falls as this difference increases.",
    )
    doc.box(L, y + 5, B, 33, SEA)
    doc.text((L + R) / 2, y + 26, "Pair loss   =   log(1 + exp(Sⱼ − Sᵢ))", SB, 11, TEAL, "center")
    y = doc.table_title(y + 61, "The same pair under three hypothetical fits")
    y = doc.table(
        y - 4,
        ["Score difference Sᵢ − Sⱼ", "Order", "Credit in C", "Fitting loss"],
        [
            ["−1", "Reversed", "0", "1.313"],
            ["0", "Tie", "½", "0.693"],
            ["+1", "Correct", "1", "0.313"],
        ],
        [180, 106, 110, 124],
        right=[2, 3],
        rh=18,
    )
    y = doc.para(
        y + 24,
        "We minimized the weighted average loss, adding costs for large effects, sharp "
        "bends and dependence on imprecisely estimated readings. We compared the fitted models "
        "using the actual C-index.",
    )
    y = doc.heading(y + 14, "Why we fitted curves")
    y = doc.para(
        y,
        "A rise from 90 to 100 mmHg can carry a different implication from a rise from 150 to "
        "160 mmHg. We joined cubic segments at points called knots, allowing contributions "
        "to turn or flatten. Step 13 checked each measurement by itself. In the combined score "
        "its contribution can look different because other tests carry some of the same information.",
    )
    y = doc.note(
        y + 4,
        "We placed knots near the weighted 5th, 25th, 50th, 75th and 95th percentiles, combined "
        "nearly coincident knots and centered each curve near its median. Beyond the outer knots "
        "an increasingly extreme value could raise the score or leave it unchanged.",
    )
    y = doc.para(
        y + 12,
        "We compared 35 combinations of penalties in five development folds. We first selected "
        "a common degree of smoothing for the panel search, then allowed individual curves to "
        "bend more in Step 19.",
    )
    bottom(
        doc,
        y,
        ("Training comparisons", reader(doc.info, "fit/men")),
        ("Model specification", doc.source("docs/fitting.md")),
    )


def missing(doc, s):
    y = doc.begin(
        header(15, "Missing measurements"),
        "Estimating missing measurements",
        "No survey measured the full panel. To compare panels on the same people we first "
        "estimated correlations between tests, then used each person’s recorded readings to "
        "estimate their missing contributions.",
    )
    links = []
    for side in SIDES:
        r = s[side]["factors"]
        n = len(r["ids"])
        links.append(f"{r['n_unknown']} of {n * (n - 1) // 2:,}")
    data = s["women"]["factors"]
    i, j, k = (data["ids"].index(x) for x in (20, 135, 123))
    if data["overlap"][i][j]:
        raise ValueError("Review the missing correlation example")
    y = doc.para(
        y,
        f"We had no direct estimates for {links[0]} correlations in men and {links[1]} in women. "
        "No woman had both waist circumference and erythrocyte sedimentation rate (ESR) "
        f"in training. We did have {data['overlap'][i][k]:,} women with waist and serum albumin "
        f"and {data['overlap'][j][k]:,} with ESR and albumin. Using these and other overlaps "
        f"we estimated a correlation of {data['completed'][i][j]:.2f} between waist and ESR. "
        "We checked this method by hiding correlations we could measure.",
    )
    y = doc.table_title(y + 11, "Mean absolute error in hidden correlations")
    rows = []
    for side in SIDES:
        for scheme in ("random", "block"):
            v = s[side]["hidden"][scheme]
            rows.append(
                [
                    side.title(),
                    "Random pairs" if scheme == "random" else "Whole groups",
                    v["n"],
                    *[fixed(v[t]["mae"]) for t in ("zero", "psd", "conditional")],
                ]
            )
    y = doc.table(
        y - 5,
        ["Sex", "Hidden entries", "Count", "Set to zero", "Projection", "Shared tests"],
        rows,
        [63, 121, 61, 80, 85, 110],
        right=[2, 3, 4, 5],
        rh=18.5,
    )
    y = doc.note(
        y + 14,
        "Projection adjusts the matrix to make the correlations mutually consistent [12]. Starting "
        "with estimates from shared tests reduced error compared with starting at zero, even when "
        "we hid all links between two groups. Error for never-observed pairs remains unknown.",
    )
    y = doc.heading(y + 10, "Measured and estimated inputs on the same people")
    y = doc.para(
        y,
        "For each missing test we averaged the fitted contribution over plausible readings given "
        "the person’s other tests. On a U-shaped curve, scoring the average reading instead "
        "can hide the high contributions at both ends.",
    )
    y = doc.para(
        y + 5,
        "We hid a measured value along with its derivatives and close substitutes. On the same "
        "internal test participants, r measures correlation with the hidden reading and C measures "
        "mortality ranking. Each C comparison uses the same pairs.",
    )
    y = doc.figure(y + 10, "Single-test rankings before and after hiding a result")
    for pos, txt in [
        (0, "Measurement"),
        (148, "People"),
        (199, "r"),
        (266, "Obs. C"),
        (326, "Est. C"),
        (513, "C from 0.40 to 0.80"),
    ]:
        doc.text(L + pos, y, txt, SB, 8.35, SLATE, "right" if pos else "left")
    y += 17
    for side, k, label in [
        ("men", 53, "Men · Grip"),
        ("men", 106, "Men · RDW"),
        ("men", 7, "Men · Systolic BP"),
        ("women", 84, "Women · Peak flow"),
        ("women", 135, "Women · ESR"),
        ("women", 7, "Women · Systolic BP"),
    ]:
        dot_axis(doc, s, y, k, side, label)
        y += 18
    y = doc.note(
        y + 4,
        "Filled dots show measured C, open dots estimated C. The tick marks chance. "
        "RDW is red cell distribution width. ESR is erythrocyte sedimentation rate. BP is blood pressure.",
    )
    q = next(r for r in s["men"]["audit"]["one_test"] if r["metric"] == 7)
    c = q["performance"]["estimates"]
    doc.para(
        y + 6,
        f"In men, estimated systolic pressure correlated only {q['corr']:.2f} with measured pressure. Yet C rose from {c['small']['c']:.3f} "
        f"to {c['hidden']['c']:.3f} when we hid it. An estimate can inherit mortality information from "
        "other tests [13]. It can overstate how well the measurement itself predicts survival.",
    )


def budget(doc, s):
    y = doc.begin(
        header(18, "Choosing the panel size"),
        "Selecting the number of inputs",
        "We allowed a loss of up to 5% of the full panel’s gain over chance in exchange for "
        "fewer tests. For example, a full panel with C = 0.70 sets a target of "
        "0.50 + 0.95 × (0.70 − 0.50) = 0.69.",
    )
    y = doc.para(
        y,
        "We divided the development sample into five groups. Each group took a turn in validation "
        "while the other four supplied the correlations, panel choices and fitted curves. At "
        "each size we kept up to ten candidate panels, tried substitutions and refitted the best.",
    )
    y = doc.figure(y + 11, "Pairs ranked correctly (C) as the number of allowed readings increases")
    for x, label, color, dash in [
        (L, "Development folds", TEAL, None),
        (L + 186, "Internal test", SLATE, [4, 2]),
        (L + 340, "95% gain target", GOLD, [2, 2]),
    ]:
        doc.line(x, y - 3, x + 22, y - 3, color, 1.5, dash)
        doc.text(x + 29, y, label, S, 8.45, SLATE)
    y = budget_plot(doc, s, y + 24)
    y = doc.note(
        y,
        "Within each sample the same people contribute to each point, with missing terms estimated. "
        "Dots mark the smallest size meeting the target in development. Internal tests did not select the size.",
    )
    rows = []
    for side in SIDES:
        path = s[side]["path"]
        rows.append(
            [
                side.title(),
                *(f"{path[k]:.4f}" for k in ("full_oof", "oof")),
                percent((path["oof"] - 0.5) / (path["full_oof"] - 0.5)),
                *(path["thresholds"][k] for k in ("90", "95", "99")),
            ]
        )
    y = doc.table_title(y + 9, "Development results and inputs required at three targets")
    y = doc.table(
        y - 4,
        ["Sex", "Full C", "Selected C", "Gain kept", "90%", "95%", "99%"],
        rows,
        [84, 78, 90, 94, 58, 58, 58],
        rh=18.4,
        fs=9,
    )
    y = doc.heading(
        y + 21, f"Selected inputs in men ({s.n_inputs('men')}) and women ({s.n_inputs('women')})"
    )
    y = doc.para(
        y,
        "Both equations use resting pulse, peak expiratory flow, waist and arm circumferences, "
        "height, weight and blood tests. Men also need the volume exhaled in one second and two "
        "urine measurements. Women need systolic pressure and a sedimentation rate.",
    )
    y = doc.note(
        y + 5,
        "Screening on the full development sample may inflate these estimates. We searched a "
        "subset of possible combinations and could have missed a smaller panel.",
    )
    bottom(
        doc,
        y,
        ("Every combination selected", doc.source("docs/full-results.md")),
        ("How to read the measurements", "#scorecard"),
    )


def direct(doc, s):
    y = doc.begin(
        header(20),
        "Which predictions can we check directly?",
        f"The internal test included {s['men']['audit']['measured']['n']:,} men who supplied all {s.n_inputs('men')} readings. "
        f"No woman had all {s.n_inputs('women')} readings. Only NHANES I supplied sedimentation rate, "
        "and it did not measure waist circumference.",
    )
    y = doc.para(
        y,
        "We separated the people who could use the calculator from those who would need estimates. "
        "Anyone in the first group also contributes to the broader test.",
    )
    y = doc.table_title(y + 11, "Coverage of the selected equations")
    rows = []
    for side in SIDES:
        d = s[side]
        for sub, txt in [(d["audit"], "Internal"), (d["later"], "Later")]:
            cov = sub["coverage"]["small"]
            rows.append(
                [
                    side.title(),
                    txt,
                    cov["fields"],
                    cov["terms"],
                    percent(cov["raw_missing_fraction"]),
                    percent(cov["missing_fraction"]),
                    f"{cov['complete']:,} / {cov['n']:,}",
                ]
            )
    y = doc.table(
        y - 5,
        ["Sex", "Sample", "Inputs", "Terms", "Inputs absent", "Terms est.", "Complete"],
        rows,
        [61, 66, 53, 55, 96, 83, 106],
        right=[2, 3, 4, 5, 6],
        fs=9,
        hs=8,
        rh=18,
    )
    y = doc.note(
        y + 14,
        "Percentages refer to missing inputs and estimated formula terms across all participants. One missing input "
        "can affect several terms. The last column counts people with all required readings.",
    )
    y = doc.heading(y + 12, "Coverage of smaller panels")
    y = doc.para(
        y,
        "Each row requires its own inputs. Differences in C can reflect who qualified.",
    )
    y = doc.table_title(y + 10, "Internal test with all listed inputs measured")
    rows = []
    for side in SIDES:
        d = s[side]
        a = d["audit"]
        smaller = a["budgets"][d["path"]["thresholds"]["90"] - 1]
        for label, fields, v in [
            ("Selected", len(d["formula"]["fields"]), a["measured"]),
            ("90% panel", smaller["n_fields"], smaller["measured"]),
            ("Common tests", len(d["common"]["panels"]["small"]["fields"]), a["common_small"]),
        ]:
            rows.append(
                [
                    side.title(),
                    label,
                    fields,
                    f"{v['n']:,}",
                    f"{v['deaths']:,}",
                    f"{v['pairs']:,}",
                    interval(v["estimates"].get("small")),
                ]
            )
    y = doc.table(
        y - 5,
        ["Sex", "Equation", "Inputs", "People", "Deaths", "Pairs", "C (95% CI)"],
        rows,
        [58, 99, 52, 60, 55, 61, 135],
        right=[2, 3, 4, 5, 6],
        emphasis=[0, 3],
        fs=8.55,
        hs=8.1,
        rh=18,
    )
    y = doc.note(
        y + 12,
        "The 90% panels used common smoothing. The common-test models used a smaller pool with complete data. "
        "We required readings within the training ranges for the latter.",
    )
    fit = s["men"]["audit"]["matched_ninety"]
    y = doc.heading(y + 10, "Two comparisons on identical pairs")
    y = doc.para(
        y,
        f"In the {fit['n']:,} men who had every test for both panels, the 90% panel gave C = "
        f"{fit['estimates']['ninety']['c']:.3f}. The selected panel gave {fit['estimates']['small']['c']:.3f}. "
        f"The difference was {interval(fit['deltas']['ninety'], 'diff')} with a 95% confidence interval.",
    )
    data = s.participation["women"]["direct"]
    if data["omitted"] != [135] or s.participation["men"]["direct"]["omitted"]:
        raise ValueError("Check the example of an incomplete panel")
    d = data["results"]
    y = doc.para(
        y + 5,
        f"For {d['n']:,} women we had every reading except sedimentation rate. Summing the measured "
        f"terms gave C = {d['estimates']['observed_sum']['c']:.3f}. Adding the estimated contribution "
        f"changed C by {interval(d['deltas']['reconstructed-observed_sum'], 'diff', 4)} on the same "
        f"{d['pairs']:,} pairs. We still don’t know what measuring sedimentation would add.",
    )


def results(doc, s):
    y = doc.begin(
        header(20, "Internal test"),
        "Validation with estimated inputs",
        "To compare the selected and full panels on identical pairs, we included everyone in "
        "the internal test and estimated missing terms. This comparison can use information "
        "from tests unavailable to someone using the calculator.",
    )
    y = doc.para(
        y,
        f"We compared the panels in {s['men']['audit']['all']['n']:,} men and "
        f"{s['women']['audit']['all']['n']:,} women. We also fitted two linear models to the "
        "selected terms, one using raw values and one using the curved model’s transformations.",
    )
    y = doc.table_title(y + 12, "Internal concordance and proportion of gain retained")
    rows = []
    for key, label in [
        ("small", "Selected curves"),
        ("full", "Full panel of curves"),
        ("plain", "Linear in raw measurements"),
        ("linear", "Linear after transformations"),
    ]:
        rows.append([label] + [interval(s[k]["audit"]["all"]["estimates"][key]) for k in SIDES])
    rows.append(
        ["Gain retained by selected panel"]
        + [
            percent(r["fraction"]) + "  (" + percent(r["lo"]) + ", " + percent(r["hi"]) + ")"
            for r in [s[k]["audit"]["all"]["retained"] for k in SIDES]
        ]
    )
    y = doc.table(
        y - 5,
        ["Model", "Men · C (95% CI)", "Women · C (95% CI)"],
        rows,
        [193, 164, 163],
        emphasis=[0, 4],
        fs=9,
        rh=19.5,
    )
    y = doc.note(
        y + 15,
        "Gain retained = (selected C − 0.50) / (full C − 0.50). The paired 95% confidence intervals "
        "for this ratio use Fieller’s method. A result over 100% would favor the smaller panel.",
    )
    y = doc.heading(y + 10, "Paired differences in concordance")
    y = doc.para(
        y,
        "For each pair we compared the answers from the two models. A dot to the right of zero "
        "favors the selected curves. If its line crosses zero the data are also compatible with no difference.",
    )
    y = doc.figure(y + 11, "Selected C minus the alternative on the same pairs")
    doc.text(R, y - 2, "Difference  (95% CI)", SB, 8.3, SLATE, "right")
    y = paired_plot(doc, s, y + 11)
    y = doc.para(
        y,
        f"The selected panel retained {percent(s['men']['audit']['all']['retained']['fraction'])} of "
        f"the full panel’s gain in men and {percent(s['women']['audit']['all']['retained']['fraction'])} "
        "in women. Both intervals extend below and above the 95% target. Neither establishes "
        "that the shorter panel retained at least 95%.",
    )
    doc.para(
        y + 6,
        "All four comparisons with straight lines had confidence intervals that included zero.",
    )


def sensitivity(doc, s):
    y = doc.begin(
        "Appendix   /   Panel validation",
        "Sensitivity to sampling and follow-up",
        "The age mix, the weights and the information available to fill in missing tests can all "
        "change the reported concordance. Only comparisons on identical participants are paired.",
    )
    y = doc.table_title(y, "Selected panels under different evaluation conditions")

    def scenarios(side):
        a = s[side]["audit"]
        t = a["all"]
        return [
            ("Internal test", t, "small"),
            ("No survey weights", a["unweighted"], "small"),
            ("No auxiliary tests for gaps", t, "marginal"),
            ("Age-adjusted correlations", t, "age_correlations"),
            ("No uncertainty penalty", t, "unprotected"),
            ("At least one tail reading", a["tail_pairs"], "small"),
            ("Observed past 2 years", a["landmark"]["24"], "small"),
            ("Observed past 5 years", a["landmark"]["60"], "small"),
            *[
                (v, a["age"][str(k)], "small")
                for k, v in [(20, "Age 20–39"), (40, "Age 40–59"), (60, "Age 60–79")]
            ],
            ("Later surveys, 2015–18", s[side]["later"]["all"], "small"),
        ]

    rows = []
    for m, f in zip(scenarios("men"), scenarios("women"), strict=True):
        row = [m[0]]
        for _, g, key in (m, f):
            row.extend([f"{g['pairs']:,}", interval(g["estimates"][key])])
        rows.append(row)
    y = doc.table(
        y - 5,
        ["Condition", "Pairs", "Men · C (95% CI)", "Pairs", "Women · C (95% CI)"],
        rows,
        [160, 53, 125, 53, 129],
        fs=8.45,
        hs=7.95,
        rh=18,
        emphasis=[0, 11],
    )
    y = doc.note(
        y + 14,
        "The uncertainty check reran the original search. The no-auxiliary check integrates "
        "missing terms over a standard normal distribution. The age-adjusted check changes only the "
        "training correlation matrix used to fill gaps. No participant age enters a score.",
    )
    y = doc.heading(y + 13, "Weighting and incomplete follow-up")
    y = doc.para(
        y,
        f"In men, removing survey weights reduced C from {s['men']['audit']['all']['estimates']['small']['c']:.3f} "
        f"to {s['men']['audit']['unweighted']['estimates']['small']['c']:.3f}. The later-period "
        f"scores were higher but had only {s['men']['later']['all']['deaths']} male and {s['women']['later']['all']['deaths']} female deaths, a median of three years "
        "observed and no complete primary panels. They cannot establish improvement over time. The "
        "two- and five-year analyses condition on continued observation past the stated landmark.",
    )
    y = doc.heading(y + 12, "Uncertainty in the comparisons")
    y = doc.para(
        y,
        "We summed pair influences at both participants, then at the primary sampling unit "
        "within survey and stratum [18]. We used design-based standard errors with a t reference and logit "
        "intervals for C. For paired differences we used the difference of pair credits. The intervals "
        "condition on the training result. They exclude the extra uncertainty from fitting, choosing "
        "markers and filling structural gaps.",
    )
    doc.note(
        y + 5,
        "A tail pair contains an observed term beyond an outer knot for at least one person. "
        "Because there are several terms, many pairs qualify. These data do not test the curve outside "
        "the observed range.",
    )


def supplementary(doc, s):
    y = doc.begin(
        "Appendix   /   Individual measurements",
        "Sensitivity of the mortality screen",
        "We compared the single-turn curve with an alternative that can turn several times. "
        "For each measurement we fitted both in development, then ranked the same internal "
        "test pairs using their measured readings.",
    )
    checks = s.supplement["shapes"]
    usable = [r for r in checks if "gain" in r]
    candidates = [r for r in usable if not r["survived"]]
    hits = [r for r in candidates if r["nonlinear"]["q"] <= 0.05 and r["nonlinear"]["c"] > 0.5]
    better = sum(r["gain"]["q"] <= 0.05 and r["gain"]["diff"] > 0 for r in usable)
    y = doc.para(
        y,
        f"Among {len(candidates)} sex-specific exclusions we could test, {len(hits)} "
        "beat chance with the alternative. These include readings excluded for medical reasons. "
        "A successful prediction need not clear the medical check. We kept the test results separate from selection.",
    )
    y = doc.table_title(
        y + 11, "Examples of excluded readings that predicted survival in the internal test"
    )
    labels = {
        27: "Body mass index",
        53: "Grip strength",
        110: "Blood urea nitrogen",
        135: "Sedimentation rate",
        866: "Animal fluency",
        867: "Delayed word recall",
    }
    rows = []
    for r in hits:
        if r["metric"] in labels:
            rows.append(
                [
                    SIDES[r["sex"] - 1].title(),
                    labels[r["metric"]],
                    f"{r['deaths']:,}",
                    f"{r['pairs']:,}",
                    fixed(r["directional"]["c"]),
                    interval(r["nonlinear"]),
                ]
            )
    y = doc.table(
        y - 4,
        ["Sex", "Measurement", "Deaths", "Pairs", "Step 12 C", "Alternative (95% CI)"],
        rows,
        [57, 141, 54, 55, 74, 139],
        fs=8.72,
        hs=8.15,
        rh=18,
        right=[2, 3, 4, 5],
    )
    y = doc.note(
        y + 13,
        "The alternative fits each scale separately, including both scales of waist relative to height. "
        "We adjusted for tests against chance and separately for differences between fits in each sex.",
    )
    y = doc.para(
        y + 9,
        f"Across all {len(usable)} paired comparisons, {better} showed a clear gain from the alternative "
        "after adjustment. Changing the curve and testing whether the measure predicts at all are different questions.",
    )
    y = doc.heading(y + 13, "Best hand versus the sum of both hands")
    y = doc.para(
        y,
        "The two grip definitions had different coverage in Step 12. To compare them directly, "
        "we used trials marked maximal for both hands in NHANES 2011–14 and required that each "
        "person qualify for both calculations.",
    )
    data = dataset("grip")
    y = doc.table_title(y + 12, "The same people and pairs in the internal test, ages 20–79")
    rows = []
    for side in SIDES:
        r = data["audit"][side]
        rows.append(
            [
                side.title(),
                *[f"{r[k]:,}" for k in ("n", "deaths", "pairs")],
                *[fixed(r["estimates"][k]["c"]) for k in ("best", "both")],
                interval(r["deltas"]["both-best"], "diff"),
            ]
        )
    y = doc.table(
        y - 2,
        ["Sex", "People", "Deaths", "Pairs", "Best C", "Sum C", "Sum − best (95% CI)"],
        rows,
        [64, 61, 58, 55, 57, 57, 168],
        fs=9,
        hs=8.1,
        rh=20,
    )
    y = doc.para(
        y + 19,
        "Both intervals for the difference include zero. The evidence allows an advantage for "
        "either definition. Using the official sum, which includes some efforts marked questionable, "
        "gave the same C-indices to three decimal places.",
    )
    y = doc.note(
        y + 7,
        "Lower strength indicates greater risk. We had seen earlier results for these participants.",
    )
    bottom(
        doc,
        y,
        (
            "NHANES grip protocol",
            "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm",
        ),
        ("Grip protocol and results", reader(doc.info, "test/7074")),
    )


def atlas(doc, s, side, start, stop):
    d = s[side]
    form = d["formula"]
    total = len(form["terms"])
    y = doc.begin(
        "Appendix   /   Fitted curves",
        f"{side.title()}   /   Terms {start + 1}–{stop} of {total}",
        f"The {total} contributions use {len(form['fields'])} readings. Higher totals predict earlier "
        "death. Each curve has its own vertical scale. The numbers beside each curve count the "
        "development folds that selected the term at this panel size.",
    )
    terms = form["terms"][start:stop]
    rows = (len(terms) + 1) // 2
    gap = 19
    w = (B - gap) / 2
    h = min(173, (654 - y) / rows - 11)
    freq = {r["metric"]: r["n"] for r in d["path"]["stability"]}
    for j, t in enumerate(terms):
        curve_tile(
            doc,
            L + (w + gap) * (j % 2),
            y + (h + 11) * (j // 2),
            w,
            h,
            t,
            side,
            j + 1 + start,
            freq[t["metric"]],
        )
    y += rows * (h + 11) + 5
    y = doc.note(
        y,
        "Dots mark knots. The horizontal axis extends up to 0.75 standardized units beyond the outer knots, "
        "within the observed range. We label log axes in the original units. A fitted turn describes the "
        "score, without establishing a safe range or the effect of changing a reading.",
    )
    bottom(
        doc,
        y,
        ("Inputs, units and full equation", doc.source(f"docs/{side}.md")),
        ("Try the equation in the calculator", download(doc.info, TOOL)),
    )


def discussion(doc, s):
    y = doc.begin(
        "Discussion",
        "Interpretation and limitations",
        f"With every reading measured, the men’s equation ranked {s['men']['audit']['measured']['estimates']['small']['c']:.1%} "
        f"of comparable pairs correctly in {s['men']['audit']['measured']['n']:,} men. The women’s equation "
        "has yet to be tested in anyone with every reading measured.",
    )
    y = doc.heading(y, "What information the comparisons used")
    counts = [s[side]["audit"]["coverage"]["small"]["unmeasured"] for side in SIDES]
    y = doc.para(
        y,
        f"For {counts[0]:,} men and {counts[1]:,} women in the internal test, we had none of the "
        "terms in the selected equation. Other measurements supplied all their estimated "
        "contributions. This kept people in the comparison but makes it difficult to attribute "
        "a correct prediction to the selected tests.",
    )
    p = s.limits["pregnancy"]["total"]
    lo, hi = p["median_gap_ci"]
    y = doc.heading(y + 12, "Pregnancy")
    y = doc.para(
        y,
        f"In NHANES 1999–2018 at ages 20–44, the median reading was {p['positive']['median']:.1f} years during pregnancy "
        f"and {p['negative']['median']:.1f} outside pregnancy, a difference of {p['median_gap']:.1f} years (95% CI {lo:.1f} to {hi:.1f}). "
        "This exploratory comparison includes estimated tests. It cannot establish a difference in mortality. "
        "The clock is unsuitable during pregnancy.",
    )
    y = doc.heading(y + 12, "What the search could miss")
    y = doc.para(
        y,
        "The inventory included the Cooper run, but only tests available in mortality studies "
        "could reach the equations. That favors routinely collected measurements. Local access "
        "varies. Home meters and survey spirometers can also differ in technique and precision. "
        "Self-testing may give different results from an examination with trained staff.",
    )
    y = doc.para(
        y + 6,
        "Clinical cohorts change the mix of illnesses. Even discharge can depend on prognosis. "
        f"We repeated the analysis without the clinical cohorts (p. {doc.sections['refits']}). "
        "A small difference can reflect how little weight those patients carried in a much larger sample.",
    )
    y = doc.para(
        y + 5,
        "We used the sex categories recorded by each study. We had seen earlier results in both "
        "test samples. Judgments about access, medical interpretation, panel selection and missing "
        "measurements add uncertainty beyond the reported intervals.",
    )
    y = doc.heading(y + 12, "What a change in clock age means")
    y = doc.para(
        y,
        "A smaller waist could follow exercise or serious illness. Both can produce the same change "
        "in the fitted score. The data cannot tell us whether changing a measurement will extend life. "
        "A three-year decrease on the clock does not imply three years of life gained.",
    )
    y = doc.heading(y + 12, "Independent validation")
    y = doc.para(
        y,
        "An independent cohort could measure all the inputs at the same visit, including lung "
        "function in both sexes and sedimentation rate in women, then test the equations unchanged. "
        "Repeating the examination would quantify variation between visits [2,16].",
    )
    y = doc.kicker(y + 10, "Transparency")
    y = doc.note(
        y,
        "The sources include surveys and clinical studies [17]. The byline reflects GitHub "
        "contributions. OpenAI Codex assisted with curation, programming, analysis and drafting. "
        "Funding and conflict declarations have not been supplied. This preprint has not been peer reviewed.",
    )
    doc.text(
        L,
        y + 10,
        "Pregnancy and high readings",
        SB,
        8.7,
        TEAL,
        url=doc.source("docs/interpretation.md"),
    )
    doc.text(
        L + B / 2,
        y + 10,
        "Alternative fits",
        SB,
        8.7,
        TEAL,
        "center",
        url=doc.source("docs/sensitivity.md"),
    )
    doc.jump(R, y + 10, "references", "Sources and code", "right")


SOURCES = [
    (
        "Levine ME et al. An epigenetic biomarker of aging for lifespan and healthspan. Aging, 2018. "
        "Supplementary methods, original clinical Phenotypic Age equation.",
        CLINICAL,
    ),
    (
        "Moqri M et al. Validation of biomarkers of aging. Nature Medicine, 2024.",
        "https://doi.org/10.1038/s41591-023-02784-9",
    ),
    (
        "National Center for Health Statistics. Third National Health and Nutrition Examination Survey, 1988–94.",
        "https://wwwn.cdc.gov/nchs/nhanes/nhanes3/default.aspx",
    ),
    (
        "National Center for Health Statistics. NHANES continuous surveys and examination data, 1999–2018.",
        "https://www.cdc.gov/nchs/nhanes/index.html",
    ),
    (
        "National Center for Health Statistics. 2019 public-use linked mortality files. Release and confidentiality notes.",
        "https://www.cdc.gov/nchs/data/datalinkage/public-use-linked-mortality-file-description.pdf",
    ),
    (
        "National Center for Health Statistics. NHANES I Epidemiologic Followup Study, 1992 vital and tracing status.",
        "https://wwwn.cdc.gov/Nchs/Nhanes/Nhefs/Default.aspx",
    ),
    (
        "Longevity World Clock. Biomarker inventory and historical decisions. Public workbook, December 2026 snapshot.",
        "https://docs.google.com/spreadsheets/d/1bJRR2H0Xe8YGeFup7uCGXUHV2sLV7A0i-RXQrIfWEkc/edit",
    ),
    (
        "Uno H et al. On the C-statistics for evaluating overall adequacy of risk prediction procedures with censored survival data. "
        "Statistics in Medicine, 2011.",
        "https://doi.org/10.1002/sim.4154",
    ),
    (
        "Benjamini Y, Hochberg Y. Controlling the false discovery rate. Journal of the Royal Statistical Society B, 1995.",
        "https://doi.org/10.1111/j.2517-6161.1995.tb02031.x",
    ),
    (
        "Abdi H, Williams LJ, Valentin D. Multiple factor analysis. WIREs Computational Statistics, 2013.",
        "https://personal.utdallas.edu/~herve/abdi-WiresCS-mfa-2013.pdf",
    ),
    (
        "Burges C et al. Learning to rank using gradient descent. ICML, 2005. Pairwise logistic cost, section 3.",
        "https://www.microsoft.com/en-us/research/wp-content/uploads/2005/08/icml_ranking.pdf",
    ),
    (
        "Higham NJ. Computing the nearest correlation matrix. IMA Journal of Numerical Analysis, 2002.",
        "https://academic.oup.com/imajna/article-abstract/22/3/329/708688",
    ),
    (
        "Hoogland J et al. Handling missing predictor values when validating and applying a prediction model to new "
        "patients. Statistics in Medicine, 2020.",
        "https://doi.org/10.1002/sim.8682",
    ),
    (
        "Koffman L, Muschelli J. Minute level step counts and physical activity data from NHANES 2011–2014. "
        "PhysioNet, version 1.0.3, 2026.",
        "https://doi.org/10.13026/ram4-kc89",
    ),
    (
        "Phillips AJK et al. Irregular sleep/wake patterns are associated with poorer academic performance and delayed "
        "circadian and sleep/wake timing. Scientific Reports, 2017.",
        "https://doi.org/10.1038/s41598-017-03171-4",
    ),
    (
        "Collins GS et al. TRIPOD+AI statement. Updated guidance for reporting clinical prediction models. BMJ, 2024.",
        "https://www.bmj.com/content/385/bmj-2023-078378",
    ),
    (
        "National Center for Health Statistics. Data user agreement, public-use data files.",
        "https://www.cdc.gov/nchs/policy/data-user-agreement.html",
    ),
    (
        "National Center for Health Statistics. NHANES variance estimation, survey design and subgroups.",
        "https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx",
    ),
    (
        "Rao JNK, Wu CFJ, Yue K. Some recent work on resampling methods for complex surveys. "
        "Survey Methodology, 1992.",
        "https://www150.statcan.gc.ca/n1/en/pub/12-001-x/1992002/article/14486-eng.pdf",
    ),
]


def references(doc, s):
    y = doc.begin(
        "References",
        "References and study materials",
    )
    for index, (text, url) in enumerate(SOURCES, 1):
        doc.text(L, y, f"{index:02}", SB, 8.05, TEAL, url=url)
        for line in wrap(text, B - 26, T, 10.85):
            doc.text(L + 26, y, line, T, 10.85, INK, url=url)
            y += 12.7
        y += 5.1
    doc.line(L, y + 2, R, y + 2)
    y = doc.heading(y + 24, "Study materials")
    y = doc.para(
        y,
        f"The {s.source_count:,} manifest entries include two catalogues of ECG files. The release contains equations and aggregate results. "
        "Data owners distribute the participant records separately. The reproduction guide covers "
        "access, verification and analysis.",
        size=11.3,
        lead=14.4,
    )
    for j, (label, fn) in enumerate(
        [
            ("Model specification", "docs/fitting.md"),
            ("Data and protocols", "docs/measurements.md"),
            ("Reproduction", "docs/reproduce.md"),
            ("Each measurement budget", "docs/full-results.md"),
            ("Screening results", "docs/eligibility.md"),
            ("Alternative fits", "docs/sensitivity.md"),
        ]
    ):
        doc.text(
            L + (j % 3) * 177, y + 10 + (j // 3) * 19, label, SB, 8.8, TEAL, url=doc.source(fn)
        )
    doc.text(L, y + 54, "github.com/nopara73/LongevityWorldClock", SB, 8.85, INK, url=BASE)
    doc.text(
        R,
        y + 54,
        "Source  " + doc.info["source"][:12],
        S,
        8.4,
        SLATE,
        "right",
        url=BASE + "/commit/" + doc.info["source"],
    )


def derived_terms(side, ids):
    from lwc.inputs import DERIVED

    definitions = {
        27: "BMI = M / h².",
        31: "Waist-to-height ratio = W / (100 h).",
        118: "Urine ACR = 100 × albumin (mg/L) / creatinine (mg/dL) in the same urine sample.",
        6638: "A Body Shape Index = (W / 100) / ((M / h²)^(2/3) × √h).",
        6639: "Conicity = W / (10.9 × √(M / h)).",
        7052: "Adjusted waist = W / √M.",
        7482: (
            "Geriatric Nutritional Risk Index (GNRI) = 14.89 × serum albumin (g/dL) + "
            "41.7 × min(1, M / R). R = 100 h − 100 − (100 h − 150) / "
            + ("4" if side == "men" else "2.5")
            + "."
        ),
    }
    derived = [k for k in ids if k in DERIVED]
    if not derived:
        return "Each of these terms takes a single reading."
    return "Use mass M in kg, height h in metres and waist W in cm. " + " ".join(
        definitions[k] for k in derived
    )


def parameters(doc, s, side, start, stop):
    from .study import value

    d = s[side]
    f = d["formula"]
    prefix = "f" if side == "men" else "g"
    y = doc.begin(
        "Appendix    /    Scoring equation",
        f"{side.title()}   /   Coefficients {start + 1}–{stop} of {len(f['terms'])}",
        "Let z = (transformed reading − center) / scale. For ln, take the natural logarithm first. "
        f"Sum all {len(f['terms'])} terms and convert the total to years on p. {doc.sections['reference_years']}.",
    )
    terms = f["terms"][start:stop]
    rh = min(19.0, 187 / len(terms))
    rows = []
    for num, t in enumerate(terms, start + 1):
        label = {
            28: "Arm circumference",
            29: "Thigh",
            30: "Calf",
            7052: "Adjusted waist",
            106: "Red cell width",
            125: "GGT",
            121: "Alkaline phosphatase",
        }.get(t["metric"], term_name(t["metric"]))
        center = value(t["center"], 6)
        scale = value(t["scale"], 6)
        knots = "  ".join(f"{v:.4f}".replace("-", "−") for v in t["knots"])
        rows.append([prefix + str(num), label, "ln" if t["log"] else "raw", center, scale, knots])
    y = doc.table(
        y + 1,
        ["Term", "Reading", "Use", "Center", "Scale", "Knot locations on z"],
        rows,
        [36, 108, 34, 67, 67, 208],
        right=[3, 4, 5],
        fs=8.4,
        hs=8.1,
        rh=rh,
    )
    y = doc.note(
        y + 13,
        f"The units are on pp. {doc.sections[side]}–{doc.sections.get(side + '_end', doc.sections[side])}. "
        "Interpolate the values below at the corresponding knots above with a natural cubic spline. "
        "A dash marks an unused position. Values are rounded.",
    )
    rows = []
    for j, t in enumerate(terms, start + 1):
        label = prefix + str(j)
        vals = [v if abs(v) > 5e-8 else 0 for v in t["heights"]]
        rows.append(
            [
                label,
                *[f"{v:.6f}".replace("-", "−") for v in vals],
                *(["—"] * (5 - len(vals))),
                *[f"{v:.6f}" for v in t["outward"]],
            ]
        )
    y = doc.table(
        y + 1,
        ["Term", "Value 1", "Value 2", "Value 3", "Value 4", "Value 5", "Left a", "Right a"],
        rows,
        [47, 69, 69, 69, 69, 69, 64, 64],
        fs=8.5,
        hs=8,
        rh=rh,
    )
    y = doc.para(
        y + 18,
        "Outside the knots, let b denote the nearest outer knot. Add a × tanh(|z − b|) to its value "
        "using the corresponding left or right a. Accuracy beyond the training range is unknown. "
        "There is no intercept."
        + (
            " At a measured sedimentation rate of zero use the limiting value, the left boundary height plus left a."
            if any(t["metric"] == 135 and t["log"] for t in terms)
            else ""
        ),
        font=S,
        size=9.0,
        lead=12.2,
    )
    y = doc.para(
        y + 4, derived_terms(side, [t["metric"] for t in terms]), font=S, size=8.75, lead=11.8
    )
    doc.text(
        L,
        y + 8,
        "Readings, units and full equation",
        SB,
        8.6,
        SEX[side],
        url=doc.source(f"docs/{side}.md"),
    )
    doc.text(
        R,
        y + 8,
        f"Example   S = {signed(d['demo']['score'], 7)}    →    {d['demo']['years']:.1f} years",
        S,
        8.6,
        SLATE,
        "right",
        url=reader(doc.info, "years/" + side),
    )


def equation_pages(side, draw, n, capacity):
    """Keep the same terms on each axis and in its matching coefficient rows."""
    page_count = (n + capacity - 1) // capacity
    for i in range(page_count):
        start = i * n // page_count
        stop = (i + 1) * n // page_count

        def page(doc, s, side=side, start=start, stop=stop):
            draw(doc, s, side, start, stop)

        if draw is atlas:
            page.__name__ = (
                side if not i else side + ("_end" if i == page_count - 1 else f"_{i + 1}")
            )
        else:
            page.__name__ = "parameters_" + side + ("" if i == page_count - 1 else f"_{i + 1}")
        yield page


def pages():
    result = [
        front,
        clock_comparison,
        contents,
        discovery,
        definitions,
        age_and_history,
        progression_and_behavior,
        practical,
        literature,
        cohort,
        peers,
        single,
        direction,
        ranking,
        missing,
        grouping,
        fitting,
        budget,
        curve_comparison,
        direct,
        results,
        reference_years,
        scorecard,
        scorecard_women,
        discussion,
        source_map,
        country_results,
        refits,
        sensitivity,
        supplementary,
        shape_controls,
    ]
    for draw, capacity in [(atlas, 8), (parameters, 14)]:
        for side in SIDES:
            n = len(dataset("formula-primary-" + side)["terms"])
            result.extend(equation_pages(side, draw, n, capacity))
    return result + [
        correction,
        recovery,
        boundary_checks,
        references,
    ]


def credits(info):
    from .layout import fonts

    fonts()
    names = info["authors"]
    byline = "   ·   ".join(names)
    if len(wrap(byline, B - 145, SB, 10)) == 1:
        return []
    # Use equally sized groups so the last page is more than a stray name.
    pages = (len(names) + 47) // 48
    return [names[i * len(names) // pages : (i + 1) * len(names) // pages] for i in range(pages)]


def contributors_page(doc, names, number, total):
    from .layout import M

    title = "Contributors" + (f"   /   {number} of {total}" if total > 1 else "")
    y = doc.begin(
        "Byline    /    GitHub",
        title,
        "Each name links to a GitHub profile. The byline was generated for this release from "
        "the default branch and the contribution history through the source revision.",
    )
    y = doc.para(
        y,
        "GitHub assigns these accounts to contributions to the repository. This list "
        "does not establish the role of each contributor, clinical responsibility, or individual "
        "approval of all conclusions. Automated accounts and unattributed commits are excluded.",
    )
    n = (len(names) + 1) // 2
    for i, login in enumerate(names):
        doc.text(
            L + (i // n) * 264,
            y + 24 + (i % n) * 20.5,
            login,
            M,
            9.3,
            TEAL,
            limit=251,
            url="https://github.com/" + login,
        )
    doc.text(
        L, 716, "How this list was assembled", SB, 9.2, TEAL, url=doc.source("docs/publication.md")
    )


def render(out, info, study):
    pdf = out / PDF
    authors = credits(info)
    sequence = pages()
    doc = Document(pdf, info, len(sequence) + len(authors), (f.__name__ for f in sequence))
    for page in sequence:
        page(doc, study)
    for i, group in enumerate(authors, 1):
        contributors_page(doc, group, i, len(authors))
    doc.end()
    return pdf
