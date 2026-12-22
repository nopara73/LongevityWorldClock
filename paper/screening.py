"""The inventory and the decisions leading to individual survival tests."""

from collections import Counter

from lwc.files import lines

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
    14: "direct",
    15: "scorecard",
}


def header(n, label=None):
    return f"Step {n}   /   {label or CHAPTERS[n - 1][2]}"


def evidence(doc, n):
    return doc.source(f"docs/{CHAPTERS[n - 1][1]}.md")


def tally(s, step):
    if step <= 8:
        return [f"{s.survivors[step - 1]:,}"]
    if step <= 12:
        summary = s.screening["summary"] if step == 12 else s.phases["summary"][f"r{step - 1}"]
        return [str(summary[k]) for k in (*SIDES, "either")]
    if step == 13:
        return [f"{s.n_inputs(side)} inputs" for side in SIDES]
    if step == 14:
        return [f"{s[side]['audit']['measured']['n']:,}" for side in SIDES]
    return [f"{s[side]['demo']['years']:.1f} y" for side in SIDES]


def design(doc, s):
    doc.begin(
        "Contents   /   Results at a glance",
        "What we can learn from one visit",
        "DunedinPACE used repeated examinations over 20 years to estimate how quickly people "
        "changed. We used a single examination and subsequent survival. That lets us ask which "
        "measurements predict earlier death. It cannot tell us how fast a particular person is aging.",
    )
    y = 163
    for i, (title, _, _) in enumerate(CHAPTERS, 1):
        if i in GROUPS:
            if i != 1:
                y += 10
            doc.text(L, y, GROUPS[i], TB, 14.6, INK)
            labels = {
                1: ["Entries left"],
                3: ["Left"],
                7: ["Left"],
                9: ["Men", "Women", "Either"],
                13: ["Men", "Women"],
            }[i]
            for j, label in enumerate(labels):
                doc.text(R - 44 - 52 * (len(labels) - 1 - j), y, label, SB, 8.2, SLATE, "right")
            doc.text(R, y, "Page", SB, 8.2, SLATE, "right")
            doc.line(L, y + 6, R, y + 6, INK, 0.8)
            y += 23
        section = PAPER_CHAPTERS[i]
        doc.text(L, y, f"{i:02}", SB, 8.8, TEAL)
        doc.text(
            L + 21, y, title, S, 9.45, INK, limit=310 if 9 <= i <= 12 else 345, url="#" + section
        )
        results = tally(s, i)
        for j, label in enumerate(results):
            doc.text(
                R - 44 - 52 * (len(results) - 1 - j),
                y,
                label,
                SB,
                8.65,
                TEAL if j == len(results) - 1 or not 9 <= i <= 12 else SLATE,
                "right",
                limit=50,
                url=evidence(doc, i),
            )
        doc.text(R, y, doc.sections[section], S, 9, INK, "right", url="#" + section)
        doc.line(L, y + 7, R, y + 7)
        y += 21
    y = doc.note(
        y + 1,
        "Click a title to go to that page, or a number in the results columns to open its evidence. "
        "The first row counts individual names. Step 2 defines the units we count from then on. "
        "From Step 9, a test can qualify in just one sex. Either counts it once even if it passed in both.",
    )
    y = doc.note(
        y + 4,
        "In the last three rows we show the number of readings in the equation, the number of internal "
        "test participants with all readings measured and the ages of two fictional people.",
    )
    y = doc.kicker(y + 14, "Supporting analyses")
    for j, (section, label) in enumerate(
        [
            ("changes", "Revised screening"),
            ("men", "All fitted curves"),
            ("parameters_men", "Equations"),
            ("references", "Sources"),
        ]
    ):
        doc.jump([L, L + 162, L + 301, R][j], y, section, label, "right" if j == 3 else "left")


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
    counts = tally(s, n)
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
        "What a survey leaves out",
        "Start with the 2011–14 US health surveys and you can study grip strength. "
        "Start a few years earlier and you can study thigh circumference instead. "
        "The choice of survey has already decided between them.",
    )
    y = doc.para(
        y,
        "We began with a list of measurements [7] drawn from population studies, lab catalogues, "
        "clinical guidance, consumer devices and fitness tests. To find gaps in the first "
        "8,900 names, we compared them with four more lists. We ignored punctuation, accents, "
        "spacing and case.",
    )
    y = doc.table_title(y + 12, "Which names were already on the list?")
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
        "NHANES is the US National Health and Nutrition Examination Survey. A synonym can hide a match. "
        "A single protocol may cover several tests. We investigated selected gaps and read the protocols.",
    )
    y = doc.heading(y + 13, "One test of smell hid another")
    y = doc.para(
        y,
        "Recognizing the smell of coffee and detecting the faintest trace of an odor are different "
        "abilities. We had recorded odor identification and missed the detection threshold. "
        "Both appeared in a source we had already used.",
    )
    y = doc.para(
        y + 6,
        f"The search added {s.catalogue_additions} candidates. We also brought back "
        f"{s.screen['backfilled'] + s.screen['later_candidates']} names from later steps. "
        f"Of these, {s.screen['later_candidates']} needed their own decisions. The rest point to earlier entries.",
    )
    y = doc.heading(y + 12, f"Where the {s.dna_scale} comes from")
    y = doc.para(
        y,
        f"The dbSNP catalogue lists {s.variant_ids:,} variant identifiers. A reference genome has roughly "
        f"{s.cpg_sites / 1e6:.1f} million sites called CpGs where methylation can be measured. "
        "A genotype and a methylation fraction give different information even at the same location.",
    )
    y = doc.para(
        y + 5,
        f"We recorded these possibilities as families. The {s.screen['inventory_rows']:,} inventory rows "
        f"contain {s.screen['family_rows']} such families and {s.screen['raw']:,} individual entries. "
        "We applied a shared decision only where one rule covered the family. Inherited variants "
        "are fixed. Acquired variants need a separate decision.",
    )
    y = doc.note(
        y + 5,
        "We cannot add overlapping catalogues to get a count of every possible human measurement. "
        "Only the individual entries enter the arithmetic on the next page.",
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
        "Six squeezes, two answers",
        "Two people squeeze a dynamometer three times with each hand. "
        "The first person produces the strongest single effort. The second has the larger sum. "
        "A list that just says “grip strength” has left out a decision.",
    )
    y = doc.table_title(y + 3, "Illustrative grip readings in kilograms of force")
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
        "We kept both quantities. We merged two descriptions if applying them to the same "
        "observations always gives the same result after unit conversion. A pulse counted for "
        "30 seconds and doubled is one way to report beats per minute.",
    )
    y = doc.para(
        y + 6,
        "We also treated standard and high-sensitivity assays for C-reactive protein as measurements "
        "of one concentration. The assays can disagree near their detection limits.",
    )
    y = doc.heading(y + 14, "Numbers can still be opinions")
    y = doc.para(
        y,
        "Asking people to rate their health from one to ten gives a number. It still records "
        "their judgment. We excluded ratings and scores that depend on them. We also set aside "
        "facts about the examination itself, such as the time spent measuring blood pressure.",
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
        "We could split one entry into several readings. We kept the original names so that "
        "someone looking up “blood pressure” can still find both the systolic and diastolic decisions.",
    )
    bottom(
        doc,
        y,
        ("Look up splits, ratings and merges", reader(doc.info, "step-2")),
        ("How the two grip tests performed", "#inventory_audit"),
    )


def age_and_behavior(doc, s):
    split_start(doc, 3, "Age and behavior")
    y = split_title(doc, s, 3, 65, "Age can enter through a lab report")
    y = doc.para(
        y,
        "Take two people of the same sex with identical blood results. One is 35, the other 65. "
        "The laboratory can give them different estimates of kidney filtration, because a common "
        "equation uses age. A clock that takes that estimate has already learned something about "
        "their birthdays.",
    )
    y = doc.para(
        y + 6,
        "We kept the concentration of cystatin C itself. We excluded age-based estimates of filtration, "
        "clinical PhenoAge and heart-rate zones defined using an age-predicted maximum.",
    )
    y = doc.para(
        y + 6,
        "Age can enter before a test even starts. In UK Biobank the cycle test uses age to "
        "set the maximum workload. Two equally capable riders could finish the prescribed test "
        "at different loads. We excluded that result.",
    )
    y = doc.note(
        y + 5,
        "We also set aside proprietary scores when we could not verify that the formula "
        "works without age. Some of these scores may in fact be age-free.",
    )
    y = doc.heading(y + 14, "Where we still use age")
    y = doc.para(
        y,
        "A test that reveals only someone’s age might predict who dies first at 35 versus 65. "
        "Give it two 55-year-olds and the advantage disappears. We used the second comparison "
        "to test mortality prediction.",
    )
    y = split_next(doc, s, 4, y, "A week of rain can lower a step count")
    y = doc.para(
        y,
        "It needn’t change how far someone can run. In the Cooper test we give everyone the "
        "same instruction. Cover as much distance as you can in twelve minutes. The distance "
        "records what you could do under those conditions.",
    )
    y = doc.table_title(y + 15, "How we separated habits from measured capacity")
    y = doc.table(
        y - 3,
        ["Excluded", "Kept at this step", "What the second reading captures"],
        [
            ["Daily step count", "Twelve-minute run", "Distance in a fixed test"],
            ["Workouts per week", "Grip strength", "Force in a maximal effort"],
            ["Protein intake", "Limb muscle estimate", "Body composition"],
        ],
        [136, 152, 232],
        rh=22,
        right=[],
        fs=9.4,
    )
    y = doc.para(
        y + 24,
        "We made a broader judgment here. We set aside markers used mainly to record exposure. "
        "That excluded cotinine as a measure of nicotine intake, but also blood lead. "
        "People can have little control over exposure in their environment. This choice "
        "can discard useful information about their health.",
    )
    bottom(
        doc,
        y,
        ("Step 3   /   All decisions about age", evidence(doc, 3)),
        ("Step 4   /   Behavior and exposure", evidence(doc, 4)),
    )


def practical(doc, s):
    split_start(doc, 5, "Modifiability and access")
    y = split_title(doc, s, 5, 65, "Why height survives inside a ratio")
    y = doc.para(
        y,
        "For an adult 180 cm tall, a waist of 90 cm gives a ratio of 0.50. "
        "At 81 cm it gives 0.45. We can observe a change in the ratio even if height "
        "stays the same for the rest of that person’s life.",
    )
    y = doc.para(
        y + 7,
        "We left out measurements an adult has little practical prospect of changing, including "
        "height on its own, inherited variants and lipoprotein(a). We treated the last as a "
        "judgment about the effort involved. Where the evidence for change was uncertain, "
        "we generally let the measurement continue.",
    )
    y = doc.para(
        y + 7,
        "Using the ratio still requires someone to "
        "measure height. We count both readings when deciding how small an equation can be.",
    )
    decisions = list(lines("decisions"))
    rejected_by_reason = Counter(
        r["change"] for r in decisions if "change" in r and "access" not in r
    )
    eye, genetic, bone = (rejected_by_reason[k] for k in ("eye_structure", "germline", "skeleton"))
    y = doc.table_title(y + 15, "Where practical modifiability ruled out a measurement")
    y = doc.table(
        y - 3,
        ["Eye anatomy or optics", "Inherited DNA", "Skeletal dimensions", "Other reasons", "Total"],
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
        "These counts follow the first reason we recorded. Glasses can improve vision while "
        "leaving the shape of the eye unchanged. A score based on inherited variants can stay "
        "fixed even as a person’s risk changes.",
    )
    y = split_next(doc, s, 6, y, "What a dentist will actually give you")
    y = doc.para(
        y,
        "An earlier equation needed mean gum attachment loss. A dentist can check your gums, "
        "but a routine visit rarely gives you the average loss across the required sites. "
        "You could walk out with a diagnosis and still have an empty box on the calculator.",
    )
    y = doc.para(
        y + 6,
        "We required the exact reading, or all its ingredients, with the effort of a routine blood "
        "test, an ordinary clinic or gym visit, or a home measurement. We allowed basic spirometry, "
        "grip strength and cystatin C. We excluded DXA scans, cardiac troponin T and direct "
        "measurement of oxygen uptake during maximal exercise.",
    )
    routes = Counter(r["access"] for r in decisions if "access" in r and "recognition" not in r)
    rejected = s.survivors[4] - s.survivors[5]
    y = doc.heading(y + 15, "The largest cut in the search")
    y = doc.para(
        y,
        f"Of {rejected:,} exclusions here, {routes['Proteomic readout']:,} required protein profiling "
        f"and {routes['Imaging or scan']:,} required imaging. Even an ordinary test can be "
        "hard to obtain in a particular place. Someone else drawing the line at a different cost "
        "would start the next step with a different list.",
    )
    y = doc.note(
        y + 8,
        "Sleep regularity illustrates the problem. A wearable can show a score without "
        "giving you the minute-by-minute record needed to calculate the same index as a survey [14,15].",
    )
    bottom(
        doc,
        y,
        ("Step 5   /   What can change", evidence(doc, 5)),
        ("Step 6   /   Routes to a measurement", evidence(doc, 6)),
    )


def literature(doc, s):
    split_start(doc, 7, "Recognition and dedicated reviews")
    y = split_title(doc, s, 7, 65, "One run gives three measurements")
    y = doc.para(
        y,
        "A runner covers 2,400 metres in twelve minutes. A watch records the cadence. "
        "The distance also gives an estimate of maximal oxygen uptake (VO2max). "
        "All three numbers are easy to get.",
    )
    y = doc.para(
        y + 6,
        f"We looked in {s.screen['documents']} sources for a reason someone had already singled out "
        "each measurement or the ability it represents. We included clinical guidelines, sports "
        "recommendations and personal protocols. Even advice against using a test could count.",
    )
    y = doc.para(
        y + 6,
        "Siim Land’s ranking discusses VO2max. We accepted the timed run and the oxygen uptake "
        "estimate as ways to assess aerobic fitness. We found no equivalent match for running "
        "cadence. The rule gives familiar tests an advantage, especially ones popular with the "
        "people whose lists we chose.",
    )
    y = doc.note(
        y + 7,
        "A missed match remains possible. Some sources were available only in part. "
        "We kept a record of the particular source credited to each measurement.",
    )
    y = split_next(doc, s, 8, y, "A review of the distance or of the formula?")
    y = doc.para(
        y,
        "The Cooper equation converts those 2,400 metres to about 42.4 mL/kg/min. "
        "The claim that a person can repeat a distance is different from the claim that "
        "this conversion accurately estimates their oxygen uptake.",
    )
    y = doc.table_title(y + 13, "What survived from the same twelve minutes")
    y = doc.table(
        y - 3,
        ["Measurement", "Recognition", "Dedicated review", "First exclusion"],
        [
            ["Running cadence", "No", "Unexamined", "Step 7"],
            ["Estimated VO₂max", "Yes", "None verified", "Step 8"],
            ["Distance run", "Yes", "Yes", "Step 9"],
        ],
        [142, 106, 143, 129],
        right=[],
        rh=21,
    )
    y = doc.para(
        y + 23,
        "We found a review of the distance test in young people. We couldn’t verify one dedicated "
        "to this conversion. We required a systematic review or meta-analysis of the measurement "
        "itself. A dedicated meta-analysis inside a broader review counted.",
    )
    y = doc.para(
        y + 6,
        "The subject of the review mattered more than the disease. Erythrocyte sedimentation "
        "rate (ESR) qualified through a review of malaria severity. Its usefulness for predicting "
        "death among peers was still an open question.",
    )
    docs = {r["metric"]: r for r in lines("reviews")}
    bottom(
        doc,
        y,
        ("Cooper test   /   Review", docs[39]["reference"]),
        ("ESR and malaria   /   Review", docs[135]["reference"]),
    )


def cohort(doc, s):
    y = doc.begin(
        header(9),
        "One test, two sources of evidence",
        "We could find out how far young people ran in twelve minutes. "
        "We couldn’t get their run distances, ages and subsequent survival in a usable "
        "cohort. The Cooper run stopped here.",
    )
    y = doc.heading(y, "Chair rises in Chile and Costa Rica")
    y = doc.para(
        y,
        "In Chile, researchers timed healthy adults standing up and sitting down five times. "
        "They reported typical times by age. In Costa Rica, two studies timed older people "
        "and followed them for years. We could test whether a slower time predicted earlier "
        "death there. Each person’s time had to belong to their own survival record.",
    )
    y = doc.para(
        y + 5,
        "Both protocols called for speed. Costa Rica’s public form leaves the finishing position "
        "unclear. We kept that uncertainty and excluded a US version performed at a usual pace.",
    )
    y = doc.note(
        y + 6,
        "For a local age curve we required observations starting before 30, reaching 45 or beyond, "
        "with at least 12 years of span. We allowed a separate young reference such as Chile’s. "
        "We required linked survival data for the measurement in each sex evaluated.",
    )
    y = doc.heading(y + 12, "Who supplied the evidence")
    y = doc.para(
        y,
        f"The US, Costa Rican and Japanese surveys linked {s.linked:,} people aged 20–79 to "
        f"follow-up ({s.deaths:,} deaths) before test-specific exclusions [3–6]. "
        f"In each of {s.survey_count} samples we reserved about 30% of participants for testing "
        "using a fixed split of identifiers. We set aside two later US waves (2015–18) in full.",
    )
    y = doc.table_title(y + 12, "Participants contributing to the combined models")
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
        y + 13,
        "The last column gives median follow-up. We counted pairs in which one person died while "
        "the other was still under observation. Step 12 explains the matching. Individual tests "
        "use different subsets. Some US follow-up times were altered for privacy.",
    )
    y = doc.para(
        y + 7,
        "We used the development sample to choose the measurements, inspect the age curves and fit "
        "the equations. We had seen earlier results in both test samples. The comparisons are exploratory.",
    )
    sex_counts(doc, s, 9, y + 7)
    bottom(
        doc,
        y + 24,
        ("Surveys, measurements and linkage", reader(doc.info, "surveys")),
        ("Chilean reference and chair protocol", reader(doc.info, "test/911")),
    )


def trajectories(doc, s):
    y = doc.begin(
        header(10),
        "The two readings from the same cuff",
        "The top number on a blood pressure monitor generally rises across adulthood. "
        "The bottom number rises and then falls. The difference cost the second reading its "
        "place in the mortality test.",
    )
    y = doc.para(
        y,
        "We fitted age curves and allowed time for development. "
        "Grip strength, for example, rose into the thirties. We then looked for a sustained rise "
        "or fall. A flat curve, an erratic one or a persistent reversal left us without a trend to test.",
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
        "The curves show fitted medians by sex, allowing surveys to differ in their overall levels. "
        "Each age represents different participants. We inspected the curves visually. The dots "
        "locate the highest fitted diastolic reading.",
    )
    y = doc.heading(y + 9, "The downturn among people who lived another 15 years")
    y = doc.para(
        y,
        "An illness preceding death might change the reading. To check this possibility we kept "
        "surveys with long follow-up and fitted their curves twice. The second fit included only "
        "people known to be alive 15 years after the exam.",
    )
    y = doc.table_title(y + 11, "Age at the diastolic maximum, in years")
    y = doc.table(
        y - 4,
        ["Sex", "All surveys", "Earlier surveys", "15-year survivors there"],
        [
            [side.title(), *[peak(i, group) for group in ("reference", "early", "survivors")]]
            for i, side in enumerate(SIDES, 1)
        ],
        [76, 104, 145, 195],
        rh=20,
    )
    y = doc.para(
        y + 22,
        "The peak barely moved. We dropped diastolic pressure in both sexes and kept systolic "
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
        "When a lower reading has two meanings",
        "C-peptide tells us about insulin production. A lower value could mean a person needs "
        "less insulin. It could also mean their pancreas can no longer make enough. "
        "The age curve alone cannot tell us which interpretation to choose.",
    )
    y = doc.para(
        y,
        "Before looking at deaths, we recorded whether lower or higher readings usually looked "
        "favorable over the range traced by the age curve. A rise had to have a clear unfavorable "
        "interpretation. So did a fall. We made these judgments separately for men and women.",
    )
    y = doc.table_title(y + 16, "A similar age trend can lead to different decisions")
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
                ("Higher" if phase["sign"] == 1 else "Lower") + " predicts earlier death"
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
        ["Fitted median", "Sex", "At 35", "At 50", "At 65", "Decision before the test"],
        rows,
        [134, 61, 50, 50, 50, 175],
        right=[2, 3, 4],
        rh=22,
        fs=9.05,
    )
    y = doc.note(
        y + 16,
        "Values come from the development curves. The last column gives the prediction we planned to test. "
        "For grip we used the best available effort. A kilogram of force is abbreviated kgf.",
    )
    y = doc.heading(y + 13, "A direction needs a range")
    y = doc.para(
        y,
        "A weaker grip means less force under the same test. For systolic pressure we judged the "
        "rise over the observed age range unfavorable using blood pressure guidance. That judgment "
        "gives us no reason to reward very low pressure or to assume every extra kilogram of force "
        "has the same value.",
    )
    y = doc.para(
        y + 6,
        "We also set aside serum creatinine. Low values can accompany better kidney filtration "
        "or less muscle. We could still use urine creatinine to express urine albumin relative "
        "to the concentration of the sample.",
    )
    y = doc.para(
        y + 6,
        f"We lost {s.survivors[9] - s.survivors[10]} measurements here. We wanted a target someone "
        "could interpret. That choice can cost us a useful predictor even when the age curve is clear.",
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
        "Only one pair counts",
        "Three women enter the same survey at age 55. The first dies after four years. "
        "We last hear from the second after six years and the third after two. "
        "Of the three possible comparisons, we can settle only one.",
    )
    y = doc.figure(y + 7, "Three fictional records from the same examination year")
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
        "A had higher pressure than B. Our prediction was that A would die first. "
        "B was still alive at year four, so pressure gets this pair right. C had the highest "
        "pressure, but we have no idea whether she was alive at year four. Neither comparison "
        "involving C earns a win or a loss.",
    )
    y = doc.heading(y + 15, "How we counted")
    y = doc.para(
        y,
        "We compared people of the same sex, examination age in completed years and survey wave. "
        "One had to die before the other person’s last known follow-up. "
        "A tie in the measurement earned half a point. We weighted each pair by the product "
        "of its members’ survey weights after scaling within surveys.",
    )
    y = doc.para(
        y + 6,
        "The weighted share ranked correctly is the C-index. Random guessing gives 0.50. "
        "A value of 0.60 means 60% credit on the available comparisons. It tells us nothing "
        "about how many of those people died in any particular year.",
    )
    y = doc.heading(y + 15, "We restricted age once, at the exam")
    lo = s.phase[1, 53]["first_age"]
    y = doc.para(
        y,
        f"For example, the best-grip comparison in men began at age {lo}. We used the start of "
        "the fitted peak bracket. If an age curve reversed late, we could also set a last age "
        "for the measurement. Every participant we included kept all subsequent follow-up.",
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
        "The larger result that missed the cut",
        "In women, the sum of both hands ranked more pairs correctly than systolic pressure. "
        "We kept pressure and dropped the sum. The difference is easiest to see in the number of deaths.",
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
    y = doc.table_title(y + 4, "Selected tests in development, using observed readings")
    y = doc.table(
        y - 2,
        ["Sex", "Measurement", "Deaths", "C (95% interval)", "Adj. P", "Result"],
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
        "Each row uses that test’s participants and age window. Differences across rows can reflect who took "
        "the test. The intervals describe individual estimates. ESR is erythrocyte sedimentation rate.",
    )
    y = doc.para(
        y + 9,
        f"The women’s pressure test had {s.single[2, 7]['deaths']:,} deaths. Both hands were available for "
        f"just {s.single[2, 7074]['deaths']:,}. The lower limit for the sum was {s.single[2, 7074]['lo']:.5f}, just below chance. "
        "Costa Rica also supplied results for the best single effort. That definition passed in both sexes.",
    )
    y = doc.para(
        y + 5,
        f"We ran {s.phases['summary']['r10']['men']} tests in men and {s.phases['summary']['r10']['women']} in women. "
        "With that many chances, even useless tests can get lucky. We adjusted the two-sided P values "
        "together within each sex using the Benjamini–Hochberg procedure [9]. We required an adjusted "
        "value of 0.05 or less and a C-index above chance in the direction we had specified.",
    )
    y = doc.para(
        y + 6,
        "The two-hand sum in women did beat chance in the internal test. Using that result to "
        "rescue the sum would let the test sample choose the predictors it was meant to judge. "
        "We kept the original decision.",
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
