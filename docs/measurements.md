# What one reading means

The calculator uses seven readings for men and nine for women. A single visit can supply several of them. Enter each result in the unit on your report. Changing a unit leaves the number you typed in place.

| Reading | Default unit | Where to look |
|---|---|---|
| Waist circumference | cm | [NHANES waist measurement](https://wwwn.cdc.gov/nchs/data/nhanes/public/2009/manuals/BodyMeasures_09.pdf#page=54). Stand and keep the tape level with the upper edge of the right hip bone. Read it at the end of a normal breath out. |
| Mid-thigh circumference | cm | The survey marked the midpoint on the front of the right thigh between the groin crease and a line just above the kneecap while seated. It measured circumference standing with most weight on the left leg, right foot forward and knee slightly bent. See the [landmarks](https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/manuals/bm.pdf#page=24) and [tape position](https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/manuals/bm.pdf#page=31). |
| Peak expiratory flow (PEF) | L/min | Best baseline flow on spirometry, before bronchodilator. The calculator also accepts L/s and mL/s. |
| Red cell distribution width (RDW-CV) | % | The percentage on the complete blood count. RDW-SD in fL is a different quantity. |
| Serum albumin | g/dL | Blood chemistry report. The urine result belongs in the next row. |
| Spot urine albumin | mg/L | Concentration in one urine sample. A ratio alone does not give either concentration. |
| Spot urine creatinine | mg/dL | Concentration in that same sample. The calculator uses 100 × albumin (mg/L) ÷ creatinine (mg/dL), in mg/g. |
| Fasting plasma glucose · women | mg/dL | Plasma glucose with a recorded fast of at least 8.5 hours and under 24 hours in this study. |
| Mid-expiratory flow (FEF₂₅–₇₅) · women | L/s | Baseline flow over the middle half of a forced expiration. The survey reports mL/s, which the calculator divides by 1,000. |

[Men’s equation](men.md) · [Women’s equation](women.md) · [Open the calculator](https://nopara73.github.io/LongevityWorldClock/)

## Repeated measurements and protocol differences

The two tape readings give both waist and waist divided by thigh. A change to waist can move the two contributions in opposite directions. A single spirometry session can supply several readings. For men, supply peak flow in L/min. For women, peak flow and mid-expiratory flow have different units. Neither equation requires chronological age.

**Reading a report.** The calculator displays the converted value beneath the field. It converts inches to centimeters by multiplying by 2.54. It uses the [NHANES glucose conversion](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/GLU_J.htm), dividing mmol/L by 0.05551 to get mg/dL. It uses the same equations for all units.

**Pulmonary function.** Use the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) for baseline tests. Continuous NHANES peak flow requires A or B quality for both FEV1 and FVC. NHANES III uses the reliability flag. [Hand force](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) uses the valid-trial indicator. The research equipment, supervision and quality checks matter. Passing the access screen does not establish interchangeability with a consumer device.

## Other readings used in the research

The larger comparison models and the individual screening tests also considered these measurements. The linked [study browser](https://nopara73.github.io/LongevityWorldClock/research/#r11) gives the decisions for each.

| Reading | Unit | Study definition |
|---|---|---|
| Systolic blood pressure | mmHg | Mean of the first three seated readings with at least two positive readings required. |
| Body mass | kg | Measured weight used for derived terms. |
| Height | cm | Standing height used for derived terms. |
| FVC | L | Best baseline forced vital capacity. |
| FEV₁ | L | Best baseline volume expired in the first second. |
| HbA1c | % | Glycated hemoglobin on the percentage scale. |
| Serum glucose | mg/dL | Chemistry panel, with no fasting restriction. |
| Cystatin C | mg/L | Serum concentration. Age-based eGFR is a different quantity. |
| CRP | mg/L | Conventional and high-sensitivity assays share a scale but have different detection limits. Multiply mg/dL by ten. |

**Grip.** The strongest single hand is one reported reading. Combined grip adds the maximum valid effort of each hand. We required a maximal-effort flag on each contributing trial. This requires both hands. Compare the two protocols and the survey’s official sum in the [grip check](../results/grip.json).

**Samples and burden.** Combining several laboratory results in one draw can reduce visits. An appointment alone does not establish that the required numerical result is available. The budget treats each distinct published quantity equally. These definitions describe study measurements. They do not prescribe medical testing or exertion.
