"""The manuscript is typeset directly from the locked study and audit arrays."""

from .charts import blood_pressure_plot, budget_plot, curve_tile, dot_axis, paired_plot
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
from .reference import boundary_checks, correction, recovery, reference_years
from .sources import country_results, source_map
from .steps import STEP_FOR
from .study import SIDES, dataset, fixed, interval, signed, term_name
from .text import abstract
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
    y = doc.abstract(doc.kicker(188, "Abstract"), abstract(s))
    doc.line(L, y + 7, R, y + 7)
    y = doc.kicker(y + 26, "Introduction")
    y = doc.para(
        y,
        "Enter the same nine blood test results into the clinical PhenoAge equation twice, first at "
        "age 40 and then at 60. PhenoAge rises by 17.8 years [1]. Even the simple gap between "
        "PhenoAge and chronological age changes. It falls by 2.2 years with no change in the blood.",
    )
    y = doc.para(
        y + 5,
        "Age belongs in an estimate of absolute mortality risk. A 60-year-old and a 40-year-old with "
        "identical results can face different risks. For tracking the measurements themselves, we wanted "
        "the same results to give the same reading at either age.",
    )
    y = doc.para(
        y + 5,
        "Why those nine tests? The authors chose them from 42 biomarkers available in one survey. "
        "Any test missing from that survey had no chance of being chosen. We approached biological "
        "age estimation as a biomarker discovery problem. We set out to inventory all the ways a human "
        "being can be measured before deciding which data to use.",
    )
    if y > 671:
        raise ValueError(f"Cover text leaves no room for navigation ({y:.1f})")
    doc.line(L, 674, R, 674)
    doc.jump(L, 695, "clock_comparison", "Published clocks")
    doc.jump((L + R) / 2, 695, "design", "Study design", "center")
    doc.jump(R, 695, "reference_years", "Conversion to years", "right")
    doc.text(L, 723, "Measurement inventory", SB, 8.6, TEAL, url=reader(doc.info))
    doc.text((L + R) / 2, 723, "Open calculator", SB, 8.6, TEAL, "center", url=CALCULATOR)
    doc.jump(R, 723, "men", "Fitted curves", "right")


def design(doc, s):
    y = doc.begin(
        "Introduction    /    Study design",
        "What counts as a useful measurement?",
        "The National Health and Nutrition Examination Survey (NHANES) measured grip strength "
        "in 2011–14 and thigh circumference in earlier waves. Choosing either period at the outset "
        "would decide between them before we saw a single death record.",
    )
    y = doc.heading(y, "Which tests get a chance")
    y = doc.para(
        y,
        "Consider two ways of widening the search. Bortz and colleagues began with 60 blood "
        "measurements from UK Biobank. Three lacked sufficient coverage and 25 passed selection. "
        "PCAge drew on 165 parameters in one NHANES wave, including questionnaire responses. "
        "Compressing them into 18 components still leaves the work of collecting the inputs.",
    )
    y = doc.para(
        y + 5,
        "We searched surveys, laboratory catalogues, clinical recommendations, fitness protocols and "
        "consumer devices. A timed chair test illustrates what the choice of data can change. A study "
        "in Chile reported how long younger adults took to stand five times. Costa Rica tracked who "
        "died after taking that test. The chair test could enter our search alongside blood tests "
        "from US and Japanese studies.",
    )
    y = doc.heading(y + 12, "What age contributes")
    y = doc.para(
        y,
        "Horvath needed birthdays to learn which methylation patterns to expect at each age. "
        "He did not need the next person’s birthday to calculate their age estimate. GrimAge uses "
        "the birthday in the final equation alongside methylation markers. We kept age available "
        "for designing the study and interpreting the results, and left it out of personal scoring.",
    )
    y = doc.heading(y + 12, "What we can learn from one visit")
    y = doc.para(
        y,
        "DunedinPACE used repeated examinations over 20 years to estimate how quickly people changed. "
        "We used a single examination and subsequent survival. That lets us ask which "
        "measurements predict earlier death. It cannot tell us how fast a particular person is aging.",
    )
    y = doc.para(
        y + 5,
        "A measurement could distinguish a 70-year-old from a 30-year-old and do no better than chance "
        "among 50-year-olds. Removing the birthday from the formula still lets the measurement earn "
        "credit for that age difference. We therefore compared only people of the same sex, examined "
        "at the same age in the same survey wave.",
    )
    y = doc.heading(y + 12, "How many tests to ask for")
    y = doc.para(
        y,
        "Suppose the full set correctly ranks 70% of comparable pairs. Chance gets 50% right. Retaining "
        "95% of the 20 percentage points gained over chance means getting 69% right. We used that "
        "rule in development to choose the smallest set of readings for each sex.",
    )
    y = doc.para(
        y + 5,
        "We tested the selected measurements on people left out of fitting. We then used the "
        "distribution of scores at each age in a US reference population to express results in years.",
    )
    y = doc.note(
        y + 6,
        "We revised the study after seeing results from the test samples. The comparisons remain "
        "exploratory. We still need a test in a new population.",
    )
    doc.jump(L, y + 7, "discovery", "Measurement inventory")
    doc.jump(R, y + 7, "direct", "Complete records", "right")


def discovery(doc, s):
    source = s.catalogues
    y = doc.begin(
        "Methods    /    Discovery",
        "How many ways can we measure a person?",
        "A laboratory lists tests, a survey lists variables and a genetics catalogue lists positions "
        "in the genome. Adding their row counts would tell us very little.",
    )
    y = doc.para(
        y,
        "We started with 8,900 entries [7]. To look for omissions, we compared their names with "
        "four public catalogues, ignoring case, punctuation, accents and spacing. We then read "
        "protocols and checked selected gaps within and beyond these catalogues.",
    )
    y = doc.table_title(y + 12, "First pass through external catalogues")
    names = [
        ("NHANES", "NHANES examinations and labs"),
        ("UK Biobank", "UK Biobank numerical fields"),
        ("PhenX", "PhenX protocols"),
        ("MedlinePlus", "MedlinePlus laboratory tests"),
    ]
    rows = [
        [title, *[f"{source['comparisons'][key][col]:,}" for col in ("rows", "labels", "matches")]]
        for key, title in names
    ]
    y = doc.table(
        y - 4,
        ["Source", "Records", "Distinct labels", "Names in inventory"],
        rows,
        [209, 75, 101, 135],
        right=[1, 2, 3],
        rh=20,
        fs=9.35,
        hs=8.35,
    )
    y = doc.note(
        y + 14,
        "A protocol can describe several measurements. An abbreviation can hide a match. We used "
        "these comparisons to find leads. We did not review every unmatched name.",
    )
    y = doc.heading(y + 11, "What we missed")
    y = doc.para(
        y,
        "Our list already included odor identification. Recognizing the smell of coffee is a "
        "different test from detecting the weakest concentration at which any smell is perceptible. "
        "Both appear in the same source. The second test was missing from our list.",
    )
    y = doc.para(
        y + 5,
        f"The catalogue search added {s.catalogue_additions} candidates. Later steps supplied another "
        f"{s.screen['backfilled'] + s.screen['later_candidates']} names. Of these, {s.screen['later_candidates']} needed separate screening. "
        "The rest point to definitions, recommendations or protocols we already used.",
    )
    y = doc.heading(y + 11, "What one row represents")
    y = doc.para(
        y,
        f"The {s.screen['inventory_rows']:,} rows comprise {s.screen['raw']:,} individual entries and "
        f"{s.screen['family_rows']} families. The list includes broad terms and their specific readings. "
        "For example, heart rate variability appears alongside six ways of measuring it. "
        "We count each distinct reading once when screening.",
    )
    y = doc.para(
        y + 5,
        f"Two families alone represent roughly {s.dna_scale} possible readings. "
        f"dbSNP lists {s.variant_ids:,} variant identifiers. A human reference genome has about "
        f"{s.cpg_sites / 1e6:.1f} million CpG sites where methylation can be measured. "
        "The catalogue also includes acquired variants. Our exclusion for fixed traits applies only "
        "to inherited variants.",
    )
    y = doc.note(
        y + 7,
        "Other families overlap or count different things. We report their sizes separately. A family row "
        "adds no entries to the individual screening totals on the next page.",
    )
    doc.text(
        L,
        y + 10,
        "Names we added later",
        SB,
        8.7,
        TEAL,
        url=reader(doc.info, "inventory/backfilled"),
    )
    doc.text(
        L + B / 2,
        y + 10,
        "Browse families",
        SB,
        8.7,
        TEAL,
        "center",
        url=reader(doc.info, "inventory/families"),
    )
    doc.text(
        R,
        y + 10,
        "Catalogues and counts",
        SB,
        8.7,
        TEAL,
        "right",
        url=doc.source("docs/coverage.md"),
    )


def cohort(doc, s):
    y = doc.begin(
        "Methods    /    Study population",
        "Age-matched survival pairs",
        "Matching on age prevents a measurement from earning credit simply because it distinguishes "
        "older adults from younger adults [1,2].",
    )
    y = doc.heading(y, "Comparable follow-up times")
    y = doc.para(
        y,
        "Three women enter a survey at 50. One dies four years later. A second is alive at six years. "
        "Follow-up ends for the third at two years. Only the first two form a comparable pair. "
        "We lack information on the third woman’s survival at year four.",
    )
    y = doc.para(
        y + 5,
        "The pair earns one point if the woman who died first scored higher, half a point if the scores "
        "tie, and zero otherwise. A C-index of 0.70 means 70% concordance across weighted pairs. "
        "It gives no estimate of a person’s probability of death.",
    )
    y = doc.heading(y + 11, "Examinations and follow-up")
    y = doc.para(
        y,
        f"At ages 20–79 we linked {s.linked:,} adults to follow-up in the US, Costa Rica and Japan "
        f"({s.deaths:,} deaths) before test-specific exclusions. We followed each from examination "
        "to death from any cause or last observation, even after the age window for that test ended. "
        "Some US times were altered for privacy [3–6].",
    )
    y = doc.table_title(y + 12, "Participants and comparable pairs in the joint analysis")
    rows = []
    for side in SIDES:
        d = s[side]
        for label, h in (
            ("Development", d["path"]["train"]),
            ("Internal test", d["audit"]["all"]),
            ("Later surveys", d["later"]["all"]),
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
        ["Sex", "Sample", "People", "Deaths", "Pairs", "Median years"],
        rows,
        [67, 116, 78, 74, 83, 102],
        right=[2, 3, 4, 5],
        rh=18.5,
        emphasis=[1, 4],
    )
    y = doc.note(
        y + 14,
        "Median years refers to observed follow-up. Each pair matches on sex, survey and age in completed years. "
        "A person can contribute to several pairs. We excluded tied follow-up times.",
    )
    y = doc.heading(y + 12, "Development and test samples")
    y = doc.para(
        y,
        f"In each of {s.survey_count} samples, a fixed split of participant identifiers reserved about 30% for "
        "the internal test. The remainder supplied the screening, tuning and fitting data. We reserved "
        "two later US surveys (2015–18) for a separate check with shorter follow-up.",
    )
    doc.para(
        y + 5,
        "We revised the study after seeing results on earlier versions of these test sets. The new "
        "comparisons remain exploratory. In particular, no country was held out of training.",
    )


def filters(doc, s):
    y = doc.begin(
        "Methods    /    Candidate selection",
        "Access to the exact measurement",
        "An earlier edition used mean gum attachment loss in both equations. Computing it takes site-by-site "
        "periodontal measurements that a routine dental appointment may never provide.",
    )
    y = doc.para(
        y,
        f"We reviewed each of the {s.screen['rounds'][4]:,} candidates at the access step. A person must be able to get the "
        "numerical result at home, in a gym, at an ordinary clinic or from a routine laboratory, "
        "or calculate it from such results. A device or appointment that returns a related score is insufficient.",
    )
    names = [
        "Individual inventory entries",
        "Distinct quantitative measurements without ratings",
        f"Recognition in {s.screen['documents']} sources, directly or by proxy",
        "No chronological age in the calculation",
        "Physical state or measured capacity, excluding behavior",
        "Practical access to the exact result",
        "Dedicated systematic review or meta-analysis",
        "Practically modifiable in adulthood",
        "Age data and mortality linkage",
        "Consistent adult age trend",
        "Defensible direction of deterioration",
        "Mortality ranking after multiple testing",
    ]
    rows = []
    for j, title in enumerate(names):
        if j <= 7:
            a, b, c = "—", "—", s.screen["rounds"][j]
        else:
            v = s.phases["summary"][f"r{j}"] if j < 11 else s.screening["summary"]
            a, b, c = v["men"], v["women"], v["either"]
        rows.append(
            [STEP_FOR[j] if STEP_FOR.get(j - 1) != STEP_FOR[j] else "", title, a, b, f"{c:,}"]
        )
    y = doc.table_title(y + 12, "How the inventory narrowed at each step")
    y = doc.table(
        y - 5,
        ["Step", "Criterion", "Men", "Women", "Total"],
        rows,
        [39, 320, 48, 57, 56],
        right=[2, 3, 4],
        fs=9,
        hs=8.2,
        rh=18.7,
        emphasis=[5, 11],
    )
    y = doc.note(
        y + 13,
        f"Steps 1–4 use one inventory [7]. In Step 5 we assessed men and women separately. "
        f"The total counts each measurement once. {s.screening['summary']['both']} passed in both groups.",
    )
    y = doc.heading(y + 10, "Revised access decisions")
    y = doc.para(
        y,
        f"We removed {s.access['removed']} of the {s.access['prior']} earlier passes, including the sleep regularity index [14,15]. "
        "A nightly summary lacks the minute-by-minute observations needed to calculate it. "
        f"We restored {s.access['restored']} earlier exclusions. Of {s.access['new']} candidates new to this check, "
        f"{s.access['new_pass']} passed, including combined grip strength.",
    )
    y = doc.para(
        y + 4,
        "We allowed basic spirometry, grip strength, leg press and cystatin C. We excluded direct "
        "gas-exchange tests, DXA scans and cardiac troponin T. Access varies by location. A home "
        "instrument may disagree with a survey device.",
    )
    y = doc.note(
        y + 6,
        "The review criterion allows a dedicated pooled analysis within a broader review. Failure to "
        "locate such a review or suitable survival data can exclude a useful test. Leg press lacked linked data.",
    )
    doc.text(
        L, y + 6, "Individual decisions and sources", SB, 8.55, TEAL, url=reader(doc.info, "r5")
    )
    doc.text(R, y + 6, "Explore the inventory", SB, 8.55, TEAL, "right", url=reader(doc.info))


def estimand(doc, s):
    y = doc.begin(
        "Methods    /    Age and direction",
        "Systolic and diastolic pressure",
        "Both readings come from the same cuff. Only one had a sustained trend that gave us a direction to test against survival.",
    )
    y = doc.para(
        y,
        "We looked for a sustained rise or fall after any early development. "
        "If a trend reversed late in life, we asked whether it persisted among people known to live at least "
        "another 15 years. A persistent reversal left us without a single direction for the mortality test.",
    )
    profiles = {(r["sex"], r["metric"]): r for r in dataset("profiles") if r["metric"] in (7, 8)}
    y = doc.figure(y + 12, "Typical pressure at different ages in the development sample")
    for i, side in enumerate(SIDES):
        left = L + i * 86
        doc.line(left, y - 3, left + 20, y - 3, SEX[side], 1.7, [4, 2] if i else None)
        doc.text(left + 26, y, side.title(), SB, 8.4, SEX[side])
    doc.text(
        R, y, "Survey-adjusted medians   /   different vertical scales", S, 8.25, SLATE, "right"
    )
    y = blood_pressure_plot(doc, profiles, y + 22)

    def peak(sex, group):
        p = profiles[sex, 8][group]
        return p["start"] + p["values"].index(max(p["values"]))

    y = doc.para(
        y,
        f"Systolic pressure generally rose across adulthood. Diastolic pressure turned down near "
        f"{peak(1, 'reference')} in men and {peak(2, 'reference')} in women. In the earlier surveys, "
        f"the curves restricted to 15-year survivors still peaked around {peak(1, 'survivors')} and "
        f"{peak(2, 'survivors')}. We therefore excluded diastolic pressure before testing its mortality ranking.",
    )
    y = doc.note(
        y + 4,
        "We fitted median splines with survey intercepts and inspected them visually. For each test and sex, "
        "we scaled weights to average one within each survey. Each line compares different people at "
        "different ages. Restricting the sample to survivors cannot establish why a curve turns.",
    )
    y = doc.heading(y + 12, "Direction of the association")
    y = doc.para(
        y,
        "We checked the interpretation of the trend separately. C-peptide rose through midlife, "
        "but a lower level can reflect either lower insulin demand or reduced insulin production. "
        "That ambiguity excluded it. Higher systolic pressure passed to the next step.",
    )
    y = doc.heading(y + 11, "Single-measurement survival tests")
    y = doc.para(
        y,
        "We fixed the direction before testing. Systolic pressure alone ranked "
        f"{percent(s.single[1, 7]['c'])} of comparable male pairs and {percent(s.single[2, 7]['c'])} of female pairs correctly. "
        "For each sex, we required C above 0.50 and a two-sided P value at most 0.05 after "
        "Benjamini–Hochberg correction across the measurements tested [9].",
    )
    doc.note(
        y + 6,
        "We restricted age at measurement to the reviewed phase for these individual tests. Follow-up continued "
        "beyond any age cutoff. Joint models used ages 20–79 throughout. See the individual results for each window.",
    )


def ranking(doc, s):
    y = doc.begin(
        "Methods    /    Estimation",
        "Fitting the mortality score",
        "A 10 cm difference in waist circumference can matter more at 110 cm than at 80 cm. "
        "We fitted a curve for each term and added their contributions to form a score.",
    )
    y = doc.heading(y, "Readings and terms")
    y = doc.para(
        y,
        "Waist circumference can enter on its own and in a waist-to-thigh ratio. "
        "That gives two fitted curves but still requires only one waist reading. Conversely, "
        "a single urine albumin-to-creatinine ratio needs two measured concentrations.",
    )
    m, w = (s[side]["path"]["panels"]["full"] for side in SIDES)
    y = doc.para(
        y + 5,
        "All finalists entered the search directly or through a retained representation. "
        f"we could fit {len(m['ids'])} terms in men and {len(w['ids'])} in women. Collecting every "
        f"ingredient would require {len(m['fields'])} and {len(w['fields'])} distinct readings respectively. "
        "We used these large models as benchmarks for choosing smaller panels.",
    )
    y = doc.heading(y + 12, "Curves and fitting criterion")
    y = doc.para(
        y,
        "For each measurement we placed knots near its 5th, 25th, 50th, 75th and 95th "
        "weighted percentiles, combining nearly coincident knots. A natural cubic spline connects them "
        "on the raw or log scale. We set the contribution to zero near the middle knot. Outside the "
        "outer knots we limited the change and stopped rewarding further extremes.",
    )
    y = doc.para(
        y + 5,
        "For a pair in which person i died first, a larger score for i reduces the fitting penalty. "
        "That lets us learn from the size and direction of a mistake, even when two candidate "
        "equations rank the same number of pairs correctly [11].",
    )
    doc.box(L, y - 2, B, 38, SEA)
    doc.text((L + R) / 2, y + 21, "Pair loss   =   log(1 + exp(Sⱼ − Sᵢ))", SB, 11, TEAL, "center")
    y = doc.para(
        y + 55,
        "We minimized the weighted average loss plus penalties for large effects, sharp bends "
        "and uncertain estimates of missing terms. Each pair’s weight is the product of its members’ "
        "survey weights, normalized within each wave. This approximates joint sampling weights. "
        "We used subsample weights where applicable for individual tests and exam weights for panels [8].",
    )
    y = doc.heading(y + 12, "Adjustment for correlated measurements")
    y = doc.para(
        y,
        "We removed survey and age trends from measured training values to identify related tests. "
        "We grouped tests when every absolute correlation within a group reached 0.707. Multiple "
        "factor analysis scaled groups by their leading eigenvalues [10]. We kept all axes, "
        "penalizing low-variance directions more heavily. This limits the influence of near-duplicates.",
    )
    doc.note(
        y + 6,
        "Only training used age to form groups. The personal equation takes the original measurements. "
        "The methods appendix and model specification give the curve checks and numerical penalties.",
    )


def missing(doc, s):
    y = doc.begin(
        "Methods    /    Missing measurements",
        "Reconstructing missing measurements",
        "Grip strength and cystatin C came from different surveys. A third measurement shared by both "
        "surveys can help estimate their relationship, but the missing correlation is still an assumption.",
    )
    links = []
    for side in SIDES:
        r = s[side]["factors"]
        n = len(r["ids"])
        links.append(f"{r['n_unknown']} of {n * (n - 1) // 2}")
    y = doc.para(
        y,
        f"We lacked a direct estimate for {links[0]} correlations in men and {links[1]} in women. "
        "We estimated these from correlations with shared measurements, then adjusted the matrix "
        "so it described a possible joint distribution [12]. We used no deaths or follow-up times. "
        "To check this method, we hid correlations we actually knew.",
    )
    y = doc.table_title(y + 11, "Average error when reconstructing a known correlation")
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
        ["Sex", "Hidden entries", "Pairs", "Guess zero", "Projection", "Shared tests"],
        rows,
        [63, 121, 61, 80, 85, 110],
        right=[2, 3, 4, 5],
        rh=18.5,
    )
    y = doc.note(
        y + 14,
        "Lower is better. Projection adjusts the matrix after starting from zero. Shared tests supply an "
        "initial estimate before projection. Hiding a group removes all links between two families of tests. "
        "These checks cannot establish the error for a pair that was never measured.",
    )
    y = doc.heading(y + 10, "Measured and estimated inputs on the same people")
    y = doc.para(
        y,
        "We hid one real result at a time in the internal test sample, along with its derivatives and close "
        "substitutes. We ranked the same people twice, once by the result and once by its estimate. "
        "The correlation r measures how well we recovered the value. C measures how well we ranked deaths.",
    )
    y = doc.figure(y + 10, "Single-test rankings before and after hiding a result")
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
        f"For men’s systolic pressure, r was {q['corr']:.2f}. Measured pressure gave C = {c['small']['c']:.3f}, "
        f"while its estimate gave {c['hidden']['c']:.3f}. Other tests can carry mortality information of "
        "their own. An estimated score can give a misleading impression of what measuring a test adds [13].",
    )


def budget(doc, s):
    y = doc.begin(
        "Results    /    Panel size",
        "Selecting the smallest panel",
        "We chose a practical stopping rule. Keep the first panel size to recover 95% of the full "
        "panel’s improvement over chance in development.",
    )
    y = doc.para(
        y,
        "Suppose the full panel scores 0.70. It gains 0.20 over chance, so a smaller panel needs "
        "0.50 + 0.95 × 0.20 = 0.69. We tried a series of limits on the number of readings. "
        "Each panel could replace earlier tests as well as add new ones.",
    )
    y = doc.para(
        y + 5,
        "In five rounds we fitted models on four fifths of the development sample and tested them on "
        "the remaining fifth. The dot marks the first limit where the average C-index reached the target. "
        "Internal test performance did not determine the limit.",
    )
    y = doc.figure(y + 13, "Pairs ranked correctly (C) as the number of allowed readings increases")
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
        "Within each test sample every point uses the same people and pairs, estimating missing terms. "
        "Lines join separately fitted panels with a common smoothing rule. The selection used the solid curves. A larger allowance can yield a lower C on new people.",
    )
    y = doc.heading(y + 10, "Where the search stopped")
    for side in SIDES:
        path = s[side]["path"]
        k = path["chosen_budget"]
        y = doc.para(
            y,
            f"{side.title()} reached the target at {k} readings. Development C was {path['oof']:.4f}, "
            f"against {path['full_oof']:.4f} for the full panel ({percent((path['oof'] - 0.5) / (path['full_oof'] - 0.5))} of the gain).",
        )
    y = doc.para(
        y + 5,
        "We then refitted the chosen panels and allowed each curve its own degree of smoothing. "
        "The search used a shortlist and local replacements, "
        "so a smaller panel may still perform as well.",
    )
    doc.note(
        y + 5,
        "The same development screen and tuning process informed all five folds. "
        "These estimates are for selection and can be optimistic.",
    )


def results(doc, s):
    y = doc.begin(
        "Results    /    Internal test",
        "Performance in the internal test",
        f"Both panels reached the target in development. In the internal test they kept "
        f"{percent(s['men']['audit']['all']['retained']['fraction'])} of the full panel’s gain in men and "
        f"{percent(s['women']['audit']['all']['retained']['fraction'])} in women. Both intervals include 95%.",
    )
    y = doc.para(
        y,
        "The linear models use the same selected measurements. One uses the original values. "
        "The other applies the same transformations as the curved model before fitting straight lines.",
    )
    y = doc.table_title(y + 12, "Same people and pairs, with missing terms estimated")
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
        "The smaller equations lost about half to seven tenths of a percentage point of concordance relative "
        "to the full models. The intervals include zero. Neither the full models nor the smaller ones "
        "showed a clear advantage for curves over straight lines.",
    )
    doc.note(
        y + 6,
        "Estimates can carry information from tests outside the equation. In a new person the "
        "calculator has only the listed readings. How much of that situation could we test?",
    )


def direct(doc, s):
    y = doc.begin(
        "Results    /    Direct evidence",
        "Performance on complete records",
        f"The internal test included {s['men']['audit']['measured']['n']:,} men who could use the calculator "
        f"with their own readings. No woman had all {s.n_inputs('women')} inputs measured together.",
    )
    y = doc.para(
        y,
        "Only NHANES I measured sedimentation rate. It lacked most of the women’s other tests. "
        "Neither later US survey measured spirometry, which both equations require.",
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
        "Inputs are distinct readings. Terms are the quantities in the formula. A single absent reading "
        "can leave several terms to estimate. Complete means every required reading was recorded.",
    )
    y = doc.heading(y + 12, "Panels with measured inputs")
    y = doc.para(
        y,
        "We also examined the first panels to preserve 90% in development and a model trained only on "
        "common tests with complete data. Each row below requires its own inputs. Samples differ.",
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
        "The smaller men’s panel uses peak flow, red cell distribution width, serum albumin and the two urine "
        "readings. The smaller women’s panel omits sedimentation rate and refits the other terms.",
    )
    n = len(s["women"]["reference"]["recovery"]["women"]["fields"])
    y = doc.heading(y + 9, f"A direct check of {n} of {s.n_inputs('women')} readings")
    v = s.participation["women"]["direct"]["results"]
    delta = v["deltas"]["reconstructed-observed_sum"]
    y = doc.para(
        y,
        f"In {v['n']:,} women we could also keep the published coefficients and simply omit the "
        f"sedimentation term. The remaining terms gave C = {interval(v['estimates']['observed_sum'])}. "
        f"Estimating the missing term changed C by {interval(delta, 'diff', 4)} on the same {v['pairs']:,} pairs.",
    )
    m = s["men"]["audit"]["masked"][-1]["result"]
    doc.note(
        y + 6,
        f"In complete male records, hiding every selected test and estimating them from other readings "
        f"gave C = {m['estimates']['hidden']['c']:.3f}. Measured minus estimated C was "
        f"{interval(m['deltas']['hidden'], 'diff')} (95% CI). No equivalent check was possible in women.",
    )


def access_comparison(doc, s):
    y = doc.begin(
        "Further results    /    Accessibility",
        "Comparison with the earlier clock",
        "The previous analysis let nine US samples determine which tests could enter the joint fit. "
        "One finalist had no way in. We removed the restriction and repeated the analysis.",
    )
    y = doc.para(
        y,
        f"The men’s equation needs {s.n_inputs('men')} readings. Two tape measurements gave way to C-reactive "
        f"protein and one-second volume. The women’s equation changed from nine to {s.n_inputs('women')} inputs. "
        "To compare versions, we kept only participants and pairs that both could score.",
    )
    y = doc.table_title(y + 12, "Earlier and current equations, with missing terms estimated")

    def row(side, sample, r):
        return [
            side.title(),
            sample,
            f"{r['n']:,}",
            f"{r['pairs']:,}",
            *[fixed(r["estimates"][key]["c"], 4) for key in ("prior", "current")],
            interval(r["deltas"]["current-prior"], "diff", 4),
        ]

    rows = [
        row(side, label, s.comparison[side][split]["all"])
        for side in SIDES
        for split, label in [("audit", "Internal"), ("later", "Later")]
    ]
    widths = [55, 58, 57, 61, 58, 57, 174]
    headers = ["Sex", "Test", "People", "Pairs", "Earlier C", "New C", "Change (95% CI)"]
    y = doc.table(
        y - 4, headers, rows, widths, right=[2, 3, 4, 5, 6], rh=21, fs=8.5, hs=8.2, emphasis=[0, 2]
    )
    y = doc.note(
        y + 15,
        f"The earlier study is archived at {s.comparison['prior']}. Each version used its own "
        "frozen training estimates. Positive differences favor the current version. People who "
        "could be scored in only one version do not enter the comparison.",
    )
    y = doc.para(
        y + 10,
        "Both point estimates rose in the internal test and fell in the later US surveys. "
        "All four intervals include zero. Comparing the overall figures in different editions would "
        "also reflect a change in which people were tested.",
    )
    y = doc.heading(y + 15, "When both equations can use real measurements")
    w = s.comparison["men"]["audit"]["both_measured"]
    y = doc.para(
        y,
        f"Of the men with every current input, {w['n']:,} also had everything for the old equation. "
        "We can compare the two scores here without any estimates.",
    )
    y = doc.table_title(y + 11, "Both equations measured in full")
    y = doc.table(
        y - 4,
        headers,
        [row("men", "Internal", w)],
        widths,
        right=[2, 3, 4, 5, 6],
        rh=22,
        fs=8.5,
        hs=8.2,
    )
    y = doc.note(
        y + 15,
        f"There were {w['deaths']:,} deaths in this common sample. No woman and no later-period "
        "participant had all readings required by both versions.",
    )
    y = doc.heading(y + 14, "What this comparison can establish")
    y = doc.para(
        y,
        "We changed the participants, rechecked which measurements passed each screen and refitted "
        "the equations. We therefore cannot attribute a difference to any one cohort or biomarker.",
    )
    y = doc.para(
        y + 6,
        "We already knew how the earlier equations performed on these people. Testing the "
        "new equations on the same records makes a fairer comparison between versions, but the results "
        "still need checking in an independent population.",
    )
    doc.text(
        L,
        y + 11,
        "Source records and changes since the earlier study",
        SB,
        8.75,
        TEAL,
        url=doc.source("docs/cohorts.md"),
    )


def sensitivity(doc, s):
    y = doc.begin(
        "Results    /    Sensitivity",
        "Sensitivity to sampling and follow-up",
        "The age mix, the weights and the information available to fill in missing tests can all "
        "change the reported concordance. Only comparisons on identical participants are paired.",
    )
    y = doc.table_title(y, "Selected panels under different evaluation conditions")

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
        "Tests excluded by the initial screen",
        "A failed single-marker test can hide a useful measurement. We evaluated that possibility "
        "after the scores were frozen. No result on this page changed the selection.",
    )
    shapes = s.supplement["shapes"]
    totals = [sum(v["sex"] == sex for v in shapes) for sex in (1, 2)]
    y = doc.para(
        y,
        f"We went back to the {totals[0]} measurements tested in men and {totals[1]} in women. "
        "For each we fitted a curve in the development sample and compared it with the original "
        "ranking on the same people in the internal test. We adjusted for multiple tests separately "
        "by sex and by question. Does the curve beat chance? Does it beat the simpler ranking?",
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
        emphasis=[2],
    )
    y = doc.note(
        y + 14,
        "Rank C uses the direction specified before testing. Curve C allows a reversal. "
        "The adjusted P value tests curve C against 0.50. The three rows cover different samples.",
    )
    record = s.single[2, 7074]
    grip = recs[2, 7074]
    delta = grip["gain"]
    gains = sum(v["gain"]["q"] <= 0.05 for v in shapes)
    y = doc.heading(y + 12, "The sum of both hands narrowly missed in women")
    y = doc.para(
        y,
        f"In development, combined grip scored C = {fixed(record['c'])} with adjusted P = {record['q']:.4f}. "
        f"In {grip['n']:,} women set aside for testing, even the simple ranking reached "
        f"{fixed(grip['directional']['c'])}. Fitting a curve gave {interval(grip['nonlinear'])} "
        f"and a paired difference of {signed(delta['diff'])} (95% CI {signed(delta['lo'])} to {signed(delta['hi'])}). "
        f"Across {len(shapes)} paired comparisons, {gains or 'none'} showed a clear improvement after adjustment. "
        "The screen may have missed a useful predictor. We have little evidence that the shape of the curve explains why.",
    )
    y = doc.heading(y + 12, "What can we check alongside sedimentation rate?")
    y = doc.para(
        y,
        "NHANES I [6] measured serum albumin and systolic pressure alongside erythrocyte sedimentation "
        "rate. We excluded imputed albumin. These are the only other tests in the women’s joint "
        "search with any direct overlap. The comparison below uses identical pairs for all three.",
    )
    rows = []
    y = doc.table_title(y + 11, "Individual C in the same participants from the earlier survey")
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
        "These comparisons use a smaller historical sample. They cannot establish what sedimentation "
        "would add to either selected panel.",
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
    cols = 2 if male else 3
    rows = (len(form["terms"]) + cols - 1) // cols
    gap = 19
    w = (B - gap * (cols - 1)) / cols
    h = 145 if male else 116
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
    y = doc.para(
        y,
        f"The {len(form['fields'])} measurements supply {len(form['terms'])} terms. The urine ratio uses two readings. "
        + (
            "Both lung readings come from spirometry."
            if male
            else "Changing waist size moves the score along two curves at once, waist and waist divided by thigh."
        ),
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
        "Limits of the evidence",
        "The two strongest limits are incomplete measurement and repeated use of the same test samples. "
        "The study estimates differences between people. It cannot establish whether improving a score "
        "changes an individual’s survival.",
    )
    y = doc.heading(y, "Information used to estimate missing readings")
    counts = [s[side]["audit"]["coverage"]["small"]["unmeasured"] for side in SIDES]
    y = doc.para(
        y,
        f"For {counts[0]} men and {counts[1]} women in the internal test, we had none of the terms "
        "in the selected equation. Every contribution to their scores came from other measurements. "
        "Including them kept comparisons on the same people, but that information is unavailable "
        "to someone using the calculator.",
    )
    y = doc.para(
        y + 5,
        "The men with every reading came from a narrower set of surveys. We could not test "
        "the women’s full equation without estimation. A larger sample with the same missing "
        "tests would still leave that question unanswered.",
    )
    y = doc.heading(y + 12, "A screening decision that depends on survey weights")
    y = doc.para(
        y,
        "The laboratory frailty index counts how many of 17 test results fall outside fixed ranges. "
        "In the previous analysis its fitted median rose between ages 20 and 79. When we rescaled "
        "the survey weights, the same participants gave a flat fitted median in both sexes. The index "
        "then failed the age screen despite predicting mortality in the earlier analysis. Small shifts "
        "in weight matter when many people share a measurement value.",
    )
    y = doc.heading(y + 12, "Changes between visits")
    y = doc.para(
        y,
        "A smaller waist could follow exercise or serious illness. Changing that one reading also "
        "changes the waist-to-thigh ratio. Looking at the waist curve alone misses the second effect. "
        "And neither curve can tell us what caused the change.",
    )
    y = doc.para(
        y + 5,
        "A change in the reference population can shift every person’s displayed age while leaving "
        "every survival ranking intact. Three years on this scale cannot be interpreted as three "
        "years gained or lost.",
    )
    y = doc.heading(y + 12, "Independent validation")
    y = doc.para(
        y,
        "A useful next test would collect every reading in a new cohort and apply the published "
        "equations unchanged. The smaller alternatives could be tested on the same people. "
        "Repeated examinations would show how much the reading varies before any intervention [2,16].",
    )
    y = doc.para(
        y + 5,
        "The search favors tests that surveys routinely collect. The two sex categories come from "
        "the surveys. Access varies by location, and home equipment can differ from survey instruments. "
        "Screening choices and repeated analysis of these samples add uncertainty beyond our intervals.",
    )
    y = doc.kicker(y + 10, "Transparency")
    y = doc.note(
        y,
        "We used public survey data under the data owners’ terms [17]. The byline reflects GitHub "
        "contributions. OpenAI Codex assisted with curation, programming, analysis and drafting. "
        "Funding and conflict declarations have not been supplied. This preprint has not been peer reviewed.",
    )
    doc.jump(L, y + 10, "access_comparison", "Compare versions")
    doc.jump(L + B / 2, y + 10, "curve_comparison", "Read a curve", "center")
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
        f"{s.source_count:,} input files and rebuild the analyses in isolation. The source manifest checks download "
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
        "One hand and two hands",
        "The strongest hand and the sum of both hands can rank two people in opposite orders. "
        "We compared both definitions in the same participants.",
    )
    y = doc.para(
        y,
        "The original search excluded a combined grip score because it could not confirm the units. "
        "NHANES explicitly reports the sum in kilograms of force. We restored that entry and ran "
        "it through every screen alongside the strongest single hand.",
    )
    y = doc.heading(y + 12, "Same trials, two quantities")
    y = doc.para(
        y,
        "With maxima of 50 and 35 kg, a person scores 50 kg by the best hand and 85 kg by the sum. "
        "With 47 and 45 kg, another person scores 47 kg and 92 kg. The first person wins by the best hand. "
        "The second has the larger sum.",
    )
    y = doc.figure(y + 10, "Median grip strength by survey age, in kg of force")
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
        y + 18,
        "We used the best effort marked maximal on each hand in the 2011–14 surveys, with the "
        "same people, age matching, weights and full follow-up for both scores. Both intervals cross "
        "zero and allow an advantage in either direction. Using the official sum, which includes "
        "some efforts marked questionable, gave the same C-indices to three decimal places.",
    )
    y = doc.para(
        y + 5,
        "Both passed the men’s screen. In women only best grip passed, with help from Costa Rica. "
        "The earlier study had already examined this comparison as a secondary analysis, so the "
        "results here do not provide independent confirmation.",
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
        f"S  =  {prefix}1({seq[0][1]}) + {prefix}2({seq[1][1]}) + … + {prefix}{len(seq)}({seq[-1][1]})",
        SB,
        10,
        TEAL,
    )
    doc.text(
        L + 13,
        y + 23,
        f"Use z = (transformed reading − center) / scale. Convert S to years on p. {doc.sections['reference_years']}.",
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
        rh=19 if male else 12.35,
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
        rh=19 if male else 12.35,
    )
    y = doc.para(
        y + 18,
        "For z beyond a boundary b, add a × tanh(|z − b|) to the boundary value, using "
        "the left or right a. This bounded rule also applies beyond the training range, where accuracy is unknown. "
        "There is no additional intercept.",
        font=S,
        size=9.0,
        lead=12.2,
    )
    y = doc.heading(y + 9, "From readings to a score")
    y = doc.para(
        y,
        "Multiply urine albumin (mg/L) by 100 and divide by urine creatinine (mg/dL) "
        "to obtain mg/g. Peak flow uses L/min and one-second volume uses L."
        + ("" if male else " Divide waist by mid-thigh circumference, both in cm."),
        font=S,
        size=9.15,
        lead=12.4,
    )
    from lwc.inputs import compute
    from lwc.score import contribution

    example = d["example"]
    x = [compute(t["metric"], example, d["sex"]) for t in f["terms"]]
    labels = [prefix + str(i + 1) for i in range(len(seq))]
    rows = [
        ["Reading", *[value(v, 4) for v in x]],
        [
            "Term value",
            *[
                signed(contribution(t, v), 4 if male else 3)
                for t, v in zip(f["terms"], x, strict=True)
            ],
        ],
    ]
    y = doc.table(
        y + 4,
        ["Example", *labels],
        rows,
        [58] + [(B - 58) / len(seq)] * len(seq),
        fs=8.0,
        hs=8.05,
        rh=15.4,
    )
    y = doc.note(
        y + 14,
        f"Urine albumin {example['urine_albumin']} mg/L and creatinine {example['urine_creatinine']} mg/dL. "
        + ("" if male else f"Waist {example['waist']} cm and thigh {example['thigh']} cm. ")
        + "We sum before rounding.",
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
    design,
    discovery,
    filters,
    cohort,
    source_map,
    estimand,
    ranking,
    missing,
    budget,
    results,
    direct,
    reference_years,
    discussion,
    access_comparison,
    country_results,
    sensitivity,
    supplementary,
    inventory_audit,
    curve_comparison,
    shape_controls,
    men,
    women,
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
