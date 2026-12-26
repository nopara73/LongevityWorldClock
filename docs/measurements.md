# What one reading means

The [men’s equation](men.md) needs **22 readings** and the [women’s equation](women.md) needs **27**. They share 15 readings.

[Open the calculator](https://nopara73.github.io/LongevityWorldClock/) · [Who had every reading?](performance.md)

| Both equations | Unit | What to enter |
|---|---|---|
| Blood urea nitrogen | mg/dL | Use blood urea nitrogen. A urea report needs conversion. |
| Triceps skinfold | mm | Use calipers on the back of the right upper arm at the midpoint between shoulder and elbow. |
| Resting pulse | beats/min | While seated at rest, count beats at the wrist for 30 seconds and double the count. Use the pulse count here. The ECG and automated cuff readings can differ. [Pulse protocol](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/BPX_G.htm) |
| Hematocrit | % | Hematocrit is the fraction of blood made up of red cells. For 0.42 L/L, enter 42% or switch to L/L. |
| Red cell count | million/µL | Use the red blood cell count from the same blood draw as your hematocrit. |
| White cell count | 10³/µL | Use your total white blood cell count. |
| Gamma-glutamyltransferase | U/L | Look for GGT or gamma-GT. Use the enzyme activity in units per litre. |
| Alkaline phosphatase | U/L | Use total ALP activity in serum. |
| C-reactive protein | mg/L | Serum CRP. Conventional and high-sensitivity assays have different detection limits. The calculator multiplies mg/dL by ten when you select that unit. |
| Peak expiratory flow | L/min | Best baseline flow (PEF) on spirometry, before bronchodilator. The calculator also accepts L/s and mL/s. |
| Upper arm circumference | cm | Measure around the middle of the relaxed right upper arm, halfway between shoulder and elbow. |
| Red cell distribution width, CV | % | Use RDW-CV in percent. RDW-SD in fL measures something different. |
| Serum albumin | g/dL | Enter the concentration from your blood chemistry panel. |
| Spot urine albumin | mg/L | Enter the concentration. A ratio in mg/g won’t work here. |
| Spot urine creatinine | mg/dL | Concentration in the same sample as urine albumin. Use 100 × albumin (mg/L) ÷ creatinine (mg/dL) to obtain the ratio in mg/g. |

| Also needed for men | Unit | What to enter |
|---|---|---|
| Glycated hemoglobin | % | Use HbA1c as a percentage of total hemoglobin. |
| Heart rate on the same ECG | beats/min | Use the heart rate from the ECG that supplied the QT interval. |
| Prothrombin time | s | Use prothrombin time in seconds. INR is a separate result. |
| QT interval on a resting ECG | ms | Use the uncorrected QT in milliseconds on a resting ECG. QTc already includes a correction. |
| Total protein | g/dL | Use the total protein concentration from your blood chemistry panel. |
| Serum creatinine | mg/dL | Use serum creatinine. The urine measurement has its own field. |
| Total calcium | mg/dL | Use unadjusted total calcium from the same blood sample as albumin. |

| Also needed for women | Unit | What to enter |
|---|---|---|
| Serum folate | nmol/L | Use serum folate. Red cell folate is a different test. |
| Serum magnesium | mg/dL | Use serum magnesium. |
| Total 25-hydroxyvitamin D | nmol/L | Use total 25-hydroxyvitamin D in nmol/L. |
| Mean seated diastolic pressure | mmHg | Use the lower number, averaged over the same readings as systolic pressure. |
| Hemoglobin | g/dL | Use the hemoglobin concentration from your complete blood count. |
| Absolute lymphocyte count | 10³/µL | Use the absolute lymphocyte count from the same blood count. A percentage has different units. |
| Serum uric acid | mg/dL | Look for uric acid or urate on your blood report. |
| HDL cholesterol | mg/dL | Use HDL cholesterol. LDL and total cholesterol have their own values. |
| Mean seated systolic pressure | mmHg | Average of the first three seated readings at one visit. At least two positive readings are required. |
| Forced expiratory volume in 1 second | L | Best one-second volume before bronchodilator. Use the actual volume in litres or millilitres. |
| Erythrocyte sedimentation rate | mm/h | ESR, a one-hour laboratory reading. Development measurements came from [NHANES I](https://wwwn.cdc.gov/Nchs/data/nhanes1/manuals/15a71_73.pdf#page=141). [Reported units](https://pubmed.ncbi.nlm.nih.gov/8426384/). The [training records](https://wwwn.cdc.gov/nchs/data/nhanes1/4800.pdf#page=19) start at 1 mm/h. Some [labs](https://mft.nhs.uk/app/uploads/2024/07/Blood-counts-reference-ranges.pdf#page=1) report zero. At zero the calculator uses the curve’s limit and flags extrapolation. We could not verify agreement with every modern method. |
| Serum glucose | mg/dL | Serum glucose from a chemistry panel. Fasting is optional. |

The calculator requires every reading. We had all of them in 0 men and 0 women in the internal test. [Direct evidence](performance.md)

## Shared readings and differences between studies

**Shared inputs.** Changing a reading recalculates every term that uses it. See [men](men.md) and [women](women.md) for the arithmetic.

**Units.** Choose the unit on the report. Changing the unit keeps the typed number and changes its interpretation. The calculator multiplies inches by 2.54 to get centimetres, and divides glucose in mmol/L by 0.05551 to get mg/dL.

**Blood pressure.** In NHANES I and II we averaged the two seated readings and omitted the one taken lying down. We averaged two readings in Costa Rica and two or three in later US surveys. The Nomura file supplied a summary value. We could not check its individual readings.

**Pulmonary function.** Use the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) for baseline tests. Continuous NHANES peak flow requires A or B quality for both FEV1 and FVC. NHANES III uses the reliability flag. The original Costa Rican cohort supplied the best of three peak-flow attempts. The research equipment, supervision and quality checks matter. Passing the access screen does not establish interchangeability with a consumer device.

## Comparing research protocols

**Resting heart rate.** Both equations use a seated pulse count. The men’s equation also uses the ECG rate recorded with the QT interval to correct that interval for heart rate. [Paired readings](filters.md) show why these two inputs can differ.

**Grip.** The [US survey](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) attempted three efforts per hand. If the strongest valid trials are 50 and 40 kgf, best grip is **50 kgf** and combined grip is **90 kgf**. [CRELES](cohorts.md) offered two attempts on the dominant hand. That can inform best grip only.

[Assays and units](assays.md) · [Sources and measurements](cohorts.md)

These definitions describe study measurements. They do not prescribe medical tests or exertion.
