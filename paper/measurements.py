"""Keep units, acquisition instructions and the active formula in one place."""

from lwc.inputs import DIRECT, FIELDS

from .explorer import TIPS

GUIDE = {
    **TIPS,
    "pef": "Best peak expiratory flow (PEF) before bronchodilator, from a [peak flow meter](https://www.nhs.uk/tests-and-treatments/peak-flow-test/) or spirometer. The calculator also accepts L/s and mL/s.",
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

    if not {"arm", "triceps", "rbc", "hct", "pef"} <= shared or not {"waist", "thigh"} <= women:
        raise ValueError("Review shared readings and the waist-to-thigh example")
    for side in study.sides:
        expected = {103, 6628} | ({7048} if side == "women" else set())
        derived = {
            t["metric"] for t in study[side]["formula"]["terms"] if t["metric"] not in DIRECT
        }
        direct = {
            DIRECT[t["metric"]] for t in study[side]["formula"]["terms"] if t["metric"] in DIRECT
        }
        if derived != expected or direct != set(study[side]["formula"]["fields"]):
            raise ValueError("Explain the calculated terms in the measurement guide")
    statements = [
        "# What one reading means",
        f"The [men’s equation](men.md) needs **{len(men)} readings** and the [women’s equation](women.md) needs **{len(women)}**. They share {len(shared)} readings.",
        "[Open the calculator](https://nopara73.github.io/LongevityWorldClock/) · [Who had every reading?](performance.md)",
        group("Both equations", shared),
        group("Also needed for men", men - shared),
        group("Also needed for women", women - shared),
        f"The calculator requires every reading. We had all of them in {study['men']['audit']['verified']['complete']:,} men and {study['women']['audit']['verified']['complete']:,} women in the internal test. [Direct evidence](performance.md)",
        "## Shared readings and differences between studies",
        "Each reading contributes on its own. Some also enter a calculation, which is why there are more terms than readings.",
        "- Mid-arm muscle circumference (cm) = arm circumference (cm) − π × triceps skinfold (mm) ÷ 10.\n"
        "- Mean red cell volume (fL) = 10 × hematocrit (%) ÷ red cell count (million/µL).\n"
        "- The women’s equation also divides waist circumference by thigh circumference.",
        "The calculator does this arithmetic. See the worked examples for [men](men.md) and [women](women.md).",
        "**Units.** Choose the unit on your report. Switching units keeps the number you entered and changes how the calculator interprets it. For instance, it multiplies inches by 2.54 to get centimetres.",
        "**Pulmonary function.** Both equations need peak flow alone. We used the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) for baseline tests. Continuous NHANES peak flow requires A or B quality for both FEV1 and FVC. NHANES III uses the reliability flag. The original Costa Rican cohort supplied the best of three peak-flow attempts. The research equipment, supervision and quality checks matter. Passing the access screen does not establish interchangeability with a consumer device.",
        "[Assays and units](assays.md) · [Sources and measurements](cohorts.md)",
        "These definitions describe study measurements. They do not prescribe medical tests or exertion.",
    ]
    return "\n\n".join(s for s in statements if s) + "\n"
