# Screening changes from screening-v2026-12-28.2 to screening-v2026-12-28.3

[Earlier comparisons](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-28.2/research/changes.md) · [Compare the releases](https://github.com/nopara73/LongevityWorldClock/compare/screening-v2026-12-28.2...screening-v2026-12-28.3)

## Biomarkers retained

| Step | screening-v2026-12-28.2 | screening-v2026-12-28.3 |
|---|---:|---:|
| 1 · Inventory all the ways a human being can be measured | 4,272 | 4,272 |
| 2 · Decide what qualifies as a biomarker | 2,417 | 2,417 |
| 3 · Eliminate measurements that require chronological age | 2,316 | 2,316 |
| 4 · Eliminate measurements of personal history | 2,282 | 2,282 |
| 5 · Eliminate measurements of progression | 2,245 | 2,245 |
| 6 · Eliminate measurements of volition | 1,960 | 1,960 |
| 7 · Eliminate practically immutable measurements | 1,649 | 1,649 |
| 8 · Eliminate inaccessible measurements | 442 | 442 |
| 9 · Require a recommended use | 335 | 335 |
| 10 · Require a dedicated systematic review or meta-analysis | 239 | 239 |
| 11 · Men | 161 | 161 |
| 11 · Women | 159 | 159 |
| 11 · Either sex | 161 | 161 |
| 12 · Men | 106 | 101 |
| 12 · Women | 106 | 106 |
| 12 · Either sex | 117 | 116 |
| 13 · Men | 96 | 91 |
| 13 · Women | 98 | 100 |
| 13 · Either sex | 110 | 111 |

These columns compare editions. Step 11 supplied the same 320 sex-specific records with the same participants. Each sex counts the waist-to-height ratio and relative fat mass as a single test.

Both editions allow at most one survival peak. We fitted the actual reading alongside age at every month and in every shuffle. The earlier fit used the distance from the expected reading at each age. This changes the test itself.

Across 318 separate tests, 37 moved to a different duration, 6 lost all estimable months and 0 gained an estimable month. A change of duration can change which participants contribute to the fitted curve.

We averaged the fitted loss over the same ages for every reading and allowed for uncertainty in the slope beyond the quantified range. [Scores and assay limits](rms.md) · [Calculation](methods.md#scoring-uncertain-estimates)

Of 116 [recommendation comparisons](medical.md), 0 had identical inputs and retained both independent readings. We requested two new readings for the other 116. [Agreement](agreement.md) · [Prior primary readings](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-28.2/research/judgments.jsonl) · [Prior repeats](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-28.2/research/repeat.jsonl)

## Changes in eligibility

The arrows run from the first edition in the table to the second. The p-value accounts for searching months. The q-value also accounts for testing other biomarkers. A dash at Step 13 means the test stopped at Step 12.

Step 13 compares the supported survival relationship within the quantified range with recommendations. An extrapolation or change in the loss score alone cannot cause a conflict.

### Men

| Biomarker | Months | Duration p | Adjusted q | Step 12 | Step 13 |
|---|---:|---:|---:|---|---|
| [Absolute basophil count](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/967/men) | 165 → — | 0.0040 → — | 0.0072 → — | Pass → Insufficient | No direction found → — |
| [Conicity index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/6639/men) | 176 → 96 | 0.0036 → 0.1268 | 0.0065 → 0.1691 | Pass → Drop | No direction found → — |
| [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/7483/men) | 78 → — | 0.00040 → — | 0.00086 → — | Pass → Insufficient | No direction found → — |
| [Serum magnesium](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/133/men) | 226 | 0.0056 → 0.4984 | 0.0098 → 0.5821 | Pass → Drop | No direction found → — |
| [Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/32/men) | 285 | 0.0092 → 0.1140 | 0.0160 → 0.1533 | Pass → Drop | Supported in part → — |

### Women

| Biomarker | Months | Duration p | Adjusted q | Step 12 | Step 13 |
|---|---:|---:|---:|---|---|
| [Animals named in one minute](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/866/women) | 58 | 0.0360 → 0.0324 | 0.0532 → 0.0488 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#review/866/women) |
| [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/93/women) | 156 | 0.0128 → 0.0068 | 0.0213 → 0.0125 | Pass | [Opposed → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#review/93/women) |
| [Calculated LDL cholesterol (Sampson, NIH equation 2)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/1230/women) | 156 | 0.0300 → 0.0156 | 0.0451 → 0.0252 | Pass | [Opposed → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#review/1230/women) |
| [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/7483/women) | 105 → — | 0.00040 → — | 0.00099 → — | Pass → Insufficient | No direction found → — |
| [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/7077/women) | 285 | 0.0140 → 0.0780 | 0.0228 → 0.1100 | Pass → Drop | No direction found → — |
| [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/690/women) | 160 | 0.0344 → 0.0324 | 0.0513 → 0.0488 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#review/690/women) |
| [Timed urine creatinine clearance](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/6705/women) | 93 → 91 | 0.1160 → 0.0036 | 0.1594 → 0.0073 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#review/6705/women) |
| [Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#test/1454/women) | 10 | 0.0260 → 0.1096 | 0.0399 → 0.1506 | Pass → Drop | No direction found → — |
