# What one reading means

The [men’s equation](men.md) needs **13 readings** and the [women’s equation](women.md) needs **14**. Ten are common to both. A spirometry session can supply both lung readings, and one urine sample can supply both concentrations.

[Open the calculator](https://nopara73.github.io/LongevityWorldClock/) · [See how many people had every reading](performance.md)

| Both equations | Unit | What to enter |
|---|---|---|
| Forced expiratory volume in 1 second | L | Best acceptable one-second volume (FEV₁) on spirometry, before bronchodilator. |
| Peak expiratory flow | L/min | Best baseline flow (PEF) on spirometry, before bronchodilator. The calculator also accepts L/s and mL/s. |
| Red cell distribution width, CV | % | RDW-CV on the complete blood count. RDW-SD in fL is a different quantity. |
| Serum albumin | g/dL | Blood chemistry report. The urine result belongs in the next row. |
| Spot urine albumin | mg/L | Concentration in one urine sample. A ratio alone does not give either concentration. |
| Spot urine creatinine | mg/dL | Concentration in that same sample. The calculator uses 100 × albumin (mg/L) ÷ creatinine (mg/dL), in mg/g. |
| C-reactive protein | mg/L | Serum CRP. Conventional and high-sensitivity assays have different detection limits. The calculator multiplies mg/dL by ten when you select that unit. |
| Mean seated systolic pressure | mmHg | Average of the first three seated readings at one visit. At least two positive readings are required. |
| Waist circumference | cm | [NHANES landmarks](https://wwwn.cdc.gov/nchs/data/nhanes/public/2009/manuals/BodyMeasures_09.pdf#page=54). Stand and keep the tape level with the upper edge of the right hip bone. Read at the end of a normal breath out. |
| Thigh circumference | cm | While seated mark the midpoint on the front of the right thigh from the groin crease to just above the kneecap. Measure standing with most weight on the left leg, right foot forward and knee slightly bent. See the [landmarks](https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/manuals/bm.pdf#page=24) and [tape position](https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/manuals/bm.pdf#page=31). |

| Also needed for men | Unit | What to enter |
|---|---|---|
| Upper arm circumference | cm | At the [midpoint of the right upper arm](https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/manuals/bm.pdf#page=27), with the arm hanging relaxed. |
| Triceps skinfold | mm | [Caliper reading](https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/manuals/bm.pdf#page=35) on a vertical fold on the back of the same arm, at the same level. |
| Glycated hemoglobin | % | [HbA1c](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/GHB_G.htm) on the percentage scale. |

| Also needed for women | Unit | What to enter |
|---|---|---|
| Fasting plasma glucose | mg/dL | [Plasma glucose](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/GLU_J.htm) from the same fasting draw as triglycerides. US survey records needed a fast of at least 8½ and under 24 hours. |
| Fasting triglycerides | mg/dL | [Laboratory triglycerides](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/TRIGLY_J.htm). Costa Rica used a fasting protocol without individual fasting times. Its serum glucose did not qualify as plasma glucose. |
| Blood cadmium | µg/L | [Whole blood](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/PBCD_J.htm). A result written as less than the detection limit gives no exact value to enter. Urinary cadmium measures something different. |
| Erythrocyte sedimentation rate | mm/h | ESR, a one-hour laboratory reading. All measurements in development came from [NHANES I](https://wwwn.cdc.gov/Nchs/data/nhanes1/manuals/15a71_73.pdf#page=141). [Reported units](https://pubmed.ncbi.nlm.nih.gov/8426384/). We could not verify agreement with every modern method. |

**No woman in the internal test had every reading.** The [observed tests](performance.md) show what we could check. Both equations require all inputs when you use the calculator.

## Shared readings and differences between studies

**One reading can affect several terms.** The men’s formula uses waist twice, on its own and divided by thigh. The women’s formula also uses it in two combinations with blood measurements. [Changing waist alone](risk-curves.md) can move the terms in opposite directions.

**Units.** Choose the unit on your report. Changing the unit keeps the number you typed and changes its interpretation. The calculator converts inches to centimetres by multiplying by 2.54. It divides glucose in mmol/L by 0.05551 and triglycerides in mmol/L by 0.01129 to get mg/dL. For cadmium, 1 ng/mL equals 1 µg/L and 1 µg/dL equals 10 µg/L.

**Blood pressure.** In NHANES I and II we averaged the two seated readings and omitted the one taken lying down. We averaged two readings in Costa Rica and two or three in later US surveys. The Nomura file supplied a summary value. We could not check its individual readings.

**Pulmonary function.** Use the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) for baseline tests. Continuous NHANES peak flow requires A or B quality for both FEV1 and FVC. NHANES III uses the reliability flag. The original Costa Rican cohort supplied the best of three peak-flow attempts. The research equipment, supervision and quality checks matter. Passing the access screen does not establish interchangeability with a consumer device.

## Other readings used in the research

The larger comparison models and the individual screening tests also considered these measurements. The [mortality comparisons](screen.md) link to the evidence for each decision.

| Reading | Unit | Study definition |
|---|---|---|
| Serum glucose | mg/dL | Chemistry sample without a fasting requirement. |
| Body mass | kg | Measured weight used for derived terms. |
| Height | cm | Standing height used for derived terms. |
| FVC | L | Best baseline forced vital capacity. |
| Mid-expiratory flow | L/s | Average over the middle half of the exhaled volume. |
| Five fast chair rises | s | Time to complete five stands without using the arms. We excluded the US usual-pace test. |
| Cystatin C | mg/L | Serum concentration. Age-based eGFR is a different quantity. |
| Grip strength | kgf | Best valid effort. See the protocol differences below. |

**Grip.** The [US survey](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) attempted three efforts per hand and identified valid trials. We used the strongest effort or, for combined grip, the sum of both hand maxima. [CRELES](cohorts.md) offered two attempts on the dominant hand. That can inform best grip only. The [paired check](../results/grip.json) compares the two US definitions and the survey's published sum.

**Samples and burden.** Combining several laboratory results in one draw can reduce visits. An appointment alone does not establish that the required numerical result is available. The budget treats each distinct published quantity equally. These definitions describe study measurements. They do not prescribe medical testing or exertion.
