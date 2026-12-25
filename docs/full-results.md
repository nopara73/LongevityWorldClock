# Performance at every measurement budget

> This page describes the [v2026-12-25.5 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-25.5). For the current screening through Step 13, see the [survival study](../research/README.md).

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

The five-fold column selected the budget. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

13,449 participants · 3,612 deaths · 63,619 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5846 | 0.582  (0.561, 0.603) | 45.1% | 7,387 | 7,387 | 1,806 | 26,439 | 0.602  (0.567, 0.635) |
| 2 | 2 | 0.6021 | 0.617  (0.597, 0.637) | 58.2% | 3,683 | 3,682 | 961 | 17,635 | 0.641  (0.599, 0.680) |
| 3 | 3 | 0.6092 | 0.627  (0.607, 0.647) | 45.0% | 3,604 | 3,603 | 933 | 16,620 | 0.666  (0.623, 0.707) |
| 4 | 4 | 0.6163 | 0.623  (0.602, 0.644) | 42.5% | 3,531 | 3,530 | 903 | 15,706 | 0.656  (0.610, 0.699) |
| 5 | 5 | 0.6251 | 0.629  (0.607, 0.651) | 39.2% | 3,476 | 3,475 | 888 | 15,081 | 0.663  (0.619, 0.704) |
| 6 | 6 | 0.6276 | 0.631  (0.608, 0.654) | 44.0% | 3,392 | 3,392 | 872 | 15,057 | 0.662  (0.611, 0.710) |
| 7 | 7 | 0.6399 | 0.639  (0.613, 0.663) | 39.8% | 3,346 | 3,346 | 851 | 14,442 | 0.672  (0.615, 0.724) |
| 8 | 8 | 0.6424 | 0.638  (0.614, 0.660) | 40.6% | 3,346 | 3,346 | 851 | 14,442 | 0.680  (0.634, 0.723) |
| 9 | 9 | 0.6424 | 0.640  (0.617, 0.661) | 44.5% | 3,346 | 3,345 | 851 | 14,442 | 0.687  (0.644, 0.727) |
| 10 | 10 | 0.6446 | 0.641  (0.618, 0.663) | 42.1% | 3,346 | 3,345 | 851 | 14,442 | 0.684  (0.640, 0.725) |
| 11 | 11 | 0.6443 | 0.644  (0.623, 0.665) | 43.2% | 2,441 | 2,440 | 460 | 4,087 | 0.696  (0.629, 0.756) |
| 12 | 12 | 0.6453 | 0.649  (0.627, 0.669) | 36.8% | 2,418 | 2,417 | 453 | 3,978 | 0.717  (0.647, 0.778) |
| 13 | 13 | 0.6482 | 0.648  (0.627, 0.668) | 38.9% | 2,418 | 2,416 | 453 | 3,978 | 0.724  (0.666, 0.776) |
| **14** | 14 | 0.6493 | 0.646  (0.624, 0.667) | 39.4% | 2,418 | 2,416 | 453 | 3,978 | 0.708  (0.647, 0.763) |
| 15 | 15 | 0.6494 | 0.645  (0.623, 0.667) | 38.6% | 2,418 | 2,416 | 453 | 3,978 | 0.700  (0.630, 0.761) |
| 16 | 16 | 0.6504 | 0.647  (0.626, 0.669) | 42.0% | 2,418 | 2,416 | 453 | 3,978 | 0.701  (0.632, 0.762) |
| 17 | 17 | 0.6529 | 0.647  (0.624, 0.670) | 37.9% | 2,400 | 2,398 | 452 | 3,954 | 0.706  (0.630, 0.772) |
| 18 | 18 | 0.6532 | 0.651  (0.630, 0.672) | 38.6% | 1,885 | 1,883 | 419 | 3,756 | 0.723  (0.660, 0.778) |
| 19 | 19 | 0.6538 | 0.652  (0.630, 0.672) | 41.5% | 1,885 | 1,883 | 419 | 3,756 | 0.720  (0.658, 0.775) |
| 20 | 20 | 0.6540 | 0.650  (0.629, 0.671) | 44.5% | 875 | 873 | 324 | 3,158 | 0.719  (0.637, 0.789) |
| 21 | 21 | 0.6537 | 0.650  (0.629, 0.671) | 45.5% | 875 | 873 | 324 | 3,158 | 0.719  (0.641, 0.786) |
| 22 | 22 | 0.6546 | 0.653  (0.632, 0.674) | 45.5% | 875 | 873 | 324 | 3,158 | 0.734  (0.658, 0.799) |
| 23 | 23 | 0.6538 | 0.654  (0.633, 0.674) | 45.4% | 875 | 873 | 324 | 3,158 | 0.736  (0.660, 0.800) |
| 24 | 24 | 0.6539 | 0.655  (0.633, 0.676) | 48.1% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6536 | 0.652  (0.631, 0.673) | 47.9% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6558 | 0.653  (0.632, 0.674) | 47.4% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6557 | 0.654  (0.633, 0.675) | 48.2% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6554 | 0.653  (0.632, 0.673) | 48.9% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6553 | 0.653  (0.632, 0.673) | 49.0% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6547 | 0.653  (0.632, 0.673) | 49.6% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6549 | 0.652  (0.632, 0.673) | 48.8% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6559 | 0.653  (0.632, 0.673) | 49.4% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6567 | 0.652  (0.632, 0.673) | 50.4% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6564 | 0.652  (0.631, 0.672) | 52.9% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6567 | 0.652  (0.631, 0.672) | 53.3% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | rdw |
| 2 | fev1, rdw |
| 3 | arm, fev1, rdw |
| 4 | arm, fev1, pulse, rdw |
| 5 | albumin, arm, fev1, pulse, rdw |
| 6 | albumin, pef, pulse, rdw, urine_albumin, urine_creatinine |
| 7 | albumin, arm, pef, pulse, rdw, urine_albumin, urine_creatinine |
| 8 | albumin, alp, arm, pef, pulse, rdw, urine_albumin, urine_creatinine |
| 9 | albumin, alp, arm, fev1, pef, pulse, rdw, urine_albumin, urine_creatinine |
| 10 | albumin, alp, arm, fev1, hct, pef, pulse, rdw, urine_albumin, urine_creatinine |
| 11 | albumin, alp, arm, fev1, ggt, hct, pef, pulse, rdw, urine_albumin, urine_creatinine |
| 12 | albumin, arm, ggt, hct, height, mass, pef, pulse, rdw, urine_albumin, urine_creatinine, waist |
| 13 | albumin, arm, fev1, ggt, hct, height, mass, pef, pulse, rdw, urine_albumin, urine_creatinine, waist |
| **14** | albumin, alp, arm, fev1, ggt, hct, height, mass, pef, pulse, rdw, urine_albumin, urine_creatinine, waist |
| 15 | albumin, alp, arm, creatinine, fev1, ggt, hct, height, mass, pef, pulse, rdw, urine_albumin, urine_creatinine, waist |
| 16 | albumin, alp, arm, creatinine, fev1, fvc, ggt, hct, height, mass, pef, pulse, rdw, urine_albumin, urine_creatinine, waist |
| 17 | a1c, albumin, alp, arm, creatinine, fev1, ggt, hct, height, mass, pef, pulse, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 18 | a1c, albumin, alp, arm, creatinine, crp, fev1, ggt, hct, height, mass, pef, pulse, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 19 | a1c, albumin, alp, arm, creatinine, crp, fev1, fvc, ggt, hct, height, mass, pef, pulse, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 20 | a1c, albumin, alp, arm, creatinine, crp, fev1, fvc, ggt, hct, height, hip, mass, pef, pulse, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 21 | a1c, albumin, alp, arm, creatinine, crp, fev1, fev6, fvc, ggt, hct, height, hip, mass, pef, pulse, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 22 | a1c, albumin, alp, arm, creatinine, crp, fev1, fev6, fvc, ggt, hct, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 23 | a1c, albumin, alp, arm, ast, creatinine, crp, fev1, fev6, fvc, ggt, hct, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 24 | a1c, albumin, alp, arm, ast, creatinine, crp, fev1, fev6, fvc, ggt, grip, hct, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 25 | a1c, albumin, alp, arm, ast, creatinine, crp, fev1, fev6, folate, fvc, ggt, grip, hct, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 26 | a1c, albumin, alp, arm, ast, creatinine, crp, fev1, fev6, folate, fvc, ggt, grip, hct, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 27 | a1c, albumin, alp, arm, ast, creatinine, crp, fev1, fev6, folate, fvc, ggt, grip, hct, hcy, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 28 | a1c, albumin, alp, arm, ast, creatinine, crp, fef, fev1, fev6, folate, fvc, ggt, grip, hct, hcy, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 29 | a1c, albumin, alp, arm, ast, creatinine, crp, fef, fev1, fev6, folate, fvc, ggt, grip, hct, hcy, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, waist |
| 30 | a1c, albumin, alp, arm, ast, creatinine, crp, fef, fev1, fev6, folate, fpg, fvc, ggt, grip, hct, hcy, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, waist |
| 31 | a1c, albumin, alp, arm, ast, creatinine, crp, dbp, fef, fev1, fev6, folate, fvc, ggt, grip, hct, hcy, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, thigh, triceps, urine_albumin, urine_creatinine, vitd, waist |
| 32 | a1c, albumin, alp, arm, ast, creatinine, crp, dbp, fef, fev1, fev6, folate, fpg, fvc, ggt, grip, hct, hcy, height, hip, lymphocytes, mass, pef, pulse, rdw, sbp, thigh, triceps, urine_albumin, urine_creatinine, vitd, waist |
| 33 | a1c, albumin, alp, arm, ast, creatinine, crp, dbp, fef, fev1, fev6, folate, fpg, fvc, ggt, grip, hct, hcy, height, hip, lymphocytes, mass, other_grip, pef, pulse, rdw, sbp, thigh, triceps, urine_albumin, urine_creatinine, vitd, waist |
| 34 | a1c, albumin, alp, arm, ast, creatinine, crp, dbp, fef, fev1, fev6, folate, fpg, fvc, ggt, grip, hct, hcy, height, hip, lymphocytes, mass, other_grip, pef, pulse, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, vitd, waist |
| 35 | a1c, albumin, alp, arm, ast, creatinine, crp, dbp, fef, fev1, fev6, folate, fpg, fvc, ggt, grip, hct, hcy, hdl, height, hip, lymphocytes, mass, other_grip, pef, pulse, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, vitd, waist |

</details>

## Women

14,013 participants · 2,701 deaths · 60,264 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5503 | 0.546  (0.524, 0.568) | 9.2% | 12,718 | 12,717 | 2,472 | 56,482 | 0.544  (0.521, 0.566) |
| 2 | 2 | 0.5867 | 0.584  (0.560, 0.606) | 39.8% | 4,053 | 4,053 | 867 | 16,778 | 0.598  (0.555, 0.640) |
| 3 | 3 | 0.6005 | 0.591  (0.570, 0.612) | 40.7% | 3,833 | 3,833 | 813 | 14,872 | 0.610  (0.572, 0.647) |
| 4 | 4 | 0.6069 | 0.596  (0.575, 0.617) | 34.1% | 3,812 | 3,812 | 802 | 14,489 | 0.615  (0.575, 0.654) |
| 5 | 5 | 0.6100 | 0.602  (0.581, 0.623) | 31.3% | 3,812 | 3,812 | 802 | 14,489 | 0.616  (0.581, 0.650) |
| 6 | 6 | 0.6128 | 0.608  (0.587, 0.629) | 34.6% | 2,915 | 2,915 | 456 | 4,672 | 0.632  (0.553, 0.704) |
| 7 | 7 | 0.6173 | 0.608  (0.588, 0.627) | 32.4% | 2,829 | 2,829 | 446 | 4,484 | 0.630  (0.559, 0.697) |
| 8 | 8 | 0.6184 | 0.606  (0.584, 0.627) | 32.6% | 2,754 | 2,754 | 442 | 4,418 | 0.628  (0.548, 0.701) |
| 9 | 9 | 0.6223 | 0.605  (0.583, 0.627) | 32.5% | 2,754 | 2,754 | 442 | 4,418 | 0.619  (0.539, 0.693) |
| 10 | 10 | 0.6230 | 0.607  (0.584, 0.629) | 31.9% | 2,743 | 2,742 | 437 | 4,313 | 0.615  (0.531, 0.692) |
| 11 | 11 | 0.6282 | 0.610  (0.586, 0.633) | 32.9% | 2,743 | 2,742 | 437 | 4,313 | 0.618  (0.533, 0.697) |
| 12 | 12 | 0.6310 | 0.609  (0.585, 0.632) | 34.2% | 2,224 | 2,223 | 412 | 4,140 | 0.617  (0.528, 0.698) |
| 13 | 13 | 0.6294 | 0.611  (0.587, 0.634) | 34.8% | 2,222 | 2,221 | 412 | 4,139 | 0.630  (0.545, 0.708) |
| 14 | 14 | 0.6305 | 0.615  (0.591, 0.638) | 37.3% | 2,222 | 2,221 | 412 | 4,139 | 0.645  (0.563, 0.720) |
| 15 | 15 | 0.6360 | 0.611  (0.588, 0.633) | 33.7% | 2,714 | 2,713 | 429 | 4,194 | 0.625  (0.544, 0.700) |
| 16 | 16 | 0.6322 | 0.611  (0.588, 0.633) | 34.5% | 2,199 | 2,198 | 405 | 4,030 | 0.618  (0.533, 0.697) |
| **17** | 17 | 0.6376 | 0.613  (0.590, 0.635) | 37.1% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6383 | 0.615  (0.592, 0.637) | 37.3% | 0 | 0 | 0 | 0 | — |
| 19 | 19 | 0.6401 | 0.617  (0.593, 0.639) | 38.9% | 0 | 0 | 0 | 0 | — |
| 20 | 20 | 0.6429 | 0.616  (0.593, 0.638) | 39.3% | 0 | 0 | 0 | 0 | — |
| 21 | 21 | 0.6427 | 0.617  (0.593, 0.639) | 38.4% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6419 | 0.616  (0.593, 0.638) | 40.0% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6424 | 0.616  (0.593, 0.639) | 40.0% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6409 | 0.616  (0.593, 0.639) | 40.2% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6433 | 0.616  (0.593, 0.638) | 41.3% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6440 | 0.616  (0.593, 0.639) | 41.4% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6439 | 0.616  (0.593, 0.638) | 42.2% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6432 | 0.616  (0.594, 0.639) | 43.1% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6436 | 0.618  (0.595, 0.640) | 44.1% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6448 | 0.617  (0.594, 0.639) | 47.4% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6446 | 0.617  (0.595, 0.639) | 48.2% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6447 | 0.617  (0.594, 0.639) | 49.1% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6442 | 0.618  (0.595, 0.640) | 49.4% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6444 | 0.617  (0.595, 0.640) | 49.9% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6441 | 0.619  (0.596, 0.641) | 49.4% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6438 | 0.619  (0.596, 0.641) | 49.3% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | arm |
| 2 | arm, fev1 |
| 3 | arm, fev1, glucose |
| 4 | arm, fev1, glucose, hb |
| 5 | albumin, arm, fev1, glucose, hb |
| 6 | albumin, arm, fev1, ggt, glucose, hb |
| 7 | albumin, arm, fev1, ggt, glucose, hb, sbp |
| 8 | albumin, arm, ggt, glucose, hb, pef, sbp, urate |
| 9 | albumin, arm, ggt, glucose, hb, pef, pulse, sbp, urate |
| 10 | albumin, arm, ggt, glucose, hb, hdl, pef, pulse, sbp, urate |
| 11 | albumin, arm, ggt, glucose, hb, hdl, pef, pulse, rdw, sbp, urate |
| 12 | albumin, arm, crp, ggt, glucose, hb, hdl, pef, pulse, rdw, sbp, urate |
| 13 | albumin, arm, crp, ggt, glucose, hb, hdl, lymphocytes, pef, pulse, rdw, sbp, urate |
| 14 | albumin, arm, crp, fev1, ggt, glucose, hb, hdl, lymphocytes, pef, pulse, rdw, sbp, urate |
| 15 | albumin, arm, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, waist |
| 16 | albumin, arm, crp, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, waist |
| **17** | albumin, arm, crp, esr, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, waist |
| 18 | albumin, arm, crp, esr, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, urine_albumin, waist |
| 19 | albumin, arm, crp, esr, fef, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, urine_albumin, waist |
| 20 | albumin, arm, crp, esr, fef, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, urine_albumin, vitd, waist |
| 21 | albumin, arm, crp, dbp, esr, fef, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, urine_albumin, vitd, waist |
| 22 | albumin, arm, calf, crp, dbp, esr, fef, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, urine_albumin, vitd, waist |
| 23 | albumin, arm, calf, crp, dbp, esr, fef, folate, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, urine_albumin, vitd, waist |
| 24 | albumin, alp, arm, calf, crp, dbp, esr, fef, folate, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, urine_albumin, vitd, waist |
| 25 | albumin, alp, arm, calf, crp, dbp, esr, fef, folate, fpg, ggt, glucose, hb, hdl, height, lymphocytes, mass, pef, pulse, rdw, sbp, urate, urine_albumin, vitd, waist |
| 26 | albumin, alp, arm, calf, crp, dbp, esr, fef, folate, fpg, ggt, glucose, hb, hdl, height, ldh, lymphocytes, mass, pef, pulse, rdw, sbp, urate, urine_albumin, vitd, waist |
| 27 | albumin, alp, arm, calf, crp, dbp, esr, fef, folate, fpg, ggt, glucose, hb, hdl, height, ldh, lymphocytes, mass, pef, pulse, rdw, sbp, thigh, urate, urine_albumin, vitd, waist |
| 28 | albumin, alp, arm, calf, crp, dbp, esr, fef, fev1, folate, fpg, ggt, glucose, hb, hdl, height, ldh, lymphocytes, mass, pef, pulse, rdw, sbp, thigh, urate, urine_albumin, vitd, waist |
| 29 | albumin, alp, arm, calf, crp, dbp, esr, fef, fev1, folate, fpg, ggt, glucose, hb, hcy, hdl, height, ldh, lymphocytes, mass, pef, pulse, rdw, sbp, thigh, urate, urine_albumin, vitd, waist |
| 30 | albumin, alp, arm, calf, crp, dbp, esr, fef, fev1, folate, fpg, ggt, glucose, hb, hcy, hdl, height, ldh, lymphocytes, mass, pef, pulse, rdw, sbp, tg, thigh, urate, urine_albumin, vitd, waist |
| 31 | albumin, alp, arm, calf, crp, dbp, esr, fef, fev1, folate, fpg, ggt, glucose, hb, hcy, hdl, height, hip, ldh, lymphocytes, mass, pef, pulse, rdw, sbp, tg, thigh, urate, urine_albumin, vitd, waist |
| 32 | albumin, alp, arm, calf, crp, dbp, esr, fef, fev1, folate, fpg, ggt, glucose, hb, hcy, hdl, height, hip, ldh, lymphocytes, mass, ogtt, pef, pulse, rdw, sbp, tg, thigh, urate, urine_albumin, vitd, waist |
| 33 | albumin, alp, arm, calf, crp, dbp, esr, fef, fev1, folate, fpg, ggt, glucose, hb, hcy, hdl, height, hip, ldh, lymphocytes, mass, monocytes, ogtt, pef, pulse, rdw, sbp, tg, thigh, urate, urine_albumin, vitd, waist |
| 34 | albumin, alp, arm, calf, crp, dbp, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hcy, hdl, height, hip, ldh, lymphocytes, mass, monocytes, ogtt, pef, pulse, rdw, sbp, tg, thigh, urate, urine_albumin, vitd, waist |
| 35 | albumin, alp, arm, calf, crp, dbp, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hcy, hdl, height, hip, ldh, lymphocytes, mass, monocytes, ogtt, pef, pulse, rdw, sbp, tc, tg, thigh, urate, urine_albumin, vitd, waist |
| 36 | albumin, alp, arm, calf, crp, dbp, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hcy, hdl, height, hip, ldh, lymphocytes, mass, monocytes, ogtt, pef, pulse, rdw, sbp, serum_tg, tc, tg, thigh, urate, urine_albumin, vitd, waist |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
