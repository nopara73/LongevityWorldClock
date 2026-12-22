# Performance at every measurement budget

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

The five-fold column selected the budget. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

11,565 participants · 3,206 deaths · 61,065 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5932 | 0.595  (0.571, 0.618) | 36.3% | 7,365 | 7,365 | 1,799 | 26,422 | 0.602  (0.567, 0.635) |
| 2 | 2 | 0.6105 | 0.621  (0.599, 0.643) | 51.5% | 3,680 | 3,679 | 961 | 17,633 | 0.640  (0.598, 0.679) |
| 3 | 3 | 0.6111 | 0.622  (0.598, 0.646) | 39.7% | 3,616 | 3,615 | 944 | 16,874 | 0.646  (0.605, 0.686) |
| 4 | 4 | 0.6143 | 0.632  (0.608, 0.655) | 45.9% | 3,635 | 3,634 | 942 | 16,982 | 0.656  (0.607, 0.701) |
| 5 | 5 | 0.6291 | 0.641  (0.614, 0.667) | 38.2% | 3,474 | 3,474 | 903 | 16,062 | 0.676  (0.619, 0.729) |
| 6 | 6 | 0.6294 | 0.642  (0.616, 0.666) | 43.9% | 3,474 | 3,473 | 903 | 16,062 | 0.676  (0.623, 0.724) |
| **7** | 7 | 0.6344 | 0.649  (0.624, 0.673) | 44.0% | 2,931 | 2,930 | 867 | 15,824 | 0.688  (0.642, 0.730) |
| 8 | 8 | 0.6311 | 0.642  (0.617, 0.667) | 44.4% | 1,819 | 1,818 | 732 | 13,893 | 0.678  (0.619, 0.731) |
| 9 | 9 | 0.6333 | 0.649  (0.626, 0.672) | 44.4% | 1,817 | 1,816 | 732 | 13,882 | 0.693  (0.648, 0.735) |
| 10 | 10 | 0.6290 | 0.650  (0.627, 0.672) | 49.0% | 1,817 | 1,815 | 732 | 13,882 | 0.691  (0.643, 0.735) |
| 11 | 11 | 0.6285 | 0.656  (0.634, 0.678) | 41.6% | 1,797 | 1,796 | 724 | 13,560 | 0.705  (0.665, 0.742) |
| 12 | 12 | 0.6309 | 0.657  (0.634, 0.680) | 35.4% | 2,731 | 2,730 | 789 | 13,381 | 0.714  (0.667, 0.757) |
| 13 | 13 | 0.6360 | 0.657  (0.635, 0.679) | 37.8% | 1,736 | 1,735 | 687 | 12,507 | 0.714  (0.667, 0.757) |
| 14 | 14 | 0.6381 | 0.656  (0.633, 0.678) | 42.4% | 1,736 | 1,734 | 687 | 12,507 | 0.712  (0.666, 0.753) |
| 15 | 15 | 0.6392 | 0.654  (0.632, 0.676) | 38.2% | 2,701 | 2,697 | 778 | 13,011 | 0.711  (0.668, 0.750) |
| 16 | 16 | 0.6387 | 0.656  (0.633, 0.677) | 41.2% | 0 | 0 | 0 | 0 | — |
| 17 | 17 | 0.6395 | 0.655  (0.633, 0.677) | 43.7% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6386 | 0.655  (0.632, 0.678) | 44.9% | 0 | 0 | 0 | 0 | — |
| 19 | 19 | 0.6369 | 0.657  (0.635, 0.679) | 48.6% | 0 | 0 | 0 | 0 | — |
| 20 | 20 | 0.6383 | 0.656  (0.632, 0.678) | 50.2% | 0 | 0 | 0 | 0 | — |
| 21 | 21 | 0.6387 | 0.654  (0.631, 0.677) | 51.5% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6381 | 0.655  (0.633, 0.677) | 53.9% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6398 | 0.655  (0.632, 0.678) | 54.5% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6405 | 0.655  (0.632, 0.678) | 54.8% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6402 | 0.655  (0.631, 0.677) | 55.2% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6401 | 0.655  (0.631, 0.677) | 56.2% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6398 | 0.654  (0.631, 0.677) | 57.2% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6401 | 0.653  (0.629, 0.676) | 57.7% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6395 | 0.654  (0.631, 0.676) | 58.4% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6399 | 0.655  (0.632, 0.677) | 57.7% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6402 | 0.655  (0.632, 0.677) | 58.6% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6399 | 0.655  (0.632, 0.677) | 58.8% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6401 | 0.655  (0.632, 0.677) | 59.2% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6407 | 0.655  (0.632, 0.677) | 59.3% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6406 | 0.655  (0.632, 0.677) | 59.6% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6404 | 0.655  (0.632, 0.677) | 60.0% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | rdw |
| 2 | fev1, rdw |
| 3 | albumin, fev1, rdw |
| 4 | fev1, rdw, urine_albumin, urine_creatinine |
| 5 | albumin, pef, rdw, urine_albumin, urine_creatinine |
| 6 | albumin, fev1, pef, rdw, urine_albumin, urine_creatinine |
| **7** | albumin, crp, fev1, pef, rdw, urine_albumin, urine_creatinine |
| 8 | albumin, fev1, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 9 | albumin, crp, fev1, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 10 | albumin, crp, fev1, fvc, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 11 | albumin, arm, crp, fev1, pef, rdw, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 12 | a1c, albumin, arm, crp, fev1, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 13 | a1c, albumin, arm, crp, fev1, pef, rdw, sbp, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 14 | a1c, albumin, arm, crp, fev1, fvc, pef, rdw, sbp, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 15 | a1c, albumin, arm, crp, fev1, fvc, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 16 | a1c, albumin, arm, crp, esr, fev1, fvc, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 17 | a1c, albumin, arm, crp, cystatin, esr, fev1, fvc, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 18 | a1c, albumin, arm, crp, cystatin, esr, fev1, fev6, fvc, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 19 | a1c, albumin, arm, crp, cystatin, esr, fev1, fev6, fvc, grip, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 20 | a1c, albumin, arm, crp, cystatin, esr, fev1, fev6, fibrinogen, fvc, grip, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 21 | a1c, albumin, arm, crp, cystatin, esr, fev1, fev6, fibrinogen, fpg, fvc, height, mass, pef, rdw, sbp, tg, triceps, urine_albumin, urine_creatinine, waist |
| 22 | a1c, albumin, arm, crp, cystatin, esr, fev1, fev6, fibrinogen, fpg, fvc, grip, height, mass, pef, rdw, sbp, tg, triceps, urine_albumin, urine_creatinine, waist |
| 23 | a1c, albumin, arm, crp, cystatin, esr, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, mass, pef, rdw, sbp, tg, triceps, urine_albumin, urine_creatinine, waist |
| 24 | a1c, albumin, arm, crp, cystatin, esr, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, mass, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 25 | a1c, albumin, arm, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, mass, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 26 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, mass, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 27 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 28 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 29 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, grip, hcy, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 30 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 31 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hear1000, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 32 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 33 | a1c, ac_initial, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 34 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hear1000, hear2000, hear4000, hear500, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 35 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 36 | a1c, ac_initial, albumin, arm, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |

</details>

## Women

13,467 participants · 2,612 deaths · 59,380 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5669 | 0.566  (0.544, 0.587) | 40.4% | 8,033 | 8,032 | 1,523 | 23,624 | 0.576  (0.544, 0.607) |
| 2 | 2 | 0.5860 | 0.592  (0.571, 0.613) | 54.8% | 3,910 | 3,910 | 842 | 15,934 | 0.629  (0.593, 0.664) |
| 3 | 3 | 0.5878 | 0.586  (0.567, 0.605) | 52.5% | 1,779 | 1,778 | 383 | 3,351 | 0.630  (0.558, 0.696) |
| 4 | 4 | 0.5910 | 0.591  (0.571, 0.611) | 36.0% | 3,768 | 3,768 | 812 | 14,810 | 0.614  (0.570, 0.655) |
| 5 | 5 | 0.5897 | 0.593  (0.571, 0.614) | 38.1% | 3,163 | 3,163 | 781 | 14,530 | 0.612  (0.565, 0.658) |
| 6 | 6 | 0.5956 | 0.598  (0.576, 0.620) | 38.6% | 3,142 | 3,141 | 770 | 14,146 | 0.622  (0.572, 0.669) |
| 7 | 7 | 0.6005 | 0.601  (0.581, 0.622) | 40.2% | 1,978 | 1,977 | 668 | 12,519 | 0.621  (0.578, 0.663) |
| 8 | 8 | 0.6024 | 0.602  (0.578, 0.625) | 38.7% | 3,107 | 3,105 | 749 | 13,511 | 0.626  (0.569, 0.679) |
| 9 | 9 | 0.6063 | 0.604  (0.581, 0.626) | 40.1% | 1,953 | 1,951 | 652 | 12,071 | 0.626  (0.572, 0.677) |
| 10 | 10 | 0.6118 | 0.604  (0.582, 0.625) | 40.9% | 1,951 | 1,949 | 651 | 12,029 | 0.627  (0.573, 0.678) |
| 11 | 11 | 0.6193 | 0.605  (0.584, 0.626) | 43.8% | 1,951 | 1,949 | 651 | 12,029 | 0.628  (0.577, 0.677) |
| **12** | 12 | 0.6249 | 0.606  (0.585, 0.627) | 47.7% | 0 | 0 | 0 | 0 | — |
| 13 | 13 | 0.6235 | 0.608  (0.587, 0.629) | 51.1% | 0 | 0 | 0 | 0 | — |
| 14 | 14 | 0.6253 | 0.608  (0.587, 0.629) | 57.7% | 0 | 0 | 0 | 0 | — |
| 15 | 15 | 0.6267 | 0.609  (0.586, 0.631) | 58.5% | 0 | 0 | 0 | 0 | — |
| 16 | 16 | 0.6262 | 0.609  (0.588, 0.630) | 55.2% | 0 | 0 | 0 | 0 | — |
| 17 | 17 | 0.6270 | 0.611  (0.590, 0.632) | 54.6% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6281 | 0.612  (0.591, 0.633) | 55.9% | 0 | 0 | 0 | 0 | — |
| 19 | 19 | 0.6287 | 0.612  (0.590, 0.633) | 56.2% | 0 | 0 | 0 | 0 | — |
| 20 | 20 | 0.6276 | 0.612  (0.591, 0.633) | 56.7% | 0 | 0 | 0 | 0 | — |
| 21 | 21 | 0.6285 | 0.613  (0.592, 0.633) | 58.1% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6297 | 0.614  (0.592, 0.635) | 59.1% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6288 | 0.614  (0.593, 0.634) | 59.4% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6290 | 0.614  (0.592, 0.635) | 60.9% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6289 | 0.614  (0.592, 0.635) | 61.6% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6281 | 0.614  (0.593, 0.635) | 60.8% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6290 | 0.613  (0.592, 0.634) | 61.2% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6290 | 0.614  (0.593, 0.635) | 62.1% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6290 | 0.614  (0.593, 0.634) | 62.4% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6287 | 0.614  (0.593, 0.635) | 62.9% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6288 | 0.614  (0.593, 0.635) | 63.2% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6288 | 0.615  (0.593, 0.635) | 63.8% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6288 | 0.614  (0.593, 0.635) | 64.2% | 0 | 0 | 0 | 0 | — |
| 34 | 33 | 0.6288 | 0.614  (0.593, 0.635) | 64.2% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6287 | 0.614  (0.593, 0.635) | 64.4% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6288 | 0.614  (0.593, 0.635) | 64.8% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | glucose |
| 2 | fev1, glucose |
| 3 | albumin, fev1, fpg |
| 4 | albumin, fev1, glucose, sbp |
| 5 | albumin, crp, glucose, pef, sbp |
| 6 | albumin, crp, glucose, pef, rdw, sbp |
| 7 | albumin, glucose, pef, rdw, sbp, thigh, waist |
| 8 | albumin, crp, glucose, pef, rdw, sbp, urine_albumin, urine_creatinine |
| 9 | albumin, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 10 | albumin, crp, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 11 | albumin, crp, fev1, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| **12** | albumin, crp, esr, fev1, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 13 | albumin, crp, esr, fev1, fvc, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 14 | albumin, crp, esr, fev1, fpg, fvc, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 15 | albumin, crp, esr, fev1, fpg, fvc, hcy, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 16 | albumin, crp, esr, fev1, fpg, fvc, hcy, height, mass, pef, rdw, sbp, tg, urine_albumin, urine_creatinine, waist |
| 17 | albumin, crp, esr, fev1, fpg, fvc, glucose, hcy, height, mass, pef, rdw, sbp, tg, urine_albumin, urine_creatinine, waist |
| 18 | albumin, crp, esr, fev1, fibrinogen, fpg, fvc, glucose, hcy, height, mass, pef, rdw, sbp, tg, urine_albumin, urine_creatinine, waist |
| 19 | albumin, crp, esr, fev1, fibrinogen, fpg, fvc, glucose, hcy, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 20 | albumin, crp, esr, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 21 | albumin, crp, esr, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 22 | albumin, crp, cystatin, esr, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 23 | albumin, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 24 | albumin, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 25 | albumin, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 26 | a1c, albumin, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 27 | a1c, albumin, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 28 | a1c, albumin, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 29 | a1c, albumin, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, insulin, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 30 | a1c, albumin, apob, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, insulin, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 31 | a1c, ac_initial, albumin, apob, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, insulin, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 32 | a1c, ac_initial, albumin, apob, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, hear1000, height, hip, insulin, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 33 | a1c, ac_initial, albumin, apob, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, insulin, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 34 | a1c, ac_initial, albumin, apob, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, insulin, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 35 | a1c, ac_initial, albumin, apob, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, insulin, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 36 | a1c, ac_initial, albumin, apob, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, insulin, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
