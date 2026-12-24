"""The inventory and the decisions leading to individual survival tests."""

from collections import Counter

from lwc.files import lines

from .layout import GOLD, INK, LIGHT, SB, SEX, SLATE, TB, TEAL, B, L, R, S
from .metadata import reader
from .steps import CHAPTERS, GROUPS
from .study import SIDES, interval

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
    14: "ranking",
    15: "missing",
    16: "grouping",
    17: "fitting",
    18: "budget",
    19: "curve_comparison",
    20: "direct",
    21: "reference_years",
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
    ends = {12: "single", 20: "results", 21: "scorecard_women"}
    for i, (title, _, _) in enumerate(CHAPTERS, 1):
        if i in GROUPS:
            y = group(y + 6, GROUPS[i])
        y = item(y, PAPER_CHAPTERS[i], title, end=ends.get(i), step=i)
    y = group(y + 6, "Discussion and supporting material")
    item_rows = [
        ("discussion", "Interpretation and limitations", None),
        ("source_map", "Study populations and results by country", "country_results"),
        (
            "refits",
            "Alternative studies, sensitivity analyses and simulations",
            "shape_controls",
        ),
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
        "A has the strongest single effort. B has the larger sum of the best effort from each "
        "hand. We kept both results. The sum depends on both hands even when the best single effort stays the same.",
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
        ("Compare methods on the same people", doc.source("docs/methods.md")),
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
        "It cannot distinguish two 55-year-olds. We evaluated mortality prediction within the "
        "same year of age to isolate that second task.",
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
        "The choice need not be immediate. Abstaining before a test can lower blood alcohol "
        "without improving liver function. We kept readings of involuntary exposure such "
        "as the concentration of lead in blood.",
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
    decisions = list(lines("decisions"))
    rejected_by_reason = Counter(
        r["change"] for r in decisions if "change" in r and "access" not in r
    )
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
        "A tape measure is enough for even an unusual circumference.",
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
                "Forced vital capacity (FVC)",
                "FVC after medication",
                "A bronchodilator and supervision",
            ],
            ["Cooper estimate", "Direct oxygen uptake", "Respiratory gas analysis"],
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
                "Eligible" if step is None else f"Excluded in Step {step}",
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
        "The American College of Sports Medicine recommends using the distance covered in "
        "a twelve-minute run to assess aerobic fitness. A watch can also time each foot’s "
        "contact with the ground. We excluded that reading at Step 6 because a runner "
        "can change it by adjusting cadence.",
    )
    y = doc.para(
        y + 7,
        "We also accepted established ways of estimating a recommended quantity. The Cooper equation "
        "converts a distance of 2,400 metres into an estimated maximum oxygen uptake of 42.4 mL/kg/min.",
    )
    y = doc.note(
        y + 9,
        f"We used a fixed list of {s.screen['documents']} sources. Knowledge of the measurements influenced "
        "which sources we chose. We may have missed uses endorsed elsewhere.",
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
        "Pairs compare people of the same age and sex in the same study wave (Step 12). "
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


def peers(doc, s):
    y = doc.begin(
        header(12),
        "Who died first among peers?",
        "Two people enter the same study at the same age. To check which of them a measurement "
        "ranks at greater risk, we must know that one was still alive when the other died. We "
        "compare people of the same sex and year of age within each study wave.",
    )
    y = doc.figure(y + 7, "Example with three women examined at 55 in the same survey")
    left = L + 167
    axis = 46
    doc.text(L, y, "Systolic pressure", SB, 9.2, INK)
    for t in range(7):
        x = left + axis * t
        doc.text(x, y, str(t), S, 8.4, SLATE, "center")
        doc.line(x, y + 9, x, y + 104, stroke=LIGHT)
    doc.text(R, y, "Years", SB, 8.8, SLATE, "right")
    for j, (label, bp, t) in enumerate([("A", 146, 4), ("B", 121, 6), ("C", 167, 2)]):
        baseline = y + 29 + j * 32
        color = GOLD if j == 0 else TEAL if j == 1 else SLATE
        doc.text(L, baseline, label, SB, 10.5, color)
        doc.text(L + 26, baseline, f"{bp} mmHg", S, 10.5, INK)
        pos = left + t * axis
        doc.line(left, baseline - 3, pos, baseline - 3, color, 2.2)
        doc.dot(pos, baseline - 3, 3.5, color if j == 0 else "#ffffff", color, 1.35)
        doc.text(pos + 10, baseline, "Died" if not j else "Last seen alive", SB, 8.7, color)
    y = doc.para(
        y + 134,
        "Suppose we rank higher pressure as adverse. A died while B was still alive. The pressure "
        "ranking was correct for that pair. C had the highest pressure, but her record ends "
        "after two years. Neither comparison involving C has a known outcome.",
    )
    y = doc.heading(y + 14, "How to read the C-index")
    y = doc.para(
        y,
        "We counted a correct ordering as one point, a tie in the score as half and an "
        "incorrect ordering as zero. We weighted pairs by the product of the two survey weights "
        "after scaling within surveys.",
    )
    y = doc.para(
        y + 6,
        "Chance gives C = 0.50. A C-index of 0.60 earns 60% of the available points. "
        "It gives no probability that an individual will die within a given time.",
    )
    y = doc.heading(y + 12, "Learning which reading predicts the earlier death")
    y = doc.para(
        y,
        "For grip strength the relationship ran one way. For body mass index both extremes could "
        "be unfavorable. We fitted a smooth curve for each measurement. It could rise, fall, level "
        "off or change direction once. A steep rise at one end need not have a counterpart at the other.",
    )
    y = doc.para(
        y + 4,
        "We split the development participants five ways. Four groups supplied the data for "
        "learning the shape and choosing the smoothness. We scored pairs in the fifth. Each "
        "group took a turn. The two test samples played no part in these fits.",
    )
    y = doc.note(
        y + 6,
        "The same person can appear in many pairs. Our intervals allow for this dependence and for survey "
        "sampling. Differences in follow-up can affect which pairs are comparable [8,18,19].",
    )
    bottom(
        doc,
        y,
        (
            "Matching and the single-turn spline",
            doc.source("docs/criteria.md#allowing-for-direction-and-shape"),
        ),
        ("People, deaths and comparable pairs", doc.source("docs/eligibility.md")),
    )


def single(doc, s):
    sleep, grip = s.single[1, 75], s.single[1, 53]
    if sleep["predicts"] or not grip["predicts"] or sleep["c"] <= grip["c"]:
        raise ValueError("Check the contrast between grip and sleep regularity")
    y = doc.begin(
        header(12, "Individual results"),
        "Why a higher C can be less convincing",
        f"In men, sleep regularity ranked {sleep['c']:.1%} of pairs correctly, compared with "
        f"{grip['c']:.1%} for grip strength. The first result rested on {sleep['earlier_deaths']:,} "
        f"earlier deaths, the second on {grip['earlier_deaths']:,}. Only grip passed.",
    )
    y = doc.para(
        y,
        "C counts a narrow win and a wide one equally. We also tested whether people who died "
        "first had higher scores on average than their peers. A flexible curve can fit noise, "
        "so the test allowed for the full range of shapes, directions and smoothing choices. "
        f"That gave p = {sleep['p']:.3f} for sleep regularity and p = {grip['p']:.4f} for grip.",
    )
    hypotheses = [r for r in s.single.values() if "shared_test" not in r]
    men = sum(t["sex"] == 1 for t in hypotheses)
    y = doc.para(
        y + 4,
        f"We counted {men} distinct signals in men and {len(hypotheses) - men} in women. Relative fat mass "
        "and waist divided by height share one test because either determines the other within "
        "a sex. We applied Benjamini–Hochberg [9] separately in each sex. We required an adjusted "
        "p-value (q) at or below 0.05 and a C-index above 0.50 on people left out of fitting.",
    )
    records = [
        (7, "Systolic pressure"),
        (9, "Resting heart rate"),
        (53, "Best grip"),
        (7074, "Sum of best grips"),
        (75, "Sleep regularity"),
        (911, "Five chair rises"),
    ]
    rows = []
    for i, side in [(1, "Men"), (2, "Women")]:
        for k, label in records:
            a = s.single[i, k]
            rows.append(
                [
                    side,
                    label,
                    f"{a['earlier_deaths']:,}",
                    f"{a['pairs']:,}",
                    interval(a),
                    "<0.0001" if a["q"] < 0.0001 else f"{a['q']:.4f}",
                    "Yes" if a["predicts"] else "No",
                ]
            )
    y = doc.table_title(y + 11, "Predictions from measured values in development")
    y = doc.table(
        y - 3,
        ["Sex", "Measurement", "Deaths", "Pairs", "C (95% CI)", "q", "Kept"],
        rows,
        [52, 116, 53, 62, 135, 61, 41],
        fs=8.65,
        hs=8.0,
        rh=17.8,
        right=[2, 3, 4, 5],
        emphasis=[2, 4],
    )
    y = doc.note(
        y + 13,
        "Deaths count distinct people whose death came first in at least one comparison. The intervals hold "
        "the fitted scores fixed. The q-values account for fitting and multiple tests. Each reading has its own sample.",
    )
    missing = sum(r["p"] is None for r in hypotheses)
    y = doc.para(
        y + 9,
        f"We lacked enough information for a statistical test in {missing} measurement and sex combinations. "
        "They counted as p = 1 in the adjustment. Their predictive value remains unknown.",
    )
    y = doc.note(
        y + 5,
        f"{s.mortality['summary']['both']} measurements passed in both sexes. Another "
        f"{s.mortality['summary']['either'] - s.mortality['summary']['both']} passed in one sex.",
    )
    sex_counts(doc, s, 12, y + 7)
    bottom(
        doc,
        y + 30,
        ("All curves and results", reader(doc.info, "step-12")),
        ("Checks on the screen", "#supplementary"),
    )


def spline_value(curve, x):
    """Evaluate a frozen cubic by de Boor's algorithm without the training stack."""
    from bisect import bisect_right

    lo, hi = curve["support"]
    v = min(hi, max(lo, x))
    u = (v - lo) / (hi - lo)
    if "rfm_offset" in curve:
        a = curve["rfm_offset"]
        u *= (a - hi) / (a - v)
    knots, c = curve["knots"], curve["coefficients"]
    if u == 1.0:
        return c[-1]
    k = bisect_right(knots, u) - 1
    v = c[k - 3 : k + 1]
    for r in range(1, 4):
        for j in range(3, r - 1, -1):
            i = k - 3 + j
            a = (u - knots[i]) / (knots[i + 4 - r] - knots[i])
            v[j] = (1 - a) * v[j - 1] + a * v[j]
    return v[3]


def bmi_figure(doc, s, y):
    for j, side in enumerate(SIDES):
        a = s.single[j + 1, 27]
        if a["direction"] != "tails" or not a["predicts"] or a["pass"] != (j == 0):
            raise ValueError("Check the BMI example")
        color = SEX[side]
        offset = L + 267 * j
        x0 = offset + 28

        def at(x, origin=x0):
            return origin + (x - 18) * 9

        def height(d):
            return y + 100 - 160 * d

        doc.text(offset, y, side.title(), SB, 9.5, color)
        doc.text(offset + 244, y, f"Minimum at {a['bend']:.1f} kg/m²", SB, 8.8, color, "right")
        for tick in (0, 0.15, 0.30, 0.45):
            doc.line(x0, height(tick), at(42), height(tick), LIGHT)
            doc.text(x0 - 4, height(tick) + 2, f"{tick:.2f}", S, 7.5, SLATE, "right")
        for pos in range(18, 43, 4):
            doc.text(at(pos), y + 112, str(pos), S, 8.2, SLATE, "center")
        base = spline_value(a["curve"], a["bend"])
        points = []
        for i in range(241):
            x = 18 + i / 10
            d = spline_value(a["curve"], x) - base
            if not -1e-8 <= d <= 0.53:
                raise ValueError("Review the scale for the body mass curves")
            points.append((at(x), height(d)))
        doc.path(points, color, 1.9)
        doc.dot(at(a["bend"]), height(0), 3.2, GOLD)
    return y + 126


def direction(doc, s):
    y = doc.begin(
        header(13),
        "Which part of a curve can we trust?",
        "An accurate prediction can reward an unhealthy reading. We checked which directions "
        "or ranges the medical literature could support.",
    )
    y = doc.heading(y + 4, "Body mass index predicted mortality in both sexes")
    y = doc.para(
        y,
        "Medical evidence supports concern about both low and high body mass index. We "
        "therefore required evidence on each side of the fitted minimum.",
    )
    y = doc.figure(y + 8, "Score above the fitted minimum by body mass index (kg/m²)")
    y = bmi_figure(doc, s, y)
    y = doc.note(
        y,
        "Scores are unitless. The two fits use separate samples. The dots locate the lowest fitted "
        "score and do not establish an ideal weight.",
    )
    rows = []
    for j, side in enumerate(SIDES, 1):
        for i, arm in enumerate(s.single[j, 27]["arms"]):
            label = f"{'≤' if i == 0 else '≥'} {arm['cut']:.2f}"
            rows.append(
                [
                    side.title(),
                    label,
                    "Lower" if i == 0 else "Higher",
                    f"{arm['pairs']:,}",
                    interval(arm),
                    "Yes" if arm["supported"] else "No",
                ]
            )
    y = doc.table_title(y + 9, "Ranking two people on the same side of the minimum")
    y = doc.table(
        y - 4,
        ["Sex", "BMI range", "Higher risk", "Pairs", "C (adjusted interval)", "Clear"],
        rows,
        [63, 91, 86, 58, 155, 67],
        rh=17.5,
        right=[3, 4],
        fs=9.05,
        hs=8.35,
        emphasis=[2],
    )
    y = doc.note(
        y + 12,
        "We used the nearest of seven prespecified percentile cutoffs inside each side. "
        "The intervals allow for testing both sides at all seven cutoffs. A clear result excludes 0.50 in the expected direction.",
    )
    y = doc.para(
        y + 7,
        "Below the dip in women the interval included 0.50. Only men’s BMI passed. That difference "
        "in evidence does not establish a difference between the sexes.",
    )
    y = doc.heading(y + 6, "When a single direction is enough")
    y = doc.para(
        y,
        "High systolic pressure is a concern in its own right. In women that side spanned the "
        "median and agreed with the overall ordering. We retained pressure and flagged the low "
        "end as uncertain. Blood urea nitrogen showed a clear signal only at low readings. We "
        "excluded it because the test missed the concern about high levels in kidney disease.",
    )
    strict = s.robustness["strict_turns"]["clinical"]
    y = doc.note(
        y + 4,
        f"Requiring evidence on both sides of every turn would leave {strict['men']} readings in men, "
        f"{strict['women']} in women and {strict['either']} in either sex.",
    )
    sex_counts(doc, s, 13, y + 6)
    bottom(
        doc,
        y + 28,
        ("Expectations and medical sources", doc.source("docs/eligibility.md#medical-evidence")),
        ("Which tests depend on one side?", doc.source("docs/sensitivity.md#uncertain-tails")),
    )
