# Performance at every measurement budget

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

The five-fold column selected the budget. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

7,736 participants · 1,898 deaths · 29,111 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.6183 | 0.599  (0.566, 0.632) | 4.8% | 7,365 | 7,365 | 1,799 | 26,422 | 0.602  (0.567, 0.635) |
| 2 | 2 | 0.6482 | 0.640  (0.609, 0.670) | 27.5% | 3,680 | 3,679 | 961 | 17,633 | 0.635  (0.594, 0.674) |
| 3 | 3 | 0.6481 | 0.648  (0.613, 0.681) | 3.5% | 7,253 | 7,253 | 1,745 | 25,230 | 0.649  (0.611, 0.685) |
| 4 | 4 | 0.6746 | 0.663  (0.628, 0.696) | 19.1% | 3,635 | 3,634 | 942 | 16,982 | 0.656  (0.610, 0.700) |
| 5 | 5 | 0.6844 | 0.680  (0.642, 0.715) | 15.8% | 3,572 | 3,571 | 926 | 16,270 | 0.676  (0.626, 0.723) |
| 6 | 6 | 0.6869 | 0.688  (0.652, 0.722) | 17.7% | 2,931 | 2,931 | 867 | 15,824 | 0.682  (0.630, 0.729) |
| **7** | 7 | 0.6925 | 0.682  (0.644, 0.718) | 18.6% | 1,819 | 1,819 | 732 | 13,893 | 0.678  (0.616, 0.734) |
| 8 | 8 | 0.6905 | 0.688  (0.650, 0.722) | 19.3% | 1,817 | 1,817 | 732 | 13,882 | 0.687  (0.629, 0.739) |
| 9 | 9 | 0.6891 | 0.687  (0.650, 0.722) | 23.2% | 1,817 | 1,816 | 732 | 13,882 | 0.690  (0.635, 0.740) |
| 10 | 10 | 0.6877 | 0.692  (0.656, 0.726) | 21.1% | 1,807 | 1,806 | 727 | 13,763 | 0.697  (0.643, 0.746) |
| 11 | 11 | 0.6889 | 0.687  (0.647, 0.724) | 19.6% | 1,755 | 1,754 | 694 | 12,775 | 0.691  (0.627, 0.749) |
| 12 | 12 | 0.6932 | 0.690  (0.651, 0.726) | 24.9% | 1,755 | 1,753 | 694 | 12,775 | 0.694  (0.633, 0.749) |
| 13 | 13 | 0.6940 | 0.689  (0.650, 0.727) | 29.0% | 0 | 0 | 0 | 0 | — |
| 14 | 14 | 0.6960 | 0.691  (0.652, 0.727) | 31.4% | 0 | 0 | 0 | 0 | — |
| 15 | 15 | 0.6968 | 0.698  (0.662, 0.731) | 28.7% | 0 | 0 | 0 | 0 | — |
| 16 | 16 | 0.6956 | 0.696  (0.660, 0.730) | 22.3% | 0 | 0 | 0 | 0 | — |
| 17 | 17 | 0.6941 | 0.696  (0.659, 0.731) | 27.4% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6960 | 0.694  (0.655, 0.730) | 29.0% | 0 | 0 | 0 | 0 | — |
| 19 | 19 | 0.6958 | 0.695  (0.658, 0.730) | 31.1% | 0 | 0 | 0 | 0 | — |
| 20 | 20 | 0.6954 | 0.695  (0.658, 0.730) | 33.4% | 0 | 0 | 0 | 0 | — |
| 21 | 21 | 0.6965 | 0.694  (0.657, 0.729) | 34.5% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6955 | 0.695  (0.658, 0.730) | 36.3% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6954 | 0.695  (0.657, 0.730) | 39.5% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6968 | 0.697  (0.659, 0.732) | 40.7% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6953 | 0.696  (0.659, 0.730) | 40.8% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6946 | 0.696  (0.658, 0.732) | 41.8% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6964 | 0.694  (0.655, 0.730) | 42.1% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6950 | 0.694  (0.655, 0.731) | 43.0% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6994 | 0.705  (0.673, 0.734) | 33.6% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6978 | 0.700  (0.667, 0.732) | 26.2% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6993 | 0.701  (0.667, 0.733) | 31.4% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6993 | 0.701  (0.667, 0.733) | 33.2% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.7023 | 0.700  (0.665, 0.732) | 32.1% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.7035 | 0.699  (0.662, 0.733) | 33.1% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.7029 | 0.701  (0.665, 0.734) | 33.5% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.7020 | 0.701  (0.665, 0.734) | 35.4% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.7017 | 0.699  (0.664, 0.733) | 36.8% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.7014 | 0.698  (0.663, 0.731) | 41.3% | 0 | 0 | 0 | 0 | — |
| 39 | 39 | 0.7008 | 0.698  (0.663, 0.732) | 41.6% | 0 | 0 | 0 | 0 | — |
| 40 | 40 | 0.7006 | 0.698  (0.663, 0.732) | 42.5% | 0 | 0 | 0 | 0 | — |
| 41 | 41 | 0.6990 | 0.699  (0.663, 0.732) | 41.4% | 0 | 0 | 0 | 0 | — |
| 42 | 42 | 0.6997 | 0.698  (0.662, 0.731) | 42.3% | 0 | 0 | 0 | 0 | — |
| 43 | 43 | 0.6999 | 0.698  (0.662, 0.731) | 42.8% | 0 | 0 | 0 | 0 | — |
| 44 | 44 | 0.7002 | 0.698  (0.662, 0.731) | 43.8% | 0 | 0 | 0 | 0 | — |
| 45 | 45 | 0.7002 | 0.698  (0.662, 0.731) | 44.3% | 0 | 0 | 0 | 0 | — |
| 46 | 46 | 0.7003 | 0.698  (0.662, 0.731) | 44.4% | 0 | 0 | 0 | 0 | — |
| 47 | 47 | 0.7000 | 0.698  (0.662, 0.731) | 44.8% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.7001 | 0.698  (0.662, 0.731) | 45.2% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | rdw |
| 2 | fev1, rdw |
| 3 | rdw, urine_albumin, urine_creatinine |
| 4 | fev1, rdw, urine_albumin, urine_creatinine |
| 5 | albumin, fev1, rdw, urine_albumin, urine_creatinine |
| 6 | albumin, crp, pef, rdw, urine_albumin, urine_creatinine |
| **7** | albumin, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 8 | albumin, crp, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 9 | albumin, crp, fev1, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 10 | a1c, albumin, crp, fev1, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 11 | a1c, albumin, crp, fev1, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 12 | a1c, albumin, crp, fev1, fvc, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 13 | a1c, albumin, crp, cystatin, fev1, fvc, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 14 | a1c, albumin, crp, cystatin, fev1, fev6, grip, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 15 | a1c, albumin, arm, crp, cystatin, fev1, fvc, pef, rdw, sbp, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 16 | a1c, albumin, arm, crp, cystatin, fev1, fvc, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 17 | a1c, albumin, arm, crp, cystatin, fev1, fev6, grip, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 18 | a1c, albumin, arm, crp, cystatin, fev1, fev6, grip, hcy, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 19 | a1c, albumin, arm, crp, cystatin, fev1, fev6, fvc, grip, hcy, height, mass, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 20 | a1c, albumin, arm, crp, cystatin, fev1, fev6, fvc, grip, hcy, height, mass, other_grip, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 21 | a1c, albumin, arm, crp, cystatin, fev1, fev6, fpg, fvc, grip, hcy, height, mass, other_grip, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 22 | a1c, albumin, arm, creatinine, crp, cystatin, fev1, fev6, fpg, fvc, grip, hcy, height, mass, other_grip, pef, rdw, sbp, triceps, urine_albumin, urine_creatinine, waist |
| 23 | a1c, albumin, arm, creatinine, crp, cystatin, fev1, fev6, fpg, fvc, grip, hcy, height, mass, other_grip, pef, rdw, sbp, tg, triceps, urine_albumin, urine_creatinine, waist |
| 24 | a1c, albumin, arm, creatinine, crp, cystatin, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, mass, other_grip, pef, rdw, sbp, tg, triceps, urine_albumin, urine_creatinine, waist |
| 25 | a1c, albumin, arm, creatinine, crp, cystatin, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 26 | a1c, albumin, arm, creatinine, crp, cystatin, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 27 | a1c, albumin, arm, creatinine, crp, cystatin, fef, fev1, fev6, fibrinogen, fpg, fvc, grip, hcy, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 28 | a1c, albumin, arm, creatinine, crp, cystatin, fef, fev1, fev6, fibrinogen, fpg, fvc, ggt, grip, hcy, height, hip, mass, other_grip, pef, rdw, sbp, tg, thigh, triceps, urine_albumin, urine_creatinine, waist |
| 29 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fev1, folate, fvc, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 30 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, dbp, fev1, fev6, folate, grip, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 31 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fev1, fev6, folate, grip, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 32 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fev1, fev6, folate, fvc, grip, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 33 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fev1, fev6, folate, fvc, glucose, grip, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 34 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fev1, fev6, folate, fvc, glucose, grip, hcy, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 35 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fev1, fev6, folate, fvc, glucose, grip, hcy, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 36 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fev1, fev6, folate, fvc, glucose, grip, hcy, height, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 37 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fev1, fev6, fibrinogen, folate, fvc, glucose, grip, hcy, height, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 38 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fev1, fev6, fibrinogen, folate, fpg, fvc, grip, hcy, height, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 39 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, grip, hcy, height, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 40 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, grip, hcy, height, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 41 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, glucose, grip, hcy, height, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 42 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, glucose, grip, hcy, height, hip, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 43 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, glucose, grip, hcy, hdl, height, hip, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 44 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 45 | a1c, ac_initial, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, height, hip, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 46 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, glucose, grip, hcy, hear1000, hear2000, hear4000, hear500, height, hip, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 47 | a1c, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 48 | a1c, ac_initial, albumin, alp, arm, ast, bun, calcium, creatinine, crp, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, mass, mcv, other_grip, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, triceps, tsh, urine_albumin, urine_creatinine, waist, wbc |

</details>

## Women

8,340 participants · 1,546 deaths · 26,393 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5652 | 0.604  (0.577, 0.630) | 50.3% | 4,149 | 4,149 | 900 | 18,014 | 0.607  (0.573, 0.640) |
| 2 | 2 | 0.6220 | 0.616  (0.587, 0.645) | 28.5% | 3,910 | 3,910 | 842 | 15,934 | 0.627  (0.590, 0.663) |
| 3 | 3 | 0.6277 | 0.626  (0.598, 0.653) | 20.6% | 3,889 | 3,888 | 831 | 15,538 | 0.628  (0.587, 0.667) |
| 4 | 4 | 0.6234 | 0.626  (0.594, 0.657) | 30.1% | 1,734 | 1,732 | 375 | 3,266 | 0.621  (0.540, 0.695) |
| 5 | 5 | 0.6402 | 0.635  (0.600, 0.669) | 16.2% | 3,768 | 3,766 | 802 | 14,744 | 0.642  (0.591, 0.689) |
| 6 | 6 | 0.6524 | 0.632  (0.597, 0.666) | 24.5% | 1,716 | 1,714 | 365 | 3,119 | 0.639  (0.557, 0.713) |
| 7 | 7 | 0.6573 | 0.635  (0.603, 0.665) | 18.6% | 2,008 | 2,005 | 675 | 12,932 | 0.623  (0.572, 0.671) |
| 8 | 8 | 0.6673 | 0.639  (0.608, 0.669) | 24.2% | 925 | 924 | 310 | 2,799 | 0.643  (0.556, 0.722) |
| **9** | 9 | 0.6713 | 0.643  (0.612, 0.673) | 27.6% | 925 | 924 | 310 | 2,799 | 0.659  (0.578, 0.732) |
| 10 | 10 | 0.6716 | 0.646  (0.615, 0.676) | 27.3% | 1,056 | 1,050 | 579 | 9,220 | 0.658  (0.609, 0.705) |
| 11 | 11 | 0.6712 | 0.654  (0.622, 0.686) | 30.2% | 539 | 536 | 268 | 2,177 | 0.703  (0.629, 0.768) |
| 12 | 12 | 0.6680 | 0.657  (0.624, 0.688) | 42.1% | 231 | 230 | 113 | 436 | 0.722  (0.561, 0.841) |
| 13 | 13 | 0.6680 | 0.657  (0.624, 0.689) | 39.8% | 226 | 225 | 112 | 425 | 0.738  (0.584, 0.850) |
| 14 | 14 | 0.6698 | 0.659  (0.625, 0.692) | 41.1% | 226 | 225 | 112 | 425 | 0.732  (0.574, 0.847) |
| 15 | 15 | 0.6724 | 0.661  (0.626, 0.695) | 38.0% | 0 | 0 | 0 | 0 | — |
| 16 | 16 | 0.6733 | 0.660  (0.626, 0.693) | 45.1% | 0 | 0 | 0 | 0 | — |
| 17 | 17 | 0.6724 | 0.662  (0.629, 0.694) | 45.4% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6701 | 0.663  (0.630, 0.694) | 43.5% | 0 | 0 | 0 | 0 | — |
| 19 | 19 | 0.6699 | 0.661  (0.630, 0.690) | 40.3% | 0 | 0 | 0 | 0 | — |
| 20 | 20 | 0.6713 | 0.664  (0.635, 0.692) | 39.0% | 0 | 0 | 0 | 0 | — |
| 21 | 21 | 0.6721 | 0.664  (0.633, 0.693) | 41.1% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6722 | 0.662  (0.632, 0.690) | 39.9% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6717 | 0.664  (0.635, 0.692) | 40.2% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6711 | 0.666  (0.638, 0.693) | 41.1% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6713 | 0.666  (0.638, 0.693) | 42.3% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6723 | 0.656  (0.624, 0.686) | 30.5% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6689 | 0.662  (0.631, 0.692) | 33.8% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6749 | 0.665  (0.631, 0.696) | 35.3% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6781 | 0.661  (0.628, 0.693) | 37.1% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6762 | 0.659  (0.626, 0.690) | 43.7% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6776 | 0.663  (0.631, 0.693) | 44.1% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6770 | 0.662  (0.630, 0.692) | 45.3% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6748 | 0.664  (0.635, 0.692) | 39.6% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6764 | 0.663  (0.634, 0.691) | 40.6% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6772 | 0.665  (0.636, 0.693) | 39.4% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6779 | 0.666  (0.637, 0.693) | 39.8% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.6795 | 0.666  (0.636, 0.694) | 41.5% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.6798 | 0.667  (0.637, 0.695) | 42.7% | 0 | 0 | 0 | 0 | — |
| 39 | 39 | 0.6798 | 0.667  (0.638, 0.695) | 43.1% | 0 | 0 | 0 | 0 | — |
| 40 | 40 | 0.6801 | 0.666  (0.637, 0.693) | 43.9% | 0 | 0 | 0 | 0 | — |
| 41 | 41 | 0.6799 | 0.665  (0.636, 0.692) | 44.9% | 0 | 0 | 0 | 0 | — |
| 42 | 42 | 0.6800 | 0.666  (0.637, 0.694) | 44.2% | 0 | 0 | 0 | 0 | — |
| 43 | 43 | 0.6803 | 0.666  (0.638, 0.694) | 44.9% | 0 | 0 | 0 | 0 | — |
| 44 | 44 | 0.6799 | 0.666  (0.637, 0.693) | 45.9% | 0 | 0 | 0 | 0 | — |
| 45 | 45 | 0.6795 | 0.664  (0.636, 0.692) | 46.5% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | fev1 |
| 2 | fev1, glucose |
| 3 | fev1, glucose, rdw |
| 4 | albumin, fpg, pef, rdw |
| 5 | glucose, pef, rdw, urine_albumin, urine_creatinine |
| 6 | albumin, fpg, pef, rdw, urine_albumin, urine_creatinine |
| 7 | albumin, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 8 | albumin, fpg, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| **9** | albumin, fef, fpg, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 10 | albumin, fef, fibrinogen, glucose, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 11 | albumin, fef, fibrinogen, glucose, hcy, pef, rdw, thigh, urine_albumin, urine_creatinine, waist |
| 12 | albumin, fef, fibrinogen, fpg, hcy, pef, rdw, tg, thigh, urine_albumin, urine_creatinine, waist |
| 13 | albumin, fef, fibrinogen, fpg, hcy, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 14 | albumin, fev1, fibrinogen, fpg, fvc, hcy, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 15 | albumin, creatinine, cystatin, fev1, fibrinogen, fvc, glucose, hcy, pef, rdw, sbp, thigh, urine_albumin, urine_creatinine, waist |
| 16 | albumin, creatinine, cystatin, fev1, fibrinogen, fpg, fvc, hcy, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 17 | albumin, creatinine, cystatin, fev1, fev6, fibrinogen, fpg, fvc, hcy, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 18 | albumin, creatinine, cystatin, fev1, fev6, fibrinogen, fpg, fvc, hcy, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 19 | albumin, creatinine, cystatin, fev1, fev6, fibrinogen, fpg, fvc, hcy, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 20 | albumin, creatinine, cystatin, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 21 | albumin, creatinine, cystatin, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 22 | a1c, albumin, creatinine, cystatin, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 23 | a1c, albumin, creatinine, cystatin, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 24 | a1c, albumin, apob, creatinine, cystatin, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 25 | a1c, albumin, apob, creatinine, cystatin, fef, fev1, fev6, fibrinogen, fpg, fvc, glucose, hcy, hdl, hear1000, height, mass, pef, rdw, sbp, tg, thigh, urine_albumin, urine_creatinine, waist |
| 26 | a1c, albumin, alp, ast, bun, calcium, creatinine, cystatin, dbp, fef, folate, glucose, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 27 | a1c, albumin, alp, ast, bun, calcium, creatinine, cystatin, dbp, fef, fibrinogen, folate, glucose, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 28 | a1c, albumin, alp, ast, bun, calcium, creatinine, cystatin, dbp, fef, fibrinogen, folate, glucose, hcy, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 29 | a1c, albumin, alp, ast, bun, calcium, creatinine, cystatin, dbp, fev1, fibrinogen, folate, fvc, glucose, hcy, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 30 | a1c, albumin, alp, ast, bun, calcium, creatinine, cystatin, dbp, fev1, fibrinogen, folate, fpg, fvc, hcy, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 31 | a1c, albumin, alp, ast, bun, calcium, creatinine, cystatin, dbp, fev1, fev6, fibrinogen, folate, fpg, fvc, hcy, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 32 | a1c, albumin, alp, ast, bun, calcium, creatinine, cystatin, dbp, fev1, fev6, fibrinogen, folate, fpg, fvc, hcy, hip, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 33 | a1c, albumin, alp, ast, bun, calcium, creatinine, cystatin, dbp, fev1, fev6, fibrinogen, folate, fpg, fvc, hcy, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 34 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fev1, fev6, fibrinogen, folate, fpg, fvc, hcy, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 35 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, hcy, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 36 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, hcy, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 37 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, hcy, hdl, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 38 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, hcy, hdl, hear1000, height, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 39 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, hcy, hdl, hear1000, height, insulin, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 40 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, hcy, hdl, hear1000, height, hip, insulin, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 41 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, grip, hcy, hdl, hear1000, height, hip, insulin, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 42 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, insulin, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 43 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, insulin, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 44 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, insulin, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |
| 45 | a1c, albumin, alp, apob, ast, bun, calcium, creatinine, cystatin, dbp, fef, fev1, fev6, fibrinogen, folate, fpg, fvc, ggt, glucose, grip, hcy, hdl, hear1000, hear2000, hear4000, hear500, height, hip, insulin, mass, mcv, pef, phosphorus, potassium, rdw, sbp, sodium, tg, thigh, total_protein, tsh, urine_albumin, urine_creatinine, waist, wbc |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
