"""The inventory and the decisions leading to individual survival tests."""

from collections import Counter

from lwc.files import ROOT, lines, read_json

from .charts import blood_pressure_plot
from .layout import GOLD, INK, LIGHT, SB, SEX, SLATE, TB, TEAL, B, L, R, S
from .metadata import reader
from .steps import CHAPTERS, GROUPS
from .study import SIDES, dataset, interval

# Some closely related steps share a page. Both keep their own evidence links.
PAPER_CHAPTERS = {
    1: "discovery",
    2: "definitions",
    3: "age_and_behavior",
    4: "age_and_behavior",
    5: "practical",
    6: "practical",
    7: "literature",
    8: "literature",
    9: "cohort",
    10: "trajectories",
    11: "direction",
    12: "peers",
    13: "ranking",
    14: "missing",
    15: "grouping",
    16: "fitting",
    17: "budget",
    18: "curve_comparison",
    19: "direct",
    20: "scorecard",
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
        return y + 16

    def group(y, title):
        doc.text(L, y, title, TB, 14.5, INK)
        doc.line(L, y + 5, R, y + 5, SLATE, 0.55)
        return y + 20

    y = item(107, "front", "Abstract and introduction")
    y = item(y, "clock_comparison", "Comparison of published clocks")
    ends = {12: "single", 19: "results", 20: "reference_years"}
    for i, (title, _, _) in enumerate(CHAPTERS, 1):
        if i in GROUPS:
            y = group(y + 6, GROUPS[i])
        y = item(y, PAPER_CHAPTERS[i], title, end=ends.get(i), step=i)
    y = group(y + 6, "Discussion and supporting material")
    item_rows = [
        ("discussion", "Interpretation and limitations", None),
        ("source_map", "Study populations and results by country", "country_results"),
        (
            "sensitivity",
            "Sensitivity analyses, excluded measurements and simulations",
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
    summary = s.screening["summary"] if n == 12 else s.phases["summary"][f"r{n - 1}"]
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
        f"{s.screen['backfilled'] + s.screen['later_candidates']} names encountered during screening. "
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
        "We kept objective quantities and merged calculations that always agree after unit "
        "conversion. The same six grip trials can yield two distinct measurements, depending "
        "on how the hands are combined.",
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
        "hand. We kept both measures. We counted 35 beats in 30 seconds and the rate of 70 "
        "beats per minute calculated from those beats as a single measurement.",
    )
    y = doc.para(
        y + 6,
        "We also grouped assays of the same quantity. Standard and high-sensitivity C-reactive "
        "protein (CRP) assays measure one concentration, although they can disagree near detection limits.",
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
        "“Blood pressure” contributes two readings, systolic and diastolic. Their separate names "
        "also appear in the inventory, so we counted each reading only once.",
    )
    bottom(
        doc,
        y,
        ("Look up splits, ratings and merges", reader(doc.info, "step-2")),
        ("How the two grip tests performed", "#supplementary"),
    )


def age_and_behavior(doc, s):
    split_start(doc, 3, "Age and behavior")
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
    y = split_next(doc, s, 4, y, "Behavior, exposure and physical capacity")
    y = doc.para(
        y,
        "A blood test can describe a habit as well as a questionnaire can. We excluded records "
        "of behavior, intake and exposure, including the dose found inside the body. We kept "
        "measures of physical capacity and physiological response.",
    )
    y = doc.table_title(y + 12, "Where the distinction changes a decision")
    y = doc.table(
        y - 3,
        ["Excluded", "Kept at this step", "What the second reading captures"],
        [
            ["Daily step count", "Cooper run", "Maximum distance in twelve minutes"],
            ["Everyday walking speed", "Timed 20-foot walk", "Usual pace on a fixed course"],
            ["Serum cotinine", "FEV₁", "Air exhaled in the first second"],
            ["24-hour urinary sodium", "Blood pressure", "Pressure in the arteries"],
        ],
        [139, 132, 249],
        rh=20,
        right=[],
        fs=9.1,
    )
    n = len(s.exposures)
    y = doc.para(
        y + 23,
        f"We removed {n} individual measurements of exposure or dose. Cadmium, for example, "
        "can accumulate for years. Its concentration in blood still describes exposure. "
        "A substance can also have a normal function in the body. We kept serum sodium, which "
        "reflects water and electrolyte balance.",
    )
    bottom(
        doc,
        y,
        ("Step 3   /   All decisions about age", evidence(doc, 3)),
        ("Step 4   /   Behavior and exposure", evidence(doc, 4)),
    )


def practical(doc, s):
    split_start(doc, 5, "Modifiability and access")
    y = split_title(doc, s, 5, 65, "Modifiability in adulthood")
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
    y = split_next(doc, s, 6, y, "Access to the required reading")
    y = doc.para(
        y,
        "We priced one blood count, comprehensive metabolic panel and lipid panel together. "
        "For each candidate we required a widely available way to obtain the exact reading "
        "within that budget. A dental visit, for instance, may yield no chart of gum attachment loss.",
    )
    visit = read_json(ROOT / "evidence" / "consumer.json")
    price = {r["route"]: r.get("total") for r in lines("routes")}
    by_metric = {r["metric"]: price[r["access"]] for r in decisions if "access" in r}
    quotes = sorted(q["total"] for q in visit["options"])
    y = doc.para(
        y + 7,
        f"Our three US cash quotes including required fees were ${quotes[0]:.2f}, ${quotes[1]:.2f} and "
        f"${quotes[2]:.2f}. We used the middle price. Cystatin C qualified at ${by_metric[117]:.2f}. "
        f"An airway meter reporting peak flow and one-second volume cost ${by_metric[81]:.2f}. "
        f"The meter we found for forced vital capacity cost ${by_metric[82]:.2f}.",
    )
    y = doc.heading(y + 15, "Sensitivity to the cost of a routine visit")
    available = {r["route"]: r["total"] for r in lines("routes") if r["available"]}
    totals = [
        sum(r.get("access") in available and available[r["access"]] <= q for r in decisions)
        for q in quotes
    ]
    if totals[1] != s.survivors[5]:
        raise ValueError("Pricing and Step 6 disagree")
    y = doc.para(
        y,
        f"Of {s.survivors[4]:,} candidates, {totals[0]} qualified at the lowest price, "
        f"{totals[1]} at the middle one and {totals[2]} at the highest. We priced a composite "
        "with all its inputs together. The final clock combines several such purchases.",
    )
    y = doc.note(
        y + 7,
        "We used advertised offers. Local stock, travel, shipping and state restrictions can affect access.",
    )
    bottom(
        doc,
        y,
        ("Step 5   /   What can change", evidence(doc, 5)),
        ("Step 6   /   Routes to a measurement", evidence(doc, 6)),
    )


def literature(doc, s):
    split_start(doc, 7, "Recognition and dedicated reviews")
    y = split_title(doc, s, 7, 65, "Recognition in guidelines or recommendations")
    y = doc.para(
        y,
        f"We searched {s.screen['documents']} sources spanning clinical guidelines, sports recommendations "
        "and personal protocols. A source had to identify the measurement or the capacity it represented. "
        "Advice against a test also counted as recognition.",
    )
    y = doc.para(
        y + 7,
        "A runner covers 2,400 metres in the Cooper test. A watch also records ground "
        "contact time. The Cooper equation converts distance to an estimated maximal oxygen uptake "
        "of 42.4 mL/kg/min.",
    )
    y = doc.para(
        y + 7,
        "Siim Land’s ranking includes maximal oxygen uptake. That qualified both the estimate and "
        "the distance as indicators of aerobic fitness. We found no match for ground contact time.",
    )
    y = doc.note(
        y + 7,
        "This rule favors tests familiar to the selected authors. We had only partial access to some sources.",
    )
    y = split_next(doc, s, 8, y, "Evidence specific to the measurement")
    y = doc.para(
        y,
        "At this step each measurement needed a dedicated systematic review or meta-analysis. "
        "A separate meta-analysis within a broader review also qualified. A review of the "
        "distance test cannot establish the accuracy of the oxygen uptake formula.",
    )
    y = doc.table_title(y + 14, "Three measurements from a single twelve-minute run")
    y = doc.table(
        y - 3,
        ["Measurement", "Recognition", "Dedicated review", "After Step 8"],
        [
            ["Ground contact time", "No", "Unexamined", "Excluded in Step 7"],
            ["Estimated oxygen uptake", "Yes", "None verified", "Excluded in Step 8"],
            ["Distance run", "Yes", "Yes", "Eligible"],
        ],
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
    measured = sum(i["status"] == "Measured" for i in dataset("availability"))
    samples = [
        h
        for side in SIDES
        for h in (s[side]["path"]["train"], s[side]["audit"]["all"], s[side]["later"]["all"])
    ]
    people = sum(h["n"] for h in samples)
    deaths = sum(h["deaths"] for h in samples)
    y = doc.begin(
        header(9),
        "Age profiles and mortality follow-up",
        "We required readings across adult ages and person-level linkage to all-cause mortality. "
        "Different studies could supply the two types of evidence. From this step on, "
        "we assessed men and women independently.",
    )
    y = doc.para(
        y,
        f"We found quantitative data for {measured} of {s.survivors[7]} candidates. "
        "For an age profile we required a span of at least 12 years, starting before 30 and "
        "reaching at least 45, or a separate reference for younger adults.",
    )
    y = doc.heading(y + 10, "When two studies can supply the evidence")
    y = doc.para(
        y,
        "A Chilean study reported times for five fast chair rises by age. Two Costa Rican cohorts "
        "timed older adults and recorded subsequent deaths. We accepted the speed test despite "
        "uncertainty about the final position in Costa Rica. We excluded a US version timed at "
        "usual pace. For the 12-minute Cooper run, we found distances by age but lacked linked survival data.",
    )
    y = doc.heading(y + 10, "Who contributed to the combined models")
    y = doc.para(
        y,
        f"US, Costa Rican and Japanese studies linked {s.linked:,} adults aged 20–79 to survival "
        f"records ({s.deaths:,} deaths). The combined models from Step 13 required at least one "
        f"observed candidate term for that sex. This excluded {s.linked - people:,} participants "
        f"({s.deaths - deaths:,} deaths), leaving {people:,} people and {deaths:,} deaths.",
    )
    y = doc.para(
        y + 5,
        f"In each of {s.survey_count} samples we reserved about 30% of participants for an internal test. "
        "We set aside two later US surveys (2015–18) in full. We used the rest to screen "
        "measurements, fit age curves and choose the equations (development sample).",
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
        "Pairs compare peers in the same survey when one died before the other’s last follow-up "
        "(Step 12). Some US follow-up times were altered for privacy [3–6]. Each individual test "
        "uses its own subset. We had seen earlier results in both test samples, so the new results are exploratory.",
    )
    sex_counts(doc, s, 9, y + 7)
    bottom(
        doc,
        y + 24,
        ("Cohorts, linkage and protocols", doc.source("docs/cohorts.md")),
        ("Chilean reference and chair protocol", reader(doc.info, "test/911")),
    )


def trajectories(doc, s):
    y = doc.begin(
        header(10),
        "Age trends in blood pressure",
        "After allowing for development or a plateau, we required a sustained rise or fall. "
        "We excluded flat or erratic profiles and reversals that persisted well before death.",
    )
    y = doc.para(
        y,
        "We fitted weighted median curves by sex, allowing for differences between surveys. "
        "We judged the shapes by visual inspection. Systolic pressure rose across adulthood. "
        "Diastolic pressure rose until middle age and then fell.",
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

    y = doc.note(
        y,
        "Each age represents different people. Dots mark the highest fitted diastolic pressure. "
        "These data cannot establish how an individual’s pressure changed over time.",
    )
    y = doc.heading(y + 9, "Testing whether the downturn was confined to the years before death")
    y = doc.para(
        y,
        "Illness preceding death could depress readings at older ages. We fitted the earlier "
        "surveys twice, first with all eligible people and then with only those known to have "
        "survived at least 15 years after the exam.",
    )
    y = doc.table_title(y + 11, "Age at the diastolic maximum, in years")
    y = doc.table(
        y - 4,
        ["Sex", "All surveys", "Earlier surveys", "Earlier surveys, survivors"],
        [
            [side.title(), *[peak(i, group) for group in ("reference", "early", "survivors")]]
            for i, side in enumerate(SIDES, 1)
        ],
        [76, 104, 145, 195],
        rh=20,
    )
    y = doc.para(
        y + 22,
        "The downturn persisted. We excluded diastolic pressure in both sexes and kept systolic "
        "pressure. Selecting survivors changes who contributes to the curve. This check cannot "
        "identify the cause of a reversal.",
    )
    sex_counts(doc, s, 10, y + 8)
    bottom(
        doc,
        y + 22,
        ("Compare the diastolic curves", reader(doc.info, "test/8")),
        ("All age trends and decisions", reader(doc.info, "step-10")),
    )


def direction(doc, s):
    y = doc.begin(
        header(11),
        "Interpreting the direction of change",
        "An increase with age could qualify only if higher values were clearly unfavorable over "
        "the range of the fitted medians. A decrease required the opposite judgment. "
        "We excluded ambiguous cases before the individual mortality test.",
    )
    y = doc.para(
        y,
        "Systolic pressure and C-peptide both rose with age. Higher pressure was unfavorable "
        "over the observed range. C-peptide reflects insulin production. A lower value could "
        "mean the body needs less insulin or the pancreas can no longer produce enough.",
    )
    y = doc.table_title(y + 16, "Fitted medians and expected direction of mortality risk")
    samples = [
        (7, "Systolic pressure", "mmHg", 0),
        (847, "C-peptide", "nmol/L", 2),
        (53, "Best grip", "kgf", 1),
    ]
    profiles = {
        (r["sex"], r["metric"]): r["reference"]
        for r in dataset("profiles")
        if r["metric"] in (7, 847, 53)
    }
    rows = []
    for k, title, unit, digits in samples:
        for i, side in enumerate(SIDES, 1):
            phase = s.phase[i, k]
            r = profiles[i, k]
            scores = [r["values"][age - r["start"]] for age in (35, 50, 65)]
            decision = (
                ("Higher" if phase["sign"] == 1 else "Lower") + " value unfavorable"
                if phase["r10"]
                else "Ambiguous, excluded"
            )
            rows.append(
                [
                    title + " (" + unit + ")",
                    side.title(),
                    *[f"{x:.{digits}f}" for x in scores],
                    decision,
                ]
            )
    y = doc.table(
        y - 4,
        ["Fitted median", "Sex", "At 35", "At 50", "At 65", "Judgment"],
        rows,
        [134, 61, 50, 50, 50, 175],
        right=[2, 3, 4],
        rh=22,
        fs=9.05,
    )
    y = doc.note(
        y + 16,
        "Medians come from the development sample. Grip is the best available effort in kilograms "
        "of force (kgf). The judgments in the last column specify the direction tested in Step 12.",
    )
    y = doc.heading(y + 13, "Limits of the judgment")
    y = doc.para(
        y,
        "The pressure decision applies to the range covered by the age trend. It says little "
        "about the risk at unusually low pressure. Likewise, a decline in grip strength need "
        "not imply a constant benefit for each extra kilogram of force. We allowed the fitted "
        "mortality curves to bend or flatten in Step 18.",
    )
    y = doc.para(
        y + 6,
        "Resting heart rate declined with age in both sexes. Treating the typical younger "
        "reading as the target would favor a faster pulse. We excluded this measurement "
        "because the age trend ran counter to the direction we judged favorable.",
    )
    y = doc.para(
        y + 6,
        f"This criterion removed {s.survivors[9] - s.survivors[10]} measurements from consideration. "
        "Some could still predict mortality. We required an interpretable direction because "
        "the study began as a search for potential health targets.",
    )
    sex_counts(doc, s, 11, y + 10)
    bottom(
        doc,
        y + 29,
        ("C-peptide   /   Evidence for the decision", reader(doc.info, "test/847")),
        ("Open all judgments on direction", reader(doc.info, "step-11")),
    )


def peers(doc, s):
    y = doc.begin(
        header(12),
        "Measuring survival concordance",
        "The C-index is the weighted fraction of comparable pairs ranked correctly. We compared "
        "people of the same sex, age in completed years and survey wave. One had to die before "
        "the other’s last known follow-up.",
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
        "A had higher systolic pressure than B and died while B was still alive. The pressure "
        "ranking was correct for that pair. C had the highest pressure, but her record ends "
        "after two years. Neither comparison involving C has a known outcome.",
    )
    y = doc.heading(y + 14, "How to read the C-index")
    y = doc.para(
        y,
        "We counted a correct ordering as one point, a tie in the measurement as half and an "
        "incorrect ordering as zero. We weighted pairs by the product of the two survey weights "
        "after scaling within surveys.",
    )
    y = doc.para(
        y + 6,
        "Chance gives C = 0.50. A C-index of 0.60 earns 60% of the available points. "
        "It gives no probability that an individual will die within a given time.",
    )
    y = doc.heading(y + 14, "Eligibility at the examination")
    lo = s.phase[1, 53]["first_age"]
    y = doc.para(
        y,
        "Eligibility began with the five-year age interval containing "
        f"its fitted peak or trough. Men qualified for the grip analysis from age {lo}. A documented "
        "late reversal could set a maximum age at examination. We retained all subsequent follow-up.",
    )
    y = doc.note(
        y + 8,
        "Each pair enters once, though one person can enter many pairs. We allowed for this dependence "
        "and for survey strata and sampling units in the intervals. Time to the last follow-up can "
        "affect which comparisons are available [8,18,19].",
    )
    bottom(
        doc,
        y,
        ("Matching and uncertainty", doc.source("docs/criteria.md")),
        ("People, deaths and comparable pairs", doc.source("docs/eligibility.md")),
    )


def single(doc, s):
    y = doc.begin(
        header(12, "Individual results"),
        "Mortality ranking by individual tests",
        f"We tested {s.phases['summary']['r10']['men']} measurements in men and "
        f"{s.phases['summary']['r10']['women']} in women. To limit false discoveries, we adjusted "
        "two-sided P values within each sex using Benjamini–Hochberg [9]. We required C above "
        "0.50 in the specified direction and an adjusted P value of 0.05 or less.",
    )

    def small_p(p):
        return "<0.0001" if p < 0.0001 else f"{p:.4f}"

    records = [
        (7, "Systolic pressure"),
        (53, "Best grip"),
        (7074, "Sum of both hands"),
        (911, "Five chair rises"),
        (135, "ESR"),
    ]
    rows = []
    for i, side in [(2, "Women"), (1, "Men")]:
        for k, label in records:
            a = s.single[i, k]
            rows.append(
                [
                    side,
                    label,
                    f"{a['deaths']:,}",
                    interval(a),
                    small_p(a["q"]),
                    "Kept" if a["pass"] else "Out",
                ]
            )
    y = doc.table_title(y + 9, "Selected measurements in the development sample")
    y = doc.table(
        y - 2,
        ["Sex", "Measurement", "Deaths", "C (95% CI)", "Adj. P", "Result"],
        rows,
        [61, 126, 63, 151, 66, 53],
        fs=8.8,
        hs=8.1,
        rh=18.7,
        right=[2, 3, 4],
        emphasis=[0, 2],
    )
    y = doc.note(
        y + 14,
        "Each row uses observed readings in its own age window. The 95% confidence intervals (CI) "
        "apply to individual estimates. ESR is the erythrocyte sedimentation rate.",
    )
    y = doc.heading(y + 12, "Why only one of two grip measures qualified in women")
    y = doc.para(
        y,
        f"In women, grip summed across hands had a higher C-index than pressure "
        f"({s.single[2, 7074]['c']:.3f} versus {s.single[2, 7]['c']:.3f}). The samples differed. "
        f"The grip analysis included {s.single[2, 7074]['deaths']:,} deaths compared with "
        f"{s.single[2, 7]['deaths']:,} for pressure. The wider grip interval extends down to "
        f"{s.single[2, 7074]['lo']:.5f}, which rounds to 0.500. Its adjusted P value exceeded 0.05.",
    )
    y = doc.para(
        y + 6,
        "The best single effort was also available in Costa Rica. It qualified in "
        "both sexes. The two-hand sum later beat chance in the women’s internal test. That "
        "exploratory result did not reverse the exclusion.",
    )
    y = doc.note(
        y + 7,
        f"{s.screening['summary']['both']} measurements passed in both sexes. The other "
        f"{s.screening['summary']['either'] - s.screening['summary']['both']} qualified in only one.",
    )
    sex_counts(doc, s, 12, y + 5)
    bottom(
        doc,
        y + 23,
        ("All individual results", reader(doc.info, "step-12")),
        ("What happened in the test sample", "#supplementary"),
    )
