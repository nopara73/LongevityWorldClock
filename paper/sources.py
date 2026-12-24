"""The recommendation register, study populations and linked records."""

from collections import Counter, defaultdict

from .layout import SB, TEAL, L, R
from .study import SIDES, interval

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
    """Count the single supporting source recorded for each Step 7 pass."""
    counts = Counter(
        decision["doc"]
        for m in cat["metrics"].values()
        if (decision := m["decisions"].get(6)) and decision["allow"]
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
        f"We reviewed {len(cat['docs'])} sources and cited {len(counts)} of them to support the "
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
            matches = link(f"step-7/kept?source={number}", f"{n:,}") if n else "0"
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
        f"| [Mayo primary biliary cholangitis]({MAYO}) | United States | 1974–84 | Separate survival check only |"
    )
    return "\n".join(table)


def sources(study, link):
    blocks = [
        "# Who contributed to the study?",
        "A participant can contribute to a study of one biomarker and have no measurement of another. Even with the right reading and follow-up, some people have no peer of the same age and sex in their study to compare with.",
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
            "We scaled the weights within each sample. Large surveys with many same-age pairs can dominate the result. Each percentage below is the share of total training pair weight for that sex. Recruitment through clinics can also change what a high reading means.",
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
            "NHANES III and eight continuous cycles through 2014 also supplied the reference for years, along with two later cycles. Other US studies include NHANES I and II.",
            "## Follow-up in clinical cohorts",
            "A sample of patients can tell us which readings distinguish people who already have the same diagnosis. It need not represent people without that diagnosis. We kept the cohorts separate when forming pairs and repeated [the whole analysis without the clinical cohorts](sensitivity.md).",
            "Two inpatient studies, in Switzerland and China, recorded death and length of stay. For people who left hospital alive we stopped at discharge. We made no assumption that they survived beyond that date. Discharge can depend on a patient’s condition, so comparisons inside hospital can differ systematically from longer follow-up.",
            "We used the time from measurement to the last known observation or death, respecting delayed entry. For a hospital measurement taken after admission, the person had to survive to the reading. A test recorded on another day could inform its own analysis without becoming part of an admission panel.",
            "## When a measurement needs two visits",
            "Weight change becomes known at the second weighing. We matched people on their age then and counted only the remaining follow-up. Counting the interval between visits would give everyone credit for surviving long enough to be weighed again.",
            f"We used measured weights in [NHEFS](https://wwwn.cdc.gov/Nchs/data/nhefs/1982intv.pdf), Health ABC and the [MIMIC-IV demonstration data](https://physionet.org/content/mimic-iv-demo/2.2/). We calculated {link('test/7522', 'change in kilograms')} as the second reading minus the first. Only NHEFS and MIMIC provided dates precise enough to calculate the {link('test/7523', 'average weekly rate')}. The intervals between visits varied. An average over a decade can conceal several cycles of weight loss and gain.",
            f"For {link('test/7524', 'change in body mass index')}, NHEFS and Health ABC used one measured height for both weights. In Boston each visit needed a same-day height. We excluded an implausible height and did not guess which units were intended when the two weights suggested a switch between pounds and kilograms.",
            f"Only Boston supplied weights {link('test/7227', 'six months apart')}. We used 181–184 days because the hospital shifts dates together for each patient. When more than one qualifying pair existed, we used the first completed pair. A later reading never filled a gap at an earlier visit.",
            "## Linkage and measurement conditions",
            "### What counts as the same age?",
            "We matched age in completed years at the baseline visit. In NHANES III and the "
            "1999–2010 surveys, we used examination age in months when available. A birthday "
            "between the interview and the exam can change the match. In the later US surveys, "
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
    mayo = study.robustness["transfer"]["Mayo-PBC"]
    checks = [
        "| Reading | Sex | People | Deaths | Pairs | C (95% CI) |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for r in mayo["checks"]:
        side = SIDES[r["sex"] - 1]
        k = r["metric"]
        label = link(f"test/{k}/{side}", study.single[r["sex"], k]["name"])
        checks.append(
            f"| {label} | {side.title()} | {r['n']:,} | {r['deaths']:,} | {r['pairs']:,} | {interval(r['estimates'].get('fixed'))} |"
        )
    ecg = study.ecg["incart"]
    blocks.extend(
        [
            "### ECG extraction check",
            f"The [INCART recordings]({INCART}) have reference beat labels. We compared our detector to the labels in {ecg['windows']:,} five-minute segments. It found {ecg['sensitivity']:.1%} of the reference beats. Of the beats it marked, {ecg['ppv']:.1%} matched a reference label. Only {ecg['reported']:,} segments passed our quality criteria. This checks beat timing in a different recording environment. It does not verify the mortality results in MUSIC.",
            "### Mayo liver cohort",
            f"The [Mayo Clinic series]({MAYO}) followed {mayo['n']:,} people with primary biliary cholangitis and recorded {mayo['deaths']:,} deaths. We treated liver transplant as the end of observation. We couldn’t rule out overlap with the Olmsted County sample, so these records played no part in selecting or fitting the clock.",
            "We checked how the individual curves that passed Step 10 ranked patients of the same age and sex here. We applied the curves unchanged. The table includes every such curve we could check using albumin, bilirubin, total cholesterol and triglycerides.",
            "\n".join(checks),
            "Only a few pairs of men could be compared. In women, both intervals were above chance. These intervals treat the curves as fixed, with no correction across these checks. The results concern people with this particular illness and do not validate the complete clock.",
            "[Return to data availability](surveys.md) · [Check the individual comparisons](eligibility.md) · [Sensitivity to study selection](sensitivity.md)",
        ]
    )
    return "\n\n".join(blocks) + "\n"


def source_map(doc, s):
    y = doc.begin(
        "Appendix   /   Study populations",
        "Who supplied the mortality comparisons",
        f"{s.survey_count} samples from {s.country_count} countries contributed to joint model development. "
        "We count each US national survey cycle separately. Rows below combine cycles or years "
        "of recruitment within a study. We formed pairs only within the original matching groups.",
    )
    y = doc.table_title(
        y, "Linked records and development pairs, excluding the two later test waves"
    )
    names = {
        "NHANES I and NHEFS": "NHANES I",
        "Continuous NHANES": "NHANES 1999–2014",
        "CRELES, original cohort": "CRELES · original",
        "CRELES, retirement cohort": "CRELES · retirement",
        "Olmsted County free light chain study": "Olmsted County",
        "Health ABC energy expenditure substudy": "Health ABC",
        "Flemish dialysis cohort": "Flemish dialysis",
        "Houston Alzheimer’s center": "Houston cognition",
        "Birmingham chronic kidney disease study": "Birmingham kidney",
        "Kitano Hospital echocardiography series": "Kitano Hospital",
        "MIMIC-IV demonstration cohort": "MIMIC-IV demo",
        "Goiânia Older Adult Project": "Goiânia",
        "Utano Parkinson’s cohort": "Utano Parkinson’s",
        "Swiss community-acquired pneumonia trial": "Swiss pneumonia",
        "Tongji Hospital COVID-19 cohort": "Tongji COVID-19",
    }
    rows = []
    counts = {side: s.participation[side]["sources"]["development"] for side in SIDES}
    for src in s.cohorts:
        if not set(src["waves"]) & set(counts["men"]):
            continue
        n = sum(r["linked"] for r in s.coverage["waves"] if r["wave"] in src["waves"])
        numbers = [
            sum(counts[side][k][col] for k in src["waves"])
            for side in SIDES
            for col in ("n", "pairs")
        ]
        rows.append(
            [
                names.get(src["title"], src["title"]),
                src["country"],
                f"{n:,}",
                *[f"{v:,}" for v in numbers],
            ]
        )
    y = doc.table(
        y - 4,
        ["Study", "Country", "Linked", "Men", "Pairs", "Women", "Pairs"],
        rows,
        [129, 95, 54, 51, 68, 55, 68],
        fs=8.6,
        hs=8.15,
        rh=16.9,
        right=[2, 3, 4, 5, 6],
    )
    if {r["title"] for r in s.cohorts if r["role"] == "Individual screening only"} != {
        "Houston Alzheimer’s center",
        "Kitano Hospital echocardiography series",
    }:
        raise ValueError("Check the study participation note")
    y = doc.note(
        y + 13,
        "Linked counts include internal test records. Men and women count development participants "
        "with at least one eligible term. Houston and Kitano supplied only individual tests.",
    )
    y = doc.heading(y + 12, "Cognition and mortality in two clinical populations")
    m, w = (s.single[i, 884] for i in (1, 2))
    y = doc.para(
        y,
        "The Houston and Utano cohorts measured cognition in people with Alzheimer’s disease "
        "and Parkinson’s disease respectively. The 30-point Mini-Mental State Examination "
        f"could be assessed in {m['n']:,} men and {w['n']:,} women in development. It fell short "
        f"in both groups after adjustment (q = {m['q']:.3f} and {w['q']:.3f}). "
        "The Japanese study also measured blood markers that entered the joint analysis.",
    )
    y = doc.note(
        y + 7,
        "The Swiss and Chinese hospital records end at discharge for survivors. Such short follow-up "
        "produced few matched comparisons. A patient sent home might still die soon afterward.",
    )
    doc.text(
        L,
        y + 9,
        "Measurement and follow-up protocols",
        SB,
        8.6,
        TEAL,
        url=doc.source("docs/cohorts.md"),
    )
    doc.jump(R, y + 9, "country_results", "Results by country", "right")


def country_results(doc, s):
    shares = [s.participation[k]["balanced"]["audit"]["shares"]["United States"] for k in SIDES]
    y = doc.begin(
        "Appendix   /   Study populations",
        "How much the US studies contribute",
        f"US samples supplied {shares[0]:.1%} of the weight in the men’s internal test and "
        f"{shares[1]:.1%} in the women’s. Most of the information about the combined score "
        "still comes from one country.",
    )
    y = doc.table_title(
        y, "Internal test with estimated inputs, countries with at least one comparable pair"
    )
    rows = []
    for side in SIDES:
        b = s.participation[side]["balanced"]["audit"]
        for country in sorted(b["countries"], key=b["shares"].get, reverse=True):
            r = b["countries"][country]
            frac = b["shares"][country]
            rows.append(
                [
                    side.title(),
                    country,
                    *[f"{r[k]:,}" for k in ("n", "deaths", "pairs")],
                    f"{frac:.2%}" if frac >= 0.0001 else "<0.01%",
                    interval(r["estimates"]["small"]),
                ]
            )
    y = doc.table(
        y - 4,
        ["Sex", "Country", "People", "Deaths", "Pairs", "Weight", "C (95% CI)"],
        rows,
        [51, 93, 59, 51, 55, 60, 151],
        right=[2, 3, 4, 5, 6],
        rh=17.0,
        fs=8.55,
        hs=8.0,
    )
    y = doc.note(
        y + 13,
        "Weight is the fraction of total pair weight. We omit intervals when the comparison cannot "
        "support one. Age, illness, follow-up and measurement coverage differ among the studies.",
    )
    y = doc.heading(y + 11, "What equal country weights would do")
    m, w = [s.participation[k]["balanced"]["audit"]["overall"]["small"] for k in SIDES]
    y = doc.para(
        y,
        f"The average of the country estimates is {m['equal']:.3f} in men and {w['equal']:.3f} in women. "
        "This gives one Swiss pair as much influence as the entire US sample in men. "
        "The estimates from small samples cannot establish how the clock would perform in those countries.",
    )
    y = doc.heading(y + 12, "What fitting only on US records would do")
    delta = [s.participation[k]["refit_us"]["tests"]["pooled"]["deltas"]["all-us"] for k in SIDES]
    y = doc.para(
        y,
        "We kept the selected inputs and smoothing fixed, then refitted on US records. "
        f"On shared internal test pairs, the international fit minus the US fit gave "
        f"{interval(delta[0], 'diff', 4)} in men and {interval(delta[1], 'diff', 4)} in women. "
        "Both intervals include zero. This check leaves earlier choices, including the panel, in place.",
    )
    doc.text(
        L, y + 10, "Countries and survey weights", SB, 8.6, TEAL, url=doc.source("docs/cohorts.md")
    )
    doc.jump(R, y + 10, "direct", "Tests with measured readings", "right")
