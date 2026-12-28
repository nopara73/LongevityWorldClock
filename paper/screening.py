"""The inventory and the decisions leading to individual survival tests."""

from collections import Counter

from lwc.files import lines

from .layout import INK, SB, SEX, SLATE, TB, TEAL, B, L, R, S
from .metadata import reader
from .steps import CHAPTERS, GROUPS
from .study import SIDES

# Some closely related steps share a page. Both keep their own evidence links.
PAPER_CHAPTERS = {
    1: "discovery",
    2: "definitions",
    3: "age_and_history",
    4: "age_and_history",
    5: "progression_and_behavior",
    6: "progression_and_behavior",
    7: "practical",
    8: "practical",
    9: "literature",
    10: "literature",
    11: "cohort",
    12: "peers",
    13: "direction",
    14: "repeatability",
    15: "ranking",
    16: "missing",
    17: "grouping",
    18: "fitting",
    19: "budget",
    20: "curve_comparison",
    21: "direct",
    22: "reference_years",
}


def header(n, label=None):
    return f"Step {n}   /   {label or CHAPTERS[n - 1][2]}"


def evidence(doc, n):
    return doc.source(f"docs/{CHAPTERS[n - 1][1]}.md")


def contents(doc, s):
    doc.begin("Research article", "Contents")
    doc.text(R, 78, "Step numbers link to the online evidence.", S, 8.8, SLATE, "right")

    def item(y, section, title, *, end=None, step=None):
        page = doc.sections[section]
        pages = f"{page}–{doc.sections[end]}" if end else str(page)
        if step:
            doc.text(L, y, f"{step:02}", SB, 9.1, TEAL, url=evidence(doc, step))
        doc.text(L + (24 if step else 0), y, title, S, 10, INK, limit=B - 77, url="#" + section)
        doc.text(R, y, pages, SB, 9.15, TEAL, "right", url="#" + section)
        return y + 15

    def group(y, title):
        doc.text(L, y, title, TB, 14.5, INK)
        doc.line(L, y + 5, R, y + 5, SLATE, 0.55)
        return y + 20

    y = item(107, "front", "Abstract and introduction")
    y = item(y, "clock_comparison", "Comparison of published clocks")
    ends = {12: "mortality_results", 21: "results", 22: "scorecard_women"}
    for i, (title, _, _) in enumerate(CHAPTERS, 1):
        if i in GROUPS:
            y = group(y + 6, GROUPS[i])
        y = item(y, PAPER_CHAPTERS[i], title, end=ends.get(i), step=i)
    y = group(y + 6, "Discussion and supporting material")
    item_rows = [
        ("discussion", "Interpretation and limitations", None),
        ("sensitivity", "Age adjustment and incomplete profiles", None),
        ("men", "Fitted curves and scoring equations", "parameters_women"),
        ("correction", "Age reference, missing measurements and extrapolation", "boundary_checks"),
        ("references", "References and study materials", None),
    ]
    for key, label, last in item_rows:
        y = item(y, key, label, end=last)


def bottom(doc, y, left, right):
    """End a short chapter with the relevant primary record and the fuller discussion."""
    if y > 711:
        raise ValueError(f"p{doc.n} needs room for the sources ({y:.1f})")
    doc.line(L, 713, R, 713)
    for x, (label, url), align in ((L, left, "left"), (R, right, "right")):
        doc.text(x, 732, label, SB, 8.75, TEAL, align, limit=254, url=url)


def split_title(doc, s, step, y, title):
    prev, n = s.survivors[step - 2 : step]
    doc.text(L, y, header(step).upper(), SB, 8.35, TEAL, url=evidence(doc, step))
    doc.text(
        R,
        y,
        f"{prev:,}   →   {n:,} measurements",
        SB,
        9.1,
        TEAL,
        "right",
        url=reader(doc.info, f"step-{step}/kept"),
    )
    doc.text(L, y + 30, title, TB, 23.1, INK, limit=B)
    return y + 55


def split_start(doc, n, title):
    doc.begin(
        f"Steps {n}–{n + 1}   /   {GROUPS[max(k for k in GROUPS if k <= n)]}", title, display=False
    )


def split_next(doc, s, n, y, title):
    y = max(364, y + 21)
    doc.line(L, y, R, y)
    return split_title(doc, s, n, y + 24, title)


def sex_counts(doc, s, n, y):
    before = s.survivors[n - 2]
    summary = s.sex_counts[f"r{n - 1}"]
    counts = [str(summary[k]) for k in (*SIDES, "either")]
    doc.line(L, y, R, y, SLATE, 0.6)
    doc.text(L, y + 19, f"Step {n}   /   {before:,} considered", SB, 9.0, INK, url=evidence(doc, n))
    for i, (num, label) in enumerate(zip(counts, ("men", "women", "either sex"), strict=True)):
        color = SEX.get(label, INK)
        link = f"step-{n}/kept" + (f"?sex={label}" if i < 2 else "")
        doc.text(
            [L + 267, L + 380, R][i],
            y + 19,
            f"{num} in {label}",
            SB,
            9.0,
            color,
            "right",
            url=reader(doc.info, link),
        )


def discovery(doc, s):
    source = s.catalogues
    y = doc.begin(
        header(1),
        "Building the measurement inventory",
        "The 2011–14 US National Health and Nutrition Examination Survey (NHANES) "
        "measured grip strength. Earlier waves measured thigh circumference. Choosing a "
        "single wave would have excluded one of these tests before we could compare them.",
    )
    y = doc.para(
        y,
        "We collected 8,900 names from surveys, clinical guidance, laboratory catalogues, "
        "consumer devices and fitness tests [7]. We checked them against four catalogues, "
        "ignoring punctuation, accents, spacing and case.",
    )
    y = doc.table_title(y + 14, "Catalogue labels matching the initial inventory")
    names = [
        ("NHANES", "NHANES examinations and labs"),
        ("UK Biobank", "UK Biobank numerical fields"),
        ("PhenX", "PhenX protocols"),
        ("MedlinePlus", "MedlinePlus lab tests"),
    ]
    rows = [
        [title, *[f"{source['comparisons'][key][col]:,}" for col in ("rows", "labels", "matches")]]
        for key, title in names
    ]
    y = doc.table(
        y - 4,
        ["Catalogue", "Records", "Distinct labels", "Name matches"],
        rows,
        [214, 78, 108, 120],
        rh=19.5,
        fs=9.4,
    )
    y = doc.note(
        y + 14,
        "The last column counts matching labels. Synonyms can hide a match, and one protocol can describe several tests. "
        "We read selected protocols to look for omissions.",
    )
    y = doc.heading(y + 16, "Additional measurements")
    y = doc.para(
        y,
        "For example, the inventory included odor identification. The same source also described "
        "an odor detection threshold, the weakest concentration a person can detect.",
    )
    y = doc.para(
        y + 6,
        f"The search added {s.catalogue_additions} candidates. We added another "
        f"{s.screen['backfilled'] + s.screen['later_candidates']:,} names encountered during screening. "
        f"Of these, {s.screen['later_candidates']} required a new decision and "
        f"{s.screen['backfilled']} referred to existing entries.",
    )
    y = doc.heading(y + 16, "Counting families and individual tests")
    y = doc.para(
        y,
        f"The {s.dna_scale} possible readings in Table 1 come from two catalogues. "
        f"dbSNP lists {s.variant_ids:,} variant identifiers. The reference genome contains about "
        f"{s.cpg_sites / 1e6:.1f} million CpG sites where methylation can be measured. "
        "We considered these sites in groups. We did not test them individually.",
    )
    y = doc.para(
        y + 6,
        f"Of the names we gathered, {s.screen['grouped_names']:,} shared a decision with other members "
        f"of a family. We kept their records together. This leaves {s.screen['raw']:,} individual "
        f"entries and {s.screen['family_rows']} families in {s.screen['inventory_rows']:,} rows. Only individual entries count toward Step 2.",
    )
    y = doc.note(
        y + 7,
        "Some research panels measure the same proteins. We kept tests with distinct uses or decisions "
        "separate, including neurofilament light. Adding panel sizes would count some targets twice.",
    )
    bottom(
        doc,
        y,
        ("Browse every name and family", reader(doc.info)),
        ("The catalogues and their limits", doc.source("docs/coverage.md")),
    )


def definitions(doc, s):
    counts = s.screen
    choice = counts["decisions"]
    correction = counts["corrections"]
    unassigned = counts["raw"] - counts["backfilled"] - counts["represented_seeds"]
    ratings = choice["rating"] + correction["rating"]
    y = doc.begin(
        header(2),
        "Defining a distinct measurement",
        "A person’s six grip trials can tell us how strong their strongest hand is or how much "
        "force the two hands can produce in total. The distinction can reverse the order of two people.",
    )
    y = doc.table_title(y + 3, "Illustrative grip readings in kilograms of force (kgf)")
    y = doc.table(
        y - 1,
        ["Person", "Left hand", "Right hand", "Best effort", "Sum of bests"],
        [
            ["A", "38    40    39", "48    50    47", "50", "90"],
            ["B", "43    45    44", "46    45    47", "47", "92"],
        ],
        [67, 110, 110, 108, 125],
        rh=28,
        fs=10.3,
    )
    y = doc.para(
        y + 24,
        "A has the strongest grip. B has the greater sum. We kept both measurements. "
        "The same principle applies to body fat estimates. Two men of equal waist and height "
        "tie on relative fat mass. The U.S. Navy equation can distinguish them by neck size.",
    )
    y = doc.heading(y + 11, "One quantity, different methods")
    pair = s.methods[0]["total"]
    lo, mid, hi = pair["quantiles"]
    y = doc.para(
        y,
        "A pulse count and an electrocardiogram (ECG) both measure resting heart rate. "
        f"In {pair['paired']:,} development participants the median difference (ECG minus pulse) was "
        f"{mid:+.0f} beats per minute. The middle 95% ranged from {lo:+.0f} to {hi:+.0f}. "
        "We counted the quantity once and used pulse counts in the clock.",
    )
    y = doc.heading(y + 15, "Objective readings")
    y = doc.para(
        y,
        "We excluded personal ratings, including health scored from one to ten, and any composite "
        "that used a rating. We also removed procedure details such as time spent measuring blood pressure.",
    )
    y = doc.table_title(y + 14, "From names to distinct quantities")
    rows = [
        ["Inventory entries", " ", counts["raw"]],
        [
            "Later names pointing to an existing decision",
            f"−{counts['backfilled']:,}",
            counts["raw"] - counts["backfilled"],
        ],
        [
            "Entries without a numerical reading of their own",
            f"−{unassigned:,}",
            counts["represented_seeds"],
        ],
        [
            "Splitting broad terms such as blood pressure",
            f"+{counts['expanded'] - counts['represented_seeds']:,}",
            counts["expanded"],
        ],
        ["Duplicate quantities", f"−{choice['alias']:,}", counts["expanded"] - choice["alias"]],
        [
            "Ratings and scores that use them",
            f"−{ratings:,}",
            counts["rounds"][1] + correction["procedure"],
        ],
        ["Procedure and quality fields", f"−{correction['procedure']:,}", counts["rounds"][1]],
    ]
    y = doc.table(
        y - 3,
        ["Decision", "Change", "Remaining"],
        [[a, b, f"{c:,}"] for a, b, c in rows],
        [323, 89, 108],
        rh=19.5,
        emphasis=[6],
    )
    y = doc.note(
        y + 15,
        f"The {choice['alias']:,} merges include {counts['grouped_methods']} alternative methods of measuring "
        f"{counts['targets_with_methods']} quantities. We kept the protocols so that each use could be checked separately.",
    )
    bottom(
        doc,
        y,
        ("Look up splits, ratings and merges", reader(doc.info, "step-2")),
        ("Compare the separate estimates", doc.source("docs/estimates.md")),
    )


def age_and_history(doc, s):
    split_start(doc, 3, "Age and personal history")
    y = split_title(doc, s, 3, 65, "Excluding age from the personal score")
    y = doc.para(
        y,
        "Labs can estimate how well the kidneys filter blood using creatinine, cystatin C or both. "
        "The standard CKD-EPI equations also use age. Two people of the same sex with identical "
        "results can receive different estimates. We excluded those estimates. Both blood "
        "measurements passed this step.",
    )
    y = doc.para(
        y + 7,
        "Age can also determine the test itself. UK Biobank used it to set the maximum workload "
        "in a cycling test. Riders with identical capacity could face different limits. We excluded "
        "that result and proprietary scores whose use of age we could not verify.",
    )
    y = doc.heading(y + 16, "Age in the study design")
    y = doc.para(
        y,
        "A reading that tracks age alone may separate a 35-year-old from a 65-year-old. "
        "It cannot distinguish two 55-year-olds. We adjusted for age continuously to estimate "
        "how much the reading tells us beyond age alone.",
    )
    y = split_next(doc, s, 4, y, "Personal history")
    y = doc.para(
        y,
        "Someone who smoked a pack a day for twenty years has a smoking history of twenty "
        "pack-years. Someone who smoked the same amount for two years has two. Either could "
        "have the stronger lungs today.",
    )
    y = doc.para(
        y + 8,
        "We excluded records of past events and exposures. We kept present measurements "
        "that may reflect their consequences. A fall remains in a person’s history after "
        "their balance returns. A current balance test can register that recovery.",
    )
    y = doc.heading(y + 17, "When a composite requires a history")
    y = doc.para(
        y,
        "The American Heart Association’s Life’s Essential 8 assigns former smokers different "
        "points according to time since quitting. That ingredient excluded the entire score. "
        "We considered its individual measurements, including blood pressure, separately.",
    )
    bottom(
        doc,
        y,
        ("Step 3   /   Age dependency", evidence(doc, 3)),
        ("Step 4   /   Personal history", evidence(doc, 4)),
    )


def progression_and_behavior(doc, s):
    split_start(doc, 5, "Progression and volition")
    y = split_title(doc, s, 5, 65, "Current level and change over time")
    y = doc.para(
        y,
        "Take seven nightly readings of heart rate variability. Averaging them estimates "
        "a typical level. Subtracting the first from the last describes a change. "
        "The same readings in reverse order illustrate the difference.",
    )
    y = doc.table_title(y + 11, "Two illustrative weeks of heart rate variability (RMSSD, ms)")
    y = doc.table(
        y - 3,
        ["Nightly readings, in order", "Mean", "Last minus first"],
        [
            ["47, 48, 49, 50, 51, 52, 53", "50 ms", "+6 ms"],
            ["53, 52, 51, 50, 49, 48, 47", "50 ms", "−6 ms"],
        ],
        [267, 96, 157],
        rh=19,
        right=[1, 2],
        fs=9.2,
    )
    y = doc.para(
        y + 19,
        "We kept the mean and excluded the change from the first night. Heart rate recovery "
        "also uses subtraction. It passed because the fall in the first minute after exercise "
        "measures the response to a defined challenge.",
    )
    y = doc.para(
        y + 7,
        "A rate can describe a present condition. Researchers needed years of follow-up to "
        "develop DunedinPoAm and DunedinPACE. Each clock estimates the pace of aging from "
        "one blood sample. Both passed here. Their specialized DNA methylation assays "
        "ruled them out at Step 8.",
    )
    y = split_next(doc, s, 6, y, "Volition")
    y = doc.para(
        y,
        "A stopwatch cannot tell us whether a walk measures a person’s speed or their choice "
        "of pace. The instructions can. We excluded results people could improve by choice "
        "alone, assuming honest participation. A best effort tells us what they can do.",
    )
    y = doc.table_title(y + 12, "Where the distinction changes a decision")
    y = doc.table(
        y - 3,
        ["Excluded", "Kept at this step", "What the second reading captures"],
        [
            ["Daily step count", "Cooper run", "Maximum distance in twelve minutes"],
            ["Timed usual walk", "Fast walk", "Maximum speed on a fixed course"],
            ["Awake breathing rate", "Sleeping rate", "Breaths taken during sleep"],
            ["Dietary sodium", "Blood sodium", "Regulation of salt and water"],
        ],
        [139, 132, 249],
        rh=20,
        right=[],
        fs=9.1,
    )
    y = doc.para(
        y + 23,
        "We excluded the Sleep Regularity Index. Someone who sleeps two hours longer on "
        "Saturday and Sunday can improve it by using the weekday alarm, losing four hours "
        "of sleep a week. Abstaining can lower blood alcohol. We kept measures of "
        "involuntary exposure such as lead in blood.",
    )
    bottom(
        doc,
        y,
        ("Step 5   /   Progression", evidence(doc, 5)),
        ("Step 6   /   Volition and capacity", evidence(doc, 6)),
    )


def practical(doc, s):
    split_start(doc, 7, "Modifiability and access")
    y = split_title(doc, s, 7, 65, "Modifiability in adulthood")
    y = doc.para(
        y,
        "We used lipoprotein(a) as a benchmark. We excluded readings at least as difficult "
        "for an ordinary adult to change deliberately. Preventing further hearing loss does "
        "not restore hearing. Better glasses can improve a test result through compensation alone.",
    )
    y = doc.para(
        y + 7,
        "A ratio can change even if its denominator stays fixed. At a height of "
        "180 cm, a change in waist circumference from 90 to 81 cm lowers waist-to-height "
        "ratio from 0.50 to 0.45. The ratio qualified and required two inputs.",
    )
    rejected_by_reason = Counter(
        r["decisions"][6].get("code", "other")
        for r in s.catalogue["metrics"].values()
        if r["exit"] == 6
    )
    assert rejected_by_reason.total() == s.survivors[5] - s.survivors[6]
    eye, genetic, bone = (rejected_by_reason[k] for k in ("eye_structure", "germline", "skeleton"))
    y = doc.table_title(y + 15, "Exclusions by primary reason")
    y = doc.table(
        y - 3,
        ["Eye structure", "Inherited DNA", "Skeletal size", "Other reasons", "Total"],
        [
            [
                eye,
                genetic,
                bone,
                rejected_by_reason.total() - eye - genetic - bone,
                rejected_by_reason.total(),
            ]
        ],
        [131, 95, 123, 99, 72],
        rh=21,
        right=[],
        fs=10,
    )
    y = doc.note(
        y + 14,
        "An inherited risk score can stay fixed while the risk it predicts changes. "
        "Exclusion here says nothing about predictive value.",
    )
    y = split_next(doc, s, 8, y, "Access to the required reading")
    y = doc.para(
        y,
        "Could someone in most countries obtain the exact result about as easily as routine "
        "bloodwork? We considered equipment people can use at home, a local gym or a clinic. "
        "For a calculation, each required reading must be available.",
    )
    y = doc.table_title(y + 12, "What the available equipment can measure")
    y = doc.table(
        y - 3,
        ["Kept", "Excluded", "What the second test also needs"],
        [
            [
                "Leg press maximum",
                "Leg press power per kg",
                "Speed of the moving load and body mass",
            ],
            [
                "FEV₁ / FVC",
                "FEV₁ / FEV₆",
                "Volume at six seconds, an optional result",
            ],
            ["Platelet count", "Plateletcrit", "Mean platelet volume, sometimes omitted"],
        ],
        [142, 138, 240],
        right=[],
        fs=9.0,
        rh=20,
    )
    y = doc.para(
        y + 21,
        "A dental visit rarely yields the measurements at each tooth needed to calculate "
        "mean gum attachment loss. Some laboratories offer cystatin C, but we couldn’t "
        "establish routine local access across countries. We excluded both.",
    )
    y = doc.note(
        y + 8, "Access was a judgment about the entire procedure. We did not survey every country."
    )
    bottom(
        doc,
        y,
        ("Step 7   /   What can change", evidence(doc, 7)),
        ("Step 8   /   Routes to a measurement", evidence(doc, 8)),
    )


def run_comparison(s):
    """Describe the same run at several filters without inventing later decisions."""

    def decision(step, at, failed):
        if step is None or step > at:
            return "Yes"
        return failed if step == at else "Unexamined"

    rows = []
    for metric, name in (
        (41, "Ground contact time"),
        (6693, "Estimated oxygen uptake"),
        (39, "Distance run"),
    ):
        step = s.first_exclusion.get(metric)
        if step is None and metric not in s.screen["ids"]:
            raise ValueError(f"Review the twelve-minute run example for {metric}")

        rows.append(
            [
                name,
                decision(step, 9, "No"),
                decision(step, 10, "None verified"),
                "Eligible" if step is None or step > 10 else f"Excluded in Step {step}",
            ]
        )
    return rows


def literature(doc, s):
    split_start(doc, 9, "Recommended use and dedicated reviews")
    y = split_title(doc, s, 9, 65, "Recommendations for adult health or fitness")
    y = doc.para(
        y,
        "We required a guideline, practice guide or practitioner’s published advice supporting "
        "a specific use. A test recommended only for certain patients could qualify. A mention "
        "or a suggestion in a research paper was insufficient.",
    )
    y = doc.para(
        y + 7,
        "The American Heart Association supports assessing aerobic fitness with field tests. "
        "We accepted distance covered in twelve minutes as an established measure of that capacity. "
        "Foot contact time failed Step 6 because a runner can change it by adjusting cadence.",
    )
    y = doc.para(
        y + 7,
        "We also accepted established ways of estimating a recommended quantity. The Cooper equation "
        "converts a distance of 2,400 metres into an estimated maximum oxygen uptake of 42.4 mL/kg/min.",
    )
    y = doc.note(
        y + 9,
        f"We used a fixed list of {s.screen['documents']} sources. Knowledge of the measurements influenced "
        "which sources we chose. We used only passages available to us.",
    )
    y = split_next(doc, s, 10, y, "Evidence specific to the measurement")
    y = doc.para(
        y,
        "At this step each measurement needed a dedicated systematic review or meta-analysis. "
        "A separate meta-analysis within a broader review also qualified. A review of the "
        "distance test cannot establish the accuracy of the oxygen uptake formula.",
    )
    y = doc.table_title(y + 14, "Three measurements from a single twelve-minute run")
    y = doc.table(
        y - 3,
        ["Measurement", "Supported use", "Dedicated review", "After Step 10"],
        run_comparison(s),
        [142, 106, 143, 129],
        right=[],
        rh=21,
    )
    y = doc.para(
        y + 23,
        "We found a review of the distance test in young people. We could not verify one "
        "dedicated to this conversion.",
    )
    y = doc.para(
        y + 6,
        "The review could address any outcome. Erythrocyte sedimentation rate (ESR) qualified "
        "through a review of malaria severity. Step 12 tests its association with all-cause mortality.",
    )
    docs = {r["metric"]: r for r in lines("reviews")}
    bottom(
        doc,
        y,
        ("Cooper test   /   Review", docs[39]["reference"]),
        ("ESR and malaria   /   Review", docs[135]["reference"]),
    )


def cohort(doc, s):
    samples = [
        h
        for side in SIDES
        for h in (s[side]["path"]["train"], s[side]["audit"]["all"], s[side]["later"]["all"])
    ]
    people = sum(h["n"] for h in samples)
    deaths = sum(h["deaths"] for h in samples)
    y = doc.begin(
        header(11),
        "Linking measurements to subsequent deaths",
        "A test can be studied for decades and still lack the records we need. We required the "
        "reading, age and sex at examination, length of observation and vital status for the same person.",
    )
    y = doc.para(
        y,
        "The Cooper Center recorded maximum leg press strength and survival in 8,762 men. We "
        "could read the group results but could not acquire the individual records. Two studies "
        "in Costa Rica supplied both rapid chair-rise times and follow-up.",
    )
    y = doc.heading(y + 13, "Who enters the analysis")
    y = doc.para(
        y,
        f"We linked {s.linked:,} records at ages 20–79 to follow-up ({s.deaths:,} deaths). "
        "We screened men and women separately, with no requirement that a reading change with age. "
        "We included patient cohorts. Where observation stopped at discharge, we counted deaths "
        "during the admission and ended follow-up at discharge for survivors.",
    )
    y = doc.para(
        y + 6,
        "We set aside two later US surveys (2015–18) and reserved about 30% of each remaining "
        "sample for internal testing. We used the rest for development. To combine measurements, "
        "we required at least one measured term from the full panel. "
        f"That left {people:,} records and {deaths:,} deaths.",
    )
    y = doc.table_title(y + 10, "Participants, comparable pairs and median follow-up")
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
        y + 12,
        "Pair counts refer to the joint model in Step 18. Step 12 uses individuals. "
        "Some US follow-up times were altered for privacy [3–6]. We had seen previous results "
        "in both test samples. These comparisons are exploratory.",
    )
    sex_counts(doc, s, 11, y + 7)
    bottom(
        doc,
        y + 24,
        ("Cohorts, linkage and protocols", doc.source("docs/cohorts.md")),
        ("Leg press and other data we sought", doc.source("docs/data-search.md")),
    )


def illustration(page):
    """Use the screening figures and their captions with this release's links."""
    from copy import copy

    from lwc.files import ROOT

    def draw(doc, s):
        e = copy(s.evidence)
        e.browse = doc.source("")
        page(doc, e, ROOT / "research" / "figures")

    draw.__name__ = page.__name__
    return draw


def mortality_results(doc, s):
    from research.records import percent, probability

    e = s.evidence
    n, a, p = (e.study[key] for key in ("available", "answered", "predictive"))
    y = doc.begin(
        header(12),
        "Which associations survived the search?",
        "We applied the same procedure to every biomarker with linked records. "
        "The statistical question was whether the reading added information about survival after accounting for age.",
    )
    y = doc.table_title(y + 6, "Biomarkers with a result in each sex")
    y = doc.table(
        y - 3,
        ["Eligible", "Men", "Women", "Either sex"],
        [
            [name, *[row[k] for k in ("men", "women", "either")]]
            for name, row in (
                ("Linked to follow-up", n),
                ("Permutation test possible", a),
                ("Adjusted p ≤ 0.05", p),
            )
        ],
        [238, 83, 89, 110],
        rh=22,
        emphasis=[2],
    )
    y = doc.para(
        y + 19,
        "The permutation test asks how often a random reassignment gives at least as large a statistic after trying all the follow-up windows. "
        "We then applied the Benjamini–Hochberg correction within each sex to limit the expected fraction of false discoveries to 5% under its assumptions.",
    )
    y = doc.table_title(y + 15, "Selected results in development")
    rows = []
    for k, label in [
        (53, "Best grip"),
        (7074, "Combined grip"),
        (93, "Friedewald LDL"),
        (98, "Apolipoprotein B"),
    ]:
        for side, r in zip(SIDES, e.both(k), strict=True):
            w = r["winning"]
            rows.append(
                [
                    label,
                    side.title(),
                    str(w["month"]),
                    f"{w['n']:,}",
                    percent(w["partial"], 3),
                    probability(r["p"]),
                    probability(r["q"]),
                ]
            )
    y = doc.table(
        y - 3,
        ["Quantity", "Sex", "Months", "People", "Partial R²", "Duration p", "Adjusted p"],
        rows,
        [114, 57, 56, 63, 77, 76, 77],
        rh=19,
        right=[2, 3, 4, 5, 6],
        fs=9.1,
        hs=8.6,
    )
    ldl_m, ldl_w = e.both(93)
    passed = tuple(r["predicts"] for r in (ldl_m, ldl_w))
    result = {
        (True, False): "only in men",
        (False, True): "only in women",
        (False, False): "in neither sex",
        (True, True): "in both sexes",
    }[passed]
    y = doc.para(
        y + 20,
        f"Friedewald LDL met the statistical criterion {result}. "
        "The outcome was survival from all causes. This test cannot settle the clinical value of a lipid measurement for predicting cardiovascular disease.",
    )
    hrv = e.rows[13, 1]
    y = doc.para(
        y + 7,
        f"Five-minute heart rate variability (SDNN) in men illustrates a limit of this screen. "
        f"At {hrv['winning']['month']} months the adjusted p-value was {probability(hrv['q'])}. All {hrv['winning']['n']:,} men in this comparison had chronic heart failure "
        f"and {hrv['winning']['deaths']:,} died by then. The same relationship may be absent in healthier men.",
    )
    y = doc.note(
        y + 7,
        "A result can reflect differences among study populations or incomplete follow-up. A small p-value can occur with few deaths. Interpretation depends on the exchangeability of sampling groups and on the age model.",
    )
    bottom(
        doc,
        y,
        ("All results and untestable cases", doc.source("research/decisions.md")),
        ("Study design and simulations", doc.source("research/checks.md")),
    )


def direction(doc, s):
    from research.review import DISPLAY_MODEL

    e = s.evidence
    y = doc.begin(
        header(13),
        "Conflicts with recommendations",
        "Longer survival at a higher reading need not mean anyone should raise it. We checked whether advice in the Step 9 sources ran counter to a supported part of the curve.",
    )
    y = doc.para(
        y,
        "A recommendation to measure a quantity cannot settle the direction. Nor does a small difference between two estimated optima imply a conflict. We required opposing directions over the same range, in a population to which the advice applied.",
    )
    y = doc.table_title(y + 18, "Decisions for associations passing Step 12")
    results = []
    for sex, side in enumerate(SIDES, 1):
        c = Counter(r["judgment"] for r in e.reviews.values() if r["sex"] == sex)
        results.append(
            [
                side.title(),
                c.total(),
                c["aligned"],
                c["silent"],
                c["opposite"],
                c.total() - c["opposite"],
            ]
        )
    y = doc.table(
        y - 3,
        ["Sex", "Assessed", "Support", "No advice", "Opposed", "Retained"],
        results,
        [92, 82, 80, 95, 85, 86],
        rh=24,
    )
    y = doc.note(
        y + 14,
        "Support can apply to part of the range. We retained associations when we found no relevant advice. Silence is weaker evidence than agreement.",
    )
    y = doc.heading(y + 20, "How we handled uncertain parts of a curve")
    man, woman = (e.reviews[31, sex] for sex in (1, 2))
    assert man["judgment"] == "opposite" and woman["judgment"] != "opposite"
    y = doc.para(
        y,
        f"NICE recommends a waist smaller than half a person’s height. The men’s curve rose from 0.50 towards a waist-to-height ratio of {man['profile']['point']} at age 60. This conflicted with the recommendation. In women the apparent reversal below {woman['profile']['point']} was uncertain. Only the men’s association failed.",
    )
    y = doc.heading(y + 19, "How often the decision depended on the reading")
    y = doc.para(
        y,
        f"{DISPLAY_MODEL} compared the fitted relationships with selected passages in two independent sessions per biomarker. We used the first decision for selection. A second reading of the same material measures repeatability. Both readings could miss the same passage.",
    )
    rows = []
    for name in ("men", "women", "overall"):
        r = e.agreement[name]
        rows.append(
            [
                name.title(),
                r["total"],
                *[
                    f"{r[key]} ({r[key] / r['total']:.1%})"
                    for key in ("same_verdict", "same_decision")
                ],
            ]
        )
    y = doc.table(
        y + 7,
        ["Group", "Assessments", "Same verdict", "Same keep/drop decision"],
        rows,
        [87, 112, 130, 191],
        rh=20,
        emphasis=[2],
    )
    sex_counts(doc, s, 13, y + 21)
    bottom(
        doc,
        y + 45,
        ("Passages and judgments", doc.source("research/medical.md")),
        ("Both readings", doc.source("research/agreement.md")),
    )


def repeatability(doc, s):
    counts = s.repeat_counts
    data = s.repeats
    rdw = s.retest[106]
    fit = rdw["pooled"]
    y = doc.begin(
        header(14),
        "Predicting a repeat reading",
        "A previous reading carries reproducible information about you if it predicts your "
        "next result better than the population median does.",
    )
    y = doc.heading(y, "The same people, two predictions")
    y = doc.para(
        y,
        f"In NHANES III, {rdw['reference_n']:,} people had their red cell distribution width "
        f"(RDW) measured. The median was {rdw['median']:.2f}%. Of those people, {fit['n']:,} "
        "had a second test. We made two predictions for each of them.",
    )
    y = doc.table(
        y - 2,
        ["Prediction for the second test", f"Average error across the {fit['n']:,} people"],
        [
            [
                f"Everyone gets the median of {rdw['median']:.2f}%",
                f"{fit['population_mae']:.3f} percentage points",
            ],
            [
                "Everyone gets their own first result",
                f"{fit['personal_mae']:.3f} percentage points",
            ],
        ],
        [295, 225],
        rh=18,
    )
    y = doc.para(
        y + 15,
        f"Knowing the first reading reduced the average absolute error by {fit['reduction']:.1%}. "
        "For each person, we subtracted the error using the first reading from the error using "
        "the median. A one-sided paired t-test asked whether the mean difference was positive.",
    )
    y = doc.table_title(y + 16, "Short-term repeatability across both sexes")
    y = doc.table(
        y - 3,
        ["Requirement", "Biomarkers"],
        [
            ["Passed Step 13 in at least one sex", counts["total"]],
            ["Comparable readings at two visits", counts["tested"]],
            ["Smaller mean absolute error using the first reading", counts["above"]],
            ["One-sided test passed before correction", counts["nominal"]],
            ["Passed the test after correction", counts["supported"]],
            ["Every required reading also passed", counts["retain"]],
        ],
        [405, 115],
        rh=18,
        emphasis=[5],
    )
    y = doc.note(
        y + 13,
        f"We applied Benjamini–Hochberg at {data['fdr']:.0%} to the {counts['total']} candidates "
        f"and separately to {len(data['auxiliary'])} additional inputs. Missing tests counted as p = 1 for correction only.",
    )
    triglycerides = next(r for r in data["auxiliary"] if r["metric"] == 97)
    y = doc.para(
        y + 13,
        "A combination and every reading in its formula had to pass. The Fatty Liver Index "
        f"reduced the error by {s.retest[7077]['pooled']['reduction']:.1%}. All five inputs also "
        f"passed, including fasting triglycerides at {triglycerides['pooled']['reduction']:.1%}.",
    )
    y = doc.heading(y + 17, "Which visits count?")
    y = doc.para(
        y,
        f"NHANES III participants returned after {data['first_day']}–{data['last_day']} days. "
        "We took each median from all eligible first visits in the development sample. "
        "For grip, each study supplied its own median and interquartile range from the first "
        "visit. We divided both readings by that range before pooling the two studies. "
        "The grip studies covered at most two weeks.",
    )
    y = doc.para(
        y + 6,
        "We pooled all intervals without adjusting for age or sex. Stable differences between "
        "groups can strengthen this result. We removed failed tests and combinations with failed "
        f"inputs from each list. That left {len(s.eligible['men'])} candidates for men and "
        f"{len(s.eligible['women'])} for women.",
    )
    bottom(
        doc,
        y + 10,
        ("Method and sources", evidence(doc, 14)),
        ("All repeat-visit decisions", reader(doc.info, "step-14/all")),
    )
