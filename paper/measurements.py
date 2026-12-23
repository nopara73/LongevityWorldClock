"""Keep units, acquisition instructions and the active formula in one place."""

from lwc.inputs import FIELDS

from .explorer import TIPS
from .study import dataset, interval

GUIDE = {
    **TIPS,
    "pef": "Best baseline flow (PEF) on spirometry, before bronchodilator. The calculator also accepts L/s and mL/s.",
    "urine_creatinine": "Concentration in the same sample as urine albumin. Use 100 × albumin (mg/L) ÷ creatinine (mg/dL) to obtain the ratio in mg/g.",
    "crp": "Serum CRP. Conventional and high-sensitivity assays have different detection limits. The calculator multiplies mg/dL by ten when you select that unit.",
    "sbp": "Average of the first three seated readings at one visit. At least two positive readings are required.",
    "waist": "[NHANES landmarks](https://wwwn.cdc.gov/nchs/data/nhanes/public/2009/manuals/BodyMeasures_09.pdf#page=54). Stand and keep the tape level with the upper edge of the right hip bone. Read at the end of a normal breath out.",
    "calf": f"{TIPS['calf']} [Measuring protocol](https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/manuals/BM.pdf#page=26)",
    "pulse": f"{TIPS['pulse']} [Pulse protocol](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/BPX_G.htm)",
    "esr": "ESR, a one-hour laboratory reading. Development measurements came from [NHANES I](https://wwwn.cdc.gov/Nchs/data/nhanes1/manuals/15a71_73.pdf#page=141). [Reported units](https://pubmed.ncbi.nlm.nih.gov/8426384/). The [training records](https://wwwn.cdc.gov/nchs/data/nhanes1/4800.pdf#page=19) start at 1 mm/h. Some [labs](https://mft.nhs.uk/app/uploads/2024/07/Blood-counts-reference-ranges.pdf#page=1) report zero. At zero the calculator uses the curve’s limit and flags extrapolation. We could not verify agreement with every modern method.",
}


def measurements(study):
    men, women = (set(study[side]["formula"]["fields"]) for side in study.sides)
    shared = men & women
    if (men | women) - GUIDE.keys():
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

    paired = [
        "| Internal test | People | Deaths | Pairs | Best hand C | Both hands C | Difference (both − best), 95% CI |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for side, result in dataset("grip")["audit"].items():
        e = result["estimates"]
        delta = result["deltas"]["both-best"]
        paired.append(
            f"| {side.title()} | {result['n']:,} | {result['deaths']:,} | {result['pairs']:,} | "
            f"{interval(e['best'])} | {interval(e['both'])} | {delta['diff']:+.3f} ({delta['lo']:+.3f}, {delta['hi']:+.3f}) |"
        )
    statements = [
        "# What one reading means",
        f"The [men’s equation](men.md) needs **{len(men)} readings** and the [women’s equation](women.md) needs **{len(women)}**. They share {len(shared)} readings. Both require peak expiratory flow. Men also need the volume exhaled in one second and two concentrations from the same urine sample.",
        "[Open the calculator](https://nopara73.github.io/LongevityWorldClock/) · [Who had every reading?](performance.md)",
        group("Both equations", shared),
        group("Also needed for men", men - shared),
        group("Also needed for women", women - shared),
        f"The calculator requires every reading. We had all of them in {study['men']['audit']['verified']['complete']:,} men and {study['women']['audit']['verified']['complete']:,} women in the internal test. [Direct evidence](performance.md)",
        "## Shared readings and differences between studies",
        "**Shared inputs.** Both equations use waist on its own, divided by height and in several body shape calculations. Changing waist once recalculates every term that uses it. Height serves only as an ingredient.",
        "**Nutritional risk.** Both equations use [the Geriatric Nutritional Risk Index](https://ajcn.nutrition.org/article/S0002-9165%2823%2929637-9/fulltext). We used measured standing height in the Lorentz equation. The original hospital study estimated height from knee height and age. That substitution would introduce age and is excluded here. Reference weight must be positive. Above that weight only the albumin term can change the index.",
        "**Units.** Choose the unit on the report. Changing the unit keeps the typed number and changes its interpretation. The calculator multiplies inches by 2.54 to get centimetres, pounds by 0.45359237 to get kilograms, and divides glucose in mmol/L by 0.05551 to get mg/dL.",
        "**Blood pressure.** In NHANES I and II we averaged the two seated readings and omitted the one taken lying down. We averaged two readings in Costa Rica and two or three in later US surveys. The Nomura file supplied a summary value. We could not check its individual readings.",
        "**Pulmonary function.** Use the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) for baseline tests. Continuous NHANES peak flow requires A or B quality for both FEV1 and FVC. NHANES III uses the reliability flag. The original Costa Rican cohort supplied the best of three peak-flow attempts. The research equipment, supervision and quality checks matter. Passing the access screen does not establish interchangeability with a consumer device.",
        "## Comparing research protocols",
        "**Resting heart rate.** Both equations use a seated pulse count. [Paired readings](filters.md) show why an ECG value cannot simply replace it.",
        "**Grip.** This test reached the panel search in men. Neither personal equation needs a grip reading. The [US survey](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) attempted three efforts per hand and identified valid trials. We used the strongest effort or, for combined grip, the sum of both hand maxima. [CRELES](cohorts.md) offered two attempts on the dominant hand. That can inform best grip only. The [paired check](../results/grip.json) compares the two US definitions and the survey's published sum.",
        "If the strongest trials are 50 and 40 kgf, the best grip is **50**. The two-hand sum would be 90. The table compares the rankings in the same people in the two US survey waves with grip tests.",
        "\n".join(paired),
        "The intervals include differences in either direction. That leaves the two protocols distinct.",
        "[Assays and units](assays.md) · [Sources and measurements](cohorts.md)",
        "These definitions describe study measurements. They do not prescribe medical tests or exertion.",
    ]
    return "\n\n".join(s for s in statements if s) + "\n"
