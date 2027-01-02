"""The README chapters connect to the same release's interactive study."""

from collections import Counter
from textwrap import dedent
from urllib.parse import quote

from . import behavior, exclusions, interpretation, routes
from .clocks import CLOCKS
from .metadata import BASE, RESEARCH, download, reader
from .sources import recommendation_list, sources, study_table
from .steps import FILTERS, STEPS, TITLES
from .study import LABELS, SIDES, ranking_summary, signed


def guide(info, study, *, screening=None, selection_link=None, extra_losses=None):
    """One source for both the pinned screening and integrated publication."""
    complete = screening is None
    if complete:
        screening = study.evidence

    def link(path, title):
        target = reader(info, path)
        if selection_link:
            target = selection_link(target)
        elif not complete:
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

    def sides(key):
        return " · ".join(link(f"{key}/{s}", s.title()) for s in SIDES)

    files = {}
    c = study.catalogue
    highlights = exclusions.exclusions(c, through=11, extra=extra_losses)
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

    Now consider two men with the same height and waist but different neck sizes. {test(6636, "Relative fat mass")} gives them the same body fat estimate. The {test(6698, "U.S. Navy equation")} also uses neck circumference, so it can tell them apart. In women it uses hip circumference too. We screened the two estimates separately.

    Even formulas with identical inputs can rank people differently. Three equations estimate {test(93, "LDL cholesterol")} from the same blood tests. They disagree about how much cholesterol to assign to other particles. Each had to pass on its own. [Compare the estimates and follow each one through the filters](estimates.md).

    We merged exact changes of scale, such as {test(6637, "body roundness index")} and {test(31, "waist-to-height ratio")}. We also counted ordinary and high-sensitivity assays of {test(1125, "C-reactive protein")} once. They measure the same protein.

    Counting once still leaves a choice of method. Among {heart["paired"]:,} people in the training data who had both a {test(9, "resting pulse count and an electrocardiogram (ECG)")}, the median difference was {delta:+.0f} beats per minute (ECG minus pulse). The middle 95% ran from {low:+.0f} to {high:+.0f}. We counted resting heart rate once and used the pulse protocol. [Compare measurements taken on the same people](methods.md).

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

    A lab can use {test(109, "creatinine")}, {test(117, "cystatin C")} or both to estimate how well the kidneys filter blood (eGFR). We excluded the [standard CKD-EPI estimates](https://www.niddk.nih.gov/research-funding/research-programs/kidney-clinical-research-epidemiology/laboratory/glomerular-filtration-rate-equations/adults) because their formulas also use chronological age. The blood measurements themselves passed this step. The {test(6706, "Grubb equation for adults")} also passed because it uses cystatin C alone.

    Age can even enter before the test begins. UK Biobank uses age to set the {test(654, "maximum workload on its exercise bike")}. Two equally capable riders can finish the prescribed test at different loads. We set that result aside. We also excluded scores whose makers disclosed too little to verify that they work without age.

    In the analysis we use age to separate what the biomarker tells us from what age alone predicts. The calculator never asks for age.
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

    Suppose you fall asleep at 11 pm every night and wake at 7 am on weekdays and 9 am on weekends. Setting the weekday alarm on weekends too can improve your {test(75, "Sleep Regularity Index")} while costing you four hours of sleep a week. You don’t need complete control over sleep to improve the score.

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

    A [standard spirometry report](https://www.aarc.org/wp-content/uploads/2026/06/ers-ats-standardization-of-spirometry.pdf#page=13) gives the volume you exhale in the first second ({test(81, "FEV₁")}) and the total volume ({test(82, "FVC")}). You can divide one by the other. But how much had you exhaled after six seconds? Neither number tells you, and the report can leave out {test(1599, "FEV₆")}. We excluded it and {test(6629, "the ratio that needs it")}. A [simple meter](https://www.nhs.uk/tests-and-treatments/peak-flow-test/) supplies {test(84, "peak flow")}.

    We applied the same rule to lab results and device exports. We kept calculations when people could obtain every input. A {test(107, "platelet count")} alone won’t give you {test(1055, "plateletcrit")}. You also need the {test(1033, "average platelet volume")}, which some labs leave off the report.

    Sometimes the number is missing from the display but easy to recover. Some chest straps [export the time between beats](https://support.polar.com/en/rr-data-export). A [browser calculator](https://hrv.expert/tools/hrv-calculator/) can use those intervals to calculate {test(7113, "the ratio of low- to high-frequency power")}. A pulse reading alone can’t.

    A dental appointment rarely yields the [site-by-site chart]({c["routes"][c["metrics"][1771]["decisions"][7]["route"]]["reference"]}) needed for {test(1771, "mean gum attachment loss")}. The {test(6693, "Cooper estimate of VO₂max")} needs a measured course and a timer. Direct VO₂max testing needs a gas analyzer.

    We kept close calls when we could identify a practical way to get the result. We excluded {test(117, "cystatin C")} because we couldn’t establish routine access across countries. These are judgments about typical access. We didn’t survey every country.

    [How to obtain each reading](routes.md) · {link("r7/uncertain", "Close calls and gaps in the evidence")}
    """,
    )

    early_step(
        8,
        f"""
    We selected {r["documents"]} guidelines and recommendations covering preventive medicine, clinical practice, sports science and longevity. We excluded measurements for which none of these sources recommended a use.

    A recommendation can cover an established way of measuring the same thing. The [American Heart Association]({c["metrics"][6693]["decisions"][8]["ref"]}) includes field tests among the ways to assess aerobic fitness in adults. We accepted the {test(39, "distance covered in the 12-minute Cooper run")} because researchers have [checked it against measured aerobic fitness]({c["metrics"][39]["decisions"][8]["basis"]}).

    The distinction matters for calculated measurements. A recommendation for a blood count gives a reason to measure several types of white blood cells. It doesn't establish a use for the {test(6669, "ratio of neutrophils to lymphocytes")}.

    A mention, a recommendation for children alone or a proposal in a research paper was insufficient. We counted optional uses, even when another source discouraged the test in a different setting.

    {screening.qualification if screening else ""}

    [Guidelines by topic](#guidelines-and-recommendations) · {link("step-9/proxy", "Indirect matches")}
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

    def age_row(i, title):
        r = bysex[i]
        m, w = (link(f"r{i}/kept?sex={s}", r[s]) for s in SIDES)
        return f"| {link(f'r{i}', title)} | {m} | {w} | {link(f'r{i}/kept', r['either'])} | {link(f'r{i}/lost', bysex[i - 1]['either'] - r['either'])} |"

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

    We checked for linked records separately in men and women [aged 20–79 at baseline](cohorts.md#age-at-examination). We kept a measurement even if only a handful of people had it. {"Next we look for people who took the same test twice." if selection_link else "The mortality test comes next."}

    {by_step(10)}

    [Enrollment, follow-up and clinical cohorts](cohorts.md) · {link("surveys", "Participants by study")} · [Other datasets we checked](data-search.md)

    {"[Next → Acquire repeatability data](repeatability.md)" if selection_link else f"[Next → {TITLES['screen']}](screen.md)"}
    """,
        directory=study_table(study),
    )

    if selection_link:
        return files

    section("behavior-review", behavior.report(study, c, link, complete=complete))
    section("routes", routes.report(study, c, link))
    section("estimates", routes.estimates(c, link, screening, study.eligible if complete else None))
    if not complete:
        return files
    from research import articles

    from .chapters import joint, repeatability

    files["docs/screen.md"] = articles.screening(screening)
    files["docs/direction.md"] = articles.direction(screening, integrated=True)
    files["docs/repeatability.md"] = repeatability(info, study)
    files.update(joint(info, study))
    men, women = (study[s] for s in SIDES)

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
    recovery = [study[side]["reference"]["recovery"][side] for side in SIDES]
    trials = " and ".join(
        f"{r['corrected']['improved_masks']} of {r['masks']} trials for {side}"
        for side, r in zip(SIDES, recovery, strict=True)
    )
    fractions = [r["synthetic_fraction"] for r in women["reference"]["annual"]]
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

    The same score can occur at many ages. A particularly low score may fall below the median at every age.

    We count what fraction of women at each age had a lower score than hers. The higher her score, the more years those fractions add.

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

    ### How well could we recover the age scale?

    In the US reference sample at ages 18–79, **{men["reference"]["complete"]:,} men** and **{women["reference"]["complete"]:,} women** had every reading for their equation.

    We tested the reconstruction on the **{recovery[0]["n"]:,} men** and **{recovery[1]["n"]:,} women** in the internal test with complete panels at ages 20–79. We hid some readings, rebuilt the age scale and compared it with the scale from the measured values.

    Using age and the other readings to draw several possible profiles beat a single estimate in **{trials}**. The average error went from {recovery[0]["original"]["mae"]:.2f} to {recovery[0]["corrected"]["mae"]:.2f} years for men and from {recovery[1]["original"]["mae"]:.2f} to {recovery[1]["corrected"]["mae"]:.2f} for women. This checks the reference scale. It cannot validate anyone’s biological age.

    {link("recovery/men", "Men’s results")} · {link("recovery/women", "Women’s results")}

    ### Where the number can mislead

    - **Ages 18–19.** An estimated {men["reference"]["checks"]["young"]["over_80"]:.1%} of men and {women["reference"]["checks"]["young"]["over_80"]:.1%} of women scored above 80. A reading above 80 does not imply the same mortality risk as an 80-year-old.
    - **Pregnancy.** Among women aged 20–44, the median was {study.limits["pregnancy"]["total"]["positive"]["median"]:.1f} during pregnancy and {study.limits["pregnancy"]["total"]["negative"]["median"]:.1f} outside pregnancy. This comparison uses estimated measurements. **The clock is unsuitable during pregnancy.** [See which terms made the difference](interpretation.md#pregnancy).
    - **High scores.** From 80 onward, we extend the trend we observed at ages 55–79. There’s no ceiling. At very high scores the result depends heavily on that projection. Try changing it for {link("projection/men", "men")} or {link("projection/women", "women")}.

    <details>
    <summary>Whose scores did we compare her with?</summary>

    We used US health surveys from 1988 to 2018 so the mix of countries wouldn’t change with age. We included {men["reference"]["n"]:,} men and {women["reference"]["n"]:,} women aged 18–79 with at least one measured biomarker in their sex’s full panel. We gave each age equal weight. The pregnancy check used the 1999–2018 surveys.

    Filling in each missing reading with a single estimate would bunch scores toward the middle. Instead, we generated {study.reference["draws_per_person"]:,} possible profiles for each participant using their age and recorded measurements. We kept the measurements we knew. Calculations that shared an ingredient used the same value for it.

    We estimated {men["reference"]["missing_term_fraction"]:.1%} of the men's contributions and {women["reference"]["missing_term_fraction"]:.1%} of the women's. Drawing more profiles cannot verify the relationships between tests that no survey collected together.

    We used age to build the reference groups. Once we fixed the scale, we needed only the person’s sex and complete measurements to calculate their result.

    {ranking_summary(study.reference)}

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
        sum(v["exit"] is None or v["exit"] > i for v in added_tests)
        for i in range(1, len(FILTERS) if complete else 13)
    ]
    changes = "".join(
        f"| {link('step-' + str(i + 1), name)} | {added_passes[i - 1] - added_passes[i]} | {added_passes[i]} |\n"
        for i, name in enumerate(FILTERS[1 : len(added_passes)], 1)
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
    section("screen-history", behavior.history(study, info))
    section("examples", behavior.examples(study, info))
    section("rechecks", behavior.rechecks(c, link, study))
    section("methods", routes.methods(study, c, link))
    files["docs/cohorts.md"] = sources(study, link)
    return files
