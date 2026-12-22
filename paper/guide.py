"""The eight short steps connect to the same release's interactive study."""

from collections import Counter
from textwrap import dedent
from urllib.parse import quote

from .metadata import RESEARCH, download, reader
from .research import catalogue
from .sources import sources
from .steps import FILTERS, TITLES
from .study import SIDES, interval


def guide(info, study):
    def link(path, title):
        return f"[{title}]({reader(info, path)})"

    def section(slug, body):
        files[f"docs/{slug}.md"] = dedent(body).strip() + "\n"

    def round_row(i, title, slug="lost"):
        return f"| {link(f'r{i}', title)} | {link(f'r{i}/kept', f'{cnt[i]:,}')} | {link(f'r{i}/{slug}', f'{cnt[i - 1] - cnt[i]:,}')} |"

    def age_row(i, title):
        r = bysex[i]
        m, w = (link(f"r{i}/kept?sex={s}", r[s]) for s in SIDES)
        return f"| {link(f'r{i}', title)} | {m} | {w} | {link(f'r{i}/kept', r['either'])} | {link(f'r{i}/lost', bysex[i - 1]['either'] - r['either'])} |"

    def sides(key):
        return " · ".join(link(f"{key}/{s}", s.title()) for s in SIDES)

    files = {}
    c = catalogue()
    cnt = study.screen["rounds"]
    bysex = {
        7: {"either": cnt[7]},
        8: study.phases["summary"]["r8"],
        9: study.phases["summary"]["r9"],
        10: study.phases["summary"]["r10"],
        11: study.screening["summary"],
    }
    individuals = [x for x in c["raw"].values() if "family" not in x]
    added_entries = [
        x for x in individuals if x.get("origin") in ("Family review", "Catalogue comparison")
    ]
    additions = len(added_entries)
    unmapped = sum(not x["choices"] and "backfill" not in x for x in individuals)
    later = study.screen["backfilled"] + study.screen["later_candidates"]
    counts = Counter(x["domain"] for x in individuals)
    categories = "".join(
        f"| {link('inventory/individual?category=' + quote(k), k)} | {n:,} |\n"
        for k, n in counts.most_common(6)
    )

    def raw_link(k, name):
        return link(f"entry/{k}", name)

    def test(k, name):
        return link(f"test/{k}", name)

    r = study.screen
    section(
        "inventory",
        f"""
    # {TITLES["inventory"]}

    If we want to find the best biomarkers of aging, which ones should we investigate in the first place?

    Start with the 2011–14 US health surveys and you can test handgrip strength. Start a few years earlier and you can test thigh circumference instead. Your choice of survey has already settled which of the two gets a chance.

    We searched population surveys, clinical recommendations, laboratory catalogues, fitness tests, consumer devices and research studies. Just two families, {raw_link(100001, "genetic variants")} and {raw_link(100005, "DNA methylation")}, account for [roughly {study.dna_scale} possible readings](coverage.md#how-big-are-the-groups-we-considered-together).

    **{link("inventory", "Explore the complete inventory →")}** · {link("inventory/backfilled", f"{later} entries found in later steps")} · [Other clocks’ starting points](clocks.md)

    | Largest categories | Individual entries |
    |---|---:|
    {categories.strip().replace(chr(10), chr(10) + "    ")}
    | {link("inventory/individual", f"All {len(counts)} categories")} | **{cnt[0]:,}** |

    The table counts individual entries. Another {link("inventory/families", str(r["family_rows"]) + " rows")} cover whole families. For instance, the same rule excludes every inherited variant because your genotype stays fixed. For {raw_link(100042, "blood chemistry")}, each test needs its own decision.

    Whenever we found another way to measure someone, we added it here. So you’ll find {raw_link(13, "heart rate variability")} alongside {raw_link(9038, "SDNN")} and the other ways we defined it. {raw_link(9206, "Blood pressure")} sits alongside {raw_link(7, "systolic")} and {raw_link(8, "diastolic pressure")}. Counting names would count some results several times. Which ones deserve separate entries in the analysis?

    [Next → {TITLES["filters"]}](filters.md) · [Save the interactive study]({download(info, RESEARCH)})
    """,
    )
    section(
        "filters",
        f"""
    # {TITLES["filters"]}

    A person squeezes a dynamometer three times with each hand. Their best attempts are 40 kgf on the left and 50 on the right. Their {test(53, "best grip")} is 50. Their {test(7074, "combined grip")} is 90. Same six attempts, different answers. We kept both.

    If two calculations on the same observations always agree after unit conversion, we count them once. We also counted {test(1125, "CRP and hs-CRP")} as one concentration measured by assays of different sensitivity. That was a decision about the quantity being measured. The assays can disagree near their detection limits.

    We needed objective readings. Asking people to rate their health from 1 to 10 still asks for an opinion. We dropped scores that depend on such ratings, even when some ingredients came from a lab.

    Of the {link("inventory/individual", f"{cnt[0]:,} names")}, {r["backfilled"]:,} pointed to existing decisions and {link("r1/unmapped", f"{unmapped:,} had no numerical result of their own")}. Splitting broad concepts such as blood pressure turned the remaining {r["represented_seeds"]:,} entries into {r["expanded"]:,} proposed readings.

    We merged {r["decisions"]["alias"]:,} duplicates and removed {r["decisions"]["rating"] + r["decisions"]["retain"] - cnt[1]:,} ratings or scores that rely on judgment. **{link("r1/kept", f"{cnt[1]:,} distinct objective measurements")} remain.**

    {link("r1/split", "Splits")} · {link("r1/different", "Replacements")} · {link("r1/merged", "Merges")} · {link("r1/ratings", "Ratings")} · {link("r1/lost", "Mixed scores")}

    Which of these measurements have people already singled out as worth tracking?

    [Next → {TITLES["recognition"]}](recognition.md)
    """,
    )
    section(
        "recognition",
        f"""
    # {TITLES["recognition"]}

    The {test(39, "Cooper test")} records how far you run in twelve minutes. The {test(6693, "oxygen uptake estimate")} converts that distance into a different number. If a source discusses aerobic fitness, should either test count?

    We kept both. A source could name a reading directly, describe a variant or discuss the ability a test estimates. A match means we found a reason to investigate the measurement. It doesn’t mean the author recommends that particular test.

    Our {link("sources", f"{r['documents']} sources")} include clinical guidelines, sports recommendations and popular longevity protocols. You can see exactly which source we used for {link("r2/kept", "each match")} and {link("r2/lost", "what we couldn’t match")}.

    Out of {cnt[1]:,} measurements, **{link("r2/kept", f"{cnt[2]:,} matched")}** and {cnt[1] - cnt[2]:,} fell out. A different set of sources could give a different list.

    Which of those numbers could someone actually use as a personal target?

    [Next → {TITLES["access"]}](access.md)
    """,
    )
    earlier, removed, restored, added = (
        study.access[k] for k in ("prior", "removed", "restored", "new_pass")
    )
    section(
        "access",
        f"""
    # {TITLES["access"]}

    An {test(116, "estimate of kidney function")} can change on your birthday even if your blood test stays the same. A {test(67, "step count")} measures how much you walked. If you want to know how far you *can* walk, you need a performance test.

    We first removed calculations that require chronological age. We then removed behaviors. The remaining tests still had to be practical, studied and possible to change.

    | Keep it if… | Kept | Removed |
    |---|---:|---:|
    {round_row(3, "It can be calculated without a birthday")}
    {round_row(4, "It measures a state or capacity")}
    {round_row(5, "You can reasonably get the exact result")}
    {round_row(6, "A systematic review or meta-analysis focuses on it")}
    {round_row(7, "An adult can realistically change it")}

    **Access.** Could you leave a routine dental visit with {test(1801, "mean attachment loss")} across the same teeth and sites the study used? An earlier formula required that number. We dropped it. Each reading had to be obtainable at home, at a gym or with the effort of a routine clinic visit or blood test. We included {test(117, "cystatin C")} by design.

    Of {earlier} earlier passes, {link("r5/newlyout", str(removed) + " lost eligibility")}. We {link("r5/restored", "restored " + str(restored))} and accepted {added} of the candidates new to this screen. That leaves **{cnt[5]}**. [Every changed decision](access-changes.md)

    **Evidence.** A dedicated meta-analysis within a broader review counts. A review that uses the test incidentally to study a treatment doesn’t. A missing citation records a gap in our search.

    **Change.** {test(26, "Height")} is effectively fixed in adults. A ratio containing height can still change. This judgment says nothing about whether actively changing a result will prolong life.

    These rules left {cnt[7]} possible targets. To find a youthful reference for each, we needed to see what people of different ages actually measured.

    [Next → {TITLES["surveys"]}](surveys.md) · [Evidence behind the rules](criteria.md)
    """,
    )
    section(
        "surveys",
        f"""
    # {TITLES["surveys"]}

    A single blood pressure measurement gives two numbers. Across adulthood the typical {test(7, "systolic reading")} rises. The {test(8, "diastolic reading")} rises, then falls. If the second number is the same at 35 and 75, which part of that curve should count as aging?

    We needed measurements across adult ages and records of who lived how long after the exam. The same study needn’t supply both. For {test(911, "five fast chair rises")}, a Chilean study helped describe younger adults. Two Costa Rican cohorts followed older adults after the test. Those records also entered our search for combinations.

    We kept the tests for men and women separate, including decisions about which ages to study. [Which studies could we use?](cohorts.md)

    Of {cnt[7]} candidates, {bysex[8]["either"]} had usable data for at least one sex. Missing data cost us {test(6462, "one widely recorded measure of heart rate variability")}. {link("surveys", "See the surveys, participants and follow-up")}.

    | Requirement | Men | Women | Either | Out for both |
    |---|---:|---:|---:|---:|
    {age_row(8, "Age and survival data")}
    {age_row(9, "A sustained rise or fall")}
    {age_row(10, "A defensible direction")}

    We looked for a sustained rise or fall in the median after any early development or plateau. Because illness can change a measurement before death, we checked reversals against people in the same surveys known to have lived another 15 years. The downturn in diastolic pressure persisted. We set it aside. This comparison selects survivors and cannot establish why a curve turns.

    The remaining curves posed a different problem. A clear trend with age can still have an ambiguous meaning. We required a defensible reason to call the direction unfavorable before looking at the mortality ranking. {test(847, "C-peptide")} failed that test in both sexes.

    The age window limits **when the measurement was taken**. We kept all subsequent follow-up. For each qualifying test we could now say which of two readings we expected to be worse.

    We then compared people of the same age and sex in the same survey. How often did the person with the worse reading die first? After accounting for how many tests we ran, {link("r11/kept?sex=men", bysex[11]["men"])} measures passed in men and {link("r11/kept?sex=women", bysex[11]["women"])} in women. **{link("r11/kept", bysex[11]["either"])} passed in at least one group.**

    [How we tested mortality, with a worked example](screen.md) · [How we chose the age windows](criteria.md)

    [Next → {TITLES["model"]}](model.md)
    """,
    )
    grip = [c["metrics"][7074][s]["mortality"] for s in SIDES]
    sbp = [c["metrics"][7][s]["mortality"] for s in SIDES]
    section(
        "screen",
        f"""
    # Which readings predicted earlier death?

    Higher blood pressure is more common at older ages. Comparing a 30-year-old with a 70-year-old could make a test look useful just because it distinguishes their ages. We only gave it credit for distinguishing people of the same age, sex and survey wave.

    Imagine two 55-year-old men from one survey. The first had higher systolic pressure and died after six years. If we know the second was alive at year six, the higher reading ranked this pair correctly. If we lost track of him in year four, we cannot tell.

    Count a tie as half and weight the comparisons for the survey design. The fraction ranked correctly is the **C-index**. Chance gives 0.50. Age alone cannot win a comparison here.

    | Requirement | Men | Women | Either | Out for both |
    |---|---:|---:|---:|---:|
    {age_row(11, "Predict the earlier death in the expected direction")}

    Look at the women’s results. Combined grip ranked more pairs correctly than systolic pressure, yet only pressure passed.

    | Test | Men · C | Women · C |
    |---|---:|---:|
    | {test(7, "Systolic pressure")} | {sbp[0]["c"]:.3f} | {sbp[1]["c"]:.3f} |
    | {test(7074, "Combined grip")} | {grip[0]["c"]:.3f} | {grip[1]["c"]:.3f} |

    In women we had {sbp[1]["deaths"]:,} deaths for pressure and {grip[1]["deaths"]:,} for combined grip. The smaller pressure result was more precise. We required C above 0.50 in the expected direction and an adjusted p-value at most 0.05. Pressure passed ({sbp[1]["q"]:.4f}). Combined grip narrowly missed ({grip[1]["q"]:.4f}).

    Why does {test(53, "best grip")} survive? The sum of the best readings from both hands requires measurements on both sides. Costa Rica measured one hand. It could contribute to the best effort test, which had {study.single[2, 53]["deaths"]:,} deaths in women, but it couldn’t supply the missing hand. The protocols still differ. [Check the effect of excluding Costa Rica](cohorts.md#what-changed).

    We applied Benjamini–Hochberg separately within each sex because testing many candidates gives more chances for a lucky result. A single direction can miss a U-shaped link. We checked that [separately](criteria.md#could-this-screen-miss-a-curved-association).

    {link("r11/all?sex=men", "Every result for men")} · {link("r11/all?sex=women", "Every result for women")} · [All counts and intervals](eligibility.md)

    A test can beat chance alone and add nothing once we already know another result. How many of the {bysex[11]["either"]} finalists would we have to measure together?

    [Next → {TITLES["model"]}](model.md) · [Weights and uncertainty](criteria.md)
    """,
    )

    men, women = (study[s] for s in SIDES)

    def pick(s):
        path = study[s]["path"]
        size = path["thresholds"]
        small = path["curve"][path["chosen_budget"] - 1]
        return f"| {link('panel/' + s, s.title())} | {path['full_oof']:.4f} | {small['c']:.4f} | {size['90']} | **{size['95']}** | {size['99']} |"

    section(
        "model",
        f"""
    # How many measurements do we need?

    In women, {test(7080, "triglycerides divided by HDL")} and the {test(7081, "atherogenic index of plasma")} ranked exactly the same pairs correctly. Both scored {study.single[2, 7080]["c"]:.6f}. One formula changes the units and takes a logarithm. Neither operation can change who ranks first. Giving both a place in the model would count the same evidence twice.

    We kept one version of equivalent rankings and preferred the visit average to individual pressure readings. We gave every other finalist a chance, including a blood test measured in the early 1970s and a chair test found only in Costa Rica. That left {link("joint/men", str(len(men["path"]["panels"]["full"]["ids"])) + " candidates for men")} and {link("joint/women", str(len(women["path"]["panels"]["full"]["ids"])) + " for women")}.

    A harder case is {test(20, "waist size")} and {test(7048, "waist divided by thigh size")}. They share a tape reading but they can rank people differently. We counted each underlying measurement once. We grouped strongly correlated tests and limited how much influence a group could get simply by having more members. {sides("groups")}

    **No survey measured everything.** To compare panels on the same people, we estimated missing values from measurements that overlapped across surveys. That can make a short panel look good by borrowing information from tests the calculator won’t have. We hid known relationships to check the errors in {sides("gaps")}.

    **How close is close enough?** Suppose the full panel ranks 70% of comparable pairs correctly. Chance gets 50%. We chose to keep 95% of the 20-point gain. A smaller panel would need 69%.

    | Explore the search | Full C | Selected C | Inputs for 90% | 95% | 99% |
    |---|---:|---:|---:|---:|---:|
    {pick("men")}
    {pick("women")}

    We tried combinations at every budget, taking turns to leave out one of five groups of development participants. Different groups can produce different selections. These averages describe how the search worked at each budget. [See every combination selected](full-results.md).

    The search settled on **{len(men["formula"]["fields"])} readings for men** and **{len(women["formula"]["fields"])} for women**. Both use two lung measurements, blood albumin, red cell distribution width, C-reactive protein and a urine albumin-to-creatinine ratio. The women’s equation adds systolic pressure, waist, thigh, serum glucose and erythrocyte sedimentation rate (ESR).

    The search also allowed each association to bend. The {link("bends/women", "women’s pressure curve")} turns upward at both ends. The {link("bends/men", "men’s curves")} level off without turning back. These shapes describe the fit. To check their predictive value we need people outside the search.

    [Next → {TITLES["performance"]}](performance.md) · [Model and search details](fitting.md)
    """,
    )

    def check(side, name):
        row = study[side]["audit"][name]
        estimate = row["estimates"].get("small")
        return f"| {side.title()} | {'Every input measured' if name == 'measured' else 'Estimates allowed'} | {row['n']:,} | {row['deaths']:,} | {row['pairs']:,} | {interval(estimate) if estimate else 'Unknown'} |"

    def retained(d):
        u = d["audit"]["all"]["retained"]
        return f"{u['fraction']:.1%} ({u['lo']:.1%}–{u['hi']:.1%})"

    direct = study.participation["women"]["direct"]["results"]
    diff = direct["deltas"]["reconstructed-observed_sum"]
    section(
        "performance",
        f"""
    # How well did the equations predict earlier death?

    Someone using the calculator supplies every reading. We could reproduce that situation for **{men["audit"]["measured"]["n"]:,} men and {women["audit"]["measured"]["n"]:,} women** in the internal test group. For everyone else the research model had to estimate at least one reading.

    | Group | Internal holdout | People | Deaths | Pairs | C (95% interval) |
    |---|---|---:|---:|---:|---:|
    {check("men", "all")}
    {check("men", "measured")}
    {check("women", "all")}
    {check("women", "measured")}

    We can’t subtract these rows to measure the cost of missing data. The rows include different people from different surveys. For a fair comparison with the full panel, both equations had to rank the same pairs. That required estimates.

    The shorter panels kept **{retained(men)}** of the full panel’s improvement over chance in men and **{retained(women)}** in women when we estimated missing inputs. Both intervals cross 95%. The development target was a way to choose a panel. Neither test result establishes that we achieved it.

    **What can we check directly in women?** {direct["n"]:,} women had every input except ESR. The measured part of the equation scored {direct["estimates"]["observed_sum"]["c"]:.3f}. Adding an estimate of ESR changed C by {diff["diff"]:+.4f} ({diff["lo"]:+.4f} to {diff["hi"]:+.4f}) on the same {direct["pairs"]:,} pairs. We still need a test with real ESR alongside the other readings. [Where the study is most exposed to missing data](cohorts.md#what-changed).

    | Look closer | Men | Women |
    |---|---|---|
    | Full panel and straight lines on the same pairs | {link("results/men", "Compare")} | {link("results/women", "Compare")} |
    | All readings measured, including shorter alternatives | {link("direct/men", "Check")} | {link("direct/women", "Check")} |
    | Remove early deaths or change assumptions | {link("robust/men", "Test")} | {link("robust/women", "Test")} |
    | Compare the previous edition | {link("changes/men", "Changes")} | {link("changes/women", "Changes")} |

    The later surveys had **no complete records** for either equation. Both tests are exploratory because we had seen earlier results before revising the study. On the internal test, allowing curves to bend gave no clear advantage over straight lines on the same inputs.

    We now have a score that can put people in order. Its units are arbitrary. Where do the years in a biological age come from?

    [Next → {TITLES["years"]}](years.md) · [Technical appendix](reproduce.md)
    """,
    )

    def display_change(after, before, bounds):
        lo, hi = bounds
        return [f"{after:.2f}", f"{after - before:+.2f} ({lo:+.2f} to {hi:+.2f})"]

    scale_rows = []
    for score in (-0.22, 0, 0.35, 0.85, 1.00, 1.20, 1.50, 2.00):
        scale_rows.append(
            "| "
            + " | ".join(
                [f"{score:.2f}", *(f"{study[k]['scale'](score):.1f}" for k in SIDES)]
            ).replace("-", "−")
            + " |"
        )
    method_changes = []
    for before in (20, 40, 60, 80, 100, 120):
        row = [str(before)]
        for side in SIDES:
            reading = next(
                v
                for v in study[side]["reference"]["point_reference"]["readings"]
                if v["before"] == before
            )
            row.extend(display_change(reading["after"], before, reading["change_interval"]))
        method_changes.append("| " + " | ".join(row).replace("-", "−") + " |")
    table = ("\n    ").join(scale_rows)
    changes = ("\n    ").join(method_changes)
    q = men["reference"]["synthetic"]
    rankings = [r for side in SIDES for r in study.reference[side]["all_pairs"].values()]
    section(
        "years",
        f"""
    # What does a biological age of 45 mean?

    In our example a man has {men["example"]["urine_albumin"]} mg/L of albumin and {men["example"]["urine_creatinine"]} mg/dL of creatinine in the same urine sample. That gives 100 × {men["example"]["urine_albumin"]} ÷ {men["example"]["urine_creatinine"]} = **{100 * men["example"]["urine_albumin"] / men["example"]["urine_creatinine"]:.1f} mg/g**. We look up the contribution of that ratio. After adding the other five terms his score is **{q["score"]:.6f}**.

    {link("years/men", "Follow the men’s example")} · {link("years/women", "Follow the women’s example")}

    We could look for an age with exactly that median score. But what if he scores below the median at every age?

    Instead, imagine one room for each age from 18 to 79, all with the same number of people of his sex. In each room, count the fraction who score below him. If 40% do, that room adds 0.40 years. Start at 18, add all 62 fractions and then add a projection for ages 80 and up.

    **18 + {q["observed_years"]:.5f} + {q["projected_years"]:.5f} = {q["total"]:.1f} years** · {link("distribution/men", "See every addition")}

    A reading of 45 means the fractions add up to 27 years above the floor of 18. Someone can beat the median in every room and still have many people below them. The median age-20 reading is **{men["reference"]["annual"][2]["median"]:.1f}** years for men and **{women["reference"]["annual"][2]["median"]:.1f}** for women. This scale would be a poor way to guess someone’s birthday.

    - **Who’s in each room?** We chose a single reference population, the US health surveys from 1988 to 2018. Comparing each score against the same mix of survey programs keeps the meaning of a year from changing with the mix of countries at each age.
    - **Missing readings.** A single estimate can squeeze scores toward the middle. We drew 1,024 possible profiles per person using age and available measurements. Every woman in the reference needed an estimate for ESR. We could check the remaining terms together, leaving extra uncertainty about the women’s scale. Your own calculation requires all readings and never asks for age. {sides("recovery")}
    - **Beyond 79.** We projected the trend at 55–79 upward without a ceiling. The answer at high scores depends strongly on that assumption. Change it and see how much the result moves. {sides("projection")}

    We checked the conversion on all {sum(r["pairs"] for r in rankings):,} internal and later test pairs. Before display rounding, every pair kept its original ranking. The scale describes a position in these reference groups. It cannot tell you how long you’ll live or what a treatment would change.

    <details>
    <summary>Look up a few scores and compare the two ways of estimating missing tests</summary>

    | Score | Men · years | Women · years |
    |---:|---:|---:|
    {table}

    The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

    We also held the score fixed within each sex and changed how we built the reference. The left column gives the age when we filled each gap with one estimate. The next columns show what happened when we allowed 1,024 possible profiles instead. The intervals cover sampling uncertainty in the change.

    | One estimate · years | Men · new | Change (95% CI) | Women · new | Change (95% CI) |
    |---:|---:|---:|---:|---:|
    {changes}

    </details>

    [Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
    """,
    )
    origin = study.catalogues
    documents = {item["key"]: item["url"] for item in origin["documents"]}
    titles = [
        ("NHANES", "nhanesL", "NHANES examination and lab listings, 1999–2023"),
        ("UK Biobank", "ukfields", "UK Biobank numerical fields"),
        ("PhenX", "phenx", "PhenX protocols"),
        ("MedlinePlus", "medline", "MedlinePlus lab tests"),
    ]
    comparisons = "".join(
        f"| [{title}]({documents[doc]}) | {x['rows']:,} | {x['labels']:,} | {x['matches']:,} |\n"
        for k, doc, title in titles
        for x in [origin["comparisons"][k]]
    )
    added_tests = [c["metrics"][x["choices"][0]["metric"]] for x in added_entries]
    family_rows = [x for x in c["raw"].values() if "family" in x]
    added_passes = [sum(v["exit"] is None or v["exit"] > i for v in added_tests) for i in range(12)]
    changes = "".join(
        f"| {link('r' + str(i), name)} | {added_passes[i - 1] - added_passes[i]} | {added_passes[i]} |\n"
        for i, name in enumerate(
            (
                "Identity",
                "Recognition",
                "No age input",
                "State or capacity",
                "Access",
                "Dedicated review",
                "Can change",
                "Suitable data",
                "Age trajectory",
                "Direction",
                "Mortality",
            ),
            1,
        )
    )

    def fam_row(x):
        f = x["family"]
        size = f"{f['count']:,}" if isinstance(f["count"], int) else f["count"]
        rule = FILTERS[f["terminal"]] if f["terminal"] else "Mixed"
        return f"| {raw_link(x['raw'], x['name'])} | {size} {f['unit']} | {rule} |"

    families = "\n".join(map(fam_row, family_rows))
    section(
        "coverage",
        f"""
    # What did the first search miss?

    A source we used for {raw_link(3077, "identifying an odor")} also described {raw_link(8907, "detecting a faint odor")}. Someone can detect a smell without knowing what it is. Our first inventory had only the first test.

    We compared the original 8,900 labels with four public catalogues, then checked protocols, papers and selected measures within the larger families. We added **{link("inventory/new", str(additions) + " individual candidates")}**. We also corrected a separate error in the original list by restoring {raw_link(1221, "the sum of the two hand maxima")}.

    | Catalogue | Records or fields | Different labels | Exact matches to the original names |
    |---|---:|---:|---:|
    {comparisons.strip().replace(chr(10), chr(10) + "    ")}

    We ignored punctuation, accents, case and spacing. A label miss can be as simple as a study using an abbreviation. These counts guided the search. They cannot measure completeness. We inspected promising gaps and did not adjudicate every unmatched label.

    A second kind of omission was harder to spot. The list already included creatinine and cystatin C. It lacked their {test(7076, "ratio")}, which produced C = {study.single[1, 7076]["c"]:.3f} in men and {study.single[2, 7076]["c"]:.3f} in women. The [NIH Toolbox]({documents["toolbox.pdf"]}) and [XPRIZE Healthspan protocol]({documents["xprRules2"]}#page=42) prompted checks of specific tasks. {raw_link(9020, "Leg press power per kilogram")} requires velocity. An ordinary leg press machine can tell you how much you lifted and leave that number unknown.

    ## What happened to the {additions} catalogue additions?

    | Test the new candidates against… | Removed | Left |
    |---|---:|---:|
    {changes.strip().replace(chr(10), chr(10) + "    ")}

    The {added_passes[-1]} new finalists all used existing readings. Two gave the same mortality ranking. None entered the short equations. Rebuilding the candidate set can still change the benchmark and the measurements selected. See {link("inventory/new", "every addition, source and decision")}.

    ## What surfaced later?

    {link("inventory/backfilled", f"We added {later} names")} while working through the list. Of these, {r["backfilled"]} point to definitions, recommendations or protocols we had already used. You can now look up a specific test directly, even if we first recorded it under a broader name.

    {link("inventory/backfilled?from=screened", str(r["later_candidates"]) + " measurements needed separate decisions")}. For example, if the best grip readings are 40 and 50 kgf, we already had the stronger hand (50) and the sum (90). We missed {test(7191, "the weaker hand’s best effort")} (40). We couldn’t verify a review dedicated to that reading. {test(7190, "Whole-body MRI muscle mass")} appeared in our notes about access and failed that check when we screened it.

    ## How big are the groups we considered together?

    The [dbSNP snapshot]({documents["dbsnp"]}) lists {study.variant_ids:,} live variant identifiers. At about [{study.cpg_sites / 1e6:.1f} million CpG positions]({c["raw"][100005]["urls"][0]}) on a human reference genome, a lab could also measure the fraction of DNA molecules carrying a methylation mark.

    That gives **roughly {study.dna_scale} possible readings**. A genotype and a methylation fraction at the same location answer different questions. The variant catalogue includes entries outside our inherited-variant decision. This estimate describes catalogue coverage. It cannot tell us how many independent traits a person has.

    The other catalogues overlap and have incompatible units. For example the CDC lists 420 chemical names in individual specimens and 77 in pools, but only 424 different names across both lists. We kept the family counts separate. One shared exclusion covers the stated scope of a family. We cannot say every member passed earlier steps. For mixed families, only the linked individual entries received decisions.

    | Family · open for examples, source and rationale | Scale in that catalogue | Shared exclusion |
    |---|---|---|
    {families.replace(chr(10), chr(10) + "    ")}

    The inventory cannot cover every possible ratio, sampling interval, tissue, laboratory platform or feature of an image. A missing entry marks a limit of this search.

    [Browse the whole list]({reader(info)}) · [Continue to the first filter](filters.md) · [Catalogue comparison details](../provenance/README.md#comparing-catalogues)
    """,
    )
    files["docs/cohorts.md"] = sources(study, link)
    return files
