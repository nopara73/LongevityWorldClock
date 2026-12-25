"""The README chapters connect to the same release's interactive study."""

from collections import Counter
from textwrap import dedent
from urllib.parse import quote

from lwc.catalogue import SOURCE_SPAN

from . import behavior, exclusions, interpretation, routes
from .clocks import CLOCKS
from .metadata import BASE, RESEARCH, download, reader
from .research import catalogue
from .sources import recommendation_list, sources, study_table
from .steps import FILTERS, STEPS, TITLES
from .study import LABELS, SIDES, dataset, interval


def guide(info, study):
    def link(path, title):
        return f"[{title}]({reader(info, path)})"

    def section(slug, body, *, directory=""):
        article = dedent(body).strip()
        if slug in highlights:
            body, marker, destination = article.rpartition("\n\n[Next → ")
            if not marker:
                raise ValueError(f"Missing next chapter after {slug}")
            article = (
                body
                + "\n\n"
                + exclusions.markdown(highlights[slug], link)
                + (
                    f"\n\n**{link('step-11/kept', format(bysex[10]['either'], ',') + ' biomarkers')} remain.**"
                    if slug == "surveys"
                    else ""
                )
                + marker
                + destination
            )
        if directory:
            article += "\n\n" + directory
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
    bysex = {9: {"either": cnt[9]}, **{i: study.sex_counts["r" + str(i)] for i in (10, 11, 12)}}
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
    olink = c["raw"][100009]["family"]["batch"]
    section(
        "inventory",
        f"""
    # {TITLES["inventory"]}

    If we want to find the best biomarkers of aging, which ones should we investigate in the first place?

    Starting with a single database leaves that choice to the people who designed it. The 2011–14 US national health surveys measured grip strength. Some earlier surveys measured thigh circumference. The choice of survey alone can decide which one we study. [How other clocks chose their inputs](clocks.md)

    We searched population surveys, clinical recommendations, laboratory catalogues, fitness tests, consumer devices and research studies. Just two families, {raw_link(100001, "genetic variants")} and {raw_link(100005, "DNA methylation")}, account for [roughly {study.dna_scale} possible readings](coverage.md#how-big-are-the-groups-we-considered-together).

    **{link("inventory", "Explore the complete inventory →")}** · {link("inventory/backfilled", f"{later:,} entries found in later steps")} · [Suggest a missing metric]({BASE}/issues/new)

    | Largest categories | Individual entries |
    |---|---:|
    {categories.strip().replace(chr(10), chr(10) + "    ")}
    | {link("inventory/individual", f"All {len(counts)} categories")} | **{cnt[0]:,}** |

    The table counts individual entries. Another {link("inventory/families", str(r["family_rows"]) + " rows")} cover whole families. For instance, the same rule excludes every inherited variant because your genotype stays fixed. For {raw_link(100042, "blood chemistry")}, each test needs its own decision.

    A single plasma panel contributed thousands of protein names. We kept {len(olink["keep"]):,} separate entries, including {raw_link(6226, "neurofilament light")}, and grouped the rest under {raw_link(100009, "the assay they share")}. A calibrated blood concentration and a relative signal on a research array can represent very different quantities. We kept the assay and units with each entry. You can still {link("inventory/grouped", f"search all {r['grouped_names']:,} names filed under families")} and see where each stopped.

    Whenever we found a new measurement, we added it here and kept the original label. Take {raw_link(9206, "blood pressure")}. We listed both numbers from a cuff, {raw_link(7, "systolic pressure")} and {raw_link(8, "diastolic pressure")}, as well as the original label. That gives us three entries for two readings.

    [Next → {TITLES["filters"]}](filters.md) · [Save the interactive study]({download(info, RESEARCH)})
    """,
    )
    heart = next(
        row["total"] for row in study.methods if row["first"] == 9 and row["second"] == 558
    )
    low, delta, high = heart["quantiles"]
    section(
        "filters",
        f"""
    # {TITLES["filters"]}

    Different names can mean the same thing. A single name can also hide several measurements. We had to decide what to count.

    Someone squeezes a grip gauge three times with each hand. The best attempt on the left measures 40 kilograms of force and the best on the right measures 50. Their {test(53, "strongest grip")} is 50. Their {test(7074, "combined grip")} is 40 + 50 = 90. The same six attempts give two distinct measurements. We kept both.

    We counted a quantity once even when there were several ways to measure it. A more sensitive assay for {test(1125, "C-reactive protein")} can read lower concentrations. It still measures the same protein. We also merged formulas that simply change the scale of a measurement, such as {test(6637, "body roundness index")} and {test(31, "waist-to-height ratio")}.

    Counting once still leaves a choice of method. Among {heart["paired"]:,} people in the training data who had both a {test(9, "resting pulse count and an electrocardiogram (ECG)")}, the median difference was {delta:+.0f} beats per minute (ECG minus pulse). The middle 95% ran from {low:+.0f} to {high:+.0f}. We counted resting heart rate once and used the pulse protocol. [Compare measurements taken on the same people](methods.md).

    Sometimes the instructions change the target itself. A comfortable walking speed and a maximum walking speed can be timed on the very same stretch of floor. We kept them separate.

    We needed objective readings. Asking people to rate their health from 1 to 10 still asks for an opinion. We dropped scores that depend on such ratings, even when some ingredients came from a lab.

    Of the {link("inventory/individual", f"{cnt[0]:,} names")}, {r["backfilled"]:,} pointed to existing decisions and {link("r1/unmapped", f"{unmapped:,} had no numerical result of their own")}. Splitting broad concepts such as blood pressure turned the remaining {r["represented_seeds"]:,} entries into {r["expanded"]:,} proposed readings.

    We merged {r["decisions"]["alias"]:,} duplicates, including {r["grouped_methods"]:,} alternative methods for {r["targets_with_methods"]:,} quantities. We removed {r["decisions"]["rating"] + r["corrections"]["rating"]:,} ratings or scores that rely on judgment and {r["corrections"]["procedure"]} entries about the procedure itself, such as {test(525, "the time spent measuring blood pressure")}. **{link("r1/kept", f"{cnt[1]:,} distinct objective measurements")} remain.**

    {link("r1/split", "Splits")} · {link("r1/different", "Replacements")} · {link("r1/merged", "Merges")} · {link("r1/ratings", "Ratings")} · {link("r1/lost", "Scores and procedural exclusions")}

    [Next → {TITLES["age-dependency"]}](age-dependency.md)
    """,
    )

    def early_step(i, body, *, directory=""):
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
            directory=directory,
        )

    mortality_clocks = [clock for clock in CLOCKS if clock.target == "Mortality"]
    require_age = sum(clock.age == "Yes" for clock in mortality_clocks)
    early_step(
        2,
        f"""
    Two people of the same sex bring in identical test results. One is 40. The other is 60. We want the clock to give them the same answer.

    {test(6562, "Clinical PhenoAge")} would put them [17.8 years apart](clocks.md). We reviewed {len(mortality_clocks)} clocks trained to predict mortality. Of those, {require_age} use chronological age to calculate a score. We excluded measurements that would bring age into ours.

    A lab can use {test(109, "creatinine")}, {test(117, "cystatin C")} or both to estimate how well the kidneys filter blood ({test(6706, "eGFR")}). We excluded the [standard CKD-EPI estimates](https://www.niddk.nih.gov/research-funding/research-programs/kidney-clinical-research-epidemiology/laboratory/glomerular-filtration-rate-equations/adults) because their formulas also use chronological age. The blood measurements themselves passed this step. So did an adult equation that uses cystatin C alone. All three still faced the later filters.

    Age can even enter before the test begins. UK Biobank uses age to set the {test(654, "maximum workload on its exercise bike")}. Two equally capable riders can finish the prescribed test at different loads. We set that result aside. We also excluded scores whose makers disclosed too little to verify that they work without age.

    We still use age in research, for instance to compare two 55-year-olds. The calculator never asks for it.
    """,
    )

    early_step(
        3,
        f"""
    Take two people who have both quit smoking. One smoked a pack a day for twenty years, the other for two. Their {test(7044, "smoking histories")} differ by eighteen pack-years. How well their lungs work today is a separate question.

    We excluded measurements that require a record of what happened to someone. We kept measurements of their present condition, even when it bears the marks of their past.

    That distinction can be surprisingly narrow. A dentist can count {test(6510, "teeth that have fillings today")} by looking at them. Counting {test(6509, "teeth lost to decay")} requires knowing why each tooth is missing.

    History can enter a score through a single ingredient. The American Heart Association’s {test(6707, "Life’s Essential 8")} gives former smokers different scores depending on {test(7559, "how long ago they quit")}. We excluded the total and assessed readings such as blood pressure separately.
    """,
    )

    early_step(
        4,
        f"""
    We both weigh 75 kg today. A year ago you weighed 80 kg and I weighed 70 kg. You’ve lost 5 kg. I’ve gained 5 kg.

    To measure weight change we need to know where each of us started. We excluded measurements that track a change from a person’s own earlier baseline.

    | Same readings | Keep at this step | Exclude |
    |---|---|---|
    | Seven nights of heart rate variability | {raw_link(10179, "Average across the seven nights")} | {test(7561, "Change from the first night to the last")} |
    | A week of morning weighings | {raw_link(10127, "Average weight")} | {raw_link(10183, "Weight gained or lost over the week")} |
    | Grip tests a year apart | {test(53, "Current grip strength")} | {test(6915, "Annual loss of strength")} |

    The seven-night average illustrates the rule. Our {test(6462, "mortality data for heart rate variability")} came from five minutes of a resting ECG. Those data can’t tell us how well the overnight average predicts mortality.

    We kept {test(17, "heart rate recovery")} even though it takes two readings. The fall in heart rate during the first minute after exercise tells us how the body responds to a specific challenge today.

    A speedometer tells you how fast you’re going now. In the same way, a rate can describe your present condition.

    Researchers used [12 years of follow-up](https://elifesciences.org/articles/54870) to develop {test(6581, "DunedinPoAm")} and [20 years](https://elifesciences.org/articles/73420) to develop {test(6582, "DunedinPACE")}. To estimate your pace of aging, either clock needs just one blood sample. Both passed this step. The specialized DNA methylation test put them out of reach at [Step 8](access.md).
    """,
    )

    early_step(
        5,
        f"""
    How fast you walk depends on how much of a hurry you’re in. How far you can run in 12 minutes depends on your fitness.

    **Eliminate measurements that can be improved by an act of will alone.**

    We assume people follow the instructions honestly. On the same course, with the same stopwatch, changing a few words can change what we measure.

    | Instruction | Decision |
    |---|---|
    | {test(64, "Walk the course at your usual pace")} | Exclude. The person chooses the pace, even on a marked course. |
    | {test(6860, "Walk as fast as possible")} | Keep. The result measures maximum walking speed. |
    | {test(39, "Cover as much ground as possible in 12 minutes")} | Keep. In the Cooper run the runner can pace themselves, but the goal is to maximize distance. |

    The distinction carries over to composite scores. The {test(6538, "Short Physical Performance Battery")} includes a usual-pace walk, so we excluded the total. We kept the time to {test(911, "stand up five times as fast as possible")}.

    A choice can take time to show up. Abstaining before a blood draw can lower {test(799, "blood alcohol")} without improving liver function.

    Some exposures happen without a person’s knowledge. A family may have little control over the fluoride in their water. We kept {test(1530, "fluoride measured in a person’s urine")}. We excluded {test(804, "fluoride measured in the water")} because it describes the water supply.

    [How we judged breathing, sleep, medicines and mixed exposures](behavior-review.md)
    """,
    )

    early_step(
        6,
        f"""
    We want targets an adult can deliberately change. Consider {test(99, "lipoprotein(a)")}. A person can reduce their cardiovascular risk through exercise and diet while the concentration barely moves. We excluded readings at least that hard to change in practice.

    Protecting your hearing can prevent further loss. A hearing aid can make a conversation easier to follow. Neither improves the {test(6623, "unaided hearing threshold")} measured in the examination. We also excluded {test(1770, "distance vision with the usual glasses or contacts")} because new lenses alone can improve the result.

    An adult who stands 180 cm tall and has a 90 cm waist has a {test(31, "waist-to-height ratio")} of 0.50. At 81 cm around the waist, it’s 0.45.

    We dropped {test(26, "adult height")} on its own. The ratio can change even if height stays fixed. It survived as one biomarker that requires two readings.

    We counted changes in the measurement itself, even when their effect on survival is unknown. We marked uncertain decisions in the {link("step-7/uncertain", "evidence for this step")}.
    """,
    )

    early_step(
        7,
        f"""
    A biomarker can be an excellent target on paper and practically useless if you can’t get it measured.

    How accessible is accessible enough? We settled on routine bloodwork as our benchmark. Could an ordinary person in most countries obtain the exact reading about that easily, at home or through a typical local provider?

    A gym can provide the machine for a {test(52, "leg press maximum")}. To measure {test(7182, "power per kilogram")} you also need to know how fast the weight moved. We kept the maximum and dropped the power measurement.

    You can book a dental appointment. Getting {test(1771, "mean gum attachment loss")} requires a [chart of readings at specified sites around each tooth]({c["routes"][c["metrics"][1771]["decisions"][7]["route"]]["reference"]}). A routine checkup rarely returns that chart.

    We excluded direct VO₂max testing, which requires analysis of breathing gases during exercise, and {test(37, "DXA scans for bone density")}. The {test(6693, "Cooper estimate of VO₂max")} needs only a measured course and a timer. Its evidence has to stand on its own.

    We kept {test(82, "forced vital capacity")} because basic spirometers report the volume of a whole forced breath. We excluded {test(117, "cystatin C")}. Some labs offer it, but we couldn’t establish routine local access across countries. This is a judgment about access. We didn’t survey every country.

    [How to obtain each reading](routes.md) · {link("r7/uncertain", "Close calls and gaps in the evidence")}
    """,
    )

    early_step(
        8,
        f"""
    We selected {r["documents"]} guidelines and recommendations covering preventive medicine, clinical practice, sports science and longevity. We excluded measurements for which none of these sources recommended a use.

    A recommendation can be as specific as testing adults with a suspected sleep disorder. The [American Academy of Sleep Medicine](https://pmc.ncbi.nlm.nih.gov/articles/PMC6040807/) supports using wrist activity recordings to assess the timing of sleep in adults with circadian rhythm disorders.

    We accepted an established way of measuring the recommended feature, even if the guideline didn't name the index. The {test(75, "Sleep Regularity Index")} compares whether someone is asleep or awake at the same minute on successive days. It captures naps and awakenings as well as shifts in bedtime. We counted it as an [indirect measure of regularity](https://pubmed.ncbi.nlm.nih.gov/33864369/).

    The distinction matters for calculated measurements. A recommendation for a blood count gives a reason to measure several types of white blood cells. It doesn't establish a use for the {test(6669, "ratio of neutrophils to lymphocytes")}.

    A mention, a recommendation for children alone or a proposal in a research paper was insufficient. We counted optional uses, even when another source discouraged the test in a different setting.

    [Guidelines by topic](#guidelines-and-recommendations) · {link("sources", "Study browser")} · {link("step-9/proxy", "Indirect matches")} · [How we chose the sources](criteria.md#eligibility)
    """,
        directory=recommendation_list(c, link),
    )

    early_step(
        9,
        f"""
    A recommendation tells us someone has a use for a reading. We also wanted evidence that researchers had studied the reading itself.

    We required a systematic review or meta-analysis dedicated to the measurement. A separate meta-analysis within a broader review qualified. A review could compare methods of measuring the same thing. Listing a test in a battery or using it to follow the effects of a treatment was insufficient.

    Suppose you run 2,400 metres in twelve minutes. The Cooper equation estimates maximum oxygen uptake at about 42 mL/kg/min. A reliable distance test could still give a poor estimate of oxygen uptake. We found a [review of the distance test]({c["metrics"][39]["decisions"][9]["reference"]}) in young people. We couldn’t verify a dedicated review of {test(6693, "the conversion")}. Only {test(39, "the distance")} passed.

    A review could answer a different question from ours. {test(135, "Erythrocyte sedimentation rate")} measures how far red blood cells settle in an hour. A [review of that rate in malaria]({c["metrics"][135]["decisions"][9]["reference"]}) met this rule. Whether it predicts earlier death among peers is a [separate test](screen.md).

    {link("r9", "Review decisions and citations")}
    """,
    )

    def by_step(i):
        return "\n    ".join(
            [
                "| At this step | Men | Women | Either sex | Dropped from either-sex total |",
                "|---|---:|---:|---:|---:|",
                age_row(i, FILTERS[i]),
            ]
        )

    surveys = {
        w
        for src in study.cohorts
        if src["title"].startswith(("NHANES", "Continuous NHANES"))
        for w in src["waves"]
    }
    outside = [
        item
        for item in study.availability
        if any(a["available"] for a in item["by_sex"])
        and not any(surveys.intersection(a["waves"]) for a in item["by_sex"])
    ]
    section(
        "surveys",
        f"""
    # {TITLES["surveys"]}

    Of the {cnt[9]:,} biomarkers remaining, which ones actually predict mortality?

    To answer this question, we need individual records containing five things.

    - The biomarker measurement.
    - Age at measurement.
    - Sex.
    - Duration of follow-up.
    - Whether the person died during follow-up.

    Our [databases](#databases) contained **{study.linked:,} examinations linked to mortality follow-up**. For {len(outside)} biomarkers, including {test(911, "five rapid chair rises")} and {test(6462, "short-term heart rate variability")}, every linked record came from outside the US National Health and Nutrition Examination Survey (NHANES).

    Data availability was particularly limiting for physical and cognitive performance. The [Cooper Center study](https://www.bmj.com/content/337/bmj.a439), for example, reported on 8,762 men. Its published summaries don’t tell us each man’s {test(52, "maximum leg press")} and how long he was followed.

    We checked for linked records separately in men and women [aged 20–79 at baseline](cohorts.md#what-counts-as-the-same-age). We kept a measurement even if only a handful of people had it. The mortality test comes next.

    {by_step(10)}

    [Enrollment, follow-up and clinical cohorts](cohorts.md) · {link("surveys", "Participants by study")} · [Other datasets we checked](data-search.md)

    [Next → {TITLES["screen"]}](screen.md)
    """,
        directory=study_table(study),
    )

    def pair_example(k, label):
        def result(j, side):
            t = study.single[j, k]
            score = link(f"test/{k}/{side}", f"{t['c']:.1%}")
            verdict = "Passed" if t["predicts"] else "Excluded"
            return f"{score} · {verdict}"

        return f"| {label} | {result(1, 'men')} | {result(2, 'women')} |"

    kept = bysex[11]
    grip = study.single[1, 53]
    sleep = study.single[1, 75]
    bp = study.single[1, 7]
    hypotheses = [t for t in study.single.values() if "shared_test" not in t]
    section(
        "screen",
        f"""
    # {TITLES["screen"]}

    Given two people, can this biomarker help predict who dies first?

    A biomarker could do that simply by telling us who’s older. So we control for age.

    But why not control for smoking as well?

    Because we want our biomarkers to capture the effects of smoking.

    Don’t we want them to capture the effects of aging as well?

    We control for how old you are chronologically. If that also controls for how old you are biologically, we might as well wrap up this entire research project.

    ### Comparing pairs

    We paired people of the same age and sex examined in the same round of the same study.

    We only compare people when we know who died first. We don’t need to know when both died. Knowing that the other person was still alive when the first one died is enough.

    ### How often did we get it right?

    Take two men of the same age. We found that the man with the weaker grip was more likely to die first.

    We tested that prediction on men we hadn’t used to discover the pattern. Across {grip["pairs"]:,} pairs, we got it right **{grip["c"]:.1%}** of the time. A coin toss would average **50%**.

    That percentage is the **C-index**. A correct prediction earns one point, a tie earns half a point and a wrong prediction earns nothing.

    Sometimes the risk is higher at both ends of the scale. To allow for that, we fitted a curve to each biomarker. It could rise, fall, level off or change direction once.

    | Biomarker | Men | Women |
    |---|---|---|
    {pair_example(53, "Strongest grip")}
    {pair_example(75, "Sleep Regularity Index")}
    {pair_example(7, "Systolic blood pressure")}

    ### Why we kept blood pressure and dropped sleep regularity

    In men, sleep regularity scored **{sleep["c"]:.1%}**. Systolic blood pressure scored just **{bp["c"]:.1%}**.

    We had {bp["pairs"]:,} pairs for blood pressure and only {sleep["pairs"]:,} for sleep regularity. And one person can appear in many pairs. Those {sleep["pairs"]:,} sleep comparisons came down to just {sleep["earlier_deaths"]:,} deaths.

    We required two things.

    1. **How often were we right?** We had to beat 50% on people we hadn’t used to fit the curve.
    2. **How strong was the evidence?** We checked whether the people who died first had higher risk scores on average. We allowed for the extra chances to get lucky when fitting different curves and testing so many biomarkers.

    Sleep regularity beat chance in both sexes, but the evidence was too weak to pass the second test. Blood pressure passed both.

    Different people took the two tests. To find out which predicts better, we’d have to compare them on the same pairs.

    <details>
    <summary>How we tested the predictions</summary>

    We matched age in whole years, used all available follow-up and excluded pairs with equal follow-up times. We weighted pairs to account for how the studies sampled people.

    We split the development sample into five groups. We learned the curve from four groups and tested it on the fifth. Each group took a turn where we had enough pairs. We reserved two other samples for testing the finished clock.

    The C-index gives a narrow win and a wide win the same credit. The second test also uses the size of the gap between risk scores. We tested the average gap across all comparable development pairs, allowing for repeated appearances by the same people, the survey design and the choice of curve.

    For sleep regularity in men, the 95% confidence interval for the C-index was {sleep["lo"]:.1%} to {sleep["hi"]:.1%}. That interval takes the fitted predictions as given. The evidence for an average gap was weak once we allowed for the choice of curve (p = {sleep["p"]:.3f}).

    We counted {sum(t["sex"] == 1 for t in hypotheses)} distinct tests in men and {sum(t["sex"] == 2 for t in hypotheses)} in women. The tape estimate of body fat and the waist-to-height ratio share a test because one is a change of scale for the other within each sex.

    We applied the Benjamini–Hochberg correction separately in each sex. We required an adjusted p-value of 0.05 or less to limit false discoveries to 5% on average among the findings. For sleep regularity in men, the adjusted p-value was {sleep["q"]:.3f}.

    [Statistical methods and assumptions](criteria.md#allowing-for-direction-and-shape) · [All estimates and confidence intervals](eligibility.md)

    </details>

    ### What survived

    In {sum(t["p"] is None for t in hypotheses)} of {len(hypotheses)} tests we lacked enough data for the second check. We set those results aside as inconclusive.

    Of the {bysex[10]["either"]} biomarkers, **{link("r11/kept", kept["either"])} passed** in at least one sex and {link("r11/lost", bysex[10]["either"] - kept["either"])} fell out. We kept {link("r11/kept?sex=men", kept["men"])} for men and {link("r11/kept?sex=women", kept["women"])} for women.

    {link("r11/all?sex=men", "Men’s curves")} · {link("r11/all?sex=women", "Women’s curves")}

    [Next → {TITLES["direction"]}](direction.md)
    """,
    )
    plateau = study.turn_checks["cases"]["plateau"]
    bm = study.single[1, 27]
    bw = study.single[2, 27]
    section(
        "direction",
        f"""
    # {TITLES["direction"]}

    A curve can predict who dies first and still point us toward a harmful target. If people with an illness have low readings, the model may reward higher values even when raising them would be dangerous.

    For each measurement, we used [published medical evidence](eligibility.md#medical-evidence) to specify what would be cause for concern. For some tests only a range made sense. For others we could defend a direction. We excluded measurements with no defensible interpretation.

    ### The same shape can lead to two decisions

    The curve for {test(27, "body mass index")} dipped near {bm["bend"]:.1f} kg/m² in {link("test/27/men", "men")} and {bw["bend"]:.1f} in {link("test/27/women", "women")}. Both curves predicted mortality. To justify using a range, we also needed evidence on each side of the dip.

    We compared people on the same side of the dip, still matching age and study wave. Below the dip, does the person with the lower body mass index tend to die first? Above it, does the person with the higher index tend to die first?

    | Side of the dip | Men · C (interval) | Women · C (interval) |
    |---|---:|---:|
    | Lower | {interval(bm["arms"][0])} | {interval(bw["arms"][0])} |
    | Higher | {interval(bm["arms"][1])} | {interval(bw["arms"][1])} |

    The intervals allow for the different places we could have split the curve. Only the lower side in women includes 0.50. We kept body mass index for men alone. The difference in decisions doesn’t establish a sex difference, and neither dip identifies an ideal weight.

    ### When only one side is clear

    A bend can be a fitting error. In [a simulation](criteria.md#which-shapes-did-we-recover) where risk fell and then stayed flat, the curve turned upward in {plateau["shapes"]["tails"]} of {plateau["simulations"]} trials.

    A single side can suffice when the medical evidence supports that direction on its own. We required it to cover at least as far as the median and agree with the ordering from one end of the curve to the other.

    In {link("test/7/women", "women’s systolic pressure")}, the evidence supported concern about high pressure. The small bend at low pressure was inconclusive. We kept the reading and flagged the uncertainty. For {test(110, "blood urea nitrogen")}, only the low side was clear. That would miss the concern about high values in kidney disease. We excluded it in both sexes.

    We also checked how much the list depended on that judgment. [Requiring evidence on both sides of every turn](sensitivity.md#uncertain-tails) would leave {study.robustness["strict_turns"]["clinical"]["either"]} of the {study.survivors[12]} biomarkers.

    {by_step(12)}

    [How we checked each side](criteria.md#medical-interpretation) · [All medical expectations and decisions](eligibility.md#medical-evidence)

    [Next → {TITLES["model"]}](model.md)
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
    Several finalists can give the same ranking, or reuse the same tape reading. We had to decide which results deserve separate places in the equation and how many readings a person would need to supply.

    A person with an 80 cm waist and a 50 cm thigh has a {test(7048, "waist-to-thigh ratio")} of 1.60. Another person with a 90 cm waist and a 60 cm thigh has a ratio of 1.50. The larger waist goes with the smaller ratio. Both waist circumference and the ratio passed our mortality and medical checks. The two terms together need two tape readings.

    Now consider a woman 160 cm tall with an 80 cm waist. Her {test(31, "waist-to-height ratio")} is 0.50. The {test(6636, "relative fat mass")} formula estimates her body fat at 76 − 20 / 0.50 = 36%. Once we know the ratio and sex we know the estimate exactly. We counted the two targets separately, tested their shared signal once and gave the ratio one place in the model.

    A **term** is the contribution of one biomarker to the equation. Several terms can reuse one reading. Others, such as the {test(118, "urine albumin-to-creatinine ratio")}, need two readings for a single term. We counted every distinct input once.

    | Group | Passed individually | Terms in the full model | Distinct readings required |
    |---|---:|---:|---:|
    {input_count("men")}
    {input_count("women")}

    Requiring complete data for either full panel would leave us with nobody to test.
    """,
        "joint",
    )

    def errors(side):
        h = study[side]["hidden"]
        a, b = h["random"], h["block"]
        return f"| {side.title()} | {study[side]['factors']['n_unknown']} | {a['conditional']['mae']:.3f} | {b['conditional']['mae']:.3f} | {b['zero']['mae']:.3f} |"

    # One observed link across two otherwise separate collections.
    fg = women["factors"]
    esr, waist_id, alb = (fg["ids"].index(k) for k in (135, 20, 123))
    overlap = fg["overlap"]
    if overlap[esr][waist_id] or min(overlap[esr][alb], overlap[waist_id][alb]) < 2:
        raise ValueError("Review the ESR and waist example")
    hidden_bp = max(
        (
            r
            for r in men["audit"]["one_test"]
            if r["performance"]["pairs"] and r["corr"] is not None
        ),
        key=lambda r: r["performance"]["pairs"],
    )
    pressure_check = hidden_bp["performance"]
    ranks = pressure_check["estimates"]
    model_step(
        "missing",
        f"""
    Nobody in the women’s development sample had both a {test(20, "waist measurement")} and an {test(135, "erythrocyte sedimentation rate")} (ESR). We can’t simply look up whether a larger waist tends to go with a higher ESR.

    We do have **{overlap[esr][alb]:,} women with ESR and serum albumin** and **{overlap[waist_id][alb]:,} with waist and serum albumin**. Albumin and other shared tests give us an indirect estimate.

    A correlation measures how closely two readings move together, from −1 for perfectly opposite movement to +1 for perfectly parallel movement. We measured correlations wherever possible. From the overlaps we estimated a correlation of {fg["completed"][esr][waist_id]:.2f} between ESR and waist on the scale used for modeling. That estimate depends on relationships carrying across surveys. Two different answers can fit the observed data equally well.

    We hid known correlations, first individually and then in whole groups to mimic a survey that skipped several tests. An error of 0.07 means we might have estimated 0.33 where we could directly observe 0.40.

    | Group | Unknown correlations | Mean error, separate | Mean error, blocks | Blocks, assume zero |
    |---|---:|---:|---:|---:|
    {errors("men")}
    {errors("women")}

    All errors are absolute differences. The harder check was hiding groups. It still can’t tell us the error on relationships no one observed.

    For a missing reading we used the person’s other tests to estimate a range of plausible values. We averaged the points those values would add to the score.

    We also hid a known reading and tried to recover it from the other measurements. For {test(hidden_bp["metric"], LABELS[hidden_bp["metric"]][1])} in {pressure_check["n"]:,} men, the correlation between estimated and measured values was {hidden_bp["corr"]:.2f}. On the same pairs the measured reading gave C = {ranks["small"]["c"]:.3f} and the estimate gave {ranks["hidden"]["c"]:.3f}. An estimate can carry information from other tests that the measurement itself lacks. That’s why we report results with complete inputs separately. The calculator requires every reading.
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
    Entering the same waist measurement four times can change a prediction without giving the model any new information.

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
    We need to learn how much each reading contributes to the score. Our only clue about the right order for two men aged 55 comes from their follow-up. If the first died while the second was still alive, we want the first man’s total to be higher.

    Moving the first man’s score from just below the second man’s to just above it changes the credit for that pair from zero to one. While the order stays the same the C-index gives no hint which adjustment helped. To learn from smaller changes we used a penalty that falls smoothly as the first man’s score rises relative to the second’s.

    | First man’s score minus second man’s | Credit in C | Fitting penalty |
    |---:|---:|---:|
    | −1 | 0 | 1.313 |
    | 0 | ½ | 0.693 |
    | +1 | 1 | 0.313 |

    We calculated this penalty as ln(1 + exp(−difference)) and minimized its weighted average across pairs. We also penalized large contributions, sharp bends and reliance on uncertain estimates. We judged the resulting rankings by the actual C-index.

    We learned a curve for each test. A change in systolic pressure from 90 to 100 mmHg can have a different effect from a change from 150 to 160. Where we had enough distinct values, we used five points in the training distribution to shape each curve. Beyond the outer points, the fitted contribution can rise or level off as a reading becomes more extreme.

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
    A formula built from every useful test would be hard to complete. We tried smaller sets of readings and measured how much predictive ability we could keep.

    The men’s full panel ranked {demo["full_oof"]:.3%} of comparable pairs correctly during development. We estimated missing measurements to compare all panel sizes on the same people. A coin flip would get 50%. We chose to keep at least 95% of the **improvement over chance**.

    **50% + 0.95 × ({demo["full_oof"]:.3%} − 50%) ≈ {target:.3%}**

    With {size - 1} readings the search reached {demo["curve"][size - 2]["c"]:.3%}. With {size} it reached {demo["curve"][size - 1]["c"]:.3%}, just {(demo["curve"][size - 1]["c"] - target) * 100:.3f} percentage points above the target. A different sample could move the cutoff.

    | Group | Full C | Chosen C | Inputs for 90% | 95% | 99% |
    |---|---:|---:|---:|---:|---:|
    {pick("men")}
    {pick("women")}

    At each size we kept up to ten promising combinations and tried swaps. We refitted the leading combination and scored it on people left out of fitting. Five groups took turns as that check. A larger budget could replace earlier choices.

    These are the smallest budgets we **found** that reached each target. An exhaustive search might find smaller ones. All five groups helped screen the individual biomarkers and choose the overall penalties. The estimates in this table belong to model development. We repeated the search at the selected budget on all development records to choose the final inputs.

    A strong predictor on its own may add little to the readings already selected. The individual C-indices below each use the people who had that particular test. The search judged whole combinations on the same people.

    [Every budget and selected combination](full-results.md)
    """,
        "panel",
    )

    def curve_row(side, k, label):
        data = study[side]["curves"]
        j = data["ids"].index(k)
        turns = data["shapes"][j]["turns"]
        where = ", ".join(f"{t['kind']} at {t['at']:.1f}" for t in turns) or "No turn"
        hits = sum(bool(r["shapes"][j]["turns"]) for r in data["stability"])
        return (
            f"| {side.title()} | {test(k, label)} | {where} | {hits} of {len(data['stability'])} |"
        )

    from .curve_checks import examples as shape_examples

    waist, _, _ = shape_examples(study)
    simulated = dataset("known-shapes")
    plateau = simulated["scenarios"]["j_strong"]["summary"]["women"]["revised"]["plateau_turns"]
    model_step(
        "risk-curves",
        f"""
    If most people have blood pressure near the middle of the range, a model can get a good average result while ranking unusually low readings badly. Step 12 let the curve for a reading turn once when used alone. In the combined equation we let each term turn more than once. The panel search applied the same penalty for bending to all terms. We then held the inputs fixed and tried a different penalty for each term.

    For each measured biomarker we gave equal weight to comparisons of low against middle values, middle against middle, and high against middle. We kept the smoothest setting close to the best result, then refitted the curves together.

    | Group | Reading | Fitted curve | Refits with a turn |
    |---|---|---|---:|
    {curve_row("men", 106, "Red cell distribution width (%)")}
    {curve_row("women", 106, "Red cell distribution width (%)")}

    Red cell distribution width measures variation in red blood cell size. A consistent turn should recur when we leave out different people. Each refit omitted a fifth of the development records. The table counts refits with a turn anywhere on the curve. The location can shift.

    Waist circumference enters five terms in each equation. {waist}

    [Change the waist reading]({reader(info, "bends/women?input=waist")}) to see the terms together. This calculation tells us what the equation would report if every other input stayed fixed. It can’t predict the effect of losing weight.

    We also simulated a test that gets better up to a point and then stops improving. With the women’s smoothing settings, the fit put a turn in that plateau in **{plateau} of {simulated["repeats"]} trials** with a strong signal. We counted even tiny reversals. A bend alone is weak evidence for an ideal value.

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

    def partial_row(side):
        d = study.participation[side]["direct"]
        r = d["results"]
        return (
            f"| {link('direct/' + side, side.title())} | {len(d['ids'])} of {len(study[side]['formula']['terms'])} | "
            f"{len(d['fields'])} | {r['n']:,} | {r['pairs']:,} | {interval(r['estimates'].get('observed_sum'))} | "
            f"{interval(r['deltas'].get('reconstructed-observed_sum'), 'diff')} |"
        )

    def direct_row(side, core=False):
        d = study[side]
        if core:
            r = d["audit"]["common_small"]
            n = len(d["common"]["panels"]["small"]["fields"])
            target = "Common readings"
        else:
            test = d["audit"]["budgets"][d["path"]["thresholds"]["90"] - 1]
            r = test["measured"]
            n = test["n_fields"]
            target = "90% target"
        return (
            f"| {link('direct/' + side, side.title())} | {target} | {n} | {r['n']:,} | "
            f"{r['deaths']:,} | {r['pairs']:,} | {interval(r['estimates'].get('small'))} |"
        )

    def sensitivity_row(key, title, part="audit"):
        def difference(side):
            estimates = study.editions[key]["paired"][side][part]["all"]
            effect = estimates["deltas"]["current-prior"]
            return f"{estimates['n']:,} | {interval(effect, 'diff', 4)}"

        return f"| {title} | {difference('men')} | {difference('women')} |"

    if women["audit"]["measured"]["n"] or not men["audit"]["measured"]["n"]:
        raise ValueError("Check interpretation of measured coverage")
    section(
        "performance",
        f"""
    # {TITLES["performance"]}

    How well would the clock rank people who took every test? We set aside about 30% of participants before screening. For each equation we first counted how many of those people we could score directly. We then included people with incomplete readings, estimating missing terms from other measurements.

    | Group | Internal holdout | People | Deaths | Pairs | C (95% interval) |
    |---|---|---:|---:|---:|---:|
    {check("men", "measured")}
    {check("men", "all")}
    {check("women", "measured")}
    {check("women", "all")}

    We could check the exact calculation in **{men["audit"]["measured"]["n"]:,} men and no women**. In particular, no women had both a waist measurement and a blood sedimentation rate in these records. The women’s C-index therefore depends on our estimates. The two rows for men cover different people. Their difference cannot tell us how much accuracy the estimates cost.

    Across the internal holdout we estimated {men["audit"]["coverage"]["small"]["missing_fraction"]:.1%} of the men’s terms and {women["audit"]["coverage"]["small"]["missing_fraction"]:.1%} of the women’s. We estimated every term for {men["audit"]["coverage"]["small"]["unmeasured"]:,} men and {women["audit"]["coverage"]["small"]["unmeasured"]:,} women who had other qualifying measurements. The calculator won’t do this. It asks for every reading.

    On exactly the same pairs as the full panels, the shorter panels kept **{retained(men)}** of the full panel’s improvement over chance in men and **{retained(women)}** in women when we estimated missing inputs. Both estimates fell just short of 95%. Both intervals include it. The intervals reflect variation among test participants. They leave out uncertainty about which formula a different training sample would produce.

    ### Smaller panels with complete readings

    We could check shorter equations directly. One set came from the search for 90% of the gain, before tuning individual curves. We fitted another using only tests commonly recorded together. For that check we also required every value to lie within the training range. Each row describes a different sample.

    | Group | Selection | Inputs | People | Deaths | Pairs | C (95% interval) |
    |---|---|---:|---:|---:|---:|---:|
    {direct_row("men")}
    {direct_row("women")}
    {direct_row("men", True)}
    {direct_row("women", True)}

    **How much did estimates add to the measured part of the published score?** In men we could check the complete equation. In {study.participation["women"]["direct"]["results"]["n"]:,} women, we had every reading except sedimentation rate. On those same pairs, we compared the sum of the measured terms with the score after adding the estimated term. A partial sum has no interpretation in years.

    | Group | Measured terms | Inputs | People | Pairs | C for the measured part | Change after estimating the rest (95% CI) |
    |---|---:|---:|---:|---:|---:|---:|
    {partial_row("men")}
    {partial_row("women")}

    ### How much did our sources matter?

    A good predictor among people with heart failure might tell us little about someone in good health. We repeated the study without the patient cohorts. We also repeated it without recommendations credited to sources {SOURCE_SPAN}, keeping every candidate in the inventory. Each comparison uses the same people and pairs for both equations, with estimates allowed. A positive difference favors the full study.

    | What we left out | Men | Difference in C (95% CI) | Women | Difference in C (95% CI) |
    |---|---:|---:|---:|---:|
    {sensitivity_row("community", "Patient cohorts · internal test")}
    {sensitivity_row("documents", f"Sources {SOURCE_SPAN} · internal test")}
    {sensitivity_row("community", "Patient cohorts · later US surveys", "later")}
    {sensitivity_row("documents", f"Sources {SOURCE_SPAN} · later US surveys", "later")}

    [Compare the input lists, deaths and pairs](sensitivity.md)

    | Look closer | Men | Women |
    |---|---|---|
    | Full panel and straight lines on the same pairs | {link("results/men", "Compare")} | {link("results/women", "Compare")} |
    | All readings measured, including shorter alternatives | {link("direct/men", "Check")} | {link("direct/women", "Check")} |
    | Remove early deaths or change assumptions | {link("robust/men", "Test")} | {link("robust/women", "Test")} |
    | Influence of the study populations and recommendations | {link("changes/men", "Compare")} | {link("changes/women", "Compare")} |

    In the 2015–18 US surveys, the equations scored {interval(men["later"]["all"]["estimates"]["small"])} in men and {interval(women["later"]["all"]["estimates"]["small"])} in women, allowing estimates. Those figures rest on {men["later"]["all"]["deaths"]:,} and {women["later"]["all"]["deaths"]:,} deaths respectively. We knew results from both test samples when making some study choices. Independent confirmation will require new people measured with the published protocols.

    The [checks at ages 18–19 and during pregnancy](interpretation.md) also show why a high clock reading can be misleading.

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
    q = women["reference"]["synthetic"]
    fractions = [r["synthetic_fraction"] for r in women["reference"]["annual"]]
    if max(fractions) >= 0.5:
        raise ValueError("Choose an example that scores below every annual median")
    rankings = [r for side in SIDES for r in study.reference[side]["all_pairs"].values()]
    if any(r["changed"] for r in rankings):
        raise ValueError("Check precision of the age ranking")
    forced = [
        f"{LABELS[int(k)][0]} · {s} ({n:,})"
        for s in SIDES
        for k, n in study[s]["reference"]["forced_index_tails"].items()
        if n
    ]
    section(
        "years",
        f"""
    # {TITLES["years"]}

    A mortality score tells us which person the equation ranks higher. It has no natural unit. We chose to express it in years by comparing a person with people of the same sex at each age.

    Take the [woman in the calculator example](women.md). Her systolic blood pressure of {women["example"]["sbp"]} mmHg contributes {women["demo"]["contributions"][7]:+.6f}. Adding all {len(women["formula"]["terms"])} terms gives **{q["score"]:.6f}**. The equation ranks the person with the higher score as more likely to die first.

    {link("years/men", "Follow the men’s example")} · {link("years/women", "Follow the women’s example")}

    If we looked for an age group where her score was typical, we’d find none. She scores below the median at **every** age in our reference population.

    Imagine one room for each age from 18 to 79, all with the same number of women. In each room, count the fraction who score below her. In the room of 20-year-olds, {fractions[2]:.1%} do. That room adds {fractions[2]:.3f} years. Start at 18, add all 62 fractions and then add a projection for ages 80 and up.

    **18 + {q["observed_years"]:.5f} + {q["projected_years"]:.5f} ≈ {q["published"]:.1f} years** · {link("distribution/women", "See every addition")}

    Some older adults score lower than a typical 20-year-old. Those older groups contribute to the total too. The median clock reading at age 20 is **{men["reference"]["annual"][2]["median"]:.1f}** years for men and **{women["reference"]["annual"][2]["median"]:.1f}** for women.

    At ages 18–19, an estimated {men["reference"]["checks"]["young"]["over_80"]:.1%} of men and {women["reference"]["checks"]["young"]["over_80"]:.1%} of women scored above 80 years, including people with estimated readings. At those ages we couldn’t establish better-than-chance mortality ranking. A high reading does not tell us that a teenager has the risk of an 80-year-old.

    We also checked pregnancy separately in the 1999–2018 US surveys. At ages 20–44 the median reading was {study.limits["pregnancy"]["total"]["positive"]["median"]:.1f} years for pregnant women and {study.limits["pregnancy"]["total"]["negative"]["median"]:.1f} for other women with known status. Every comparison involved estimated tests. **The clock is unsuitable during pregnancy.** [See which terms account for the difference](interpretation.md#pregnancy).

    - **Who’s in each room?** We chose a single reference population, the US health surveys from 1988 to 2018. That way, the mix of countries doesn’t change with age.
    - **Missing readings.** A single estimate can squeeze scores toward the middle. We drew {study.reference["draws_per_person"]:,} possible profiles per person using age and available measurements. We used the same underlying measurements for related calculations, so waist divided by height agrees with the waist and height in the profile. Tests missing from an entire survey depend on what we can learn elsewhere. Simulating more profiles reduces numerical noise. It can’t recover a relationship the data never identified. The personal calculation requires all readings and never asks for age. {sides("recovery")}
    - **Beyond 79.** We projected the trend at 55–79 upward without a ceiling. The answer at high scores depends strongly on that assumption. Change it and see how much the result moves. {sides("projection")}

    We checked the conversion on all {sum(r["pairs"] for r in rankings):,} internal and later test pairs. Before display rounding, every pair kept its original ranking. The scale describes a position in these reference groups. It cannot tell you how long you’ll live or what a treatment would change.

    <details>
    <summary>Look up a few scores and compare the two ways of estimating missing tests</summary>

    | Score | Men · years | Women · years |
    |---:|---:|---:|
    {table}

    The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

    {("In a few cases, no value we could draw for a missing reading would keep a calculated index inside its training range. We kept the measured inputs and used the same [curve beyond the training range](scale.md) as the calculator. The affected indices and counts were " + " and ".join(forced) + ".") if forced else ""}

    We also held the score fixed within each sex and changed how we built the reference. The left column gives the age when we filled each gap with one estimate. The next columns show what happened when we allowed {study.reference["draws_per_person"]:,} possible profiles instead. The intervals cover sampling uncertainty in the change.

    | One estimate · years | Men · profiles | Change (95% CI) | Women · profiles | Change (95% CI) |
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
    added_tests = [
        c["metrics"][x["choices"][0]["metric"]]
        for x in added_entries
        if x["choices"] and x["choices"][0]["decision"] == "retain"
    ]
    # Count names at Step 1. At Step 2 a second method ceases to be an independent entry.
    family_rows = [x for x in c["raw"].values() if "family" in x]
    added_passes = [additions] + [
        sum(v["exit"] is None or v["exit"] > i for v in added_tests) for i in range(1, len(FILTERS))
    ]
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
    # What the inventory covers

    A source we used for {raw_link(3077, "identifying an odor")} also described {raw_link(8907, "detecting a faint odor")}. Someone can detect a smell without knowing what it is. A search for familiar test names can easily miss the second measurement.

    We compared a list of 8,900 source labels with four public catalogues and checked protocols, papers and selected measures within the larger families. This search contributed **{link("inventory/new", str(additions) + " individual candidates")}**.

    | Catalogue | Records or fields | Different labels | Exact name matches |
    |---|---:|---:|---:|
    {comparisons.strip().replace(chr(10), chr(10) + "    ")}

    We ignored punctuation, accents, case and spacing. A label miss can be as simple as a study using an abbreviation. These counts guided the search. They cannot measure completeness. We inspected promising gaps and did not adjudicate every unmatched label.

    Two familiar tests can give a third measurement. We screened the {test(7076, "ratio of creatinine to cystatin C")} separately. Like cystatin C it fell out at Step 8. The [NIH Toolbox]({documents["toolbox.pdf"]}) and [XPRIZE Healthspan protocol]({documents["xprRules2"]}#page=42) also prompted checks of specific tasks. {raw_link(9020, "Leg press power per kilogram")} requires velocity. A machine can tell you how much you lifted and leave that number unknown.

    ## What happened to the {additions} catalogue additions?

    | Step | Merged or excluded | Left |
    |---|---:|---:|
    {changes.strip().replace(chr(10), chr(10) + "    ")}

    {added_passes[-1]} of these additions passed through the medical evidence check in at least one sex. One new ratio can change the list of finalists without adding a single new blood draw. See {link("inventory/new", "every addition, source and decision")}.

    ## Multiple names for a measurement

    We traced {link("inventory/backfilled", f"{later:,} additional names")} from definitions, recommendations and protocols back to the inventory. Of these, {r["backfilled"]:,} were labels for measurements already represented.

    {link("inventory/backfilled?from=screened", str(r["later_candidates"]) + " measurements needed separate decisions")}. Consider the {test(7191, "weaker hand’s best grip")}. It can be calculated from the strongest grip and the sum of both hands’ best attempts. If the sum is 90 kgf and the stronger hand achieves 50, the other contributes 40. That result qualified as an assessment of strength. We could not verify a review dedicated to the weaker hand’s maximum alone.

    ## How big are the groups we considered together?

    The [dbSNP snapshot]({documents["dbsnp"]}) lists {study.variant_ids:,} live variant identifiers. At about [{study.cpg_sites / 1e6:.1f} million CpG positions]({c["raw"][100005]["urls"][0]}) on a human reference genome, a lab could also measure the fraction of DNA molecules carrying a methylation mark.

    That gives **roughly {study.dna_scale} possible readings**. A genotype and a methylation fraction at the same location answer different questions. The variant catalogue includes entries outside our inherited-variant decision. This estimate describes catalogue coverage. It cannot tell us how many independent traits a person has.

    The other catalogues overlap and have incompatible units. For example the CDC lists 420 chemical names in individual specimens and 77 in pools, but only 424 different names across both lists. We kept the family counts separate. One shared exclusion covers the stated scope of a family. We cannot say every member passed earlier steps. For mixed families, only the linked individual entries received decisions.

    | Family · open for examples, source and rationale | Scale in that catalogue | Shared exclusion |
    |---|---|---|
    {families.replace(chr(10), chr(10) + "    ")}

    ## Which names share a decision?

    We grouped {link("inventory/grouped", f"{r['grouped_names']:,} labels")} in {r["groups_with_archive"]} families, including regional MRI measurements, chemical panels and relative protein signals. Every label still links to its source and decision. We kept distinct consumer assays, individual exceptions and informative examples in the main list. On the plasma panel alone, {len(olink["keep"])} names kept their own entries. The [family records]({reader(info, "inventory/families")}) explain each grouping.

    The inventory cannot cover every possible ratio, sampling interval, tissue, laboratory platform or feature of an image. A missing entry marks a limit of this search.

    [Browse the whole list]({reader(info)}) · [Continue to the first filter](filters.md) · [Catalogue comparison details](../provenance/README.md#comparing-catalogues)
    """,
    )
    section("interpretation", interpretation.notes(study, link))
    section("sensitivity", behavior.sensitivity(study, c, link))
    section("screen-history", behavior.history(study, c, link, info))
    section("examples", behavior.examples(study, info))
    section("rechecks", behavior.rechecks(c, link, study))
    section("routes", routes.report(study, c, link))
    section("methods", routes.methods(study, c, link))
    section("behavior-review", behavior.report(study, c, link))
    files["docs/cohorts.md"] = sources(study, link)
    return files
