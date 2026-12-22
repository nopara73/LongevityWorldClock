"""The manuscript is typeset directly from the locked study and audit arrays."""

from .charts import budget_plot, curve_tile, dot_axis, paired_plot
from .clocks import CLINICAL, clock_comparison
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
from .reference import boundary_checks, correction, recovery, reference_years, scorecard
from .screening import (
    age_and_behavior,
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
    single,
    trajectories,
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
        L, 121, "Age-matched survival in the United States, Costa Rica and Japan", T, 16.0, SLATE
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
    doc.jump(R, 695, "scorecard", "Conversion to years", "right")
    doc.text(L, 723, "Measurement inventory", SB, 8.6, TEAL, url=reader(doc.info))
    doc.text((L + R) / 2, 723, "Open calculator", SB, 8.6, TEAL, "center", url=CALCULATOR)
    doc.jump(R, 723, "men", "Fitted curves", "right")


def ranking(doc, s):
    male, female = (s[side]["path"]["panels"]["full"] for side in SIDES)
    lipid, log_lipid = (s.single[2, k]["c"] for k in (7080, 7081))
    if abs(lipid - log_lipid) > 1e-8:
        raise ValueError("Check the lipid example against the measured pairs")
    y = doc.begin(
        header(13),
        "Counting the required measurements",
        "We sought the fewest readings that would retain 95% of the full panel’s gain in "
        "concordance over chance. We counted each input once, even when several terms in "
        "the equation used it.",
    )
    y = doc.heading(y, "What belongs in the full panel")
    y = doc.para(
        y,
        "The ratio of triglycerides to high-density lipoprotein cholesterol and its logarithm after unit conversion "
        f"ranked every pair identically in women (C = {lipid:.6f}). We kept one version. "
        "We also preferred the visit average to separate blood pressure readings. Waist and "
        "waist divided by thigh circumference can rank people differently, so we allowed both.",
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
        "ratio needs two concentrations from the same sample. We counted both. The cost "
        "here is a count of readings. It gives no discount for a lab that reports many "
        "results from a single blood draw.",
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
        header(15),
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
        header(16),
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
        "We minimized the survey-weighted average loss, adding costs for large effects, sharp "
        "bends and dependence on imprecisely estimated readings. We compared the fitted models "
        "using the actual C-index.",
    )
    y = doc.heading(y + 14, "Why we fitted curves")
    y = doc.para(
        y,
        "A rise from 90 to 100 mmHg can carry a different implication from a rise from 150 to "
        "160 mmHg. We joined cubic segments at points called knots, allowing contributions "
        "to turn or flatten. Step 11 set the direction for screening over typical ages. It did "
        "not impose a single slope on the fitted term.",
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
        "bend more in Step 18.",
    )
    bottom(
        doc,
        y,
        ("Training comparisons", reader(doc.info, "fit/men")),
        ("Model specification", doc.source("docs/fitting.md")),
    )


def missing(doc, s):
    y = doc.begin(
        header(14, "Missing measurements"),
        "Estimating missing measurements",
        "No survey measured the full panel. To compare panels on the same people we first "
        "estimated correlations between tests, then used each person’s recorded readings to "
        "estimate their missing contributions.",
    )
    links = []
    for side in SIDES:
        r = s[side]["factors"]
        n = len(r["ids"])
        links.append(f"{r['n_unknown']} of {n * (n - 1) // 2}")
    y = doc.para(
        y,
        f"We lacked direct estimates for {links[0]} correlations in men and {links[1]} in women. "
        "Grip strength and cystatin C, for example, came from different surveys. We used tests "
        "common to both to estimate their correlation. We fitted these relationships in the "
        "training data without survival outcomes, then checked them by hiding known correlations.",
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
        ("women", 118, "Women · Urine ACR"),
        ("women", 7, "Women · Systolic BP"),
    ]:
        dot_axis(doc, s, y, k, side, label)
        y += 18
    y = doc.note(
        y + 4,
        "Filled dots show measured C, open dots estimated C. The tick marks chance. "
        "RDW is red cell distribution width. ACR is the urine albumin-to-creatinine ratio. BP is blood pressure.",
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
        header(17, "Choosing the panel size"),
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
        "Both use systolic pressure, waist, thigh, two lung readings, red cell distribution width, "
        "albumin, C-reactive protein and two urine tests. Men also need arm circumference, triceps "
        "skinfold and HbA1c. Women also need fasting glucose and triglycerides, blood cadmium "
        "and sedimentation rate.",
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
        header(19),
        "Validation with measured inputs",
        f"In the internal test, {s['men']['audit']['measured']['n']:,} men had all "
        f"{s.n_inputs('men')} inputs. No woman had all {s.n_inputs('women')}. We could therefore "
        "test the complete calculator directly only in men.",
    )
    y = doc.para(
        y,
        "Among our surveys, only NHANES I measured erythrocyte sedimentation rate. It lacked "
        "most other inputs in the women’s equation. Neither later US survey measured spirometry, "
        "which both equations require.",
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
        "We also tested panels meeting the 90% target in development and equations fitted to "
        "common tests in complete records. Each row requires its own inputs, so differences in "
        "C may reflect differences in who qualified.",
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
        y + 13,
        "The women’s 90% panel still requires blood cadmium and spirometry. No woman in the "
        "internal test had all its inputs. The common tests form a separate model with different inputs.",
    )
    n = len(s.participation["women"]["direct"]["fields"])
    y = doc.heading(
        y + 9,
        f"A partial test in women ({n} of {s.n_inputs('women')} inputs observed)",
    )
    v = s.participation["women"]["direct"]["results"]
    delta = v["deltas"]["reconstructed-observed_sum"]
    y = doc.para(
        y,
        f"For {v['n']:,} women we could sum the fitted terms except sedimentation rate and blood "
        f"cadmium. This gave C = {interval(v['estimates']['observed_sum'])}. Adding estimates "
        f"for both changed C by {interval(delta, 'diff', 4)} on the same {v['pairs']:,} pairs. "
        "This tests information borrowed from other readings.",
    )
    m = s["men"]["audit"]["masked"][-1]["result"]
    doc.note(
        y + 6,
        f"In complete male records, hiding every selected test and estimating them from other readings "
        f"gave C = {m['estimates']['hidden']['c']:.3f}. Measured minus estimated C was "
        f"{interval(m['deltas']['hidden'], 'diff')} (95% CI). No equivalent check was possible in women.",
    )


def results(doc, s):
    y = doc.begin(
        header(19, "Internal test"),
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
        "In women the curves outperformed straight lines on raw readings. Both comparisons "
        "with straight lines on transformed readings had intervals that included zero.",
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
        "scores were higher but had only 162 male and 81 female deaths, a median of three years "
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
        "A single direction can miss a U-shaped association. We fitted a curve to each "
        "measurement in the development sample and compared it with the original ranking "
        "on the same internal test pairs. We kept the published selections fixed.",
    )
    shapes = s.supplement["shapes"]
    totals = [sum(v["sex"] == sex for v in shapes) for sex in (1, 2)]
    y = doc.para(
        y,
        f"We tested {totals[0]} measurements in men and {totals[1]} in women. We adjusted P values "
        "separately by sex for two comparisons, the curve against chance and the curve against "
        "the original ranking.",
    )
    y = doc.table_title(y + 12, "Exclusions whose curved model beat chance after adjustment")
    recs = {(v["sex"], v["metric"]): v for v in s.supplement["shapes"]}
    rows = []
    labels = {6626: "Triglyceride–glucose index", 7074: "Sum of both grip maxima"}
    for (i, k), r in sorted(recs.items()):
        if r["survived"] or r["nonlinear"]["q"] > 0.05:
            continue
        term = labels.get(k, r["label"])
        q = r["nonlinear"]["q"]
        rows.append(
            [
                "Men" if i == 1 else "Women",
                term,
                f"{r['deaths']:,}",
                f"{r['pairs']:,}",
                fixed(r["directional"]["c"]),
                fixed(r["nonlinear"]["c"]),
                f"{q:.5f}",
            ]
        )
    y = doc.table(
        y - 5,
        ["Sex", "Excluded term", "Deaths", "Pairs", "Rank C", "Curve C", "Adj. P"],
        rows,
        [56, 185, 56, 54, 55, 57, 57],
        right=[2, 3, 4, 5, 6],
        fs=8.45,
        hs=8,
        rh=19.5,
        emphasis=[i for i, row in enumerate(rows) if row[1] == "Blood mercury"],
    )
    y = doc.note(
        y + 14,
        "Rank C uses the direction specified before testing. Curve C allows a reversal. "
        "The adjusted P value tests curve C against 0.50. The samples differ across rows.",
    )
    grip = recs[2, 7074]
    delta = grip["gain"]
    gains = sum(v["gain"]["q"] <= 0.05 and v["gain"]["diff"] > 0 for v in shapes)
    mercury = recs[1, 2145]["gain"]
    y = doc.para(
        y + 10,
        f"Across {len(shapes)} comparisons, {gains or 'none'} of the curves clearly improved on the "
        "original ranking after adjustment. In men, reversing the mercury ranking alone gave "
        f"C = {fixed(1 - recs[1, 2145]['directional']['c'])}. The fitted curve beat chance, "
        f"but its improvement over the original direction had adjusted P = {mercury['q']:.3f}. "
        f"For combined grip in women the change was {signed(delta['diff'])} "
        f"(95% CI {signed(delta['lo'])} to {signed(delta['hi'])}).",
    )
    y = doc.heading(y + 13, "Best hand versus the sum of both hands")
    y = doc.para(
        y,
        "The two grip definitions had different coverage in Step 12. To compare them directly, "
        "we used trials marked maximal for both hands in NHANES 2011–14 and required that each "
        "person qualify for both calculations.",
    )
    data = dataset("grip")
    y = doc.table_title(y + 12, "The same people and pairs in the internal test, ages 30–79")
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
        "The best single effort also qualified in Costa Rica. We had seen this secondary comparison "
        "when reconsidering the two-hand sum, so these estimates are exploratory.",
    )
    bottom(
        doc,
        y,
        (
            "NHANES grip protocol",
            "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm",
        ),
        ("Grip data and screening history", reader(doc.info, "test/7074")),
    )


def atlas(doc, s, side, start=0, stop=None):
    male = side == "men"
    d = s[side]
    form = d["formula"]
    y = doc.begin(
        "Appendix   /   Fitted curves",
        side.title()
        + "   /   "
        + (
            f"{len(form['fields'])} measurements, {len(form['terms'])} terms"
            if male
            else f"Terms {start + 1}–{stop} of {len(form['terms'])}"
        ),
        "Each curve gives one contribution to the score. We sum the contributions to rank "
        "survival, with higher totals predicting earlier death. Vertical scales differ.",
    )
    terms = form["terms"][start:stop]
    cols = 3 if male else 2
    rows = (len(terms) + cols - 1) // cols
    gap = 19
    w = (B - gap * (cols - 1)) / cols
    h = 114
    freq = {r["metric"]: r["n"] for r in d["path"]["stability"]}
    for j, t in enumerate(terms):
        curve_tile(
            doc,
            L + (w + gap) * (j % cols),
            y + (h + 11) * (j // cols),
            w,
            h,
            t,
            side,
            j + 1 + start,
            freq[t["metric"]],
        )
    y += rows * (h + 11) + 8
    y = doc.para(
        y,
        "Both lung readings come from spirometry. The urine ratio requires two measurements."
        if male
        else (
            "Waist also contributes to the three derived terms on the next page."
            if not start
            else "Waist enters four terms. TyG is the triglyceride–glucose index."
        ),
    )
    y = doc.note(
        y + 2,
        "Dots mark knots. The horizontal axis extends up to 0.75 standardized units beyond "
        "the outer knots, clipped to observed limits. Log axes show the original units. Fold counts "
        "give the number of development splits that selected the term at this panel size.",
    )
    doc.text(
        L,
        y + 7,
        "Exact inputs and numerical formula",
        SB,
        8.8,
        SEX[side],
        url=doc.source(f"docs/{side}.md"),
    )
    doc.text(
        R,
        y + 7,
        "Download this calculator   ↗",
        SB,
        8.8,
        SEX[side],
        "right",
        url=download(doc.info, TOOL),
    )


def men(doc, s):
    atlas(doc, s, "men")


def women(doc, s):
    atlas(doc, s, "women", 0, 8)


def women_more(doc, s):
    atlas(doc, s, "women", 8, len(s["women"]["formula"]["terms"]))


def discussion(doc, s):
    y = doc.begin(
        "Discussion",
        "Interpretation and limitations",
        f"Among {s['men']['audit']['measured']['n']:,} men with complete measurements, the "
        f"{s.n_inputs('men')}-input equation achieved C = "
        f"{interval(s['men']['audit']['measured']['estimates']['small'])} (95% CI). "
        f"No woman had all {s.n_inputs('women')} inputs. How well the complete women’s equation "
        "predicts survival remains unknown.",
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
    y = doc.para(
        y + 5,
        "The men with complete records came from fewer surveys. Differences in age, follow-up "
        "and selection into those surveys could explain why concordance was higher in that group.",
    )
    delta = [s.revision[side]["audit"]["all"]["deltas"]["current-prior"] for side in SIDES]
    y = doc.para(
        y + 5,
        f"Compared with {s.revision['prior']} on the same pairs, the larger panels changed C by "
        f"{interval(delta[0], 'diff', 4)} in men and {interval(delta[1], 'diff', 4)} in women "
        "(95% CI, estimates allowed). Neither change establishes a benefit from the extra tests.",
    )
    y = doc.heading(y + 12, "What the search could miss")
    y = doc.para(
        y,
        "The inventory included the Cooper run, but only tests available in mortality studies "
        "could reach the equations. That favors routinely collected measurements. Local access "
        "varies. Blood cadmium requires a separate order. It can reflect smoking. Our age-matched "
        "analysis leaves smoking and occupation as possible explanations for part of its association.",
    )
    y = doc.para(
        y + 5,
        "The age curves compare different people. Differences between generations can resemble "
        "changes due to aging. We used the sex categories recorded in the surveys. Visual judgments "
        "of age trends, model selection and reuse of test samples add uncertainty beyond the intervals.",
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
        "A new cohort would need all inputs at the same visit, including spirometry and sedimentation "
        "rate and blood cadmium in women. Testing the equations unchanged would allow comparison with "
        "the smaller panels. Repeating the exam would also quantify variation between visits [2,16].",
    )
    y = doc.kicker(y + 10, "Transparency")
    y = doc.note(
        y,
        "We used public survey data under the data owners’ terms [17]. The byline reflects GitHub "
        "contributions. OpenAI Codex assisted with curation, programming, analysis and drafting. "
        "Funding and conflict declarations have not been supplied. This preprint has not been peer reviewed.",
    )
    doc.text(
        L, y + 10, "Screening history", SB, 8.7, TEAL, url=doc.source("docs/screen-history.md")
    )
    doc.text(
        L + B / 2,
        y + 10,
        "Earlier equations",
        SB,
        8.7,
        TEAL,
        "center",
        url=doc.source("docs/cohorts.md#comparison-with-the-earlier-equations"),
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
        f"The release includes the equations, aggregate results and a manifest of {s.source_count:,} input files. "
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
            ("Screening history", "docs/screen-history.md"),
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


def parameters(doc, s, side):
    from .study import value

    d = s[side]
    f = d["formula"]
    male = side == "men"
    prefix = "f" if male else "g"
    y = doc.begin(
        "Appendix    /    Numerical specification",
        side.title() + "   /   Scoring equation",
        f"Use z = (transformed reading − center) / scale. Sum all {len(f['terms'])} contributions "
        f"and convert to years on p. {doc.sections['reference_years']}. Parameters are rounded.",
    )
    seq = [(i + 1, term_name(t["metric"])) for i, t in enumerate(f["terms"])]
    rows = []
    for (num, label), t in zip(seq, f["terms"], strict=True):
        label = {
            7: "SBP",
            53: "Grip",
            84: "Peak flow",
            85: "Fasting plasma glucose",
            87: "HbA1c",
            117: "Cystatin C",
            118: "Urine ACR",
            7052: "Adjusted waist",
        }.get(t["metric"], label)
        center = value(t["center"], 6)
        scale = value(t["scale"], 6)
        knots = "  ".join(f"{v:.4f}".replace("-", "−") for v in t["knots"])
        rows.append([prefix + str(num), label, "ln" if t["log"] else "raw", center, scale, knots])
    y = doc.table(
        y + 1,
        ["Term", "Reading", "Use", "Center", "Scale", "Knot locations on z"],
        rows,
        [36, 119, 34, 64, 61, 206],
        right=[3, 4, 5],
        fs=8.4,
        hs=8.1,
        rh=16.7 if male else 11.95,
    )
    pages = (
        f"p. {doc.sections[side]}"
        if male
        else f"pp. {doc.sections[side]}–{doc.sections['women_more']}"
    )
    y = doc.note(
        y + 14,
        f"Use the units on {pages}. Here ln denotes the natural logarithm. Fit a natural cubic spline "
        "through the five knot positions above and their corresponding values below.",
    )
    rows = []
    for j, t in enumerate(f["terms"]):
        label = prefix + str(j + 1)
        vals = [v if abs(v) > 5e-8 else 0 for v in t["heights"]]
        rows.append(
            [
                label,
                *[f"{v:.6f}".replace("-", "−") for v in vals],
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
        rh=16.7 if male else 11.95,
    )
    y = doc.para(
        y + 18,
        "Outside the knots, let b denote the nearest outer knot. Add a × tanh(|z − b|) to its value "
        "using the corresponding left or right a. Accuracy beyond the training range is unknown. "
        "There is no intercept.",
        font=S,
        size=9.0,
        lead=12.2,
    )
    y = doc.heading(y + 8, "Calculating the derived readings")
    y = doc.para(
        y,
        "Multiply urine albumin (mg/L) by 100 and divide by urine creatinine (mg/dL) to obtain mg/g. "
        "Divide waist by mid-thigh circumference, both in cm. "
        + (
            "For arm muscle circumference in cm, subtract π times the triceps skinfold in mm divided by 10 "
            "from the arm circumference in cm. The example gives 32 − π × 13 / 10 = 27.92 cm."
            if male
            else "TyG = ln(fasting triglycerides × fasting glucose / 2), both in mg/dL. Use waist in cm "
            "for TyG × waist. Lipid accumulation = (waist − 58) × 0.01129 × triglycerides. "
            "Replace the difference with 1 only if it is zero or negative."
        ),
        font=S,
        size=9.1,
        lead=11.8,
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


def parameters_men(doc, s):
    parameters(doc, s, "men")


def parameters_women(doc, s):
    parameters(doc, s, "women")


PAGES = [
    front,
    clock_comparison,
    contents,
    discovery,
    definitions,
    age_and_behavior,
    practical,
    literature,
    cohort,
    trajectories,
    direction,
    peers,
    single,
    ranking,
    missing,
    grouping,
    fitting,
    budget,
    curve_comparison,
    direct,
    results,
    scorecard,
    reference_years,
    discussion,
    source_map,
    country_results,
    sensitivity,
    supplementary,
    shape_controls,
    men,
    women,
    women_more,
    parameters_men,
    parameters_women,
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
    doc = Document(pdf, info, len(PAGES) + len(authors), (f.__name__ for f in PAGES))
    for page in PAGES:
        page(doc, study)
    for i, group in enumerate(authors, 1):
        contributors_page(doc, group, i, len(authors))
    doc.end()
    return pdf
