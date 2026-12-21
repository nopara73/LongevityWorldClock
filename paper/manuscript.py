"""The manuscript is typeset directly from the locked study and audit arrays."""

from .charts import budget_plot, curve_tile, dot_axis, paired_plot, profile
from .layout import (
    INK,
    PALE,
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
from .metadata import APP, BASE, CALCULATOR, PDF, TOOL, download
from .reference import boundary_checks, correction, recovery, reference_years
from .study import SIDES, dataset, fixed, interval, signed, term_name
from .turns import curve_comparison, shape_controls


def percent(x):
    return f"{100 * x:.1f}%"


def front(doc, s):
    doc.begin("Original research    /    Preprint", APP, display=False)
    doc.text(L, 91, APP, TB, 41, INK)
    doc.text(L, 121, "Can a small set of accessible measurements rank survival", T, 19.1, SLATE)
    doc.text(L, 145, "among people of the same age?", T, 19.1, SLATE)
    info = doc.info
    byline = "   ·   ".join(info["authors"])
    if len(wrap(byline, B - 145, SB, 10)) > 1:
        byline = "Longevity World Clock contributors   /   see byline at end"
    doc.text(L, 174, byline, SB, 10, TEAL, url=BASE + "/graphs/contributors")
    doc.text(R, 174, info["date"] + "     /     " + info["version"], S, 9, SLATE, "right")
    doc.line(L, 188, R, 188)
    y = doc.kicker(211, "Abstract")
    m, w = (s[k]["audit"]["all"] for k in SIDES)
    measured = s["women"]["audit"]["measured"]
    direct = measured["estimates"]["small"]
    y = doc.para(
        y,
        "We asked how many accessible readings could retain most of a larger panel’s ability "
        "to predict who dies earlier. We screened 8,900 candidate entries, then developed separate "
        "nonlinear scores for men and women in US health examination surveys. We compared people "
        "of the same age in the same survey. Neither equation needs a birthday.",
    )
    y = doc.para(
        y + 5,
        "In development, 15 readings in men and nine in women reached 95% of the full panel’s "
        "gain over chance. We later tuned the curves separately. With missing tests estimated, "
        f"internal concordance was {m['estimates']['small']['c']:.3f} in men and "
        f"{w['estimates']['small']['c']:.3f} in women, retaining {m['retained']['fraction']:.0%} "
        f"and {w['retained']['fraction']:.0%} of the gains. We found no clear advantage over "
        "the earlier fit or linear controls.",
    )
    y = doc.para(
        y + 5,
        f"No man had every selected reading. In {measured['n']:,} women with complete panels "
        f"in the internal holdout, concordance was {direct['c']:.3f} (95% CI {direct['lo']:.3f} "
        f"to {direct['hi']:.3f}). We used survey ages to estimate missing reference tests. "
        "The scale starts at 18 and projects beyond 79. The year labels need validation.",
    )
    y = doc.kicker(y + 16, "Figure 1   /   Internal holdout concordance by measurement budget")
    y = budget_plot(doc, s, y + 4)
    y = doc.note(
        y,
        "Each line uses the same people and pairs with missing tests estimated. Dots mark the original "
        "budget choices before individual curve tuning. We revised the method after seeing both holdouts, "
        "so the new comparisons are exploratory (pp. 20–21). Chance is 0.50.",
    )
    doc.line(L, 700, R, 700)
    doc.text(
        L, 719, "Source code and study files", SB, 9, TEAL, url=doc.source("docs/reproduce.md")
    )
    doc.text(L + 198, 719, "Open latest calculator", SB, 9, TEAL, url=CALCULATOR)
    doc.text(R, 719, "Curve atlas  /  pp. 11–12", S, 8.4, SLATE, "right")


def cohort(doc, s):
    y = doc.begin(
        "Methods    /    Population",
        "From examinations to comparable pairs",
        "The target is earlier death among peers. A test that only distinguishes older people from "
        "younger people has little help from that signal here.",
    )
    y = doc.heading(y, "The question")
    y = doc.para(
        y,
        "Many biological age measures include chronological age or are trained to predict it [1,2]. "
        "We wanted to isolate the information available from feasible measurements. We chose an empirical "
        "target of 95% of a larger model’s improvement over random ordering. This is a design choice, "
        "without a clinical interpretation.",
    )
    y = doc.heading(y + 12, "Sampling and outcome")
    y = doc.para(
        y,
        "The mortality fit used NHANES III (1988–94) and ten two-year NHANES surveys (1999–2018), ages "
        "20–79, with positive examination weights [3,4]. The outcome was death from any cause, with "
        "months from examination to death or administrative censoring through 2019. Public linkage "
        "preserves vital status but substitutes some follow-up times to protect confidentiality [5]. "
        "We checked participant keys before linking outcomes. Pages 16–19 add ages 18–19 and 80–89.",
    )
    y = doc.kicker(y + 13, "Table 1   /   Participants in the joint prediction study")
    rows = []
    for side in SIDES:
        d = s[side]
        for label, h in (
            ("Development", d["path"]["train"]),
            ("Internal", d["audit"]["all"]),
            ("Later", d["later"]["all"]),
        ):
            rows.append(
                [
                    side.title(),
                    label,
                    *[f"{h[k]:,}" for k in ("n", "deaths", "pairs")],
                    f"{h['median_followup']:.1f}",
                ]
            )
    y = doc.table(
        y - 5,
        ["Sex", "Partition", "People", "Deaths", "Pairs", "Median years"],
        rows,
        [67, 116, 78, 74, 83, 102],
        right=[2, 3, 4, 5],
        emphasis=[1, 4],
    )
    y = doc.note(
        y + 15,
        "Median years describes observed follow-up, including censored intervals. "
        "Of 30,631 examined men and 33,376 examined women, 30,582 and 33,306 had linked mortality. "
        "A further 25 men and 42 women had no measurement in their sex’s candidate panel.",
    )
    y = doc.heading(y + 14, "What was held out")
    y = doc.para(
        y,
        "Before fitting, a deterministic hash of survey and participant number assigned "
        "roughly 30% of pre-2015 participants to an internal holdout. The entire 2015–18 sample was "
        "reserved for a later-period check. We used development data for screening, tuning and fitting. "
        "After inspecting the original holdouts we revised the smoothing method. We froze the new "
        "equations before repeating the comparison.",
    )
    y = doc.para(
        y + 5,
        "Previous work on the same public surveys informed the inventory and study design. "
        "The new split protects the present fit from reuse of test outcomes. It cannot erase the "
        "earlier exploration, and participants in different partitions can share survey clusters.",
    )
    doc.note(
        y + 9,
        "Earlier NHANES I follow-up [6] and NHANES II electrocardiography contributed only to "
        "the individual screens or ancillary checks. They are outside Table 1.",
    )


def filters(doc, s):
    y = doc.begin(
        "Methods    /    Eligibility",
        "Which measurements had a chance?",
        "A biomarker can disappear because it is difficult to obtain, because a survey never measured "
        "it, or because it failed a statistical test. These exclusions answer different questions.",
    )
    y = doc.para(
        y,
        "We replayed a frozen, iteratively assembled inventory and its source decisions [7]. "
        "We reviewed access under a stricter rule, removed 12 additional rating-dependent instruments "
        "and rebuilt the analyses that follow. A missing quantitative mapping or absent dataset "
        "says little about a measurement’s biological importance. See the original exclusions on p. 15.",
    )
    y = doc.kicker(y + 13, "Table 2   /   Selection from the recorded inventory")
    names = [
        "Candidate entries",
        "Distinct quantitative measurements without ratings",
        "Recognition in 85 recommendation sources or by proxy",
        "No chronological age in the calculation",
        "Physiological state or measured capacity",
        "Accessible by an ordinary route",
        "Dedicated systematic review or meta-analysis",
        "Practically modifiable as an adult",
        "Age data and mortality linkage",
        "Coherent adult age trend",
        "Compatible favorable direction",
        "Mortality ordering after multiplicity correction",
    ]
    rows = []
    for j, title in enumerate(names):
        if j <= 7:
            a, b, c = "—", "—", s.screen["rounds"][j]
        else:
            v = s.phases["summary"][f"r{j}"] if j < 11 else s.screening["summary"]
            a, b, c = v["men"], v["women"], v["either"]
        rows.append([j, title, a, b, f"{c:,}"])
    y = doc.table(
        y - 5,
        ["Step", "Retained criterion", "Men", "Women", "Union"],
        rows,
        [39, 320, 48, 57, 56],
        right=[2, 3, 4],
        fs=9,
        hs=8.2,
        rh=18.7,
        emphasis=[5, 11],
    )
    y = doc.note(
        y + 14,
        "Steps 0–7 apply to the shared dictionary. The union counts a measurement once "
        "if either sex passed. Thirty-five measurements passed the last step in both sexes. The two "
        "analyses never pooled their observations.",
    )
    y = doc.heading(y + 13, "Accessibility changes the panel")
    y = doc.para(
        y,
        "We allowed home or gym equipment, routine clinic or dental visits and ordinary "
        "outpatient laboratory work. Cystatin C was an explicit exception. Grip, leg press and basic "
        "spirometry qualified. Gas-exchange testing, DXA and high-sensitivity cardiac troponin T did "
        "not. Leg press later lacked suitable matched data. A run-based fitness estimate did not meet "
        "the dedicated-review rule.",
    )
    y = doc.para(
        y + 6,
        "Each distinct result costs one input. Urine albumin and creatinine cost two even "
        "when reported as a ratio. A week of wrist recordings can cost one. Periodontal attachment "
        "loss may require up to 56 site readings. A small input count can still require several visits.",
    )
    doc.note(
        y + 8,
        "The archived inventory contains 7,654 quantitative entries mapped from 7,593 original "
        "rows. There are 1,307 rows without a mapping, 686 aliases and 101 earlier rating exclusions.",
    )


def estimand(doc, s):
    y = doc.begin(
        "Methods    /    Survival comparison",
        "Two curves, two different questions",
        "An age curve describes the typical measurement at each age. A mortality curve describes how "
        "the score changes with the measurement, holding the other terms fixed.",
    )
    y = doc.kicker(y, "Figure 2   /   Serum albumin in men")
    p = next(r for r in dataset("profiles") if r["sex"] == 1 and r["metric"] == 123)
    profile(doc, s, L, y + 1, (B - 32) / 2, 123, "men", p)
    y = doc.note(
        y + 167,
        "Left, the survey-adjusted median and raw five-year group medians in development. "
        "Right, the contribution to the joint score. Filled dots mark spline knots. The curve flattens "
        "near 4.9 g/dL. Neither panel estimates what happens if a person raises their albumin.",
    )
    y = doc.heading(y + 14, "Aging profile and direction")
    y = doc.para(
        y,
        "We fitted weighted median splines by sex with survey intercepts to find a "
        "sustained change after any development or plateau. We used separate early references where "
        "recorded. For a possible late reversal, we compared earlier survey periods with the same "
        "periods restricted to known 15-year survivors. Conditioning on survival selects participants. "
        "It can suggest an explanation but cannot establish terminal illness as the cause.",
    )
    y = doc.para(
        y + 4,
        "Unresolved reversals, flat profiles and ambiguous favorable directions failed. "
        "Single-marker eligibility began at the reviewed bracket and ended at a recorded reversal "
        "if present. The bounds applied to measurement age only. The joint score uses "
        "the same adults across budgets and needs no age to decide which terms to include.",
    )
    y = doc.heading(y + 12, "The comparison that counts")
    y = doc.para(
        y,
        "Within a sex, survey and completed age, form a pair when one person dies strictly "
        "before the other dies or is censored. Score a correct ordering as 1, a tie as ½ and the "
        "reverse as 0. Follow-up ties contribute nothing to either sum. Let P denote these ordered "
        "pairs, with the earlier death first.",
    )
    doc.box(L, y - 3, B, 38, PALE)
    doc.text(
        (L + R) / 2,
        y + 21,
        "C  =  Σ  wᵢ wⱼ  credit(Sᵢ, Sⱼ)   /   Σ  wᵢ wⱼ      over (i, j) in P",
        S,
        11,
        TEAL,
        "center",
    )
    y = doc.para(
        y + 55,
        "We used examination or applicable subsample weights for the one-marker screen, "
        "and examination weights for joint prediction. We divided by the wave mean within each "
        "comparison. Pair products define a study estimand. They approximate joint inclusion weights. "
        "We did not estimate a national mortality rate or correct censoring with inverse probabilities [8].",
    )
    doc.note(
        y + 6,
        "We used age at examination where available, otherwise survey age. Within-year variation remains.",
    )


def ranking(doc, s):
    y = doc.begin(
        "Methods    /    Estimation",
        "Learning a curved score",
        "A straight line would give the same credit for every additional unit. Here the data can "
        "support a smaller return, a plateau or a reversal.",
    )
    y = doc.heading(y, "Start with measurements that have a direction")
    y = doc.para(
        y,
        "We oriented each measurement before testing it. For a marker where higher is "
        "favorable we reversed its rank. Within sex we adjusted two-sided tests of C against 0.50 "
        "by Benjamini–Hochberg at 5% [9]. A pass also required C above 0.50. This selection can "
        "miss an association that curves back on itself. We tested that limitation separately (p. 10).",
    )
    y = doc.para(
        y + 5,
        "After removing interchangeable representations and the 1970s-only sedimentation "
        "measure, 33 terms in men and 35 in women were eligible for the joint model. These required "
        "46 and 47 distinct readings respectively, since ratios and indices can have many ingredients.",
    )
    y = doc.heading(y + 13, "Keep the birthday out of the equation")
    y = doc.para(
        y,
        "We estimated correlations using training participants with both measurements, adjusting "
        "for survey wave. For grouping and the population reference, we also removed a nonlinear "
        "age trend fitted on observed training values. Complete-link clustering required every "
        "pair in a group to have an absolute residual correlation of at least 0.707. In men, "
        "five waist-based terms clustered together.",
    )
    y = doc.para(
        y + 5,
        "We applied multiple factor analysis (MFA) normalization [10], dividing each group "
        "by the square root of its largest correlation eigenvalue. The resulting axes shaped the "
        "penalty on coefficients. We kept every axis and penalized low-variance directions more. "
        "The resulting model acts on measured values directly. No participant needs an age-specific "
        "baseline subtracted at scoring.",
    )
    y = doc.heading(y + 13, "Fit the ordering of deaths")
    y = doc.para(
        y,
        "Each term has a natural cubic spline on the recorded or log scale. We used the "
        "5th, 25th, 50th, 75th and 95th weighted percentiles, merging nearly coincident knots. The "
        "interior knot nearest the standardized origin contributes zero. A bounded extension joins "
        "each endpoint smoothly. The derivative pointing outward cannot be negative. This choice "
        "rules out unlimited rewards at extremes, but can suppress a real trend.",
    )
    doc.box(L, y - 2, B, 45, SEA)
    doc.text(
        (L + R) / 2,
        y + 16,
        "Score  S  =  sum of fitted terms.   For each earlier death i and later observation j,",
        S,
        9.55,
        TEAL,
        "center",
    )
    doc.text((L + R) / 2, y + 32, "pair loss  =  log(1 + exp(Sⱼ − Sᵢ))", SB, 10.6, TEAL, "center")
    y = doc.para(
        y + 60,
        "We minimized the weighted loss with penalties on effect size, curvature and "
        "uncertainty about unmeasured tests. This smooth surrogate rewards correct ordering [11]. "
        "The C-index selected a shared penalty during the budget search. We then tuned curvature "
        "separately for each selected term (p. 20). Linear controls used the same inputs.",
    )
    doc.note(
        y + 5,
        "The constrained fit uses analytic gradients and L-BFGS-B. Exact objectives, tuning grids "
        "and numerical details are in the linked model specification on p. 14.",
    )


def missing(doc, s):
    y = doc.begin(
        "Methods and diagnostics    /    Missing data",
        "When the tests never met",
        "Estimating a missing test and ordering mortality with that estimate are two different tasks. "
        "An estimate can be poor at the first and surprisingly good at the second.",
    )
    y = doc.para(
        y,
        "Of 528 possible marker pairs in men, 34 had no directly estimable correlation. "
        "In women, 23 of 595 were missing. We estimated each available correlation from shared "
        "observations. For a missing pair, we regressed through their common neighbors and projected "
        "to a positive definite correlation matrix [12]. This assumes no substantial residual "
        "association outside those neighbors. No outcomes entered the reconstruction.",
    )
    y = doc.kicker(y + 11, "Table 3   /   Mean absolute error for hidden correlations")
    rows = []
    for side in SIDES:
        for scheme in ("random", "block"):
            v = s[side]["hidden"][scheme]
            rows.append(
                [
                    side.title(),
                    "Mixed pairs" if scheme == "random" else "Domain blocks",
                    v["n"],
                    *[fixed(v[t]["mae"]) for t in ("zero", "psd", "conditional")],
                ]
            )
    y = doc.table(
        y - 5,
        ["Sex", "Hidden entries", "Pairs", "Set to 0", "Projection", "Neighbors"],
        rows,
        [70, 136, 63, 75, 85, 91],
        right=[2, 3, 4, 5],
        rh=19,
    )
    y = doc.note(
        y + 14,
        "We hid entries across waves in five partitions, then repeated the check between "
        "whole groups such as lung and metabolic measurements. The held-out entries share people. "
        "Neither test identifies the true error for pairs that were never observed.",
    )
    y = doc.heading(y + 11, "What happens if we hide a real result?")
    y = doc.para(
        y,
        "For each internal holdout participant with the measurement, we hid it and derived "
        "quantities using it, then predicted its standardized value using the other available tests. "
        "We also hid close substitutes, including the rest of a spirometry session. We kept the same "
        "direction and pairs for the observed and reconstructed ranks.",
    )
    y = doc.kicker(y + 10, "Figure 3   /   Measured and reconstructed rankings")
    for pos, txt in [
        (0, "Measurement"),
        (148, "People"),
        (199, "r"),
        (266, "Real C"),
        (326, "Est. C"),
        (513, "C from 0.40 to 0.80"),
    ]:
        doc.text(L + pos, y, txt, SB, 8.35, SLATE, "right" if pos else "left")
    y += 17
    for side, k, label in [
        ("men", 75, "Men · Sleep regularity"),
        ("men", 53, "Men · Grip"),
        ("men", 106, "Men · RDW"),
        ("women", 84, "Women · Peak flow"),
        ("women", 118, "Women · Urine ACR"),
        ("women", 1801, "Women · Attachment"),
    ]:
        dot_axis(doc, s, y, k, side, label)
        y += 18
    y = doc.note(
        y + 4,
        "Filled dots show measured C, open dots reconstructed C. The tick marks chance. "
        "Here r is the survey-weighted correlation of observed and reconstructed values.",
    )
    y = doc.para(
        y + 8,
        "The men’s sleep estimate correlated only 0.18 with the measurement. Yet its "
        "mortality C was 0.692 versus 0.450 measured (81 deaths, 576 pairs). The auxiliary tests can "
        "carry their own mortality information. High reconstructed C cannot establish that collecting "
        "the individual test would be equally informative [13].",
    )


def results(doc, s):
    y = doc.begin(
        "Results    /    Internal holdout",
        "How much prediction did we retain?",
        "In men the smaller panel reached the 95% target by point estimate. In women it fell short. "
        "The uncertainty intervals include the target in both sexes.",
    )
    y = doc.para(
        y,
        "Five development folds chose penalty settings and the first measurement budget at "
        "which the smaller model retained at least 95% of the full model’s gain over 0.50. At each "
        "budget a beam search and local swaps approximated the full score. We refitted every selected "
        "menu. The search cannot prove a smaller, better menu is impossible.",
    )
    y = doc.kicker(y + 13, "Table 4   /   Same people and pairs, missing inputs estimated")
    rows = []
    for key, label in [
        ("small", "Selected nonlinear score"),
        ("full", "Full nonlinear score"),
        ("plain", "Linear in raw measurements"),
        ("linear", "Linear after transforms"),
    ]:
        rows.append([label] + [interval(s[k]["audit"]["all"]["estimates"][key]) for k in SIDES])
    for label, key in [("Development C at selection", "oof"), ("Full development C", "full_oof")]:
        rows.append([label] + [fixed(s[k]["path"][key]) for k in SIDES])
    rows.append(
        ["Holdout gain retained"]
        + [
            percent(r["fraction"]) + "  (" + percent(r["lo"]) + ", " + percent(r["hi"]) + ")"
            for r in [s[k]["audit"]["all"]["retained"] for k in SIDES]
        ]
    )
    y = doc.table(
        y - 5,
        ["Score or quantity", "Men", "Women"],
        rows,
        [193, 164, 163],
        emphasis=[0, 6],
        fs=9,
        rh=19.5,
    )
    y = doc.note(
        y + 15,
        "Intervals are pointwise 95% confidence intervals. Gain retained = (selected C − 0.50) / "
        "(full C − 0.50). Fieller intervals account for the paired estimates. Ratios above 100% are possible.",
    )
    y = doc.kicker(
        y + 12, "Figure 4   /   Selected score minus comparator, paired differences in C"
    )
    doc.text(R, y - 3, "Difference  (95% CI)", SB, 8.3, SLATE, "right")
    y = paired_plot(doc, s, y + 10)
    y = doc.note(
        y - 2,
        "A positive difference favors the selected curves. Confidence intervals use the same "
        "pairs for both scores. The raw and transformed linear controls use the selected inputs.",
    )
    y = doc.para(
        y + 7,
        "In women, the full panel exceeded the revised score by "
        f"{-s['women']['audit']['all']['deltas']['full']['diff']:.3f} "
        f"(95% CI {-s['women']['audit']['all']['deltas']['full']['hi']:.3f} to "
        f"{-s['women']['audit']['all']['deltas']['full']['lo']:.3f}). "
        "Neither revised score clearly improved on its linear controls. The full panel retains "
        "the original shared smoothing.",
    )
    doc.note(
        y + 5,
        "The development screen was shared across its five folds. Development estimates are "
        "optimistic. The internal holdout was excluded from that search.",
    )


def direct(doc, s):
    y = doc.begin(
        "Results    /    Direct evidence",
        "Who actually took all the tests?",
        "The public equation requires complete measurements. A survey score computed with auxiliary "
        "tests estimates a different quantity. This page keeps the two populations separate.",
    )
    y = doc.kicker(y, "Table 5   /   Observability of the two primary formulas")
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
        ["Sex", "Sample", "Inputs", "Terms", "Inputs est.", "Terms est.", "Complete"],
        rows,
        [65, 79, 57, 58, 85, 81, 95],
        right=[2, 3, 4, 5, 6],
        fs=9.05,
        rh=19.5,
    )
    y = doc.note(
        y + 14,
        "Inputs est. counts absent raw quantities. Terms est. counts missing fitted terms, "
        "including derived ratios. Shared ingredients count once.",
    )
    y = doc.para(
        y + 8,
        "In men, cystatin C came from 1999–2004, while hand grip and wrist sleep measures "
        "came from 2011–14. There is no direct test of the 15-input combination. In women, the "
        "complete subset gives a direct but imprecise estimate. Differences in eligibility and era "
        "make direct comparisons across the rows below unsafe.",
    )
    y = doc.kicker(y + 11, "Table 6   /   Internal holdout, all listed terms observed")
    rows = []
    for side in SIDES:
        d = s[side]
        a = d["audit"]
        for label, fields, v in [
            ("Primary", len(d["formula"]["fields"]), a["measured"]),
            ("90% budget", 8, a["budgets"][7]["measured"]),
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
        rh=19.5,
    )
    y = doc.note(
        y + 14,
        "The common-test score was trained separately with only complete records and a "
        "smaller set of candidate tests. It requires all its inputs within range. The 90% panels "
        "include one man and three women just outside training support in the research evaluation.",
    )
    y = doc.heading(y + 12, "What eight readings buy")
    y = doc.para(
        y,
        "Both eight-input alternatives used waist, peak flow, serum albumin, red cell "
        "distribution width, periodontal attachment loss and two urine tests. The eighth was CRP in "
        "men and serum glucose in women. Both reached 90% of the development gain. Their measured "
        "results here are secondary comparisons, with no reselection of the primary panels.",
    )
    hidden = s["women"]["audit"]["masked"][-1]["result"]
    doc.note(
        y + 6,
        f"Masking the selected tests and their ingredients in {hidden['n']:,} women reduced C from "
        f"{hidden['estimates']['small']['c']:.3f} to {hidden['estimates']['hidden']['c']:.3f}. "
        f"The paired decrease was {interval(hidden['deltas']['hidden'], 'diff')} (95% CI). "
        "There was no equivalent test of the primary male equation.",
    )


def sensitivity(doc, s):
    y = doc.begin(
        "Results    /    Sensitivity",
        "What changed the result?",
        "The age mix, the weights and the information available to fill in missing tests can all "
        "change the reported concordance. Only comparisons on identical participants are paired.",
    )
    y = doc.kicker(y, "Table 7   /   Primary panels under different evaluation conditions")

    def scenarios(side):
        a = s[side]["audit"]
        t = a["all"]
        return [
            ("Internal holdout", t, "small"),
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
        "Exploratory results    /    Selection",
        "What the screen missed",
        "A failed single-marker test can hide a useful measurement. We evaluated that possibility "
        "after the scores were frozen. No result on this page changed the selection.",
    )
    y = doc.para(
        y,
        "We fitted a separate spline to each of 50 male and 52 female single-marker tests "
        "in development, using fixed penalties. We compared it with the original directional rank on "
        "the same observed internal holdout records. Within sex we adjusted tests against chance "
        "and paired tests of improvement as separate families.",
    )
    y = doc.kicker(
        y + 12, "Table 8   /   Exclusions with curved holdout C above chance after adjustment"
    )
    recs = {(v["sex"], v["metric"]): v for v in s.supplement["shapes"]}
    rows = []
    for i, k, term in [
        (1, 506, "Prostate-specific antigen"),
        (1, 1276, "Urine ACR, second sample"),
        (1, 1768, "Final visual acuity"),
        (1, 6626, "Triglyceride–glucose index"),
        (2, 53, "Grip strength"),
        (2, 231, "Impedance fat-free mass"),
        (2, 6702, "Cunningham metabolic rate"),
    ]:
        r = recs[i, k]
        q = r["nonlinear"]["q"]
        rows.append(
            [
                "Men" if i == 1 else "Women",
                term,
                f"{r['deaths']:,}",
                f"{r['pairs']:,}",
                fixed(r["directional"]["c"]),
                fixed(r["nonlinear"]["c"]),
                f"{q:.4f}",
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
        emphasis=[4],
    )
    y = doc.note(
        y + 14,
        "Rank and curve columns describe the holdout. Adjusted P is for curve C versus 0.50. "
        "Cunningham metabolic rate is a linear transform of fat-free mass here. The two rows provide "
        "the same ordering and are not independent findings.",
    )
    y = doc.heading(y + 12, "Grip strength narrowly missed the women’s screen")
    y = doc.para(
        y,
        "In development its C was 0.583 with adjusted P = 0.0545. In 1,195 holdout women, "
        "the univariate curve reached 0.660 (95% CI 0.593 to 0.721). It is unclear how much of the "
        "difference is sampling variation. Across all 102 tests no curve showed a significant "
        "paired gain over its directional rank after adjustment. The seven rows do not demonstrate "
        "seven U-shaped relationships.",
    )
    y = doc.heading(y + 12, "An older source can still answer a narrower question")
    y = doc.para(
        y,
        "In the 1970s cohort [6] we located measured serum albumin and seated systolic "
        "pressure alongside erythrocyte sedimentation rate. We excluded imputed albumin. In the "
        "held-out subset with all three, sedimentation ranked comparably to the other markers. This "
        "earlier examination protocol was outside the joint training period.",
    )
    rows = []
    for side in SIDES:
        v = s.supplement["sedimentation"][side]["audit"]
        rows.append(
            [
                side.title(),
                f"{v['n']:,}",
                v["deaths"],
                f"{v['pairs']:,}",
                *[fixed(v["estimates"][k]["c"]) for k in ("sedimentation", "albumin", "systolic")],
            ]
        )
    y = doc.table(
        y + 1,
        ["Sex", "People", "Deaths", "Pairs", "Sedimentation", "Albumin", "Systolic BP"],
        rows,
        [65, 65, 61, 69, 103, 75, 82],
        fs=8.9,
        hs=8,
        rh=19,
    )
    doc.note(
        y + 14,
        "A further dental check added 1,166 men and 1,234 women from 2003–04. The fitted "
        "median number of decayed teeth remained zero. Attachment loss is a different measurement.",
    )


def atlas(doc, s, side):
    male = side == "men"
    d = s[side]
    form = d["formula"]
    y = doc.begin(
        "Fitted equations    /    Curve atlas",
        side.title()
        + "   /   "
        + f"{len(form['fields'])} measurements, {len(form['terms'])} terms",
        "Add the contributions. Each curve shows the score change from its own zero point. "
        "Higher totals predict earlier death among peers. The vertical scales differ.",
    )
    rows = 5 if male else 4
    cols = 3 if male else 2
    gap = 19
    w = (B - gap * (cols - 1)) / cols
    h = 94 if male else 107
    freq = {r["metric"]: r["n"] for r in d["path"]["stability"]}
    for j, t in enumerate(form["terms"]):
        curve_tile(
            doc,
            L + (w + gap) * (j % cols),
            y + (h + 11) * (j // cols),
            w,
            h,
            t,
            side,
            j + 1,
            freq[t["metric"]],
        )
    y += rows * (h + 11) + 8
    if not male:
        y = doc.para(
            y,
            "Waist circumference enters both directly and divided by mid-thigh circumference. "
            "The urine ratio uses two measured inputs. This gives eight fitted terms from nine readings. "
            "A person with a different waist will usually move along two curves at once.",
        )
    y = doc.note(
        y + 2,
        "Dots mark knots. The horizontal axis extends up to 0.75 standardized units beyond "
        "the outer knots, clipped to observed limits. Log axes show the original units. Fold counts "
        "show how often a term was selected at this budget in five development splits.",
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
    atlas(doc, s, "women")


def discussion(doc, s):
    y = doc.begin(
        "Discussion    /    Interpretation",
        "What does the score establish?",
        "On these data, the clearest evidence is for ranking groups of peers. The most important "
        "unanswered question is how the full equations perform when everyone takes every test.",
    )
    y = doc.heading(y, "The information available to the model matters")
    y = doc.para(
        y,
        "The common-population comparison answers how well a research system can rank "
        "people using a changing mix of observed and estimated readings. It can borrow information "
        "from tests that are absent from the equation. In the internal set, even the selected terms "
        "were entirely unmeasured in nine men and 29 women. We excluded people missing every "
        "candidate biomarker, so those records still had other tests.",
    )
    y = doc.para(
        y + 4,
        "The fully measured estimates answer a narrower question. People who completed "
        "periodontal examinations, fasting tests and spirometry can differ systematically from "
        "everyone else. Their numbers do not identify performance for a new population. Individual "
        "test quality, device variation and test–retest precision need separate evaluation.",
    )
    y = doc.heading(y + 12, "What a curve cannot tell us")
    y = doc.para(
        y,
        "A cross-sectional difference can reflect cohort, disease, treatment or selective "
        "survival. A measurement can predict death because of existing illness. A favorable-looking "
        "point on the fitted curve does not establish a target. Altering one measurement might also "
        "change other terms. For instance, changing body mass changes two ratios in the male equation.",
    )
    y = doc.para(
        y + 4,
        "The search favored routinely collected measurements. Our access rule depends on "
        "where someone lives. Visual decisions, reuse of historical evidence and the choice of age "
        "windows add selection uncertainty. The two sex categories follow the published survey fields. "
        "Small subgroups and people outside the reference population require additional studies.",
    )
    y = doc.heading(y + 12, "What would change the conclusion")
    y = doc.para(
        y,
        "Apply the frozen equations in a separate cohort with the specified measurements "
        "collected together. Compare them against the simpler panels and linear controls on identical "
        "people. Report missingness and loss of performance by age, site and protocol. A change "
        "motivated by these results requires another evaluation [2,16].",
    )
    y = doc.para(
        y + 4,
        "Multiplying every score by ten would leave every ordering unchanged. Concordance "
        "cannot attach a year to the score. After the mortality audit we defined an experimental "
        "scale in reference years (pp. 16–19). A change to that population can move the same score "
        "by several years. The difference cannot establish a change in lifespan or treatment benefit.",
    )
    y = doc.kicker(y + 11, "Transparency")
    y = doc.note(
        y,
        "Secondary analysis of public-use records under the data owners’ terms [17]. The "
        "GitHub byline denotes repository contributions, not individual attestation of medical claims. "
        "OpenAI Codex assisted with curation, programming, analysis and drafting. Funding and conflict "
        "declarations have not been supplied. This manuscript has not been peer reviewed.",
    )


SOURCES = [
    (
        "Liu Z et al. A new aging measure captures morbidity and mortality risk across diverse subpopulations "
        "from NHANES IV. PLOS Medicine, 2018.",
        "https://doi.org/10.1371/journal.pmed.1002718",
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
        "Mayr A, Schmid M. Boosting the concordance index for survival data. PLOS ONE, 2014.",
        "https://pubmed.ncbi.nlm.nih.gov/24400093/",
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
        "References    /    Reproducibility",
        "Sources and study materials",
        "Each reference links to its source. The tagged repository contains the complete study "
        "manifest, machine-readable equations and aggregate results.",
    )
    for index, (text, url) in enumerate(SOURCES, 1):
        doc.text(L, y, f"{index:02}", SB, 8.05, TEAL, url=url)
        for line in wrap(text, B - 26, T, 10.85):
            doc.text(L + 26, y, line, T, 10.85, INK, url=url)
            y += 12.7
        y += 5.1
    doc.line(L, y + 2, R, y + 2)
    y = doc.heading(y + 24, "Rebuild this release")
    y = doc.para(
        y,
        "Use Python 3.12 and the pinned dependencies. Run python -m lwc.reproduce to verify "
        "276 input files and rebuild the analyses in isolation. The source manifest checks download "
        "size and SHA-256. The scoring command itself uses the standard library alone.",
        size=11.3,
        lead=14.4,
    )
    for j, (label, fn) in enumerate(
        [
            ("Model specification", "docs/model.md"),
            ("Data and protocols", "docs/measurements.md"),
            ("Reproduction", "docs/reproduce.md"),
            ("Each measurement budget", "docs/performance.md"),
            ("Screening results", "results/screening.json"),
            ("Frozen parameters", "results/lock.json"),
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


def inventory_audit(doc, s):
    from .layout import LIGHT

    y = doc.begin(
        "Appendix    /    Measurement identity",
        "Which grip strength?",
        "The strongest hand and the sum of both hands can rank two people in opposite orders. "
        "A mistake in the original inventory gave us a way to test how much that mattered.",
    )
    y = doc.para(
        y,
        "The historical inventory yielded 7,654 entries from 7,593 starting rows. We recovered "
        "the recorded exclusions for the remaining 1,307 after locking the scores. For 523 the original "
        "search had left the numerical scale unconfirmed. This included the sum of hand maxima. "
        "NHANES explicitly reports it in kilograms. The archived exclusion was wrong.",
    )
    y = doc.heading(y + 12, "Same trials, two quantities")
    y = doc.para(
        y,
        "With maxima of 50 and 35 kg, a person scores 50 kg by the best hand and 85 kg by the sum. "
        "With 47 and 45 kg, another person scores 47 kg and 92 kg. The first person wins by the best hand. "
        "The second wins by the sum. We used the original best-hand formula throughout the main study.",
    )
    y = doc.kicker(y + 10, "Figure 5   /   Weighted median grip strength in development, kg")
    data = dataset("grip")
    for j, side in enumerate(SIDES):
        f = data["profiles"][side]
        start = f["both"]["start"]
        end = f["both"]["end"]
        left = L + j * 273
        x0 = left + 22
        right = left + 231
        color = SEX[side]
        scale = [25, 35, 45, 55] if j == 0 else [15, 22, 29, 36]
        doc.text(left, y + 3, side.title(), SB, 9.5, color)

        def xx(age, start=start, end=end, a=x0, b=right):
            return a + (b - a) * (age - start) / (end - start)

        def yy(m, limits=scale, top=y):
            return top + 16 + 70 * (limits[-1] - m) / (limits[-1] - limits[0])

        for m in scale:
            doc.line(x0, yy(m), right, yy(m), LIGHT)
            doc.text(x0 - 6, yy(m) + 2, str(m), S, 8, SLATE, "right")
        for k, divisor, stroke, style in [("best", 1, color, None), ("both", 2, SLATE, [4, 3])]:
            pts = [(xx(start + i), yy(v / divisor)) for i, v in enumerate(f[k]["values"])]
            doc.path(pts, stroke, 1.7, dash=style)
            m = max(f[k]["values"])
            doc.dot(xx(start + f[k]["values"].index(m)), yy(m / divisor), 2.5, stroke)
        for age in (20, 30, 40, 50, 60, 70, 79):
            doc.text(xx(age), y + 100, age, S, 7.8, SLATE, "center")
    y = doc.note(
        y + 118,
        "Age at examination in years. Solid lines show the strongest hand. Dashed lines show "
        "the two-hand sum divided by two for display. Dots indicate fitted maxima. Both protocols "
        "peaked in the 30–34 age bracket in each sex. The vertical scales differ.",
    )
    y = doc.kicker(y + 12, "Table 9   /   Paired comparison in the internal holdout, ages 30–79")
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
        y + 18,
        "We used the best effort marked maximal on each hand in the 2011–14 surveys, with the "
        "same people, age matching, weights and full follow-up for both scores. Both intervals cross "
        "zero and allow an advantage in either direction. Using the official sum, which includes "
        "some efforts marked questionable, gave the same C-indices to three decimal places.",
    )
    y = doc.para(
        y + 5,
        "This exploratory comparison addresses one omission. It does not establish that all other "
        "exclusions were correct. A revised discovery list needs a new evaluation.",
    )
    for j, (label, link) in enumerate(
        [
            ("Original decisions", doc.source("provenance/README.md")),
            ("All tested markers", doc.source("docs/eligibility.md")),
            (
                "NHANES protocol",
                "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm",
            ),
            ("Paired analysis", doc.source("results/grip.json")),
        ]
    ):
        doc.text(L + j * 133, y + 10, label, SB, 8.45, TEAL, url=link)


def parameters(doc, s, side):
    from .study import value

    d = s[side]
    f = d["formula"]
    male = side == "men"
    prefix = "f" if male else "g"
    y = doc.begin(
        "Appendix    /    Numerical specification",
        side.title() + "   /   Scoring equation",
        "Evaluate each numbered function on the indicated measurement, then add the results. "
        "Use the linked coefficients for full precision. This table is rounded for inspection.",
    )
    doc.box(L, y - 8, B, 41, SEA)
    seq = [(i + 1, term_name(t["metric"])) for i, t in enumerate(f["terms"])]
    doc.text(
        L + 13,
        y + 9,
        (
            "S  =  f1(SBP) + f2(waist) + f3(grip) + … + f15(weight-adjusted waist)"
            if male
            else "S  =  g1(waist) + g2(peak flow) + g3(fasting glucose) + … + g8(waist / thigh)"
        ),
        SB,
        10,
        TEAL,
    )
    doc.text(
        L + 13,
        y + 23,
        "Each row gives the spline on z = (transformed reading − center) / scale.",
        S,
        8.9,
        TEAL,
    )
    rows = []
    for (num, label), t in zip(seq, f["terms"], strict=True):
        label = {
            7: "SBP",
            53: "Grip",
            84: "Peak flow",
            85: "Fasting plasma glucose",
            87: "HbA1c",
            117: "Cystatin C",
            1801: "Attachment loss",
            118: "Urine ACR",
            7052: "Adjusted waist",
        }.get(t["metric"], label)
        center = value(t["center"], 6)
        scale = value(t["scale"], 6)
        knots = "  ".join(f"{v:.4f}".replace("-", "−") for v in t["knots"])
        rows.append([prefix + str(num), label, "ln" if t["log"] else "raw", center, scale, knots])
    y = doc.table(
        y + 42,
        ["Term", "Reading", "Use", "Center", "Scale", "Knot locations on z"],
        rows,
        [36, 119, 34, 64, 61, 206],
        right=[3, 4, 5],
        fs=8.4,
        hs=8.1,
        rh=13.5 if male else 17,
    )
    y = doc.note(
        y + 14,
        "ln denotes the natural logarithm. The units on the curve atlas are mandatory. "
        "Fit a natural cubic spline through these positions and the matching ordinates below.",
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
        rh=13.5 if male else 17,
    )
    y = doc.para(
        y + 18,
        "For z beyond a boundary b, add a × tanh(|z − b|) to the boundary value, using "
        "the left or right a as appropriate. Values outside the observed training range are refused. "
        "There is no additional intercept.",
        font=S,
        size=9.0,
        lead=12.2,
    )
    if not male:
        y = doc.heading(y + 12, "Measurement conventions for both formulas")
        y = doc.para(
            y,
            "Use urine albumin (mg/L) times 100 divided by urine creatinine (mg/dL). Use "
            "waist and thigh in cm, mass in kg and grip in kgf. Adjusted waist is waist divided by "
            "the square root of mass. Attachment loss averages valid mid-facial and mesiofacial "
            "measurements. Use baseline spirometry and the best valid single-hand force.",
        )
        y = doc.para(
            y + 4,
            "For regularity [14,15], compare valid wrist-classified sleep and wake minutes "
            "exactly 24 hours apart over seven noon-to-noon days. Require 4,320 or more matched "
            "minutes. Multiply the fraction in agreement by 200 and subtract 100.",
        )
    doc.text(
        L,
        y + 8,
        "Download full-precision equation and support limits",
        SB,
        8.6,
        SEX[side],
        url=doc.source(f"results/formula-primary-{side}.json"),
    )
    doc.text(
        R,
        y + 8,
        f"Example   S = {signed(d['demo']['score'], 7)}    →    {d['demo']['years']:.1f} years",
        S,
        8.6,
        SLATE,
        "right",
        url=doc.source(f"examples/{side}.json"),
    )


def parameters_men(doc, s):
    parameters(doc, s, "men")


def parameters_women(doc, s):
    parameters(doc, s, "women")


PAGES = [
    front,
    cohort,
    filters,
    estimand,
    ranking,
    missing,
    results,
    direct,
    sensitivity,
    supplementary,
    men,
    women,
    discussion,
    references,
    inventory_audit,
    reference_years,
    correction,
    recovery,
    boundary_checks,
    curve_comparison,
    shape_controls,
    parameters_men,
    parameters_women,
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
    doc = Document(pdf, info, len(PAGES) + len(authors))
    for page in PAGES:
        page(doc, study)
    for i, group in enumerate(authors, 1):
        contributors_page(doc, group, i, len(authors))
    doc.end()
    return pdf
