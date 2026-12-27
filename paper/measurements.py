"""Keep units, acquisition instructions and the active formula in one place."""

from lwc.inputs import DERIVED, bill, ingredients

from .explorer import TIPS
from .labels import FIELDS, LABELS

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

    uses = {}
    for side in study.sides:
        formula = study[side]["formula"]
        ids = [t["metric"] for t in formula["terms"]]
        if bill(ids) != sorted(formula["fields"]):
            raise ValueError("The guide needs every measurement used by the equation")
        for k in ids:
            if k in DERIVED:
                uses.setdefault(k, []).append(side)
    derived = []
    if uses:
        derived = [
            "## What the calculator works out from those readings\n",
            "Each reading counts once, even when several terms use it. The links show the arithmetic with example values.\n",
            "| Calculated term | Readings used | Worked example |",
            "|---|---|---|",
        ]
        for k, sides in uses.items():
            readings = ", ".join(FIELDS[key][0] for key in ingredients(k))
            examples = " · ".join(f"[{s.title()}]({s}.md#how-the-curves-add-up)" for s in sides)
            derived.append(f"| {LABELS[k][0]} | {readings} | {examples} |")

    lung = (men | women) & {"pef", "fev1", "fvc"}
    protocol = ""
    if lung:
        protocol = (
            "**Pulmonary function.** We used the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) "
            "for baseline spirometry. Continuous NHANES required A or B quality for both FEV1 and FVC. "
            "NHANES III used its reliability flag. "
            + (
                "The original Costa Rican cohort supplied the best of three peak-flow attempts. "
                if "pef" in lung
                else ""
            )
            + "Results from a home device may differ from those obtained under supervision."
        )
    statements = [
        "# What one reading means",
        f"The [men’s equation](men.md) needs **{len(men)} readings** and the [women’s equation](women.md) needs **{len(women)}**. They share {len(shared)} readings.",
        "[Open the calculator](https://nopara73.github.io/LongevityWorldClock/) · [Who had every reading?](performance.md)",
        group("Both equations", shared),
        group("Also needed for men", men - shared),
        group("Also needed for women", women - shared),
        f"The calculator requires every reading. We had all of them in {study['men']['audit']['verified']['complete']:,} men and {study['women']['audit']['verified']['complete']:,} women in the internal test. [Direct evidence](performance.md)",
        "\n".join(derived),
        "**Units.** Choose the unit on your report. Switching units keeps the number you entered and changes how the calculator interprets it. For instance, it multiplies inches by 2.54 to get centimetres.",
        protocol,
        "[Assays and units](assays.md) · [Sources and measurements](cohorts.md)",
        "These definitions describe study measurements. They do not prescribe medical tests or exertion.",
    ]
    return "\n\n".join(s for s in statements if s) + "\n"
