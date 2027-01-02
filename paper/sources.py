"""The recommendation register, study populations and linked records."""

from collections import Counter, defaultdict

from .study import SIDES

MAYO = "https://stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html"
INCART = "https://physionet.org/content/incartdb/1.0.0/"


# Group related headings for readers without changing the frozen source records.
TOPICS = {
    "Adult preventive care": "Preventive care",
    "Prevention": "Preventive care",
    "Nutrition": "Nutrition, iron and gut health",
    "Iron and anemia": "Nutrition, iron and gut health",
    "Gut health": "Nutrition, iron and gut health",
    "Metabolic, kidney, liver, and endocrine health": "Metabolism, kidneys, liver and hormones",
    "Reproductive health": "Metabolism, kidneys, liver and hormones",
    "Respiratory health": "Lung function and sleep",
    "Cancer prevention": "Cancer prevention and screening",
    "Cancer": "Cancer prevention and screening",
    "Vision and hearing": "Vision, hearing and oral health",
    "Oral health": "Vision, hearing and oral health",
    "Immunity and exposure": "Immunization and lead exposure",
}


def recommendation_list(cat, link):
    """Count the single supporting source recorded for each Step 9 pass."""
    counts = Counter(
        decision["doc"]
        for m in cat["metrics"].values()
        if (decision := m["decisions"].get(8)) and decision["allow"]
    )
    groups = defaultdict(list)
    for doc in cat["docs"].values():
        area = doc["area"]
        groups[TOPICS.get(area, area)].append(doc)
    topics = sorted(groups)
    index = " · ".join(
        f"[{title}](#{title.lower().replace(',', '').replace(' ', '-')})" for title in topics
    )
    blocks = [
        "## Guidelines and recommendations",
        f"We selected {len(cat['docs'])} sources and cited {len(counts)} of them to support the "
        f"{counts.total():,} measurements that passed. Each measurement counts once. "
        "Select a number in the Measurements column to see the list. "
        "A zero means no measurement relied on that source to pass.",
        index,
    ]
    for title in topics:
        rows = ["| No. | Source | Measurements |", "|---:|---|---:|"]
        for doc in sorted(groups[title], key=lambda d: d["source"].casefold()):
            number, url = doc["doc"], doc["url"]
            target = cat["links"].get(url, {})
            source = f"[{doc['source']}]({target.get('url', url)})"
            if note := target.get("note"):
                source += f" · {note}"
            n = counts[number]
            matches = link(f"step-9/kept?source={number}", f"{n:,}") if n else "0"
            rows.append(f"| {number} | {source} | {matches} |")
        blocks.extend((f"### {title}", "\n".join(rows)))
    return "\n\n".join(blocks)


def study_table(study):
    waves = {r["wave"] for r in study.coverage["waves"]}
    documented = [w for source in study.cohorts for w in source["waves"]]
    if set(documented) != waves or len(documented) != len(waves):
        raise ValueError("Check study boundaries against the measured data")
    table = [
        "## Databases",
        "",
        "| Study | Country | Examination years | Use |",
        "|---|---|---|---|",
    ]
    for src in study.cohorts:
        link = next(iter(src["links"].values()))
        role = src["role"]
        if src["clinical"]:
            role += " · clinical"
        table.append(f"| [{src['title']}]({link}) | {src['country']} | {src['period']} | {role} |")
    table.extend(
        ["", "### Separate checks", "", "| Study | Country | Period | Use |", "|---|---|---|---|"]
    )
    table.append(f"| [INCART]({INCART}) | Russia | 2008 release | ECG method check only |")
    table.append(
        f"| [Mayo primary biliary cholangitis]({MAYO}) | United States | 1974–84 | Overlap check only |"
    )
    return "\n".join(table)


def sources(study, link):
    blocks = [
        "# Who contributed to the study?",
        "Each study supplied a different set of measurements. We pooled individual readings for the single-biomarker screen. When fitting the combined score we compared survival within each study wave, separately for men and women.",
        "The first two numeric columns count examinations at ages 20–79. A link requires both vital status and a follow-up time. The last four columns cover the joint development sample only. The 2015–18 US surveys supplied a later test. For survival ranking we compare people within the same study and wave.",
        f"{link('surveys', 'Examine enrollment and follow-up')} · [All studies and their roles](surveys.md#databases) · [Selection and uncertainty](criteria.md)",
    ]
    counts = {s: study.participation[s]["sources"]["development"] for s in SIDES}
    rows = [
        "| Study | Examined | Linked | Men | Pairs | Women | Pairs |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for src in study.cohorts:
        enroll = [
            sum(r[key] for r in study.coverage["waves"] if r["wave"] in src["waves"])
            for key in ("examined", "linked")
        ]
        joint = [
            sum(counts[s].get(wave, {}).get(key, 0) for wave in src["waves"])
            for s in SIDES
            for key in ("n", "pairs")
        ]
        rows.append(
            f"| {src['title']} · {src['period']} | "
            + " | ".join(f"{v:,}" for v in enroll + joint)
            + " |"
        )
    blocks.append("\n".join(rows))
    blocks.extend(
        [
            "## Where the comparisons came from",
            "We scaled the weights within each sample. Large surveys with many comparable pairs can dominate the result. Each percentage below is the share of total training pair weight for that sex. Recruitment through clinics can also change what a high reading means.",
            "\n".join(
                [
                    "| Training sample | Men | Pair weight | Women | Pair weight |",
                    "|---|---:|---:|---:|---:|",
                ]
                + [
                    f"| {label} | {v['men']['n']:,} | {v['men']['share']:.1%} | {v['women']['n']:,} | {v['women']['share']:.1%} |"
                    for label, v in study.training_mix.items()
                ]
            ),
        ]
    )
    return follow_up(study, blocks, current=False)


def current_sources(study, clock):
    rows = [
        "| Study | Examined | Linked | Men in development | Women in development |",
        "|---|---:|---:|---:|---:|",
    ]
    totals = [0, 0]
    for src in clock.early.cohorts:
        counts = [
            sum(r[key] for r in study.coverage["waves"] if r["wave"] in src["waves"])
            for key in ("examined", "linked")
        ]
        for i, c in enumerate(clock.clocks):
            n = sum(c.perf["waves"].get(w, 0) for w in src["waves"])
            totals[i] += n
            counts.append(n)
        rows.append(
            f"| {src['title']} · {src['period']} | " + " | ".join(f"{n:,}" for n in counts) + " |"
        )
    assert totals == [c.model["training"] for c in clock.clocks]
    blocks = [
        "# Who contributed to the study?",
        "We looked for linked measurements and mortality records at ages 20–79. The first two columns count examinations and those with both vital status and a follow-up time. The last two count participants available for fitting the clocks. Some studies supplied measurements for screening only. We held out the 2015–18 US surveys for a later mortality test.",
        "[Studies and their roles](surveys.md#databases) · [Every screening step](criteria.md)",
        "\n".join(rows),
        "## Where the comparisons came from",
        f"The development sample included {totals[0]:,} men and {totals[1]:,} women. We calibrated each curve on the participants with that measurement. The [whole-clock optimization](stability.md) could use {clock.m.constraint['n']:,} men and {clock.w.constraint['n']:,} women with a score, giving {clock.m.constraint['pairs']:,} and {clock.w.constraint['pairs']:,} comparable pairs respectively.",
    ]
    return follow_up(study, blocks, current=True)


def follow_up(study, blocks, *, current):
    blocks.extend(
        [
            "NHANES III and eight continuous cycles through 2014 also supplied the reference for years, along with two later cycles. Other US studies include NHANES I and II.",
            "## Follow-up in clinical cohorts",
            "Step 13 pools individual records. An association can partly reflect differences between populations, especially when a study recruits people with the same diagnosis. The combined score compares people within the same study wave, separately for men and women."
            if current
            else "A sample of patients can tell us which readings distinguish people who already have the same diagnosis. It need not represent people without that diagnosis. Step 12 pools individual records. When fitting the combined score we form pairs within each study wave. We checked [which measurements still have data outside clinical cohorts](sensitivity.md).",
            "Two inpatient studies, in Switzerland and China, recorded death and length of stay. For people who left hospital alive we stopped at discharge. We made no assumption that they survived beyond that date. Discharge can depend on a patient’s condition, so comparisons inside hospital can differ systematically from longer follow-up.",
            "We used the time from measurement to the last known observation or death, respecting delayed entry. For a hospital measurement taken after admission, the person had to survive to the reading. A test recorded on another day could inform its own analysis without becoming part of an admission panel.",
            "## Linkage and measurement conditions",
            "### Age at examination",
            "We used age at the baseline visit, retaining months where available. In NHANES III and "
            "the 1999–2010 surveys the examination could be months after the interview. In later US surveys, "
            "the [public adult age](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DEMO_J.htm#RIDAGEYR) "
            "refers to screening, so we could miss that birthday. Everyone aged 80 or more in "
            "those files has the same recorded age. We couldn’t make single-year comparisons "
            "there. We used ages 20–79 for fitting and checked [younger and older adults](interpretation.md) "
            "separately where we knew their ages.",
        ]
    )
    for src in study.cohorts:
        blocks.extend(
            [
                f"### {src['title']} · {src['country']} · {src['period']}",
                src["details"],
                src["caveat"],
                src["access"]
                + " · "
                + " · ".join(f"[{title}]({url})" for title, url in src["links"].items()),
            ]
        )
    ecg = study.ecg["incart"]
    blocks.extend(
        [
            "### ECG extraction check",
            f"The [INCART recordings]({INCART}) have reference beat labels. We compared our detector to the labels in {ecg['windows']:,} five-minute segments. It found {ecg['sensitivity']:.1%} of the reference beats. Of the beats it marked, {ecg['ppv']:.1%} matched a reference label. Only {ecg['reported']:,} segments passed our quality criteria. This checks beat timing in a different recording environment. It does not verify the mortality results in MUSIC.",
            "### Mayo liver cohort",
            f"We could not rule out overlap between the [Mayo Clinic series]({MAYO}) and the Olmsted County sample. We excluded the former from screening, model fitting and validation.",
            "[Return to data availability](surveys.md) · [Check the individual comparisons](eligibility.md) · "
            + (
                "[Validation](performance.md)"
                if current
                else "[Sensitivity to study selection](sensitivity.md)"
            ),
        ]
    )
    return "\n\n".join(blocks) + "\n"
