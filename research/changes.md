# Screening changes from screening-v2026-12-27.2 to screening-v2026-12-28.1

[Earlier comparisons](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-27.2/research/changes.md) · [Compare the releases](https://github.com/nopara73/LongevityWorldClock/compare/screening-v2026-12-27.2...screening-v2026-12-28.1)

## Biomarkers retained

| Step | screening-v2026-12-27.2 | screening-v2026-12-28.1 |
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
| 12 · Men | 97 | 106 |
| 12 · Women | 95 | 106 |
| 12 · Either sex | 106 | 117 |
| 13 · Men | 90 | 96 |
| 13 · Women | 90 | 98 |
| 13 · Either sex | 102 | 110 |

These columns compare editions. Step 11 supplied the same 320 sex-specific records with the same participants. Each sex counts the waist-to-height ratio and relative fat mass as a single test.

The monthly test now allows a single peak in survival or a one-way relationship. It rules out a survival trough. We applied that restriction to the observed data and every shuffled search.

The winning month changed in 29 distinct searches. We estimated a smoothing spline with the same shape restriction for each estimable result. [Method and uncertainty](methods.md#estimating-the-shape)

We obtained two new independent readings of each of the 117 [recommendation comparisons](medical.md). [Agreement](agreement.md) · [Prior primary readings](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-27.2/research/judgments.jsonl) · [Prior repeats](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-27.2/research/repeat.jsonl)

## Changes in eligibility

The arrows run from the first edition in the table to the second. The p-value accounts for searching months. The q-value also accounts for testing other biomarkers. A dash at Step 13 means the test stopped at Step 12.

Even if the strongest observed statistic stays the same, fewer shuffled searches can exceed it when the allowed shapes change. Results close to the cutoff are sensitive to simulation error. Each curve links to the calculation.

### Men

| Biomarker | Months | Duration p | Adjusted q | Step 12 | Step 13 |
|---|---:|---:|---:|---|---|
| [Absolute basophil count](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/967/men) | 165 | 0.0464 → 0.0040 | 0.0714 → 0.0072 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/967/men) |
| [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/93/men) | 81 | 0.0384 → 0.0244 | 0.0614 → 0.0375 | Drop → Pass | [— → Opposed](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/93/men) |
| [Calculated LDL cholesterol (Martin–Hopkins)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/1229/men) | 81 | 0.0320 → 0.0140 | 0.0522 → 0.0233 | Drop → Pass | [— → Opposed](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/1229/men) |
| [Calculated LDL cholesterol (Sampson, NIH equation 2)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/1230/men) | 107 | 0.0532 → 0.0276 | 0.0796 → 0.0421 | Drop → Pass | [— → Opposed](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/1230/men) |
| [ECG PR interval (PQ interval)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/682/men) | 285 | 0.0392 → 0.0240 | 0.0621 → 0.0373 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/682/men) |
| [Resting heart rate variability over five minutes (RMSSD)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/6462/men) | 17 | 0.0384 → 0.0180 | 0.0614 → 0.0291 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/6462/men) |
| [Resting heart rate variability over five minutes (SDNN)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/13/men) | 16 | 0.0468 → 0.0180 | 0.0714 → 0.0291 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/13/men) |
| [Simple visual reaction time](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/165/men) | 285 | 0.0316 → 0.0020 | 0.0521 → 0.0038 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/165/men) |
| [Two-hour plasma glucose after a 75 g glucose load](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/966/men) | 154 | 0.0792 → 0.0240 | 0.1121 → 0.0373 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/966/men) |

### Women

| Biomarker | Months | Duration p | Adjusted q | Step 12 | Step 13 |
|---|---:|---:|---:|---|---|
| [Absolute monocyte count](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/973/women) | 201 | 0.0912 → 0.0284 | 0.1298 → 0.0431 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/973/women) |
| [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/93/women) | 156 | 0.0384 → 0.0128 | 0.0607 → 0.0213 | Drop → Pass | [— → Opposed](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/93/women) |
| [Calculated LDL cholesterol (Martin–Hopkins)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/1229/women) | 10 → 8 | 0.0516 → 0.0148 | 0.0762 → 0.0239 | Drop → Pass | [— → Opposed](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/1229/women) |
| [Calculated LDL cholesterol (Sampson, NIH equation 2)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/1230/women) | 156 | 0.1012 → 0.0300 | 0.1390 → 0.0451 | Drop → Pass | [— → Opposed](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/1230/women) |
| [Heart rate variability (low-frequency power)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/6466/women) | 30 | 0.0352 → 0.0236 | 0.0568 → 0.0366 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/6466/women) |
| [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/7234/women) | 6 → 1 | 0.0044 → 0.6724 | 0.0094 → 0.7482 | Pass → Drop | No direction found → — |
| [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/1064/women) | 6 → 1 | 0.0012 → 0.6688 | 0.0028 → 0.7482 | Pass → Drop | No direction found → — |
| [Serum triglycerides without a fasting requirement](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/1235/women) | 285 | 0.0584 → 0.0048 | 0.0847 → 0.0094 | Drop → Pass | [— → Supported in part](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/1235/women) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/136/women) | 25 → 38 | 0.0344 → 0.0104 | 0.0560 → 0.0183 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/136/women) |
| [Time for five rapid chair rises (5×STS)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/911/women) | 110 | 0.0396 → 0.0212 | 0.0613 → 0.0335 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/911/women) |
| [Total bilirubin](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/122/women) | 177 | 0.0540 → 0.0128 | 0.0790 → 0.0213 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/122/women) |
| [Total-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/1226/women) | 130 | 0.0408 → 0.0104 | 0.0620 → 0.0183 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/1226/women) |
| [Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/1454/women) | 10 | 0.0304 → 0.0260 | 0.05003 → 0.0399 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/1454/women) |
| [Triglyceride–glucose index × waist circumference (TyG-WC)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/7084/women) | 285 | 0.0392 → 0.0136 | 0.0613 → 0.0224 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/7084/women) |
| [Triglyceride–glucose index × waist-to-height ratio (TyG-WHtR)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/7085/women) | 201 | 0.0304 → 0.0128 | 0.05003 → 0.0213 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/7085/women) |
| [Urine specific gravity](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/142/women) | 7 → 8 | 0.0104 → 0.0729 | 0.0194 → 0.1020 | Pass → Drop | No direction found → — |
| [VLDL cholesterol estimated from fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#test/2719/women) | 285 | 0.0476 → 0.0236 | 0.0716 → 0.0366 | Drop → Pass | [— → No direction found](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.1/#review/2719/women) |
