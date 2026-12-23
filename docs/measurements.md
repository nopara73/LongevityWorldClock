# What one reading means

The [men’s equation](men.md) needs **14 readings** and the [women’s equation](women.md) needs **17**. They share 9 readings. Both require peak expiratory flow. Men also need the volume exhaled in one second and two concentrations from the same urine sample.

[Open the calculator](https://nopara73.github.io/LongevityWorldClock/) · [Who had every reading?](performance.md)

| Both equations | Unit | What to enter |
|---|---|---|
| Resting pulse | beats/min | While seated at rest, count beats at the wrist for 30 seconds and double the count. Use the pulse count here. The ECG and automated cuff readings can differ. [Pulse protocol](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/BPX_G.htm) |
| Gamma-glutamyltransferase | U/L | Look for GGT or gamma-GT. Use the enzyme activity in units per litre. |
| Waist circumference | cm | [NHANES landmarks](https://wwwn.cdc.gov/nchs/data/nhanes/public/2009/manuals/BodyMeasures_09.pdf#page=54). Stand and keep the tape level with the upper edge of the right hip bone. Read at the end of a normal breath out. |
| Peak expiratory flow | L/min | Best baseline flow (PEF) on spirometry, before bronchodilator. The calculator also accepts L/s and mL/s. |
| Upper arm circumference | cm | Measure around the middle of the relaxed right upper arm, halfway between shoulder and elbow. |
| Standing height | cm | Measure standing height without shoes against a vertical surface. Use the measured height, even for calculations that also use weight. |
| Body weight | kg | Weigh yourself in light clothing on a firm surface. |
| Red cell distribution width, CV | % | Use RDW-CV in percent. RDW-SD in fL measures something different. |
| Serum albumin | g/dL | Enter the concentration from your blood chemistry panel. |

| Also needed for men | Unit | What to enter |
|---|---|---|
| Hematocrit | % | Hematocrit is the fraction of blood made up of red cells. For 0.42 L/L, enter 42% or switch to L/L. |
| Alkaline phosphatase | U/L | Use total ALP activity in serum. |
| Forced expiratory volume in 1 second | L | Best one-second volume before bronchodilator. Use the actual volume in litres or millilitres. |
| Spot urine albumin | mg/L | Enter the concentration. A ratio in mg/g won’t work here. |
| Spot urine creatinine | mg/dL | Concentration in the same sample as urine albumin. Use 100 × albumin (mg/L) ÷ creatinine (mg/dL) to obtain the ratio in mg/g. |

| Also needed for women | Unit | What to enter |
|---|---|---|
| Hemoglobin | g/dL | Use the hemoglobin concentration from your complete blood count. |
| Absolute lymphocyte count | 10³/µL | Use the absolute lymphocyte count from the same blood count. A percentage has different units. |
| Serum uric acid | mg/dL | Look for uric acid or urate on your blood report. |
| HDL cholesterol | mg/dL | Use HDL cholesterol. LDL and total cholesterol have their own values. |
| Mean seated systolic pressure | mmHg | Average of the first three seated readings at one visit. At least two positive readings are required. |
| C-reactive protein | mg/L | Serum CRP. Conventional and high-sensitivity assays have different detection limits. The calculator multiplies mg/dL by ten when you select that unit. |
| Erythrocyte sedimentation rate | mm/h | ESR, a one-hour laboratory reading. Development measurements came from [NHANES I](https://wwwn.cdc.gov/Nchs/data/nhanes1/manuals/15a71_73.pdf#page=141). [Reported units](https://pubmed.ncbi.nlm.nih.gov/8426384/). The [training records](https://wwwn.cdc.gov/nchs/data/nhanes1/4800.pdf#page=19) start at 1 mm/h. Some [labs](https://mft.nhs.uk/app/uploads/2024/07/Blood-counts-reference-ranges.pdf#page=1) report zero. At zero the calculator uses the curve’s limit and flags extrapolation. We could not verify agreement with every modern method. |
| Serum glucose | mg/dL | Serum glucose from a chemistry panel. Fasting is optional. |

The calculator requires every reading. We had all of them in 2,418 men and 0 women in the internal test. [Direct evidence](performance.md)

## Shared readings and differences between studies

**Shared inputs.** Both equations use waist on its own, divided by height and in several body shape calculations. Changing waist once recalculates every term that uses it. Height serves only as an ingredient.

**Nutritional risk.** Both equations use [the Geriatric Nutritional Risk Index](https://ajcn.nutrition.org/article/S0002-9165%2823%2929637-9/fulltext). We used measured standing height in the Lorentz equation. The original hospital study estimated height from knee height and age. That substitution would introduce age and is excluded here. Reference weight must be positive. Above that weight only the albumin term can change the index.

**Units.** Choose the unit on the report. Changing the unit keeps the typed number and changes its interpretation. The calculator multiplies inches by 2.54 to get centimetres, pounds by 0.45359237 to get kilograms, and divides glucose in mmol/L by 0.05551 to get mg/dL.

**Blood pressure.** In NHANES I and II we averaged the two seated readings and omitted the one taken lying down. We averaged two readings in Costa Rica and two or three in later US surveys. The Nomura file supplied a summary value. We could not check its individual readings.

**Pulmonary function.** Use the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) for baseline tests. Continuous NHANES peak flow requires A or B quality for both FEV1 and FVC. NHANES III uses the reliability flag. The original Costa Rican cohort supplied the best of three peak-flow attempts. The research equipment, supervision and quality checks matter. Passing the access screen does not establish interchangeability with a consumer device.

## Comparing research protocols

**Resting heart rate.** Both equations use a seated pulse count. [Paired readings](filters.md) show why an ECG value cannot simply replace it.

**Grip.** This test reached the panel search in men. Neither personal equation needs a grip reading. The [US survey](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) attempted three efforts per hand and identified valid trials. We used the strongest effort or, for combined grip, the sum of both hand maxima. [CRELES](cohorts.md) offered two attempts on the dominant hand. That can inform best grip only. The [paired check](../results/grip.json) compares the two US definitions and the survey's published sum.

If the strongest trials are 50 and 40 kgf, the best grip is **50**. The two-hand sum would be 90. The table compares the rankings in the same people in the two US survey waves with grip tests.

| Internal test | People | Deaths | Pairs | Best hand C | Both hands C | Difference (both − best), 95% CI |
|---|---:|---:|---:|---:|---:|---:|
| Men | 1,377 | 91 | 746 | 0.623  (0.515, 0.720) | 0.626  (0.532, 0.712) | +0.004 (-0.088, +0.096) |
| Women | 1,412 | 76 | 653 | 0.612  (0.519, 0.697) | 0.626  (0.552, 0.695) | +0.015 (-0.031, +0.060) |

The intervals include differences in either direction. That leaves the two protocols distinct.

[Assays and units](assays.md) · [Sources and measurements](cohorts.md)

These definitions describe study measurements. They do not prescribe medical tests or exertion.
