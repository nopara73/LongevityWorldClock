# Performance at every measurement budget

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

The five-fold column selected the budget. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

11,565 participants · 3,206 deaths · 61,065 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5836 | 0.609  (0.580, 0.637) | 66.7% | 3,849 | 3,848 | 1,002 | 19,101 | 0.609  (0.550, 0.665) |
| 2 | 2 | 0.5935 | 0.616  (0.593, 0.638) | 51.5% | 3,680 | 3,679 | 961 | 17,633 | 0.633  (0.592, 0.672) |
| 3 | 3 | 0.6043 | 0.615  (0.592, 0.637) | 39.7% | 3,616 | 3,615 | 944 | 16,874 | 0.639  (0.600, 0.676) |
| 4 | 4 | 0.6066 | 0.625  (0.600, 0.649) | 32.5% | 3,408 | 3,408 | 879 | 15,329 | 0.648  (0.599, 0.695) |
| 5 | 5 | 0.6196 | 0.639  (0.613, 0.665) | 38.2% | 3,474 | 3,474 | 903 | 16,062 | 0.671  (0.615, 0.722) |
| 6 | 6 | 0.6317 | 0.639  (0.613, 0.664) | 36.5% | 3,395 | 3,395 | 874 | 15,154 | 0.668  (0.608, 0.724) |
| 7 | 7 | 0.6317 | 0.641  (0.615, 0.666) | 41.5% | 3,395 | 3,394 | 874 | 15,154 | 0.669  (0.611, 0.722) |
| 8 | 8 | 0.6321 | 0.646  (0.621, 0.670) | 42.0% | 2,866 | 2,865 | 840 | 14,929 | 0.678  (0.628, 0.725) |
| 9 | 9 | 0.6297 | 0.646  (0.622, 0.669) | 44.4% | 1,817 | 1,816 | 732 | 13,882 | 0.683  (0.633, 0.730) |
| 10 | 10 | 0.6293 | 0.646  (0.620, 0.671) | 37.2% | 2,778 | 2,777 | 800 | 13,780 | 0.687  (0.630, 0.740) |
| 11 | 11 | 0.6308 | 0.656  (0.633, 0.680) | 32.0% | 2,731 | 2,731 | 789 | 13,381 | 0.709  (0.660, 0.754) |
| 12 | 12 | 0.6335 | 0.657  (0.634, 0.679) | 35.4% | 2,731 | 2,730 | 789 | 13,381 | 0.713  (0.666, 0.756) |
| **13** | 13 | 0.6382 | 0.655  (0.632, 0.678) | 37.8% | 1,736 | 1,735 | 687 | 12,507 | 0.708  (0.657, 0.754) |
| 14 | 14 | 0.6393 | 0.657  (0.633, 0.680) | 39.5% | 0 | 0 | 0 | 0 | — |
| 15 | 15 | 0.6397 | 0.655  (0.631, 0.677) | 35.5% | 978 | 977 | 90 | 520 | 0.728  (0.566, 0.846) |
| 16 | 16 | 0.6390 | 0.653  (0.630, 0.676) | 38.7% | 0 | 0 | 0 | 0 | — |
| 17 | 17 | 0.6404 | 0.655  (0.632, 0.677) | 41.9% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6407 | 0.655  (0.631, 0.677) | 41.5% | 0 | 0 | 0 | 0 | — |
| 19 | 19 | 0.6384 | 0.654  (0.631, 0.677) | 43.6% | 0 | 0 | 0 | 0 | — |
| 20 | 20 | 0.6375 | 0.655  (0.631, 0.678) | 47.2% | 0 | 0 | 0 | 0 | — |
| 21 | 21 | 0.6363 | 0.656  (0.632, 0.679) | 49.0% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6369 | 0.656  (0.632, 0.679) | 50.6% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6390 | 0.659  (0.636, 0.681) | 52.8% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6385 | 0.658  (0.635, 0.681) | 54.0% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6380 | 0.656  (0.632, 0.680) | 54.6% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6381 | 0.657  (0.634, 0.680) | 55.0% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6378 | 0.656  (0.633, 0.678) | 55.2% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6391 | 0.655  (0.632, 0.677) | 55.9% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6392 | 0.656  (0.633, 0.679) | 56.3% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6392 | 0.656  (0.632, 0.679) | 57.2% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6392 | 0.656  (0.632, 0.679) | 57.7% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6396 | 0.658  (0.635, 0.680) | 57.1% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6401 | 0.658  (0.635, 0.680) | 57.9% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6402 | 0.658  (0.635, 0.680) | 58.2% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6409 | 0.659  (0.636, 0.681) | 58.6% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6405 | 0.657  (0.634, 0.680) | 58.6% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.6406 | 0.658  (0.635, 0.680) | 58.9% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.6408 | 0.658  (0.635, 0.680) | 59.3% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | fev1 |
| 2 | fev1, rdw |
| 3 | albumin, fev1, rdw |
| 4 | albumin, pef, rdw, sbp |
| 5 | albumin, pef, rdw, urine_albumin, urine_creatinine |
| 6 | albumin, pef, rdw, urine_albumin, urine_creatinine, waist |
| 7 | albumin, fev1, pef, rdw, urine_albumin, urine_creatinine, waist |
| 8 | albumin, crp, fev1, pef, rdw, urine_albumin, urine_creatinine, waist |
| 9 | albumin, crp, fev1, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 10 | a1c, albumin, crp, fev1, pef, rdw, sbp, urine_albumin, urine_creatinine, waist |
| 11 | a1c, albumin, arm, crp, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 12 | a1c, albumin, arm, crp, fev1, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| **13** | a1c, albumin, arm, crp, fev1, pef, rdw, sbp, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 14 | a1c, albumin, arm, cadmium, crp, fev1, pef, rdw, sbp, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 15 | a1c, albumin, arm, cadmium, crp, fev1, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 16 | a1c, albumin, arm, cadmium, crp, cystatin, fev1, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 17 | a1c, albumin, arm, cadmium, crp, cystatin, fev1, fvc, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 18 | a1c, albumin, arm, cadmium, crp, cystatin, fev1, fvc, height, lead, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 19 | a1c, albumin, arm, cadmium, crp, cystatin, fev1, fibrinogen, fvc, height, lead, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 20 | a1c, albumin, arm, cadmium, crp, cystatin, fev1, fibrinogen, fvc, grip, height, lead, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 21 | a1c, albumin, arm, cadmium, crp, cystatin, esr, fev1, fibrinogen, fvc, grip, height, lead, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 22 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fev1, fibrinogen, fvc, grip, height, lead, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 23 | a1c, albumin, arm, cadmium, crp, cystatin, esr, fev1, fibrinogen, fpg, fvc, grip, height, lead, mass, pef, rdw, sbp, tg, triceps, urine_albumin, urine_creatinine, waist |
| 24 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, fvc, grip, height, lead, mass, pef, rdw, sbp, tg, triceps, urine_albumin, urine_creatinine, waist |
| 25 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fev1, fibrinogen, fpg, fvc, grip, hcy, height, lead, mass, pef, rdw, sbp, tg, triceps, urine_albumin, urine_creatinine, waist |
| 26 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fibrinogen, fpg, fvc, grip, hcy, height, lead, mass, pef, rdw, sbp, tg, triceps, urine_albumin, urine_creatinine, waist |
| 27 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fibrinogen, fpg, fvc, grip, hcy, height, lead, mass, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 28 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fibrinogen, fpg, fvc, ggt, grip, hcy, height, lead, mass, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 29 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, grip, hcy, height, lead, mass, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 30 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, grip, hcy, height, lead, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 31 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, grip, hcy, height, hip, lead, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 32 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, height, hip, lead, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 33 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hear1000, height, hip, lead, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 34 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, lead, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 35 | a1c, ac_initial, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, lead, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 36 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hear1000, hear2000, hear4000, hear500, height, hip, lead, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 37 | a1c, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, lead, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 38 | a1c, ac_initial, albumin, arm, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, lead, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |

</details>

## Women

13,468 participants · 2,612 deaths · 59,381 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5651 | 0.559  (0.538, 0.581) | 32.2% | 9,127 | 9,126 | 1,626 | 26,243 | 0.565  (0.534, 0.595) |
| 2 | 2 | 0.5839 | 0.591  (0.570, 0.612) | 54.8% | 3,910 | 3,910 | 842 | 15,934 | 0.625  (0.589, 0.660) |
| 3 | 3 | 0.5914 | 0.585  (0.566, 0.604) | 52.5% | 1,779 | 1,778 | 383 | 3,351 | 0.629  (0.557, 0.695) |
| 4 | 4 | 0.5875 | 0.590  (0.569, 0.610) | 36.0% | 3,768 | 3,768 | 812 | 14,810 | 0.613  (0.570, 0.654) |
| 5 | 5 | 0.5903 | 0.592  (0.569, 0.614) | 38.1% | 3,163 | 3,163 | 781 | 14,530 | 0.612  (0.563, 0.660) |
| 6 | 6 | 0.5977 | 0.595  (0.573, 0.617) | 38.6% | 3,142 | 3,141 | 770 | 14,146 | 0.618  (0.568, 0.666) |
| 7 | 7 | 0.6027 | 0.596  (0.575, 0.617) | 54.8% | 1,457 | 1,452 | 360 | 3,167 | 0.639  (0.561, 0.710) |
| 8 | 8 | 0.6029 | 0.600  (0.580, 0.620) | 50.5% | 2,023 | 2,019 | 684 | 13,233 | 0.624  (0.578, 0.668) |
| 9 | 9 | 0.6078 | 0.602  (0.582, 0.622) | 49.5% | 2,006 | 2,001 | 673 | 12,866 | 0.626  (0.577, 0.672) |
| 10 | 10 | 0.6106 | 0.602  (0.582, 0.623) | 49.3% | 2,004 | 1,999 | 672 | 12,823 | 0.629  (0.578, 0.677) |
| 11 | 11 | 0.6165 | 0.606  (0.584, 0.627) | 43.8% | 1,951 | 1,949 | 651 | 12,029 | 0.633  (0.581, 0.682) |
| 12 | 12 | 0.6195 | 0.609  (0.588, 0.630) | 45.3% | 0 | 0 | 0 | 0 | — |
| 13 | 13 | 0.6221 | 0.611  (0.590, 0.632) | 48.8% | 0 | 0 | 0 | 0 | — |
| **14** | 14 | 0.6252 | 0.610  (0.588, 0.630) | 56.4% | 0 | 0 | 0 | 0 | — |
| 15 | 15 | 0.6249 | 0.610  (0.589, 0.630) | 57.9% | 0 | 0 | 0 | 0 | — |
| 16 | 16 | 0.6270 | 0.610  (0.589, 0.632) | 58.7% | 0 | 0 | 0 | 0 | — |
| 17 | 17 | 0.6247 | 0.613  (0.591, 0.634) | 57.8% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6276 | 0.614  (0.593, 0.635) | 56.8% | 0 | 0 | 0 | 0 | — |
| 19 | 19 | 0.6274 | 0.613  (0.593, 0.633) | 54.3% | 0 | 0 | 0 | 0 | — |
| 20 | 20 | 0.6269 | 0.613  (0.593, 0.633) | 54.6% | 0 | 0 | 0 | 0 | — |
| 21 | 21 | 0.6274 | 0.614  (0.594, 0.634) | 55.7% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6291 | 0.614  (0.593, 0.634) | 56.2% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6308 | 0.614  (0.594, 0.634) | 57.3% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6307 | 0.615  (0.595, 0.635) | 58.5% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6308 | 0.615  (0.594, 0.635) | 57.8% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6307 | 0.614  (0.594, 0.634) | 58.1% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6304 | 0.615  (0.595, 0.635) | 59.5% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6298 | 0.616  (0.595, 0.635) | 60.2% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6298 | 0.615  (0.595, 0.635) | 60.6% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6308 | 0.615  (0.595, 0.635) | 61.0% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6306 | 0.616  (0.595, 0.636) | 61.8% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6304 | 0.616  (0.596, 0.636) | 62.1% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6305 | 0.616  (0.595, 0.635) | 62.6% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6314 | 0.616  (0.595, 0.635) | 63.2% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6310 | 0.615  (0.595, 0.635) | 63.6% | 0 | 0 | 0 | 0 | — |
| 36 | 35 | 0.6310 | 0.615  (0.595, 0.635) | 63.6% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.6312 | 0.616  (0.595, 0.635) | 63.7% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.6311 | 0.616  (0.595, 0.635) | 64.1% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | a1c |
| 2 | fev1, glucose |
| 3 | albumin, fev1, fpg |
| 4 | albumin, fev1, glucose, sbp |
| 5 | albumin, crp, glucose, pef, sbp |
| 6 | albumin, crp, glucose, pef, rdw, sbp |
| 7 | albumin, crp, fev1, fpg, fvc, urine_albumin, urine_creatinine |
| 8 | albumin, fev1, fvc, glucose, thigh, urine_albumin, urine_creatinine, waist |
| 9 | albumin, fev1, fvc, glucose, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 10 | albumin, crp, fev1, fvc, glucose, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 11 | albumin, crp, fev1, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 12 | albumin, cadmium, crp, fev1, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 13 | albumin, cadmium, crp, esr, fev1, glucose, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| **14** | albumin, cadmium, crp, esr, fev1, fpg, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 15 | albumin, cadmium, crp, esr, fev1, fpg, fvc, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 16 | albumin, cadmium, crp, esr, fev1, fpg, fvc, hcy, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 17 | albumin, cadmium, crp, esr, fev1, fpg, fvc, glucose, hcy, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 18 | albumin, cadmium, crp, esr, fev1, fpg, fvc, glucose, hcy, lead, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 19 | albumin, cadmium, crp, esr, fev1, fpg, fvc, glucose, hcy, height, lead, mass, pef, rdw, sbp, tg, urine_albumin, urine_creatinine, waist |
| 20 | albumin, cadmium, crp, esr, fev1, fpg, fvc, glucose, hcy, height, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 21 | albumin, cadmium, crp, esr, fev1, fibrinogen, fpg, fvc, glucose, hcy, height, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 22 | albumin, cadmium, crp, esr, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, height, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 23 | albumin, cadmium, crp, cystatin, esr, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, height, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 24 | albumin, cadmium, crp, cystatin, esr, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 25 | a1c, albumin, cadmium, crp, cystatin, esr, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 26 | a1c, albumin, cadmium, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 27 | a1c, albumin, cadmium, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 28 | a1c, albumin, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 29 | a1c, albumin, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 30 | a1c, albumin, cadmium, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, insulin, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 31 | a1c, albumin, cadmium, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, insulin, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 32 | a1c, ac_initial, albumin, cadmium, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, insulin, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 33 | a1c, ac_initial, albumin, apob, cadmium, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, height, hip, insulin, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 34 | a1c, ac_initial, albumin, apob, cadmium, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, hear1000, height, hip, insulin, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 35 | a1c, ac_initial, albumin, apob, cadmium, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, insulin, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 36 | a1c, ac_initial, albumin, apob, cadmium, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, insulin, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 37 | a1c, ac_initial, albumin, apob, cadmium, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, insulin, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 38 | a1c, ac_initial, albumin, apob, cadmium, chair, creatinine, crp, cystatin, esr, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, insulin, lead, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
