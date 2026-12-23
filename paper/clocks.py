"""Published versions used for the introduction, with the units of each dataset count."""

from typing import NamedTuple

from .layout import SB, TEAL, H, L


class Clock(NamedTuple):
    model: str
    data: str
    start: str
    target: str
    age: str
    paper: str
    url: str
    evidence: str
    test: str


LEVINE = "https://pmc.ncbi.nlm.nih.gov/articles/PMC5940111/"
PCA = "https://www.nature.com/articles/s43587-024-00646-8"
CLINICAL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC5940111.1/aging-10-101414-s001.pdf"
CLOCKS = [
    Clock(
        "KDM1",
        "1 · NHANES III",
        "21 clinical measures",
        "Age",
        "Yes",
        "Levine, 2013",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC3660119/",
        "The Biomarkers and Biological Age sections describe 21 candidates and the ten-variable "
        "Klemera–Doubal estimate. The chronological age term contributes to the estimate. "
        "Other KDM implementations can omit it.",
        "Mortality follow-up of the same survey participants.",
    ),
    Clock(
        "Clinical PhenoAge",
        "1 · NHANES III",
        "42 biomarkers",
        "Mortality",
        "Yes",
        "Levine et al., 2018",
        LEVINE,
        "Figure 1 and Table 1. Nine markers and age predict mortality from selected aging-related "
        "causes. We count the 42 candidate biomarkers separately from age. "
        f"See also the [original clinical equation]({CLINICAL}).",
        "Later NHANES waves supplied a separate mortality check.",
    ),
    Clock(
        "Bortz (full ENC)",
        "1 · UK Biobank",
        "60 blood measures",
        "Mortality",
        "Yes",
        "Bortz et al., 2023",
        "https://www.nature.com/articles/s42003-023-05456-z",
        "Data preparation and Figure 1. The authors excluded three measures for missingness. "
        "Of the remaining 57, 25 passed stability selection. Age and sex entered without a penalty.",
        "Participants in Scotland formed the geographic test set within UK Biobank.",
    ),
    Clock(
        "PCAge",
        "1 · NHANES 1999–00",
        "165 parameters",
        "Mortality",
        "Yes",
        "Fong et al., 2024",
        PCA,
        "Results and PCAge and LinAge development. The authors derived 18 principal components "
        "from 165 parameters including questionnaire indices. The survival model also included age.",
        "The 2001–02 NHANES wave supplied the main test.",
    ),
    Clock(
        "LinAge",
        "1 · NHANES 1999–00",
        "61 parameters",
        "Mortality",
        "Yes",
        "Fong et al., 2024",
        PCA,
        "The same paper reduced the data requirements to 61 parameters, with age included. "
        "The parameters include clinical history. Some require multiple observations.",
        "The authors evaluated these equations in NHANES 2001–02. A retrained CALERIE version is a separate model.",
    ),
    Clock(
        "LinAge2",
        "1 · NHANES 1999–00",
        "60 parameters",
        "Mortality",
        "Yes",
        "Fong et al., 2025",
        "https://www.nature.com/articles/s41514-025-00221-4",
        "Methods and Supplementary Tables 2–4. The authors report 60 parameters. "
        "The published equations include chronological age alongside the selected components.",
        "NHANES 2001–02 supplied the comparison with clinical and methylation clocks.",
    ),
    Clock(
        "Hannum",
        "1 · Blood cohort",
        ">450,000 CpG sites",
        "Age",
        "No",
        "Hannum et al., 2013",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC3780611/",
        "The primary whole-blood series had 482 participants. The published age predictor uses "
        "71 markers. The starting number describes assay coverage before filtering.",
        "A second series included 174 participants.",
    ),
    Clock(
        "Horvath",
        "39 · Multiple tissues",
        "21,369 CpG sites",
        "Age",
        "No",
        "Horvath, 2013",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC4015143/",
        "Data and Methods. The predictor uses 353 sites selected from probes common to two arrays. "
        "Of 82 datasets assembled, 39 trained the clock.",
        "Datasets 40–71 tested it. Datasets 72–82 served other purposes.",
    ),
    Clock(
        "DNAm PhenoAge",
        "1 · InCHIANTI",
        "20,169 CpG sites",
        "Clinical score",
        "No",
        "Levine et al., 2018",
        LEVINE,
        "Figure 1, Step 2. The authors fitted 513 methylation weights in InCHIANTI. "
        "A different dataset, NHANES III, supplied the earlier clinical formula used as the target. "
        "The two-stage development therefore drew on two studies.",
        "Mortality tests included the Framingham, Normative Aging and Jackson Heart studies.",
    ),
    Clock(
        "GrimAge",
        "1 · Framingham",
        "88 proteins, smoking",
        "Mortality",
        "Yes",
        "Lu et al., 2019",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC6366976/",
        "Figure 1. The targets for the methylation proxies were 88 proteins and smoking history. "
        "Twelve protein proxies entered selection. Seven remained alongside the smoking proxy, age and sex.",
        "Five evaluation datasets included a Framingham split, two Women’s Health Initiative samples, "
        "Jackson Heart Study and InCHIANTI.",
    ),
    Clock(
        "AltumAge",
        "142 · Experiments",
        "20,318 CpG sites",
        "Age",
        "No",
        "de Lima Camillo et al., 2022",
        "https://www.nature.com/articles/s41514-022-00085-y",
        "The published Methods describe 142 experiments and a shared set of sites across three arrays. "
        "We use the published count, which differs from an earlier preprint.",
        "The authors also withheld each dataset in turn to test transfer.",
    ),
    Clock(
        "Systems Age",
        "2 · HRS and FHS",
        "11 systems",
        "Mortality",
        "No",
        "Sehgal et al., 2025",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC13222069/",
        "Figure 2 and Methods. The Health and Retirement Study (HRS) supplied the clinical patterns "
        "and DNA methylation proxies. Framingham (FHS) supplied survival data. The composite "
        "includes age predicted from methylation. Two Framingham generations supplied the age scale.",
        "Checks included the Women’s Health Initiative and Baltimore Longitudinal Study of Aging.",
    ),
    Clock(
        "GlycanAge",
        "1 · Orkney",
        "IgG glycan peaks",
        "Age",
        "No",
        "Krištić et al., 2014",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC4049143/",
        "The original sex-specific glycan model uses peaks GP6, GP14 and GP15. This row describes "
        "the Orkney equation. The authors also fitted separate versions in other populations.",
        "The paper reports results for Vis and TwinsUK.",
    ),
    Clock(
        "Organ ages",
        "1 · Knight ADRC",
        "4,778 proteins",
        "Age",
        "No",
        "Oh et al., 2023",
        "https://www.nature.com/articles/s41586-023-06802-1",
        "Figure 1. Of 4,979 proteins, 4,778 passed quality checks. Organ-specific models used subsets "
        "defined with GTEx expression data. Knight ADRC supplied 1,398 healthy training participants. "
        "The model uses sex. We count GTEx as an annotation resource.",
        "Four separate cohorts including LonGenity tested the models.",
    ),
    Clock(
        "ProtAge",
        "1 · UK Biobank",
        "2,897 proteins",
        "Age",
        "No",
        "Argentieri et al., 2024",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC11405266/",
        "Figure 1. UK Biobank supplied the training data for the 204-protein model. "
        "The study also reports a 20-protein version. The age gap requires a separate subtraction.",
        "A UK Biobank split, China Kadoorie Biobank and FinnGen tested the predictor.",
    ),
    Clock(
        "DunedinPoAm",
        "1 · Dunedin",
        "18 repeated measures",
        "Pace",
        "No",
        "Belsky et al., 2020",
        "https://elifesciences.org/articles/54870",
        "Change over 12 years in 18 biomarkers defined the target. The fitted DNA methylation "
        "algorithm uses 46 CpG sites and estimates change per year.",
        "Checks included Understanding Society and the Normative Aging Study.",
    ),
    Clock(
        "DunedinPACE",
        "1 · Dunedin",
        "19 repeated measures",
        "Pace",
        "No",
        "Belsky et al., 2022",
        "https://elifesciences.org/articles/73420",
        "Four visits across 20 years defined a rate of change. A blood sample at age 45 supplied "
        "the methylation data used to fit a predictor with 173 sites. Its output is a rate.",
        "Checks included the Normative Aging Study, Framingham and E-Risk.",
    ),
]


def clock_comparison(doc, s):
    y = doc.begin(
        "Introduction    /    Prior work",
        "Data behind 17 published clocks",
        "Fourteen of these 17 equations were fitted using one source each. Seven require the "
        "person’s age at the time of scoring. The two versions of PhenoAge show why that matters.",
    )
    y = doc.para(
        y,
        "Clinical PhenoAge uses age. DNAm PhenoAge estimates that clinical score from methylation alone. "
        "We counted each cohort, survey wave or experiment used to fit the named equation. "
        f"For LWC, {s.survey_count} samples in {s.country_count} countries contributed to training.",
    )
    y = doc.table_title(y + 10, "Development data and requirements for a new person")
    # Add clickable rectangles to the first column so the article can be opened from the PDF.
    table_top = y - 6
    rows = [[r.model, r.data, r.start, r.target, r.age] for r in CLOCKS]
    rows.append(
        [
            "LWC",
            f"{s.survey_count} · {s.country_count} countries",
            f"≈{s.dna_scale} readings*",
            "Mortality",
            "No",
        ]
    )
    widths = [110, 129, 124, 99, 58]
    line_height = 18.5
    y = doc.table(
        table_top,
        ["Clock", "Training data", "Candidate scope", "Training target", "Age input"],
        rows,
        widths,
        fs=8.35,
        hs=8.18,
        rh=line_height,
        right=[],
        emphasis=[len(CLOCKS)],
    )
    for i, r in enumerate(CLOCKS):
        t = table_top + 21 + i * line_height
        doc.c.linkURL(
            r.url, (L + 2, H - t - line_height, L + widths[0], H - t), relative=0, thickness=0
        )
    doc.text(
        L,
        y + 14,
        f"* LWC counts variant IDs and CpG sites in two catalogues. We considered these as families (p. {doc.sections['discovery']}).",
        size=8.65,
        color=TEAL,
        url="#discovery",
    )
    y = doc.note(
        y + 28,
        "Select a clock name to open its paper. “Age” means chronological age. “Pace” means the rate of physiological change. "
        "A CpG is a site at which DNA methylation can be measured. HRS and FHS are the Health and Retirement Study and "
        "Framingham Heart Study. The candidate column names the pool or the traits used to define the target. Units differ.",
    )
    y = doc.para(
        y + 6,
        "Horvath assembled 82 datasets. He used 39 for fitting and 32 for testing. "
        "AltumAge used 142 experiments. Both searched methylation sites. "
        "A single NHANES wave can offer blood tests, spirometry and physical performance. "
        "A dataset count alone says little about the range of measurements considered.",
    )
    y = doc.para(
        y + 4,
        "ProtAge illustrates a different distinction. The authors trained the protein model in UK Biobank "
        "and tested it in China Kadoorie Biobank and FinnGen. Those additional cohorts strengthen the "
        "evidence for generalization, although neither supplied new candidate proteins to the fit.",
    )
    doc.text(
        L,
        y + 7,
        "Study selection, original equations and validation samples",
        SB,
        8.55,
        TEAL,
        url=doc.source("docs/clocks.md"),
    )


def comparison_notes(study):
    rows = [
        "# The measurements behind 17 aging clocks",
        "",
        "Clinical PhenoAge changes when you change the birthday alone. Its methylation counterpart can be calculated without the birthday. The distinction comes from the equation applied to the next person.",
        "",
        f"In the [original clinical equation]({CLINICAL}), age contributes 0.0804 per year to the log hazard score. Substituting the mortality expression into the conversion to years cancels the exponential and logarithm. Holding all nine lab results fixed, the difference between ages 40 and 60 is **17.83 years** (20 × 0.0804 / 0.090165).",
        "",
        "Of the 17 examples below, 14 used one fitting source and seven require chronological age at scoring. We selected examples of clinical, methylation, protein and glycan clocks with published development methods. These examples illustrate design choices. They cannot establish how often clocks in general use chronological age.",
        "",
        "Count each data source that fitted the named equation once. We separate earlier target construction, annotation resources and tests of frozen models below. An NHANES cycle counts as one survey dataset. Several samples or waves can come from a single research programme. For example, UK Biobank counts once even when the study reserved a geographic region for testing.",
        "",
        "| Clock and original study | Training data | Candidate scope or source of target | Target | Age required at use |",
        "|---|---|---|---|---|",
        *[
            f"| [{r.model}]({r.url}) | {r.data} | {r.start} | {r.target} | {r.age} |"
            for r in CLOCKS
        ],
        "",
        "CpG sites are positions where DNA methylation can be quantified. Assay sites, clinical variables and longitudinal traits have different meanings. For a two-stage model, an intermediate clinical target may itself depend on chronological age. The last column refers to the raw output, before calculating any age gap or acceleration.",
        "",
        "## Sources and separate tests",
        "",
    ]
    for r in CLOCKS:
        rows += [f"### {r.model}", "", f"[{r.paper}]({r.url}). {r.evidence}", "", r.test, ""]
    rows += [
        "### Longevity World Clock",
        "",
        f"The joint models use {study.survey_count} samples from {study.country_count} countries. These include NHANES I, II and III, eight continuous survey waves through 2014 and both Costa Rican CRELES cohorts. We count separate US national survey cycles but count one cohort once if it is divided by enrollment year or visit for matching. The {study.fitting_waves} matching strata with eligible development records include some without comparable deaths. A source used only for individual screening does not contribute to this fitting count. [Which data reached each calculation?](cohorts.md)",
        "",
        "We reserved participants within each sample for an internal test. The US waves from 2015–18 form a separate later test. The US age reference uses NHANES III and ten continuous waves, including test records. The scale in years has no independent validation. [Which data reached each calculation?](cohorts.md)",
        "",
        "[Open the inventory](inventory.md) · [Study population](surveys.md) · [Results on held-out participants](performance.md)",
        "",
    ]
    return "\n".join(rows)
