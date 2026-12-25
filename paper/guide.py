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
from .study import LABELS, SIDES, dataset, interval, signed


def guide(info, study, *, screening=None):
    def link(path, title):
        target = reader(info, path)
        if screening:
            slug = target.split("#", 1)[1]
            if slug == "sources":
                target = "../research/sources.md"
            elif slug == "test/6637":
                assert any(v["metric"] == 31 for v in study.catalogue["raw"][8369]["choices"])
                target = screening.url + "#entry/8369"
            elif slug.startswith("test/"):
                target = screening.url + "#metric/" + slug.split("/")[1]
            elif slug.startswith("entry/") and int(slug.split("/")[1]) < 100000:
                target = screening.url + "#" + slug
            elif (
                slug in ("inventory", "inventory/backfilled")
                or slug.startswith("inventory/individual")
                or (
                    slug.startswith("step-")
                    and slug.split("/")[-1] not in ("ratings", "different", "merged", "split")
                )
            ):
                target = screening.url + "#" + slug
        return f"[{title}]({target})"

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
    c = study.catalogue if screening else catalogue()
    highlights = exclusions.exclusions(c, through=11 if screening else None)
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

    {screening.qualification if screening else ""}

    [Guidelines by topic](#guidelines-and-recommendations) · {link("sources", "Source texts and gaps" if screening else "Study browser")} · {link("step-9/proxy", "Indirect matches")} · [How we chose the sources](criteria.md#eligibility)
    """,
        directory=recommendation_list(c, link),
    )

    early_step(
        9,
        f"""
    A recommendation tells us someone has a use for a reading. We also wanted evidence that researchers had studied the reading itself.

    We required a systematic review or meta-analysis dedicated to the measurement. A separate meta-analysis within a broader review qualified. A review could compare methods of measuring the same thing. Listing a test in a battery or using it to follow the effects of a treatment was insufficient.

    Suppose you run 2,400 metres in twelve minutes. The Cooper equation estimates maximum oxygen uptake at about 42 mL/kg/min. A reliable distance test could still give a poor estimate of oxygen uptake. We found a [review of the distance test]({c["metrics"][39]["decisions"][9]["reference"]}) in young people. We couldn’t verify a dedicated review of {test(6693, "the conversion")}. Only {test(39, "the distance")} passed.

    A review could answer a different question from ours. {test(135, "Erythrocyte sedimentation rate")} measures how far red blood cells settle in an hour. A [review of that rate in malaria]({c["metrics"][135]["decisions"][9]["reference"]}) met this rule. Whether it predicts survival after accounting for age is a [separate test](screen.md).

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

    if screening:
        return files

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

    ### Comparing pairs

    We paired people of the same age and sex examined in the same round of the same study.

    We only compare people when we know who died first. We don’t need to know when both died. Knowing that the other person was still alive when the first one died is enough.

    ### How often did we get it right?

    Take two men of the same age. We found that the man with the weaker grip was more likely to die first.

    We used **five-fold cross-validation**. We split the men into five groups and used each group in turn to test the pattern we learned from the other four.

    Across {grip["pairs"]:,} pairs, we got it right **{grip["c"]:.1%}** of the time. A coin toss would average **50%**.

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

    We ran cross-validation separately for men and women wherever we had enough pairs. We reserved two other samples for testing the finished clock.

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

    def percent_range(row):
        return f"{row['c']:.1%} ({row['lo']:.1%}–{row['hi']:.1%})"

    plateau = study.turn_checks["cases"]["plateau"]
    bm = study.single[1, 27]
    bw = study.single[2, 27]

    def support(assessment, side):
        return "Supported" if assessment["arms"][side]["supported"] else "Uncertain"

    section(
        "direction",
        f"""
    # {TITLES["direction"]}

    {test(19, "Body weight")} helped predict who died first. Does that mean the clock should give you a better score for losing weight?

    You could lose fat. You could also lose muscle. The scale can’t tell the difference.

    **We dropped body weight as a target.** We can still use it to calculate other biomarkers.

    For each test we checked what [medical evidence](eligibility.md#medical-evidence) gave us reason to worry about. High readings? Low readings? Both? We only kept a test when the pattern of deaths made sense in light of that evidence.

    ### When both extremes matter

    For {test(27, "body mass index")} (BMI), we expected higher risk at both ends. That’s also what the curves suggested. The curves dipped near {bm["bend"]:.1f} kg/m² in {link("test/27/men", "men")} and {bw["bend"]:.1f} kg/m² in {link("test/27/women", "women")}.

    We checked each half of the curve separately.

    | Among people with… | Who tended to die first? | Men | Women |
    |---|---|---|---|
    | Low BMI | The person with the lower BMI | {support(bm, 0)} | {support(bw, 0)} |
    | High BMI | The person with the higher BMI | {support(bm, 1)} | {support(bw, 1)} |

    **BMI passed in men only.** In women, we couldn’t tell whether the pattern at the low end was real. That doesn’t establish a difference between men and women. Neither curve tells us anyone’s ideal weight.

    ### When one side is enough

    For {link("test/7/women", "systolic blood pressure in women")}, we had clear evidence that higher readings predicted earlier death. We could make sense of that finding on its own. We kept the measurement and marked the low end as uncertain.

    For {test(110, "blood urea nitrogen")}, high readings concerned us because they can signal kidney problems. Only the low end showed a clear pattern in our data. We dropped it.

    <details>
    <summary>How much evidence did we need on each side?</summary>

    We compared people on the same side of the dip, matching age, sex and study round as before. Here’s how often the ordering in the BMI table was right.

    | BMI | Men · C-index and interval | Women · C-index and interval |
    |---|---:|---:|
    | Low | {percent_range(bm["arms"][0])} | {percent_range(bw["arms"][0])} |
    | High | {percent_range(bm["arms"][1])} | {percent_range(bw["arms"][1])} |

    We allowed for the different places we could split the curve. We required the whole interval to sit above 50%. Only the low end in women missed that mark.

    Why tolerate an uncertain bend? In [a simulation](criteria.md#which-shapes-did-we-recover), we made risk fall and then stay flat. The fitted curve still turned upward in {plateau["shapes"]["tails"]} of {plateau["simulations"]} trials.

    To keep a measurement on the strength of one side alone, that side had to make medical sense by itself, reach at least the median and agree with the direction from one end of the curve to the other.

    [Requiring evidence on both sides of every turn](sensitivity.md#uncertain-tails) would leave {study.robustness["strict_turns"]["clinical"]["either"]} of the {study.survivors[12]} biomarkers.

    [Decision rules](criteria.md#medical-interpretation) · [Medical evidence for each decision](eligibility.md#medical-evidence)

    </details>

    Of the {bysex[11]["either"]} biomarkers that predicted mortality, **{link("r12/kept", bysex[12]["either"])} passed** in at least one sex and {link("r12/lost", bysex[11]["either"] - bysex[12]["either"])} fell out. We kept {link("r12/kept?sex=men", bysex[12]["men"])} for men and {link("r12/kept?sex=women", bysex[12]["women"])} for women.

    [Next → {TITLES["model"]}](model.md)
    """,
    )

    men, women = (study[s] for s in SIDES)

    example = women["example"]
    waist_cm, height_cm = example["waist"], example["height"]
    ratio = waist_cm / height_cm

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
    The woman in our [calculator example](women.md#worked-example) has a {waist_cm:g} cm waist and is {height_cm:g} cm tall.

    Those two readings give us her {test(20, "waist circumference")} and her {test(31, "waist-to-height ratio")}.

    **{waist_cm:g} ÷ {height_cm:g} ≈ {ratio:.3f}**

    Now add her weight of {example["mass"]:g} kg. We can calculate three more measures of body shape. That’s five biomarkers from three readings.

    The reverse happens too. A single {test(118, "urine albumin-to-creatinine ratio")} takes two lab results.

    **We counted how many numbers you’d have to supply.** Each counts once, however often the equation uses it.

    Each biomarker we use contributes one term to the equation. If two give us exactly the same ranking by construction, we only need one of them.

    | | Biomarkers that passed | Terms in the full equation | Readings you’d need |
    |---|---:|---:|---:|
    {input_count("men")}
    {input_count("women")}

    <details>
    <summary>Why does each equation have one fewer term than the number of biomarkers that passed?</summary>

    We gave waist-to-height ratio and {test(6636, "relative fat mass")} a single term because knowing one tells us the other exactly within each sex.

    For the woman above, the body fat estimate is 76 − 20 ÷ ({waist_cm:g} ÷ {height_cm:g}) ≈ {76 - 20 / ratio:.1f}%. It puts women in exactly the same order as the ratio. We tested that ranking once and used the ratio in the equation.

    [How we used her waist measurement five times](women.md#how-the-curves-add-up) · [How we counted readings](fitting.md#which-measurements-count)

    </details>

    Nobody in our study had every reading needed for the full equation.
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
    Some studies measured {test(20, "waist circumference")}. Another measured how fast red blood cells settle in a tube, a blood test called the {test(135, "erythrocyte sedimentation rate")} (ESR).

    **No woman in the training data had both.**

    Another blood test, serum albumin, gave us a way to connect the two.

    | Measurements recorded together | Women |
    |---|---:|
    | Waist and ESR | 0 |
    | Waist and albumin | {overlap[waist_id][alb]:,} |
    | ESR and albumin | {overlap[esr][alb]:,} |

    We used albumin and other shared measurements to estimate how the missing tests might vary together. For each person, we worked out a range of plausible readings and averaged the points they’d add to the score.

    ### How close did we get?

    We tried to predict who died first in pairs drawn from {pressure_check["n"]:,} men. First we used their recorded {test(hidden_bp["metric"], LABELS[hidden_bp["metric"]][1])}. Then we hid those readings, estimated them from other tests and tried again on the same pairs.

    | What we used | Predictions correct |
    |---|---:|
    | Actual measurement | {ranks["small"]["c"]:.1%} |
    | Estimate from other tests | {ranks["hidden"]["c"]:.1%} |

    We can check an estimate against a reading we deliberately hid. We can’t do that for waist and ESR. No one measured them together in these women.

    <details>
    <summary>How well could we recover relationships between tests?</summary>

    A correlation near +1 means two measurements tend to rise together. Near −1 they move in opposite directions. Zero means there’s no straight-line relationship.

    For waist and ESR we estimated a correlation of {fg["completed"][esr][waist_id]:.2f} on the scale used for fitting. Other values could fit the available data too. The estimate assumes that relationships carry across studies.

    We hid correlations we could measure, first one at a time, then in groups to mimic studies that skipped a whole set of tests. The table shows average absolute errors. Estimating 0.33 for a known correlation of 0.40 gives an error of 0.07.

    | | Unknown correlations | Hide one at a time | Hide a group | Hide a group and assume zero |
    |---|---:|---:|---:|---:|
    {errors("men")}
    {errors("women")}

    In the individual test above, the correlation between the measured and estimated readings was {hidden_bp["corr"]:.2f}. Other tests can supply clues about mortality that the original reading lacks. We report results for [people with every reading measured](performance.md) separately.

    [How we estimated missing relationships](fitting.md#fit-two-correlation-matrices-on-each-training-sample)

    </details>

    We used estimates for research. **The calculator requires every reading.**
    """,
        "gaps",
    )

    def cluster_row(side):
        f = study[side]["factors"]
        i, j = (f["ids"].index(k) for k in (20, 31))
        assert any({20, 31} <= set(g) for g in f["groups"])
        return f"| {side.title()} | {len(f['ids'])} | {len(f['groups'])} | {f['age_adjusted'][i][j]:.3f} |"

    model_step(
        "groups",
        f"""
    If you entered your waist measurement four times, should it have more say in your score?

    Something similar can happen when we use {test(20, "waist circumference")} alongside {test(31, "waist divided by height")}. People with a larger waist tend to have a larger ratio too.

    We grouped measurements that told us much the same thing. **The more information they shared, the less weight we gave each one during training.**

    | | Terms | Groups | Correlation between waist and waist-to-height ratio |
    |---|---:|---:|---:|
    {cluster_row("men")}
    {cluster_row("women")}

    A correlation of 1 would mean the two moved perfectly in step. Waist and the ratio came close in both sexes, so we grouped them together.

    We kept both. The ratio still tells us something waist alone can’t. A {waist_cm:g} cm waist takes up a larger share of your height if you’re short.

    <details>
    <summary>How we stop four copies from getting extra weight</summary>

    We discourage the equation from relying too heavily on any one test. To see the problem, imagine charging a penalty equal to the square of each weight.

    - One copy with weight 1 costs 1.
    - Four copies with weight ¼ each make the same prediction for a total cost of just ¼.

    We used **multiple factor analysis** to scale the readings in each group. With four identical copies, it halves each reading. To make the same prediction, each copy now needs a weight of ½. The total penalty is back to 1.

    Before grouping, we removed typical age patterns and differences between surveys. We estimated the correlations again and required every pair in a group to have a correlation of at least 0.707 in either direction. Age helps us form the groups. The calculator never asks for it.

    [Grouping and weights](fitting.md#use-multiple-factor-analysis-to-control-redundancy)

    </details>
    """,
        "groups",
    )

    points = women["demo"]["contributions"]
    score = women["reference"]["synthetic"]["score"]
    terms = len(women["formula"]["terms"])
    model_step(
        "ranking",
        f"""
    We want the person who dies first to have the higher score.

    Each biomarker contributes points. We learn how many by trying to get the order right for as many [pairs of people the same age](screen.md) as possible.

    ### Where the points come from

    Take systolic blood pressure. Going from 90 to 100 mmHg might mean something quite different from going from 150 to 160. So we let the points follow a curve.

    We fit all the curves together. That lets us ask how much blood pressure adds once we already know the other readings.

    Here’s how the [woman in the calculator](women.md#how-the-curves-add-up) gets her score.

    | Reading | Points |
    |---|---:|
    | Systolic blood pressure of {example["sbp"]:g} mmHg | {signed(points[7], 4)} |
    | Resting pulse of {example["pulse"]:g} beats per minute | {signed(points[9], 4)} |
    | Waist of {waist_cm:g} cm | {signed(points[20], 4)} |
    | Other {terms - 3} terms combined | {signed(score - points[7] - points[9] - points[20], 4)} |
    | **Total** | **{signed(score, 4)}** |

    **These points only tell us the order.** A score below zero puts her at lower predicted risk than a woman who scores zero. We’ll [convert the total to years](years.md) at the end.

    <details>
    <summary>How we learned the curves</summary>

    Suppose the equation puts two people in the wrong order. A small adjustment brings their scores closer together. The C-index gives us no credit until they tie or switch places.

    To learn from those small improvements, we used a penalty that gets smaller as the score of the person who died first rises relative to the other score.

    | Score of the person who died first | Credit in the C-index | Penalty during fitting |
    |---|---:|---:|
    | One point lower | 0 | 1.313 |
    | Equal | ½ | 0.693 |
    | One point higher | 1 | 0.313 |

    For a score difference of d, the penalty is ln(1 + exp(−d)). We minimized the weighted average across pairs while discouraging large contributions, sharp bends and reliance on uncertain estimates. We used the C-index to judge the resulting rankings.

    Where possible, we used five points along the range of training values to shape each curve. Beyond the outer points, a more extreme reading can raise the score or leave it flat.

    [How we fitted the curves](fitting.md#estimate-a-separate-mortality-curve-per-term)

    </details>
    """,
        "fit",
    )

    def budget_row(side):
        path = study[side]["path"]
        k = path["chosen_budget"]
        target = 0.5 + 0.95 * (path["full_oof"] - 0.5)
        return (
            f"| {link('panel/' + side, side.title())} | {path['full_oof']:.2%} | {target:.2%} | "
            f"{k - 1} readings · {path['curve'][k - 2]['c']:.2%} | **{k} readings · {path['curve'][k - 1]['c']:.2%}** |"
        )

    def targets(side):
        path = study[side]["path"]
        size = path["thresholds"]
        return f"| {side.title()} | {size['90']} | {size['95']} | {size['99']} | {len(path['panels']['full']['fields'])} |"

    demo = men["path"]
    size = demo["chosen_budget"]
    gain = (demo["full_oof"] - 0.5) * 100
    model_step(
        "panel",
        f"""
    The full men’s equation needs {len(demo["panels"]["full"]["fields"])} readings. How much would we lose if we asked for just {size}?

    During development, the full equation got **{demo["full_oof"]:.2%}** of the comparisons right. Guessing would get 50%. That gives us **{gain:.2f} percentage points** to work with.

    We decided to keep at least 95% of that gain. For men, that meant getting **{50 + 0.95 * gain:.2f}%** of the comparisons right.

    ### Where we crossed the line

    We tried different combinations at each size. We compared them on the same people, [estimating missing readings](missing.md) where necessary.

    | | Full equation | Target | Just short | First to reach it |
    |---|---:|---:|---:|---:|
    {budget_row("men")}
    {budget_row("women")}

    **We chose {size} readings for men and {women["path"]["chosen_budget"]} for women.** These were the smallest sets we found. We didn’t try every possible combination.

    The choice of 95% matters. Here’s how many readings we’d need to keep more or less of the gain.

    | | 90% | 95% | 99% | Full equation |
    |---|---:|---:|---:|---:|
    {targets("men")}
    {targets("women")}

    These results helped us choose the equations. [Step 20](performance.md) shows how much of the gain we kept when we tested them on other people.

    <details>
    <summary>How we searched for combinations</summary>

    At each size we kept up to ten promising sets and tried swapping readings in and out. We could drop a reading even if it had been part of the best smaller set.

    We fitted each leading combination on four groups and scored it on the fifth. All five groups took a turn. They also helped us screen the individual biomarkers and decide how strongly to discourage large weights and sharp bends. That can make these results optimistic.

    Once we chose the number of readings, we repeated the search at that size using everyone in the development sample to select the final inputs.

    [Every size and selected combination](full-results.md) · [Search method](fitting.md#find-a-small-set-of-readings)

    </details>

    A test can predict well on its own and add little to a combination. The percentages below come from testing each biomarker alone, on the people who had it measured.
    """,
        "panel",
    )

    def curve_row(side, k):
        data = study[side]["curves"]
        j = data["ids"].index(k)
        turns = data["shapes"][j]["turns"]
        where = (
            ", ".join(
                f"{'Low' if t['kind'] == 'min' else 'High'} point at {t['at']:.1f}%" for t in turns
            )
            or "No turn"
        )
        hits = sum(bool(r["shapes"][j]["turns"]) for r in data["stability"])
        return f"| {side.title()} | {where} | {hits} of {len(data['stability'])} |"

    from .curve_checks import waist_effects

    base = waist_effects(women, waist_cm)
    wider = waist_effects(women, waist_cm + 10)
    simulated = dataset("known-shapes")
    plateau = simulated["scenarios"]["j_strong"]["summary"]["women"]["revised"]["plateau_turns"]
    model_step(
        "risk-curves",
        f"""
    A clock could get almost every prediction wrong at very low blood pressure and still look good overall. Most people have readings closer to the middle.

    We gave the extremes more say. For each biomarker, we gave equal weight to three comparisons.

    - Low readings against middle readings.
    - Middle readings against each other.
    - High readings against middle readings.

    ### Did the same bend show up again?

    {test(106, "Red cell distribution width")} tells us how much red blood cells vary in size. In women, the score fell as this reading rose, then started climbing again.

    We left out a fifth of the people at a time and fitted the equation again.

    | | Curve using everyone in training | Refits with a turn |
    |---|---|---:|
    {curve_row("men", 106)}
    {curve_row("women", 106)}

    The turn kept showing up in women. Its location could move, and the five groups we trained on shared many of the same people.

    **Even a flat stretch can look like a turn.** We simulated a test where risk fell and then stayed flat. With the settings we used for women, we found a turn in **{plateau} of {simulated["repeats"]} trials**. We counted even tiny bends. We wouldn’t use the lowest point to set a health target.

    ### One reading can change several curves

    Take the [woman from Step 17](ranking.md). Suppose we change her waist measurement from {waist_cm:g} to {waist_cm + 10:g} cm in the calculator.

    | What we count | Change in score |
    |---|---:|
    | Waist circumference alone | {signed(wider[0] - base[0], 4)} |
    | Waist and all four calculations that use it | **{signed(wider[1] - base[1], 4)}** |

    [Try changing her waist measurement]({reader(info, "bends/women?input=waist")}). This shows how the equation responds when everything else stays the same. It can’t tell us what losing weight would do to her health.

    <details>
    <summary>How we chose how much each curve could bend</summary>

    In Step 12 we allowed one turn when testing a biomarker on its own. In the combined equation we allowed more than one. We initially discouraged bending equally for all terms.

    Once we had picked the readings, we tried different amounts of smoothing for each curve. Both people in a comparison had to have the reading we were checking. We chose the smoothest curve within one standard error of the best result and fitted all the curves together again.

    We designed this check knowing how the equations had performed in both test samples. We used only the development data to fit the curves. The simulation above used a strong signal and counted any reversal on the plateau.

    [All curves and their limits](curves.md) · [Fitting procedure](fitting.md#let-each-selected-term-choose-how-much-to-bend)

    </details>
    """,
        "bends",
    )

    def check(side, name):
        row = study[side]["audit"][name]
        estimate = row["estimates"].get("small")
        scope = "Every input measured" if name == "measured" else "Estimates allowed"
        result = percent_range(estimate) if estimate else "Unknown"
        return f"| {side.title()} | {scope} | {row['n']:,} | {row['deaths']:,} | {row['pairs']:,} | {result} |"

    def validation(side):
        data = study[side]
        u = data["audit"]["all"]["retained"]
        n = data["path"]["chosen_budget"]
        return f"| {side.title()} | {n} | **{u['fraction']:.1%}** | {u['lo']:.1%}–{u['hi']:.1%} |"

    def later_row(side):
        row = study[side]["later"]["all"]
        return f"| {side.title()} | {row['n']:,} | {row['deaths']:,} | {row['pairs']:,} | {percent_range(row['estimates']['small'])} |"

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
    partial = study.participation["women"]["direct"]
    almost = partial["results"]
    delta = almost["deltas"]["reconstructed-observed_sum"]
    if set(women["example"]) - set(partial["fields"]) != {"esr"}:
        raise ValueError("Review the example with one missing test")
    section(
        "performance",
        f"""
    # {TITLES["performance"]}

    We set aside about 30% of the people before screening the biomarkers. We wanted to know how often the finished clock could predict who died first in pairs it had never trained on.

    **We could test the calculator exactly as you’d use it in {men["audit"]["measured"]["n"]:,} men and no women.**

    In those men we got the order right **{men["audit"]["measured"]["estimates"]["small"]["c"]:.1%}** of the time.

    ### What we could check in women

    The women’s equation needs both waist circumference and a blood test called erythrocyte sedimentation rate (ESR). As we saw in [Step 15](missing.md), the studies that recorded one didn’t record the other.

    We found {almost["n"]:,} women with everything except ESR. Using just the parts we could measure, we got **{almost["estimates"]["observed_sum"]["c"]:.1%}** right. Adding an estimate for ESR changed that by {signed(delta["diff"] * 100, 1)} percentage points on the same pairs.

    We still don’t know what a measured ESR would have added.

    ### Including people with missing readings

    We estimated missing values from other tests to include more people. The calculator requires you to supply every reading.

    | | Readings | People | Deaths | Pairs | Correct predictions (95% interval) |
    |---|---|---:|---:|---:|---:|
    {check("men", "measured")}
    {check("men", "all")}
    {check("women", "measured")}
    {check("women", "all")}

    The two results for men cover different groups. Their scores can’t tell us how much accuracy we lose by estimating readings.

    ### Did the shorter equations keep 95% of the gain?

    We compared the short and full equations on **the same pairs**, allowing estimates for both. We measured the gain over a coin toss, just as we did when [choosing the number of readings](panel.md).

    | | Readings in the short equation | Gain retained | 95% interval |
    |---|---:|---:|---:|
    {validation("men")}
    {validation("women")}

    Both estimates fell just short of 95%. Both intervals include it. The intervals reflect how the results might vary with different test participants. Training the clock again on different people could change the equations too.

    ### A second test in later US surveys

    We also tested the equations on people examined in 2015–18. We estimated missing readings here too. With fewer deaths, the results are less precise.

    | | People | Deaths | Pairs | Correct predictions (95% interval) |
    |---|---:|---:|---:|---:|
    {later_row("men")}
    {later_row("women")}

    **We knew results from both test samples when making some study choices.** Independent confirmation requires new people who took all the tests.

    <details>
    <summary>How much did we have to estimate?</summary>

    Across the first test sample, we estimated {men["audit"]["coverage"]["small"]["missing_fraction"]:.1%} of the men’s terms and {women["audit"]["coverage"]["small"]["missing_fraction"]:.1%} of the women’s. For {men["audit"]["coverage"]["small"]["unmeasured"]:,} men and {women["audit"]["coverage"]["small"]["unmeasured"]:,} women, we estimated every term from other measurements.

    Here’s the closest we came to testing the complete equations directly. The last column shows the change in C-index when we added estimates for any remaining terms on the same pairs. A partial score can’t be converted to years.

    | | Measured terms | Readings | People | Pairs | C-index with measured terms | Change (95% interval) |
    |---|---:|---:|---:|---:|---:|---:|
    {partial_row("men")}
    {partial_row("women")}

    </details>

    <details>
    <summary>Could we test shorter equations without estimating anything?</summary>

    Yes. We tried the sets that kept 90% of the gain in development, before tuning individual curves. We also built equations using only readings commonly recorded together. For those we required every reading to be within the training range.

    Each row covers different people. The C-index is the fraction of pairs ranked correctly, with half credit for ties.

    | | Selection | Readings | People | Deaths | Pairs | C-index (95% interval) |
    |---|---|---:|---:|---:|---:|---:|
    {direct_row("men")}
    {direct_row("women")}
    {direct_row("men", True)}
    {direct_row("women", True)}

    </details>

    <details>
    <summary>How much did the choice of studies and recommendations matter?</summary>

    A test that predicts mortality in a heart failure clinic might tell us little about someone in good health. We repeated the analysis without the patient cohorts. In a separate check, we left out recommendations from [sources {SOURCE_SPAN}](recognition.md#guidelines-and-recommendations) while keeping the inventory intact.

    We compared each alternative with the published clock on identical pairs, allowing estimates. A positive difference in C-index favors the published clock.

    | What we left out | Men | Difference (95% interval) | Women | Difference (95% interval) |
    |---|---:|---:|---:|---:|
    {sensitivity_row("community", "Patient cohorts · first test")}
    {sensitivity_row("documents", f"Sources {SOURCE_SPAN} · first test")}
    {sensitivity_row("community", "Patient cohorts · later US surveys", "later")}
    {sensitivity_row("documents", f"Sources {SOURCE_SPAN} · later US surveys", "later")}

    [Compare the input lists, deaths and pairs](sensitivity.md)

    </details>

    <details>
    <summary>Explore the comparisons by sex</summary>

    | Explore the results | Men | Women |
    |---|---|---|
    | Short equation, full equation and straight lines | {link("results/men", "Compare")} | {link("results/women", "Compare")} |
    | Equations with every input measured | {link("direct/men", "Check")} | {link("direct/women", "Check")} |
    | Remove early deaths or change assumptions | {link("robust/men", "Test")} | {link("robust/women", "Test")} |
    | Leave out studies or recommendations | {link("changes/men", "Compare")} | {link("changes/women", "Compare")} |

    </details>

    [Results at ages 18–19 and during pregnancy](interpretation.md)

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

    The [woman in our example](women.md#how-the-curves-add-up) has a score of **{signed(q["score"], 4)}**. How old does that make her?

    We can’t just look for the age where her score is typical. She scores below the median at **every age** in our reference population.

    Instead, we count what fraction of women at each age had a lower score than hers. The higher her score, the more years those fractions add.

    ### How she gets {q["published"]:.1f} years

    Start at 18. Compare her with women aged 18, then 19, then 20, all the way through 79. Each age group can add up to one year.

    Among 20-year-olds, **{fractions[2]:.1%}** scored lower than she did. That adds **{fractions[2]:.3f} years**. We do the same calculation at every age.

    | | Years |
    |---|---:|
    | Starting age | 18 |
    | [Add up the fractions for ages 18–79]({reader(info, "distribution/women")}) | +{q["observed_years"]:.3f} |
    | Add the projected contribution from ages 80 and up | +{q["projected_years"]:.3f} |
    | **Clock reading** | **{q["published"]:.1f}** |

    We compare men with other men in the same way. **You never enter your own age.**

    {link("years/men", "Follow the men’s example")} · {link("years/women", "Follow the women’s example")}

    ### Why a typical 20-year-old can score much older

    Plenty of people over 20 have lower scores than a typical 20-year-old. Each of those older age groups still adds something.

    At age 20, the median clock reading was **{men["reference"]["annual"][2]["median"]:.1f} years for men** and **{women["reference"]["annual"][2]["median"]:.1f} for women**.

    The number tells you where your score falls among people of different ages. It can’t tell you how long you’ll live or how many years a treatment might buy you.

    ### Where the number can mislead

    - **Ages 18–19.** We couldn’t establish that the clock predicted mortality better than chance here. An estimated {men["reference"]["checks"]["young"]["over_80"]:.1%} of men and {women["reference"]["checks"]["young"]["over_80"]:.1%} of women scored above 80. That doesn’t mean they faced the same risk as 80-year-olds.
    - **Pregnancy.** Among women aged 20–44, the median was {study.limits["pregnancy"]["total"]["positive"]["median"]:.1f} years during pregnancy and {study.limits["pregnancy"]["total"]["negative"]["median"]:.1f} for those known not to be pregnant. Every comparison involved estimated readings. **The clock is unsuitable during pregnancy.** [See which terms made the difference](interpretation.md#pregnancy).
    - **High scores.** From 80 onward, we extend the trend we observed at ages 55–79. There’s no ceiling. At very high scores the result depends heavily on that projection. Try changing it for {link("projection/men", "men")} or {link("projection/women", "women")}.

    <details>
    <summary>Whose scores did we compare her with?</summary>

    We used US health surveys from 1988 to 2018 so the mix of countries wouldn’t change with age. We gave each age equal weight. The pregnancy check used the 1999–2018 surveys.

    Filling in each missing reading with a single estimate would bunch scores toward the middle. Instead, we generated {study.reference["draws_per_person"]:,} possible profiles for each participant using their age and recorded measurements. We kept the measurements we knew. Calculations that shared an ingredient used the same value for it.

    We had to estimate sedimentation rate for every woman in this reference population. Generating more profiles can’t tell us whether the relationships we learned from an earlier survey still held decades later.

    We used age to build the reference groups. Once we fixed the scale, we needed only the person’s sex and complete measurements to calculate their result.

    We checked {sum(r["pairs"] for r in rankings):,} pairs across both test samples. Before rounding for display, converting to years preserved the order of every pair.

    Check the estimates · {sides("recovery")}

    </details>

    <details>
    <summary>Look up a score on either scale</summary>

    | Score | Men · years | Women · years |
    |---:|---:|---:|
    {table}

    The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

    </details>

    <details>
    <summary>How sensitive are the ages to the way we estimate missing readings?</summary>

    {("In a few cases, no value we could draw for a missing reading would keep a calculated index inside its training range. We kept the measured inputs and used the same [curve beyond the training range](scale.md) as the calculator. The affected indices and counts were " + " and ".join(forced) + ".") if forced else ""}

    We kept each score fixed and changed how we estimated missing readings in the reference population. The first column gives the result with one estimate per person. The other columns show what happened when we used {study.reference["draws_per_person"]:,} possible profiles instead. The intervals describe sampling uncertainty in the change.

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
