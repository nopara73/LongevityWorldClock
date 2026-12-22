"""Keep units, acquisition instructions and the active formula in one place."""

from lwc.inputs import FIELDS

GUIDE = {
    "fev1": "Best acceptable one-second volume (FEV₁) on spirometry, before bronchodilator.",
    "pef": "Best baseline flow (PEF) on spirometry, before bronchodilator. The calculator also accepts L/s and mL/s.",
    "rdw": "RDW-CV on the complete blood count. RDW-SD in fL is a different quantity.",
    "albumin": "Albumin on the blood chemistry report. Urine albumin is a separate measurement.",
    "urine_albumin": "Concentration in one urine sample. A ratio alone does not give either concentration.",
    "urine_creatinine": "Concentration in that same sample. The calculator uses 100 × albumin (mg/L) ÷ creatinine (mg/dL), in mg/g.",
    "crp": "Serum CRP. Conventional and high-sensitivity assays have different detection limits. The calculator multiplies mg/dL by ten when you select that unit.",
    "sbp": "Average of the first three seated readings at one visit. At least two positive readings are required.",
    "waist": "[NHANES landmarks](https://wwwn.cdc.gov/nchs/data/nhanes/public/2009/manuals/BodyMeasures_09.pdf#page=54). Stand and keep the tape level with the upper edge of the right hip bone. Read at the end of a normal breath out.",
    "height": "Stand upright without shoes. Measure from the floor to the top of the head.",
    "mass": "Weigh without shoes on a level surface. Use light clothing.",
    "glucose": "Serum glucose on the chemistry panel. Fasting is not required for this reading.",
    "esr": "ESR, a one-hour laboratory reading. All measurements in development came from [NHANES I](https://wwwn.cdc.gov/Nchs/data/nhanes1/manuals/15a71_73.pdf#page=141). [Reported units](https://pubmed.ncbi.nlm.nih.gov/8426384/). We could not verify agreement with every modern method.",
}


def measurements(study):
    men, women = (set(study[side]["formula"]["fields"]) for side in study.sides)
    shared = men & women
    if men | women != GUIDE.keys():
        raise ValueError("Check the measurement guide against the new terms")

    def group(label, keys):
        if not keys:
            return ""
        table = [f"| {label} | Unit | What to enter |", "|---|---|---|"]
        for k, hint in GUIDE.items():
            if k in keys:
                title, unit = FIELDS[k][:2]
                table.append(f"| {title} | {unit} | {hint} |")
        return "\n".join(table)

    statements = [
        "# What one reading means",
        f"The [men’s equation](men.md) needs **{len(men)} readings** and the [women’s equation](women.md) needs **{len(women)}**. They share {len(shared)} readings. One spirometry session can supply both lung readings. One urine sample can supply both concentrations.",
        "[Open the calculator](https://nopara73.github.io/LongevityWorldClock/) · [Who had every reading?](performance.md) · [What the tests cost](costs.md)",
        group("Both equations", shared),
        group("Also needed for men", men - shared),
        group("Also needed for women", women - shared),
        "The calculator requires all inputs for the selected equation. No woman in the internal test had every reading. [What we could verify directly](performance.md)",
        "## Shared readings and differences between studies",
        "**Waist.** In the women’s equation, waist affects five terms. The raw reading, waist-to-height ratio, A Body Shape Index, conicity index and weight-adjusted waist all move together when waist changes. Their effects can point in opposite directions. See [how we add them](women.md).",
        "**Units.** Choose the unit on the report. Changing the unit keeps the typed number and changes its interpretation. The calculator multiplies inches by 2.54 to get centimetres, pounds by 0.45359237 to get kilograms, and divides glucose in mmol/L by 0.05551 to get mg/dL.",
        "**Blood pressure.** In NHANES I and II we averaged the two seated readings and omitted the one taken lying down. We averaged two readings in Costa Rica and two or three in later US surveys. The Nomura file supplied a summary value. We could not check its individual readings.",
        "**Pulmonary function.** Use the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) for baseline tests. Continuous NHANES peak flow requires A or B quality for both FEV1 and FVC. NHANES III uses the reliability flag. The original Costa Rican cohort supplied the best of three peak-flow attempts. The research equipment, supervision and quality checks matter. Passing the access screen does not establish interchangeability with a consumer device.",
        "## Other readings used in the research",
        "We compared additional tests, including [grip strength](screen.md), five fast chair rises and cystatin C. Their protocols matter when comparing studies. [Assays and units](assays.md) · [Sources and measurements](cohorts.md)",
        "**Grip.** The [US survey](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) attempted three efforts per hand and identified valid trials. We used the strongest effort or, for combined grip, the sum of both hand maxima. [CRELES](cohorts.md) offered two attempts on the dominant hand. That can inform best grip only. The [paired check](../results/grip.json) compares the two US definitions and the survey's published sum.",
        "These definitions describe study measurements. They do not prescribe medical tests or exertion.",
    ]
    return "\n\n".join(s for s in statements if s) + "\n"
