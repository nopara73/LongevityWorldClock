# What one reading means

Use the exact quantities below. The study operates on reported results, after invalid and missing values are removed. One reported result can require multiple trials, days or sites. The [men's](men.md) and [women's](women.md) equations use different subsets. The [survey derivations](../lwc/measure.py) define the reference protocol. Numerical support limits are study limits, not clinical reference ranges.

| Input | Unit | Study definition |
|---|---|---|
| `sbp` | mmHg | Mean of the first three seated systolic readings, at least two positive readings required. |
| `waist` | cm | Standing abdominal circumference at the upper border of the ilium. |
| `mass` | kg | Measured body mass. Used in relative grip and weight-adjusted waist. |
| `height` | cm | Standing height. Used in derived terms in the restricted women's panel only. |
| `thigh` | cm | Mid-thigh circumference from the survey anthropometry protocol. Match the anatomical site. |
| `grip` | kgf | Maximum valid single-hand force over up to three attempts per hand. The sum of the best forces is a different quantity. |
| `sri` | points | Sleep regularity index calculated below from wrist classifications. |
| `fev1` | L | Best baseline volume expelled in the first second of a forced expiration, before bronchodilator. |
| `pef` | L/min | Best baseline peak flow from the survey spirometry test. Multiply mL/s by 0.06. |
| `attachment` | mm | Mean clinical attachment loss across valid mid-facial and mesiofacial sites examined. Zero is valid, an absent examination is missing. |
| `a1c` | % | HbA1c on the percentage scale. |
| `fpg` | mg/dL | Plasma glucose after at least 8.5 and under 24 recorded fasting hours in the survey. |
| `glucose` | mg/dL | Serum glucose from the chemistry panel, without the fasting restriction, in the restricted women's panel. |
| `rdw` | % | Red cell distribution width as a coefficient of variation. Do not supply the width in fL. |
| `cystatin` | mg/L | Serum cystatin C concentration. An age-based eGFR is a different measurement. |
| `crp` | mg/L | Serum C-reactive protein. The conventional and high-sensitivity assays are put on a common scale, with different detection limits. Multiply mg/dL by ten. |
| `albumin` | g/dL | Serum albumin. Keep separate from the two spot urine values. |
| `urine_albumin` | mg/L | Spot urine albumin from the same sample as urine creatinine. |
| `urine_creatinine` | mg/dL | Spot urine creatinine. The score uses `100 × urine_albumin / urine_creatinine` in mg/g. |

## Repeated measurements and protocol differences

**Sleep.** The [study implementation](../lwc/sleep.py) uses the [PhysioNet minute files](https://doi.org/10.13026/ram4-kc89) derived from NHANES 2011–14. Treat flagged, nonwear and unknown minutes as missing. Form seven noon-to-noon windows from the first eight calendar days. Compare each valid minute with the minute exactly 24 hours later. Require at least 4,320 valid pairs. If $p$ is the fraction with matching sleep or waking states, the [sleep regularity index](https://www.nature.com/articles/s41598-017-03171-4) is $200p-100$. The study uses this exact quality rule. A watch's proprietary sleep score cannot be substituted.

**Pulmonary function.** Use the [quality flags](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/SPX_G.htm) for baseline tests. Continuous NHANES peak flow requires A or B quality for both FEV1 and FVC. NHANES III uses the reliability flag. [Hand force](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) uses the valid-trial indicator. The research equipment, supervision and quality checks matter. Passing the access screen does not establish interchangeability with a consumer device.

**Dentistry.** A periodontal chart can involve up to 56 eligible site readings on 28 teeth. Earlier waves examined a portion of the mouth. Later [full-mouth examinations](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/OHXPER_H.htm) were restricted to the same two site types for comparison. A probing depth, number of teeth, gum-health score or whole-mouth average over six sites is a different measure. There is no score for someone with no valid sites. The conditional handling of missing tests in the research data cannot resolve this clinical distinction.

**Samples and burden.** Combining several laboratory results in one draw can reduce visits. Collecting a single wearable summary or a periodontal result can require more effort than collecting several blood measurements. The budget treats each distinct published quantity equally. These definitions describe study measurements. They do not prescribe medical testing or exertion.
