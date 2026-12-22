"""The README chapters connect to the same release's interactive study."""

from collections import Counter
from textwrap import dedent
from urllib.parse import quote

from lwc.catalogue import CRITERIA

from . import behavior, exclusions
from .metadata import BASE, RESEARCH, download, reader
from .research import catalogue
from .sources import sources
from .steps import FILTERS, STEPS, TITLES
from .study import SIDES, interval


def guide(info, study):
    def link(path, title):
        return f"[{title}]({reader(info, path)})"

    def section(slug, body):
        article = dedent(body).strip()
        if slug in highlights:
            body, marker, destination = article.rpartition("\n\n[Next → ")
            if not marker:
                raise ValueError(f"Missing next chapter after {slug}")
            article = (
                body + "\n\n" + exclusions.markdown(highlights[slug], link) + marker + destination
            )
        files[f"docs/{slug}.md"] = article + "\n"

    def age_row(i, title):
        r = bysex[i]
        m, w = (link(f"r{i}/kept?sex={s}", r[s]) for s in SIDES)
        return f"| {link(f'r{i}', title)} | {m} | {w} | {link(f'r{i}/kept', r['either'])} | {link(f'r{i}/lost', bysex[i - 1]['either'] - r['either'])} |"

    def sides(key):
        return " · ".join(link(f"{key}/{s}", s.title()) for s in SIDES)

    files = {}
    c = catalogue()
    highlights = exclusions.exclusions(c)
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

    Start with the 2011–14 US health surveys and you can test handgrip strength. Start a few years earlier and you can test thigh circumference instead. Your choice of survey has already settled which of the two gets a chance. [Other clocks’ starting points](clocks.md)

    We searched population surveys, clinical recommendations, laboratory catalogues, fitness tests, consumer devices and research studies. Just two families, {raw_link(100001, "genetic variants")} and {raw_link(100005, "DNA methylation")}, account for [roughly {study.dna_scale} possible readings](coverage.md#how-big-are-the-groups-we-considered-together).

    **{link("inventory", "Explore the complete inventory →")}** · {link("inventory/backfilled", f"{later} entries found in later steps")} · [Suggest a missing metric]({BASE}/issues/new)

    | Largest categories | Individual entries |
    |---|---:|
    {categories.strip().replace(chr(10), chr(10) + "    ")}
    | {link("inventory/individual", f"All {len(counts)} categories")} | **{cnt[0]:,}** |

    The table counts individual entries. Another {link("inventory/families", str(r["family_rows"]) + " rows")} cover whole families. For instance, the same rule excludes every inherited variant because your genotype stays fixed. For {raw_link(100042, "blood chemistry")}, each test needs its own decision.

    Whenever we found a new measurement, we added it here and kept the original label. Take {raw_link(9206, "blood pressure")}. We listed both numbers from a cuff, {raw_link(7, "systolic pressure")} and {raw_link(8, "diastolic pressure")}, as well as the original label. That gives us three entries for two readings.

    [Next → {TITLES["filters"]}](filters.md) · [Save the interactive study]({download(info, RESEARCH)})
    """,
    )
    section(
        "filters",
        f"""
    # {TITLES["filters"]}

    Someone squeezes a grip gauge three times with each hand. The best attempt on the left measures 40 kilograms of force and the best on the right measures 50. Their {test(53, "strongest grip")} is 50. Their {test(7074, "combined grip")} is 40 + 50 = 90. The same six attempts give two distinct measurements. We kept both.

    If two calculations on the same observations always agree after unit conversion, we count them once. We also counted {test(1125, "CRP and hs-CRP")} as one concentration measured by assays of different sensitivity. That was a decision about the quantity being measured. The assays can disagree near their detection limits.

    We needed objective readings. Asking people to rate their health from 1 to 10 still asks for an opinion. We dropped scores that depend on such ratings, even when some ingredients came from a lab.

    Of the {link("inventory/individual", f"{cnt[0]:,} names")}, {r["backfilled"]:,} pointed to existing decisions and {link("r1/unmapped", f"{unmapped:,} had no numerical result of their own")}. Splitting broad concepts such as blood pressure turned the remaining {r["represented_seeds"]:,} entries into {r["expanded"]:,} proposed readings.

    We merged {r["decisions"]["alias"]:,} duplicates, including {raw_link(703, "pulse reported from a 30-second count")}. We removed {r["decisions"]["rating"] + r["corrections"]["rating"]:,} ratings or scores that rely on judgment and {r["corrections"]["procedure"]} entries about the procedure itself, such as {test(525, "the time spent measuring blood pressure")}. **{link("r1/kept", f"{cnt[1]:,} distinct objective measurements")} remain.**

    {link("r1/split", "Splits")} · {link("r1/different", "Replacements")} · {link("r1/merged", "Merges")} · {link("r1/ratings", "Ratings")} · {link("r1/lost", "Scores and procedural exclusions")}

    [Next → {TITLES["age-dependency"]}](age-dependency.md)
    """,
    )

    def early_step(i, body):
        _, slug = STEPS[i]
        next_title, route = STEPS[i + 1]
        outcome = (
            f"Of {cnt[i - 1]:,} measurements, **{link(f'r{i}/kept', f'{cnt[i]:,} passed')}** "
            f"and {link(f'r{i}/lost', f'{cnt[i - 1] - cnt[i]:,} fell out')}."
        )
        section(
            slug,
            f"# {TITLES[slug]}\n\n"
            + dedent(body).strip()
            + f"\n\n{outcome}\n\n[Next → {next_title}]({route}.md)",
        )

    early_step(
        2,
        f"""
    Two people of the same sex bring in identical readings. One is 35. The other is 65. We want the clock to give them the same answer. That rules out {test(6562, "blood PhenoAge")}, which includes the person’s age in its formula.

    A lab can use {test(109, "creatinine")}, {test(117, "cystatin C")} or both to estimate how well the kidneys filter blood ({test(116, "eGFR")}). We excluded the [standard CKD-EPI estimates](https://www.niddk.nih.gov/research-funding/research-programs/kidney-clinical-research-epidemiology/laboratory/glomerular-filtration-rate-equations/adults) because their formulas also use chronological age. The blood measurements themselves passed this step.

    Age can even enter before the test begins. UK Biobank uses age to set the {test(654, "maximum workload on its exercise bike")}. Two equally capable riders can finish the prescribed test at different loads. We set that result aside. We also excluded scores whose makers disclosed too little to verify that they work without age.

    We still use age in research, for instance to compare two 55-year-olds. The calculator never asks for it.
    """,
    )

    early_step(
        3,
        f"""
    How fast you walk depends on how much of a hurry you’re in. How far you can run in 12 minutes depends on your fitness.

    We dropped records of habits, such as {test(67, "daily steps")}, {test(6624, "protein intake per kilogram")} and {test(7197, "walking speed during everyday trips")}. Setting a task changes what the number means.

    | Task | What the result tells us |
    |---|---|
    | {test(64, "Walk 20 feet at your usual pace")} | The examiner times the same course for everyone. This measures ordinary walking function. We kept it separate from maximum speed. |
    | {test(39, "Cover as much ground as possible in 12 minutes")} | The Cooper test asks for maximum effort. The result is distance. |

    We also separated the act of smoking from what a blood sample contains. A cigarette count records behavior. {test(1517, "Serum cotinine")} measures a breakdown product of nicotine. It can reflect several sources, including secondhand smoke. We kept it here, along with {test(1512, "blood lead")} and {test(2125, "blood cadmium")}. We excluded {test(804, "fluoride in drinking water")} and kept {test(1530, "fluoride in urine")} at this step.

    [See all the decisions we revisited](behavior-review.md)
    """,
    )

    early_step(
        4,
        f"""
    An adult who stands 180 cm tall and has a 90 cm waist has a {test(31, "waist-to-height ratio")} of 0.50. At 81 cm around the waist, it’s 0.45.

    We dropped {test(26, "adult height")} on its own. The ratio can change even if height stays fixed. It survived as one biomarker that requires two readings.

    We set aside traits that adults have no practical way to change.
    """,
    )

    early_step(
        5,
        f"""
    An earlier equation asked for {test(1801, "mean gum attachment loss")}. A dentist can assess gum health, but a routine appointment rarely produces that average across the specified sites. Most people couldn’t fill in the box.

    We required a way to obtain the exact reading or all its ingredients at home, in an ordinary gym or with the effort of a routine clinic visit or blood test.

    | Measurement | What someone can actually get |
    |---|---|
    | {test(52, "Leg press maximum")} | The load on a gym machine. It qualifies. |
    | {test(7182, "Leg press power per kilogram")} | Load alone leaves the speed of the lift unknown. We excluded it. |
    | {test(117, "Cystatin C")} | A blood concentration. We explicitly included it although local availability varies. |
    | {test(2125, "Blood cadmium")} | An outpatient lab offers a [separate test](https://caladx.com/tests/cadmium-blood) or a [metals panel](https://requestatest.com/heavy-metal-blood-test). We counted the ordinary blood draw. It costs extra and a routine blood count won’t include it. |
    | {test(7190, "Whole-body MRI muscle mass")} | A scan plus specialized processing. We excluded it. |

    This was the largest cut. The [decision rules and examples](criteria.md#follow-the-number-back-to-the-person) make our judgment calls visible. [Compare editions](screen-history.md).
    """,
    )

    early_step(
        6,
        f"""
    A running watch can record {test(41, "how long your foot touches the ground")} at each step and {test(39, "how far you can run in twelve minutes")}. Both passed the access check.

    We looked for a reason someone had already singled out the measurement or the ability it estimates. Our {link("sources", f"{r['documents']} sources")} range from clinical guidelines to sports recommendations and public longevity protocols. A source that considered a test and advised against it could still establish recognition. A passing mention in a bibliography was insufficient.

    We found a match for the timed run. We also accepted its {test(6693, "oxygen uptake estimate")} as a proxy. That gives the estimate a chance to be studied even if the source never endorsed that conversion. We found no match for ground contact time in these sources.

    The choice of sources matters. We reused documented matches and rechecked newly eligible readings. Some source material was unavailable. An unmatched result records a gap in this search.
    """,
    )

    early_step(
        7,
        f"""
    Suppose you run 2,400 metres in twelve minutes. One formula turns that distance into an estimated maximum oxygen uptake of about 42 mL per kilogram per minute. The distance is measured. The conversion needs evidence of its own.

    We found a review that tested how reliably children and teenagers repeated {test(39, "the distance test")}. We couldn’t verify one for {test(6693, "the particular conversion equation")}. Only the distance passed.

    A systematic review or meta-analysis had to focus on the measurement itself. A dedicated meta-analysis inside a larger review qualified too. A drug trial review that happened to report the reading as an outcome was insufficient.

    The {test(135, "erythrocyte sedimentation rate (ESR)")} measures how far red blood cells settle in an hour. The [review we found]({c["metrics"][135]["decisions"][7]["reference"]}) examined how ESR varied with malaria severity. That was enough here. It tells us very little about how well ESR predicts death among people of the same age. We tested that in [Step 12](screen.md).

    [What changed when we reran the filters](screen-history.md) · [Review decisions and citations]({reader(info, "r7")})
    """,
    )

    section(
        "surveys",
        f"""
    # {TITLES["surveys"]}

    To recognize aging, we needed measurements at different ages. To test whether the change matters, we needed to know what happened to people after their exam.

    For {test(911, "five fast chair rises")}, a Chilean study helped describe younger adults. Two Costa Rican cohorts followed older adults after the test. The two sources answer different questions. We linked each Costa Rican result to that person’s own follow-up. A chair test at usual pace could not substitute for [five rises as fast as possible](https://ccp.ucr.ac.cr/sites/default/files/creles/documentacion/primera_ronda/manual_Antropometria.pdf).

    We judged men and women independently. A usable age curve needed to span at least 12 years, start before 30 and reach 45. We allowed a separate young reference for the same test. The {test(64, "timed US walk")} starts at age 50. We set aside the young treadmill results because the instructions and setting differ.

    Before fitting the age curves we reserved about 30% of the linked participants for an internal check. Two later US surveys (2015–18) stayed separate. Only the remaining development records could enter the search. {link("surveys", "See which surveys contributed people, measurements and follow-up")}.

    | Requirement | Men | Women | Either | Out for both |
    |---|---:|---:|---:|---:|
    {age_row(8, "Age and survival data")}

    Of {cnt[7]} candidates, **{bysex[8]["either"]} had both kinds of evidence in at least one sex**. We lost {test(6462, "heart rate variability measured by RMSSD")} and the {test(39, "Cooper test")} here. We can’t tell how well they would have performed. [Data sources and limits](cohorts.md) · [All individual decisions](eligibility.md#disposition)

    [Next → {TITLES["trajectories"]}](trajectories.md)
    """,
    )
    section(
        "trajectories",
        f"""
    # {TITLES["trajectories"]}

    The same cuff gives us two readings. Typical {test(7, "systolic pressure")} rises across adulthood. {test(8, "Diastolic pressure")} rises and then falls. The same diastolic reading could put you on either side of the bend.

    We fitted a smooth curve to estimate the survey-weighted median at each age and inspected each curve. We allowed an early period of development, then looked for a sustained rise or fall. A flat or erratic curve gave us no direction to follow.

    Illness before death could account for some late turns. Where follow-up allowed it, we compared the curve in the same surveys with the curve among people known to have survived another 15 years. The diastolic downturn persisted. We set it aside in both sexes. Selecting survivors can itself change the curve, so this check cannot establish the cause.

    | Requirement | Men | Women | Either | Out for both |
    |---|---:|---:|---:|---:|
    {age_row(9, "A sustained trend in the median")}

    For {test(53, "best grip")}, the estimated peak was in the {study.phase[1, 53]["first_age"]}–{study.phase[1, 53]["first_age"] + 4} age bracket for men and {study.phase[2, 53]["first_age"]}–{study.phase[2, 53]["first_age"] + 4} for women. We used the start of each bracket to decide which examinations counted. The curves compare people of different ages. An individual could peak much earlier or later.

    [Next → {TITLES["direction"]}](direction.md) · [How we fitted and reviewed the curves](criteria.md#inspect-age-profiles)
    """,
    )
    section(
        "direction",
        f"""
    # {TITLES["direction"]}

    A younger group can have higher readings for the wrong reason. In both sexes, younger adults had more {test(1517, "cotinine in their blood")}. Treating the younger value as a target would reward greater nicotine exposure.

    Some readings have two plausible interpretations. The pancreas releases {test(847, "C-peptide")} as it makes insulin. A lower level could mean the body needs less insulin or that the pancreas has lost the ability to produce enough.

    We required an interpretation of the trend before testing deaths. If higher readings usually indicate better function, the typical reading had to decline. If lower readings usually indicate better function, it had to rise. We removed cases with a conflicting or ambiguous direction, separately for each sex.

    | Requirement | Men | Women | Either | Out for both |
    |---|---:|---:|---:|---:|
    {age_row(10, "An unfavorable age trend")}

    {test(7, "Systolic pressure")} passed. This gives us a prediction for a pair of peers. The higher reading should more often belong to the one who dies earlier. It leaves open what happens at unusually low pressures.

    [Next → {TITLES["screen"]}](screen.md) · [Each direction and its evidence]({reader(info, "r10")})
    """,
    )

    def pair_example(k, label):
        a, b = (study.single[j, k] for j in (1, 2))
        values = " | ".join(f"{x['n']:,} | {x['deaths']:,} | {x['c']:.3f}" for x in (a, b))
        return f"| {test(k, label)} | {values} |"

    grip = [c["metrics"][7074][s]["mortality"] for s in SIDES]
    sbp = [c["metrics"][7][s]["mortality"] for s in SIDES]
    section(
        "screen",
        f"""
    # {TITLES["screen"]}

    Higher blood pressure is more common at older ages. Comparing a 30-year-old with a 70-year-old could make a test look useful just because it distinguishes their ages. We only gave it credit for distinguishing people of the same age, sex and survey wave.

    Imagine two 55-year-old men from one survey. The first had higher systolic pressure and died after six years. If we know the second was alive at year six, the higher reading ranked this pair correctly. If we lost track of him in year four, we cannot tell.

    Only the age at measurement had to be in the window we chose. We kept every subsequent year of follow-up.

    Count a tie as half and weight the comparisons for the survey design. The fraction ranked correctly is the **C-index**. Chance gives 0.50. Age alone cannot win a comparison here.

    | Requirement | Men | Women | Either | Out for both |
    |---|---:|---:|---:|---:|
    {age_row(11, "Predict the earlier death in the expected direction")}

    We required C above 0.50 in the expected direction. Testing many candidates creates more chances for a lucky result. We used the Benjamini–Hochberg adjustment separately in each sex and required an adjusted p-value of at most 0.05.

    | Test | Men | Deaths | C | Women | Deaths | C |
    |---|---:|---:|---:|---:|---:|---:|
    {pair_example(7, "Systolic pressure")}
    {pair_example(53, "Best grip")}
    {pair_example(7074, "Combined grip")}
    {pair_example(1512, "Blood lead")}
    {pair_example(2125, "Blood cadmium")}

    In women, combined grip had a higher C than systolic pressure. Pressure passed and combined grip fell short. We observed {sbp[1]["deaths"]:,} deaths for pressure and {grip[1]["deaths"]:,} for combined grip. The pressure estimate was more precise. The adjusted p-values were {sbp[1]["q"]:.4f} for pressure and {grip[1]["q"]:.4f} for combined grip.

    Best grip passed in women. Costa Rica measured one hand. Those observations contributed to best grip, but couldn’t supply a two-hand sum. [Compare the result with and without the Costa Rican studies](cohorts.md#what-changed).

    Each row uses whoever took that test. A head-to-head comparison requires the same people. Screening in one direction can also miss a U-shaped association. [Check the readings this rule rejected](criteria.md#could-this-screen-miss-a-curved-association).

    {link("r11/all?sex=men", "Every result for men")} · {link("r11/all?sex=women", "Every result for women")} · [All counts and intervals](eligibility.md)

    [Next → {TITLES["model"]}](model.md) · [Weights and uncertainty](criteria.md)
    """,
    )

    men, women = (study[s] for s in SIDES)

    def pick(s):
        path = study[s]["path"]
        size = path["thresholds"]
        small = path["curve"][path["chosen_budget"] - 1]
        return f"| {link('panel/' + s, s.title())} | {path['full_oof']:.4f} | {small['c']:.4f} | {size['90']} | **{size['95']}** | {size['99']} |"

    def model_step(slug, body, view):
        i = next(n for n, (_, page) in enumerate(STEPS) if slug == page)
        nxt, url = STEPS[i + 1]
        section(
            slug,
            f"# {TITLES[slug]}\n\n"
            + dedent(body).strip()
            + f"\n\nExplore the evidence · {sides(view)}\n\n[Next → {nxt}]({url}.md)",
        )

    def input_count(side):
        data = study[side]
        full = data["path"]["panels"]["full"]
        return f"| {side.title()} | {study.screening['summary'][side]} | {len(full['ids'])} | {len(full['fields'])} |"

    model_step(
        "model",
        f"""
    A person with an 80 cm waist and a 50 cm thigh has a {test(7048, "waist-to-thigh ratio")} of 1.60. Another person with a 90 cm waist and a 60 cm thigh has a ratio of 1.50. The larger waist goes with the smaller ratio. We let both waist and the ratio compete. Using both costs two tape readings.

    Other differences disappear when we rank people. In women, {test(7080, "triglycerides divided by HDL cholesterol")} and {test(7081, "the logarithm of that ratio after a unit conversion")} gave the same ordering (C = {study.single[2, 7080]["c"]:.6f}). We used one. We also preferred an average of repeated pressure measurements over individual attempts.

    A **term** is the contribution of one biomarker to the equation. Several terms can reuse one reading. Others, such as the {test(118, "urine albumin-to-creatinine ratio")}, need two readings for a single term. We counted every distinct input once.

    | Group | Passed individually | Terms in the full model | Distinct readings required |
    |---|---:|---:|---:|
    {input_count("men")}
    {input_count("women")}

    No one in the study supplied every reading in either full panel. Requiring complete data at this point would leave us with nobody to test.
    """,
        "joint",
    )

    def errors(side):
        h = study[side]["hidden"]
        a, b = h["random"], h["block"]
        return f"| {side.title()} | {study[side]['factors']['n_unknown']} | {a['conditional']['mae']:.3f} | {b['conditional']['mae']:.3f} | {b['zero']['mae']:.3f} |"

    esr = study.participation["women"]["candidates"]["135"]
    hidden_bp = next(row for row in men["audit"]["one_test"] if row["metric"] == 7)
    pressure_check = hidden_bp["performance"]
    ranks = pressure_check["estimates"]
    model_step(
        "missing",
        f"""
    None of the women with {test(135, "a blood sedimentation test")} in our training data had a lung function reading. But {esr["bridges"]["123"]:,} of those women had serum albumin measured. Other surveys measured both albumin and lung function. The common measurements let us estimate how the missing tests might vary together.

    A correlation measures how closely two readings move together, from −1 for perfectly opposite movement to +1 for perfectly parallel movement. We measured it wherever people supplied both readings. We estimated the missing correlations from shared tests, using only the training group. We used neither age nor survival outcomes to fill gaps when predicting mortality.

    We hid known correlations, first individually and then in whole groups to mimic a survey that skipped several tests. An error of 0.07 means we might have estimated 0.33 where we could directly observe 0.40.

    | Group | Unknown correlations | Mean error, separate | Mean error, blocks | Blocks, assume zero |
    |---|---:|---:|---:|---:|
    {errors("men")}
    {errors("women")}

    All errors are absolute differences. The harder check was hiding groups. It still can’t tell us the error on relationships no one observed.

    For a missing reading we used the person’s other tests to estimate a range of plausible values. We averaged the points those values would add to the score.

    **An estimate can predict death better than the measurement it replaces.** We hid systolic pressure in {pressure_check["n"]:,} men in the internal test. Our estimate correlated only {hidden_bp["corr"]:.2f} with actual pressure. Yet it ranked mortality better on those pairs (C = {ranks["hidden"]["c"]:.3f} estimated, {ranks["small"]["c"]:.3f} measured). The estimate carried information from other tests. That’s why we show results for complete records separately. The calculator requires every input.
    """,
        "gaps",
    )

    def cluster_row(side):
        f = study[side]["factors"]
        i, j = (f["ids"].index(k) for k in (20, 31))
        assert any({20, 31} <= set(g) for g in f["groups"])
        return f"| {side.title()} | {f['age_adjusted'][i][j]:.3f} | {len(f['ids'])} | {len(f['groups'])} | {f['weights'][i]:.3f} |"

    model_step(
        "groups",
        f"""
    Copying the waist column four times can give waist size more influence over the score. Here’s why.

    To limit how much any one test can sway the prediction, we penalize large weights. In a simple example the penalty is the sum of the squared weights. One waist measurement with weight 1 incurs a penalty of 1. Four copies with weight ¼ each give exactly the same prediction for a penalty of only 4 × (¼)² = ¼.

    {test(20, "Waist circumference")} and {test(31, "waist divided by height")} aren’t identical copies. They’re close enough for a similar problem to arise.

    For grouping we first removed each test’s usual age pattern and differences between surveys. We repeated the correlation estimates on these adjusted readings. We grouped tests only when every pair had a correlation of at least 0.707 in magnitude. That corresponds to half the variation in one reading being predictable from the other with a straight line.

    | Group | Waist vs waist/height | Terms | Groups | Waist group multiplier |
    |---|---:|---:|---:|---:|
    {cluster_row("men")}
    {cluster_row("women")}

    We used **multiple factor analysis** to scale down groups with stronger shared patterns. For four identical copies, it multiplies each reading by ½. To reproduce the original prediction we now need four weights of ½. The penalty is back to 4 × (½)² = 1.

    We kept every pattern and made it harder to fit a large effect to tiny differences within a group. The grouping changes how we learn the formula. A person still enters their original measurements, without supplying their age.
    """,
        "groups",
    )

    model_step(
        "ranking",
        """
    Returning to our pair of 55-year-olds, suppose the first man died while the second was still alive. We add up the two men’s test contributions separately. A higher score for the first man puts them in the right order.

    Moving the first man’s score from just below the second man’s to just above it changes the credit for that pair from zero to one. While the order stays the same the C-index gives no hint which adjustment helped. To learn from smaller changes we used a penalty that falls smoothly as the first man’s score rises relative to the second’s.

    | First man’s score minus second man’s | Credit in C | Fitting penalty |
    |---:|---:|---:|
    | −1 | 0 | 1.313 |
    | 0 | ½ | 0.693 |
    | +1 | 1 | 0.313 |

    The penalty is ln(1 + exp(−difference)). We minimized its survey-weighted average. We also penalized large contributions, sharp bends and reliance on uncertain estimates. We judged the resulting rankings by the actual C-index.

    We learned a curve for each test. A change from 90 to 100 mmHg can have a different effect from a change from 150 to 160. We joined smooth segments at five points in the training distribution where the data allowed it. Beyond the outer points, the fitted contribution can rise or level off as a reading becomes more extreme.

    [How the coefficients and penalties were fitted](fitting.md)
    """,
        "fit",
    )

    demo = men["path"]
    size = demo["chosen_budget"]
    target = 0.5 + 0.95 * (demo["full_oof"] - 0.5)
    model_step(
        "panel",
        f"""
    The men’s full panel ranked {demo["full_oof"]:.2%} of comparable pairs correctly during development. A coin flip would get 50%. We chose to keep at least 95% of the **improvement over chance**.

    **50% + 0.95 × ({demo["full_oof"]:.2%} − 50%) = {target:.2%}**

    With {size - 1} readings the search reached {demo["curve"][size - 2]["c"]:.2%}. That fell just short. With {size} it reached {demo["curve"][size - 1]["c"]:.2%}. Those few hundredths of a percentage point at the boundary are a reason to treat the exact panel size cautiously.

    | Group | Full C | Chosen C | Inputs for 90% | 95% | 99% |
    |---|---:|---:|---:|---:|---:|
    {pick("men")}
    {pick("women")}

    At each size we kept up to ten promising combinations and tried swaps. We refitted the leading combination and scored it on people left out of fitting. Five groups took turns as that check. A larger budget could replace earlier choices.

    These are the smallest budgets we **found** that reached each target. An exhaustive search might find smaller ones. The table describes the search across groups. We chose the final inputs by repeating the search at the selected budget on all development records.

    [Every budget and selected combination](full-results.md)
    """,
        "panel",
    )

    def curve_row(side):
        data = study[side]["curves"]
        j = data["ids"].index(7)
        turns = data["shapes"][j]["turns"]
        t = next(turn["at"] for turn in turns if turn["kind"] == "min")
        hits = sum(bool(r["shapes"][j]["turns"]) for r in data["stability"])
        return f"| {side.title()} | {t:.1f} mmHg | {hits} of {len(data['stability'])} |"

    model_step(
        "risk-curves",
        f"""
    If most people have blood pressure near the middle of the range, a model can get a good average result while ranking unusually low readings badly. The panel search used the same limit on bending for every measurement. We then held the inputs fixed and varied that limit for each curve.

    We gave equal weight to three comparisons using measured values. Low against middle, middle against middle, and high against middle. We kept the smoothest setting close to the best result, then refitted the curves together.

    | Group | Lowest fitted contribution of systolic pressure | Refits with a turn |
    |---|---:|---:|
    {curve_row("men")}
    {curve_row("women")}

    Each refit left out one fifth of the development records. A turn can move or disappear. The table describes the equation with the other inputs fixed. It cannot establish an ideal blood pressure. The model also restricts the shape at the extremes, where there are few observations.

    [See each fitted curve and the limits of the method](curves.md)
    """,
        "bends",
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
    # {TITLES["performance"]}

    Someone using the calculator supplies every reading. We could reproduce that situation for **{men["audit"]["measured"]["n"]:,} men and {women["audit"]["measured"]["n"]:,} women** in the internal test group. For everyone else the research model had to estimate at least one reading.

    | Group | Internal holdout | People | Deaths | Pairs | C (95% interval) |
    |---|---|---:|---:|---:|---:|
    {check("men", "all")}
    {check("men", "measured")}
    {check("women", "all")}
    {check("women", "measured")}

    We can’t subtract these rows to measure the cost of missing data. The rows include different people from different surveys. For a fair comparison with the full panel, both equations had to rank the same pairs. That required estimates.

    The shorter panels kept **{retained(men)}** of the full panel’s improvement over chance in men and **{retained(women)}** in women when we estimated missing inputs. Both intervals cross 95%. The development target was a way to choose a panel. Neither test result establishes that we achieved it.

    **What we could measure directly in women.** {direct["n"]:,} women provided every reading except sedimentation rate and blood cadmium. The measured terms alone gave C = {direct["estimates"]["observed_sum"]["c"]:.3f}. Adding estimates for both missing tests changed C by {diff["diff"]:+.4f} ({diff["lo"]:+.4f} to {diff["hi"]:+.4f}) on the same {direct["pairs"]:,} pairs. Those predictions could borrow information from other tests. We still need a study that measures all {study.n_inputs("women")} readings together.

    | Look closer | Men | Women |
    |---|---|---|
    | Full panel and straight lines on the same pairs | {link("results/men", "Compare")} | {link("results/women", "Compare")} |
    | All readings measured, including shorter alternatives | {link("direct/men", "Check")} | {link("direct/women", "Check")} |
    | Remove early deaths or change assumptions | {link("robust/men", "Test")} | {link("robust/women", "Test")} |
    | Compare with the earlier US-only study | {link("changes/men", "Changes")} | {link("changes/women", "Changes")} |

    For women, curves beat straight lines fitted to raw measurements in the internal test. When we let both models use the same transformations, such as taking the logarithm of a concentration, neither sex showed a clear advantage for the curves.

    The later surveys had **no complete records** for either equation. We had seen earlier results from both test samples when we revised the study. [Comparing the larger panels with the previous equations on the same pairs](behavior-review.md#the-equations-on-the-same-people) showed no clear improvement.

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
    # {TITLES["years"]}

    In our example a man has {men["example"]["urine_albumin"]} mg/L of albumin and {men["example"]["urine_creatinine"]} mg/dL of creatinine in the same urine sample. That gives 100 × {men["example"]["urine_albumin"]} ÷ {men["example"]["urine_creatinine"]} = **{100 * men["example"]["urine_albumin"] / men["example"]["urine_creatinine"]:.1f} mg/g**. We look up the contribution of that ratio. After adding the other {len(men["formula"]["terms"]) - 1} terms his score is **{q["score"]:.6f}**.

    {link("years/men", "Follow the men’s example")} · {link("years/women", "Follow the women’s example")}

    We could look for an age with exactly that median score. But what if he scores below the median at every age?

    Instead, imagine one room for each age from 18 to 79, all with the same number of people of his sex. In each room, count the fraction who score below him. If 40% do, that room adds 0.40 years. Start at 18, add all 62 fractions and then add a projection for ages 80 and up.

    **18 + {q["observed_years"]:.5f} + {q["projected_years"]:.5f} = {q["total"]:.1f} years** · {link("distribution/men", "See every addition")}

    A reading of 45 means the fractions add up to 27 years above the floor of 18. Someone can beat the median in every room and still have many people below them. The median clock reading at age 20 is **{men["reference"]["annual"][2]["median"]:.1f}** years for men and **{women["reference"]["annual"][2]["median"]:.1f}** for women. This scale would be a poor way to guess someone’s birthday.

    - **Who’s in each room?** We chose a single reference population, the US health surveys from 1988 to 2018. Comparing each score against the same mix of survey programs keeps the meaning of a year from changing with the mix of countries at each age.
    - **Missing readings.** A single estimate can squeeze scores toward the middle. We drew 1,024 possible profiles per person using age and available measurements. Every woman in the reference needed an estimate for sedimentation rate. Our check using jointly observed readings also had to omit blood cadmium. That leaves extra uncertainty about the women’s scale. Your own calculation requires all readings and never asks for age. {sides("recovery")}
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
        for i, name in enumerate(FILTERS[1:], 1)
    )

    def fam_row(x):
        f = x["family"]
        size = f"{f['count']:,}" if isinstance(f["count"], int) else f["count"]
        rule = (
            f"""Step {f["stop_step"]} · {FILTERS[f["stop_step"] - 1]}"""
            if f["stop_step"]
            else "Mixed"
        )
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
    section("screen-history", history(study, c, link))
    section("behavior-review", behavior.report(study, c, link))
    files["docs/cohorts.md"] = sources(study, link)
    return files


def history(study, c, link):
    """Compare each gate at its own former denominator, including the reordered ones."""
    past = study.history
    previous = past["counts"]
    current = study.survivors
    rows = []
    for i, (code, name) in enumerate(zip(CRITERIA, FILTERS, strict=True)):
        j = past["keys"].index(code)
        old_in = previous[past["keys"][j - 1]] if j else None
        old_out = previous[code]
        prior_change = "—" if not j or j == 1 else f"{old_in - old_out:,}"
        loss = "—" if i <= 1 else f"{current[i - 1] - current[i]:,}"
        before = f"{old_in:,}" if j else "—"
        now = f"{current[i - 1]:,}" if i else "—"
        rows.append(
            f"| [{i + 1}. {name}]({STEPS[i][1]}.md) | {before} | {prior_change} | {old_out:,} | {now} | {loss} | **{current[i]:,}** |"
        )
    measures = c["metrics"]
    matched = [v for v in measures.values() if v["decisions"].get(6, {}).get("recheck")]
    extra = study.new_reviews

    def count(i):
        return sum(measures[k]["exit"] is None or measures[k]["exit"] > i for k in extra)

    changes_by_sex = [
        "| Passed | Men · before → now | Women · before → now | Either · before → now |",
        "|---|---:|---:|---:|",
    ]
    for i in range(8, 12):
        was = past["sides"][CRITERIA[i]]
        now = study.phases["summary"][f"r{i}"] if i < 11 else study.screening["summary"]
        cells = " | ".join(f"{was[v]} → {now[v]}" for v in (*SIDES, "either"))
        changes_by_sex.append(f"| {i + 1}. {FILTERS[i]} | {cells} |")

    parts = [
        "# What changed when we moved the filters?",
        f"In [{past['edition']}]({BASE}/tree/{past['edition']}), we looked for a recommendation immediately after defining the measurement. That left {previous['definition'] - previous['recognition']:,} without a recorded match. We moved the practical checks ahead of recognition and made an explicit decision for every measurement that reached each one.",
        "Read the table across. The previous edition ran these filters in a different order, so each column starts with the measurements that actually reached that test. Step 2 can turn one name into several tests. Below Step 8 the counts include a measurement if it passed for either sex.",
        "\n".join(
            [
                "| Step now | Before · in | Out | Left | Now · in | Out | Left |",
                "|---|---:|---:|---:|---:|---:|---:|",
                *rows,
            ]
        ),
        f"The inventory grew by {current[0] - previous['inventory']} names. [See the subsequent corrections to exposure and walking tests](behavior-review.md). One more {link('entry/703', 'pulse entry')} now shares an identity with resting heart rate. We removed {study.screen['corrections']['procedure']} procedure and quality-control fields from the list of human measurements.",
        f"Changing the order exposed gaps in our earlier work. We documented {link('r6/rechecked', str(len(matched)) + ' additional recommendation matches')} and {link('r8/new', str(len(extra)) + ' more measurements')} met the review rule. We reused earlier decisions where they still applied. We could not retrieve every source in full, so missed matches remain possible.",
        "\n".join(changes_by_sex),
        f"## The {len(extra)} additional candidates we checked for data",
        f"Of these, {count(8)} had suitable data, {count(9)} had a sustained trend and {count(10)} passed the direction test. {count(11) or 'None'} passed the mortality screen. Each link leads to the evidence for that measurement.",
    ]

    def reason(k, side):
        record = measures[k][side]
        i = record["exit"]
        if i == 11:
            score = record["mortality"]
            q = "&lt;0.0001" if score["q"] < 0.0001 else f"{score['q']:.4f}"
            return f"12 · C {score['c']:.3f}, adjusted p {q}"
        if i in (8, 9, 10):
            return f"{i + 1} · {record['reason']}"
        return "Passed"

    table = ["| Measurement | Men · first exclusion | Women · first exclusion |", "|---|---|---|"]
    for k in sorted(
        extra, key=lambda k: (measures[k]["exit"] or 12, measures[k]["name"].casefold())
    ):
        row = measures[k]
        table.append(
            f"| {link('test/' + str(k), row['link']['measure'])} | {reason(k, 'men')} | {reason(k, 'women')} |"
        )
    parts.append("\n".join(table))
    parts += [
        f"Blood lead and cadmium passed in both sexes. Mercury ranked deaths in the unexpected direction in men. The estimate for {link('test/742', 'automated systolic pressure')} was inconclusive in both sexes. The more general {link('test/7', 'resting systolic average')} still passes. It includes the same automated readings and many more observations. This comparison cannot tell us which cuff works better.",
        "## Mortality finalists",
    ]
    for side in SIDES:
        was = set(past["finalists"][side])
        now = {k for k, r in measures.items() if side in r and r[side]["exit"] not in range(8, 12)}
        parts.append(
            f"**{side.title()}** · {len(now)} passed, {len(now - was)} gained and {len(was - now)} lost. "
            + link(f"r11/all?sex={side}", "See every test.")
        )
    parts += [
        "Additional age data shifted the fitted bracket for QT intervals in both sexes and the second systolic reading in women. See the [age windows and their effects](criteria.md#sensitivity-of-the-new-profiles).",
        "We repeated the adjustment for multiple testing over the revised set of tests in each sex. The same people had already contributed to earlier evaluations. These results remain exploratory.",
        "[See every measurement](inventory.md) · [Inspect the mortality comparisons](screen.md) · [Earlier accessibility comparison](access-changes.md)",
    ]
    return "\n\n".join(parts)
