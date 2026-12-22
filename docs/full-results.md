# Performance at every measurement budget

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

The five-fold column selected the budget. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

11,556 participants · 3,203 deaths · 61,045 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5949 | 0.593  (0.569, 0.616) | 36.3% | 7,365 | 7,365 | 1,799 | 26,422 | 0.602  (0.567, 0.635) |
| 2 | 2 | 0.6116 | 0.621  (0.599, 0.643) | 51.5% | 3,680 | 3,679 | 961 | 17,633 | 0.641  (0.600, 0.680) |
| 3 | 3 | 0.6077 | 0.621  (0.598, 0.644) | 39.6% | 3,616 | 3,615 | 944 | 16,874 | 0.647  (0.606, 0.686) |
| 4 | 4 | 0.6206 | 0.629  (0.606, 0.652) | 45.8% | 3,635 | 3,634 | 942 | 16,982 | 0.652  (0.602, 0.698) |
| 5 | 5 | 0.6306 | 0.639  (0.613, 0.664) | 38.4% | 3,572 | 3,571 | 926 | 16,270 | 0.677  (0.627, 0.723) |
| **6** | 6 | 0.6328 | 0.642  (0.618, 0.667) | 43.8% | 3,474 | 3,473 | 903 | 16,062 | 0.680  (0.632, 0.724) |
| 7 | 7 | 0.6325 | 0.648  (0.623, 0.672) | 44.0% | 2,931 | 2,930 | 867 | 15,824 | 0.689  (0.644, 0.731) |
| 8 | 8 | 0.6340 | 0.651  (0.626, 0.675) | 48.5% | 1,776 | 1,774 | 711 | 13,335 | 0.693  (0.641, 0.741) |
| 9 | 9 | 0.6352 | 0.653  (0.627, 0.678) | 46.1% | 1,766 | 1,764 | 706 | 13,222 | 0.699  (0.644, 0.749) |
| 10 | 10 | 0.6345 | 0.653  (0.627, 0.677) | 42.3% | 1,750 | 1,748 | 693 | 12,824 | 0.701  (0.646, 0.751) |
| 11 | 11 | 0.6327 | 0.653  (0.629, 0.675) | 46.0% | 1,722 | 1,720 | 679 | 12,339 | 0.707  (0.662, 0.748) |
| 12 | 12 | 0.6343 | 0.657  (0.633, 0.680) | 40.0% | 1,706 | 1,704 | 671 | 12,060 | 0.714  (0.665, 0.759) |
| 13 | 13 | 0.6343 | 0.656  (0.634, 0.678) | 43.6% | 1,702 | 1,700 | 671 | 12,040 | 0.712  (0.669, 0.751) |
| 14 | 14 | 0.6395 | 0.658  (0.635, 0.680) | 40.9% | 1,688 | 1,686 | 660 | 11,718 | 0.717  (0.675, 0.755) |
| 15 | 15 | 0.6388 | 0.655  (0.632, 0.678) | 36.7% | 1,670 | 1,667 | 657 | 11,608 | 0.714  (0.665, 0.758) |
| 16 | 16 | 0.6380 | 0.655  (0.631, 0.677) | 42.2% | 0 | 0 | 0 | 0 | — |
| 17 | 17 | 0.6401 | 0.655  (0.632, 0.678) | 44.8% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6403 | 0.657  (0.633, 0.679) | 47.0% | 0 | 0 | 0 | 0 | — |
| 19 | 19 | 0.6406 | 0.656  (0.632, 0.679) | 48.9% | 0 | 0 | 0 | 0 | — |
| 20 | 20 | 0.6387 | 0.656  (0.632, 0.679) | 50.6% | 0 | 0 | 0 | 0 | — |
| 21 | 21 | 0.6399 | 0.655  (0.632, 0.678) | 51.1% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6411 | 0.656  (0.632, 0.679) | 54.4% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6388 | 0.655  (0.632, 0.679) | 55.6% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6398 | 0.655  (0.631, 0.679) | 56.2% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6394 | 0.655  (0.631, 0.678) | 56.4% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6392 | 0.655  (0.631, 0.678) | 57.4% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6398 | 0.655  (0.631, 0.678) | 57.9% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6396 | 0.654  (0.630, 0.677) | 58.6% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6398 | 0.654  (0.630, 0.677) | 59.1% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6401 | 0.654  (0.630, 0.678) | 59.8% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6392 | 0.654  (0.630, 0.677) | 60.0% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6393 | 0.653  (0.629, 0.677) | 59.3% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | rdw |
| 2 | fev1, rdw |
| 3 | albumin, fev1, rdw |
| 4 | fev1, rdw, urine_albumin, urine_creatinine |
| 5 | albumin, fev1, rdw, urine_albumin, urine_creatinine |
| **6** | albumin, fev1, pef, rdw, urine_albumin, urine_creatinine |
| 7 | albumin, crp, fev1, pef, rdw, urine_albumin, urine_creatinine |
| 8 | albumin, crp, fev1, pef, phase, rdw, urine_albumin, urine_creatinine |
| 9 | a1c, albumin, crp, fev1, pef, phase, rdw, urine_albumin, urine_creatinine |
| 10 | a1c, albumin, crp, fev1, pef, phase, rdw, sbp, urine_albumin, urine_creatinine |
| 11 | a1c, albumin, crp, fev1, pef, phase, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 12 | a1c, albumin, arm, crp, fev1, pef, phase, rdw, sbp, triceps, urine_albumin, urine_creatinine |
| 13 | a1c, albumin, arm, crp, fev1, pef, phase, rdw, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 14 | a1c, albumin, arm, crp, fev1, pef, phase, rdw, sbp, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 15 | a1c, albumin, arm, crp, fev1, height, mass, pef, phase, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 16 | a1c, albumin, arm, crp, fev1, grip, height, mass, pef, phase, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 17 | a1c, albumin, arm, crp, esr, fev1, grip, height, mass, pef, phase, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 18 | a1c, albumin, arm, crp, esr, fev1, grip, height, mass, pef, phase, rdw, sbp, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 19 | a1c, albumin, arm, crp, cystatin, esr, fev1, grip, height, mass, pef, phase, rdw, sbp, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 20 | a1c, albumin, arm, crp, cystatin, esr, fev1, fibrinogen, grip, height, mass, pef, phase, rdw, sbp, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 21 | a1c, albumin, arm, crp, cystatin, esr, fev1, fibrinogen, grip, height, mass, pef, phase, rdw, sbp, thigh, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 22 | a1c, albumin, arm, crp, cystatin, esr, fev1, fibrinogen, fpg, grip, height, mass, pef, phase, rdw, sbp, tg, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 23 | a1c, albumin, arm, crp, cystatin, esr, fev1, fibrinogen, fpg, grip, height, mass, other_grip, pef, phase, rdw, sbp, tg, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 24 | a1c, albumin, arm, crp, cystatin, esr, fev1, fibrinogen, fpg, grip, hcy, height, mass, other_grip, pef, phase, rdw, sbp, tg, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 25 | a1c, albumin, arm, crp, cystatin, esr, fev1, fibrinogen, fpg, grip, hcy, height, mass, other_grip, pef, phase, rdw, sbp, tg, thigh, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 26 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, grip, hcy, height, mass, other_grip, pef, phase, rdw, sbp, tg, thigh, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 27 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, grip, hcy, height, hip, mass, other_grip, pef, phase, rdw, sbp, tg, thigh, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 28 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, ggt, grip, hcy, height, hip, mass, other_grip, pef, phase, rdw, sbp, tg, thigh, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 29 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, ggt, grip, hcy, height, hip, mass, mma, other_grip, pef, phase, rdw, sbp, tg, thigh, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 30 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, ggt, grip, hcy, height, hip, mass, mma, ogtt, other_grip, pef, phase, rdw, sbp, tg, thigh, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 31 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, ggt, grip, hcy, hdl, height, hip, mass, mma, ogtt, other_grip, pef, phase, rdw, sbp, tg, thigh, tnt, triceps, urine_albumin, urine_creatinine, waist |
| 32 | a1c, albumin, arm, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, ggt, glucose, grip, hcy, hdl, height, hip, mass, mma, ogtt, other_grip, pef, phase, rdw, sbp, tg, thigh, tnt, triceps, urine_albumin, urine_creatinine, waist |

</details>

## Women

13,454 participants · 2,609 deaths · 59,349 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5650 | 0.558  (0.536, 0.580) | 32.2% | 9,127 | 9,126 | 1,626 | 26,243 | 0.565  (0.534, 0.595) |
| 2 | 2 | 0.5858 | 0.593  (0.573, 0.613) | 54.7% | 3,910 | 3,910 | 842 | 15,934 | 0.628  (0.594, 0.660) |
| 3 | 3 | 0.5846 | 0.588  (0.569, 0.607) | 52.4% | 1,779 | 1,778 | 383 | 3,351 | 0.631  (0.561, 0.695) |
| 4 | 4 | 0.5908 | 0.593  (0.572, 0.613) | 35.9% | 3,768 | 3,768 | 812 | 14,810 | 0.618  (0.574, 0.659) |
| 5 | 5 | 0.5947 | 0.596  (0.574, 0.617) | 38.2% | 3,218 | 3,218 | 784 | 14,583 | 0.623  (0.576, 0.668) |
| 6 | 6 | 0.5993 | 0.599  (0.578, 0.620) | 38.7% | 3,197 | 3,196 | 773 | 14,199 | 0.626  (0.583, 0.668) |
| 7 | 7 | 0.6002 | 0.597  (0.574, 0.620) | 38.4% | 3,182 | 3,181 | 763 | 13,933 | 0.616  (0.560, 0.669) |
| 8 | 8 | 0.6024 | 0.598  (0.575, 0.621) | 38.8% | 3,162 | 3,160 | 752 | 13,564 | 0.622  (0.568, 0.672) |
| 9 | 9 | 0.6070 | 0.601  (0.578, 0.624) | 42.4% | 3,107 | 3,105 | 749 | 13,511 | 0.631  (0.575, 0.683) |
| 10 | 10 | 0.6115 | 0.602  (0.580, 0.624) | 40.9% | 1,951 | 1,949 | 651 | 12,029 | 0.622  (0.567, 0.673) |
| 11 | 11 | 0.6142 | 0.603  (0.580, 0.625) | 43.7% | 1,951 | 1,949 | 651 | 12,029 | 0.626  (0.570, 0.678) |
| 12 | 12 | 0.6227 | 0.605  (0.583, 0.627) | 47.6% | 0 | 0 | 0 | 0 | — |
| **13** | 13 | 0.6243 | 0.608  (0.589, 0.628) | 42.5% | 0 | 0 | 0 | 0 | — |
| 14 | 14 | 0.6267 | 0.606  (0.586, 0.627) | 52.9% | 0 | 0 | 0 | 0 | — |
| 15 | 15 | 0.6251 | 0.609  (0.587, 0.630) | 53.8% | 0 | 0 | 0 | 0 | — |
| 16 | 16 | 0.6258 | 0.609  (0.588, 0.630) | 55.0% | 0 | 0 | 0 | 0 | — |
| 17 | 17 | 0.6264 | 0.610  (0.589, 0.632) | 54.3% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6266 | 0.611  (0.589, 0.632) | 55.6% | 0 | 0 | 0 | 0 | — |
| 19 | 19 | 0.6267 | 0.611  (0.589, 0.632) | 56.9% | 0 | 0 | 0 | 0 | — |
| 20 | 20 | 0.6276 | 0.612  (0.590, 0.633) | 58.9% | 0 | 0 | 0 | 0 | — |
| 21 | 21 | 0.6281 | 0.612  (0.590, 0.634) | 59.9% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6284 | 0.612  (0.590, 0.634) | 61.0% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6293 | 0.613  (0.591, 0.635) | 61.8% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6290 | 0.614  (0.592, 0.635) | 60.9% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6293 | 0.614  (0.591, 0.636) | 61.0% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6295 | 0.613  (0.591, 0.635) | 61.7% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6296 | 0.614  (0.591, 0.636) | 62.6% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6300 | 0.613  (0.591, 0.635) | 63.0% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6299 | 0.613  (0.591, 0.635) | 63.3% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6303 | 0.614  (0.592, 0.636) | 63.6% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6300 | 0.614  (0.591, 0.635) | 64.0% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6302 | 0.613  (0.590, 0.635) | 64.7% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6306 | 0.613  (0.590, 0.635) | 65.1% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | a1c |
| 2 | fev1, glucose |
| 3 | albumin, fev1, fpg |
| 4 | albumin, fev1, glucose, sbp |
| 5 | albumin, crp, fev1, glucose, sbp |
| 6 | albumin, crp, fev1, glucose, rdw, sbp |
| 7 | albumin, crp, fev1, glucose, sbp, urine_albumin, urine_creatinine |
| 8 | albumin, crp, fev1, glucose, rdw, sbp, urine_albumin, urine_creatinine |
| 9 | albumin, crp, fev1, glucose, pef, rdw, sbp, urine_albumin, urine_creatinine |
| 10 | albumin, crp, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 11 | albumin, crp, fev1, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 12 | albumin, crp, esr, fev1, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| **13** | albumin, crp, esr, fev1, glucose, height, mass, pef, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 14 | albumin, crp, esr, fev1, fpg, height, mass, pef, rdw, sbp, tg, urine_albumin, urine_creatinine, waist |
| 15 | albumin, crp, esr, fev1, fpg, hcy, height, mass, pef, rdw, sbp, tg, urine_albumin, urine_creatinine, waist |
| 16 | albumin, crp, esr, fev1, fpg, hcy, height, mass, pef, phase, rdw, sbp, tg, urine_albumin, urine_creatinine, waist |
| 17 | albumin, crp, esr, fev1, fpg, glucose, hcy, height, mass, pef, phase, rdw, sbp, tg, urine_albumin, urine_creatinine, waist |
| 18 | albumin, crp, esr, fev1, fibrinogen, fpg, glucose, hcy, height, mass, pef, phase, rdw, sbp, tg, urine_albumin, urine_creatinine, waist |
| 19 | albumin, crp, esr, fev1, fibrinogen, fpg, glucose, hcy, height, mass, pef, phase, rdw, sbp, tg, tnt, urine_albumin, urine_creatinine, waist |
| 20 | albumin, crp, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, height, mass, pef, phase, rdw, sbp, tg, tnt, urine_albumin, urine_creatinine, waist |
| 21 | albumin, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, height, mass, pef, phase, rdw, sbp, tg, tnt, urine_albumin, urine_creatinine, waist |
| 22 | albumin, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, mass, pef, phase, rdw, sbp, tg, tnt, urine_albumin, urine_creatinine, waist |
| 23 | albumin, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, mass, pef, phase, rdw, sbp, tg, tnt, urine_albumin, urine_creatinine, waist |
| 24 | a1c, albumin, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, mass, pef, phase, rdw, sbp, tg, tnt, urine_albumin, urine_creatinine, waist |
| 25 | a1c, albumin, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, mass, pef, phase, rdw, sbp, tg, thigh, tnt, urine_albumin, urine_creatinine, waist |
| 26 | a1c, albumin, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, mass, ogtt, pef, phase, rdw, sbp, tg, thigh, tnt, urine_albumin, urine_creatinine, waist |
| 27 | a1c, albumin, chair, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, mass, ogtt, pef, phase, rdw, sbp, tg, thigh, tnt, urine_albumin, urine_creatinine, waist |
| 28 | a1c, albumin, chair, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, hip, mass, ogtt, pef, phase, rdw, sbp, tg, thigh, tnt, urine_albumin, urine_creatinine, waist |
| 29 | a1c, albumin, chair, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, hip, mass, mma, ogtt, pef, phase, rdw, sbp, tg, thigh, tnt, urine_albumin, urine_creatinine, waist |
| 30 | a1c, albumin, chair, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, hip, insulin, mass, mma, ogtt, pef, phase, rdw, sbp, tg, thigh, tnt, urine_albumin, urine_creatinine, waist |
| 31 | a1c, albumin, apob, chair, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, hip, insulin, mass, mma, ogtt, pef, phase, rdw, sbp, tg, thigh, tnt, urine_albumin, urine_creatinine, waist |
| 32 | a1c, albumin, apoa1, apob, chair, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, glucose, grip, hcy, hdl, height, hip, insulin, mass, mma, ogtt, pef, phase, rdw, sbp, tg, thigh, tnt, urine_albumin, urine_creatinine, waist |
| 33 | a1c, albumin, apoa1, apob, chair, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, ggt, glucose, grip, hcy, hdl, height, hip, insulin, mass, mma, ogtt, pef, phase, rdw, sbp, tg, thigh, tnt, urine_albumin, urine_creatinine, waist |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
