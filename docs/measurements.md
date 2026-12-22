# What one reading means

The calculator uses **seven readings for men**. Women provide the same seven plus **five more**. A single session can supply both lung readings and the same urine sample supplies two concentrations. Choose the unit printed on your report. Changing units leaves the number you typed in place.

| Both equations | Unit | What to enter |
|---|---|---|
| Forced expiratory volume in one second (FEV₁) | L | Best acceptable baseline one-second volume on spirometry, before bronchodilator. |
| Peak expiratory flow (PEF) | L/min | Best baseline flow on spirometry, before bronchodilator. The calculator also accepts L/s and mL/s. |
| Red cell distribution width (RDW-CV) | % | The percentage on the complete blood count. RDW-SD in fL is a different quantity. |
| Serum albumin | g/dL | Blood chemistry report. The urine result belongs in the next row. |
| Spot urine albumin | mg/L | Concentration in one urine sample. A ratio alone does not give either concentration. |
| Spot urine creatinine | mg/dL | Concentration in that same sample. The calculator uses 100 × albumin (mg/L) ÷ creatinine (mg/dL), in mg/g. |
| C-reactive protein (CRP) | mg/L | Serum concentration. Conventional and high-sensitivity assays have different detection limits. The calculator multiplies mg/dL by ten when you select that unit. |

| Also needed for women | Unit | What to enter |
|---|---|---|
| Systolic blood pressure | mmHg | Average of the first three seated readings at one visit. At least two positive readings are required. |
| Waist circumference | cm | [NHANES landmarks](https://wwwn.cdc.gov/nchs/data/nhanes/public/2009/manuals/BodyMeasures_09.pdf#page=54). Stand and keep the tape level with the upper edge of the right hip bone. Read at the end of a normal breath out. |
| Mid-thigh circumference | cm | While seated mark the midpoint on the front of the right thigh from the groin crease to just above the kneecap. Measure standing with most weight on the left leg, right foot forward and knee slightly bent. See the [landmarks](https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/manuals/bm.pdf#page=24) and [tape position](https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/manuals/bm.pdf#page=31). |
| Serum glucose | mg/dL | Chemistry panel. We did not require a fast. A capillary glucose meter or continuous glucose monitor uses a different protocol. |
| Erythrocyte sedimentation rate (ESR) | mm/h | One-hour laboratory reading. All measurements in development came from [NHANES I](https://wwwn.cdc.gov/Nchs/data/nhanes1/manuals/15a71_73.pdf#page=141). [Reported units](https://pubmed.ncbi.nlm.nih.gov/8426384/). We could not verify agreement with every modern method. |

**No woman in the study had all twelve readings together.** The [observed tests](performance.md) show what we could check. The calculator has no way to reconstruct the missing readings for you.

[Men’s equation](men.md) · [Women’s equation](women.md) · [Open the calculator](https://nopara73.github.io/LongevityWorldClock/)

## Repeated measurements and protocol differences

In women the two tape readings supply both waist and waist divided by thigh. A change in waist can move these two terms in opposite directions. A spirometry session supplies FEV₁ in L and peak flow in L/min. Neither equation asks for age.

**Reading a report.** The calculator displays the converted value beneath the field. It converts inches to centimeters by multiplying by 2.54. It uses the [NHANES glucose conversion](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/GLU_J.htm), dividing mmol/L by 0.05551 to get mg/dL. It uses the same equations for all units.

**Blood pressure.** In NHANES I and II we averaged the two seated readings and omitted the one taken lying down. We averaged two readings in Costa Rica and two or three in later US surveys. The Nomura file supplied a summary value. We could not check its individual readings.

**Pulmonary function.** Use the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) for baseline tests. Continuous NHANES peak flow requires A or B quality for both FEV1 and FVC. NHANES III uses the reliability flag. The original Costa Rican cohort supplied the best of three peak-flow attempts. The research equipment, supervision and quality checks matter. Passing the access screen does not establish interchangeability with a consumer device.

## Other readings used in the research

The larger comparison models and the individual screening tests also considered these measurements. The linked [study browser](https://nopara73.github.io/LongevityWorldClock/research/#r11) gives the decisions for each.

| Reading | Unit | Study definition |
|---|---|---|
| Fasting plasma glucose | mg/dL | Plasma sample after a documented fast. The public equation uses serum glucose. |
| Body mass | kg | Measured weight used for derived terms. |
| Height | cm | Standing height used for derived terms. |
| FVC | L | Best baseline forced vital capacity. |
| Mid-expiratory flow | L/s | Average over the middle half of the exhaled volume. |
| HbA1c | % | Glycated hemoglobin on the percentage scale. |
| Five fast chair rises | s | Time to complete five stands without using the arms. We excluded the US usual-pace test. |
| Cystatin C | mg/L | Serum concentration. Age-based eGFR is a different quantity. |
| Grip strength | kgf | Best valid effort. See the protocol differences below. |

**Grip.** The [US survey](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) attempted three efforts per hand and identified valid trials. We used the strongest effort or, for combined grip, the sum of both hand maxima. [CRELES](cohorts.md) offered two attempts on the dominant hand. That can inform best grip only. The [paired check](../results/grip.json) compares the two US definitions and the survey's published sum.

**Samples and burden.** Combining several laboratory results in one draw can reduce visits. An appointment alone does not establish that the required numerical result is available. The budget treats each distinct published quantity equally. These definitions describe study measurements. They do not prescribe medical testing or exertion.
