# Performance at every measurement budget

> This page describes the [v2026-12-28.1 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-28.1). For the current screening through Step 13, see the [survival study](../research/README.md).

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

Gain kept is the share of the full panel’s improvement over chance in five-fold testing. We used the unrounded values for selection. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

13,443 participants · 3,610 deaths · 3,575,298 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Gain kept | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.58216 | 48.80% | 0.597  (0.575, 0.619) | 71.3% | 3,852 | 3,851 | 1,002 | 1,409,397 | 0.597  (0.554, 0.638) |
| 2 | 2 | 0.59703 | 57.64% | 0.606  (0.583, 0.627) | 44.9% | 3,757 | 3,756 | 971 | 1,329,040 | 0.623  (0.581, 0.663) |
| 3 | 3 | 0.60674 | 63.41% | 0.624  (0.602, 0.645) | 50.3% | 3,489 | 3,489 | 903 | 1,197,194 | 0.629  (0.584, 0.671) |
| 4 | 4 | 0.61947 | 70.97% | 0.623  (0.601, 0.643) | 42.5% | 3,531 | 3,530 | 903 | 1,160,694 | 0.631  (0.588, 0.673) |
| 5 | 5 | 0.62691 | 75.39% | 0.634  (0.612, 0.655) | 42.2% | 2,587 | 2,586 | 496 | 327,171 | 0.622  (0.559, 0.682) |
| 6 | 6 | 0.62799 | 76.03% | 0.636  (0.614, 0.657) | 39.6% | 2,587 | 2,586 | 496 | 327,171 | 0.624  (0.558, 0.686) |
| 7 | 7 | 0.64255 | 84.68% | 0.635  (0.613, 0.656) | 39.0% | 2,551 | 2,550 | 487 | 316,829 | 0.612  (0.549, 0.672) |
| 8 | 8 | 0.64144 | 84.02% | 0.641  (0.618, 0.664) | 37.2% | 2,455 | 2,455 | 463 | 302,021 | 0.623  (0.553, 0.689) |
| 9 | 9 | 0.64533 | 86.33% | 0.646  (0.623, 0.669) | 39.9% | 2,441 | 2,441 | 460 | 297,473 | 0.627  (0.558, 0.691) |
| 10 | 10 | 0.65470 | 91.90% | 0.647  (0.623, 0.670) | 38.5% | 2,441 | 2,441 | 460 | 297,473 | 0.628  (0.554, 0.696) |
| 11 | 11 | 0.65368 | 91.29% | 0.646  (0.621, 0.669) | 36.3% | 2,441 | 2,441 | 460 | 297,473 | 0.628  (0.553, 0.698) |
| 12 | 12 | 0.65636 | 92.89% | 0.647  (0.624, 0.669) | 37.0% | 2,441 | 2,441 | 460 | 297,473 | 0.641  (0.575, 0.702) |
| 13 | 13 | 0.65579 | 92.55% | 0.648  (0.626, 0.670) | 38.0% | 1,918 | 1,918 | 424 | 280,554 | 0.641  (0.576, 0.702) |
| 14 | 14 | 0.65696 | 93.24% | 0.650  (0.627, 0.671) | 38.1% | 1,915 | 1,915 | 424 | 280,151 | 0.643  (0.577, 0.705) |
| 15 | 15 | 0.65729 | 93.44% | 0.653  (0.629, 0.675) | 38.3% | 1,915 | 1,915 | 424 | 280,151 | 0.643  (0.571, 0.710) |
| 16 | 16 | 0.65916 | 94.55% | 0.652  (0.629, 0.675) | 37.5% | 1,903 | 1,903 | 424 | 279,605 | 0.642  (0.569, 0.709) |
| **17** | 17 | 0.66047 | 95.32% | 0.651  (0.627, 0.675) | 37.3% | 1,901 | 1,901 | 424 | 279,513 | 0.634  (0.558, 0.704) |
| 18 | 18 | 0.66268 | 96.64% | 0.652  (0.628, 0.676) | 36.7% | 1,866 | 1,866 | 419 | 273,441 | 0.636  (0.563, 0.703) |
| 19 | 19 | 0.66249 | 96.53% | 0.652  (0.628, 0.675) | 39.1% | 412 | 411 | 147 | 48,844 | 0.627  (0.507, 0.733) |
| 20 | 20 | 0.66074 | 95.49% | 0.652  (0.628, 0.675) | 40.5% | 412 | 410 | 147 | 48,844 | 0.629  (0.505, 0.738) |
| 21 | 21 | 0.66410 | 97.48% | 0.654  (0.631, 0.677) | 39.9% | 412 | 410 | 147 | 48,844 | 0.637  (0.515, 0.744) |
| 22 | 22 | 0.66407 | 97.47% | 0.654  (0.630, 0.677) | 42.5% | 412 | 410 | 147 | 48,844 | 0.632  (0.504, 0.744) |
| 23 | 23 | 0.66355 | 97.16% | 0.654  (0.631, 0.677) | 42.6% | 412 | 410 | 147 | 48,844 | 0.639  (0.519, 0.744) |
| 24 | 24 | 0.66401 | 97.43% | 0.653  (0.629, 0.677) | 37.4% | 1,848 | 1,846 | 414 | 265,741 | 0.643  (0.564, 0.715) |
| 25 | 25 | 0.66441 | 97.67% | 0.653  (0.628, 0.677) | 39.6% | 1,848 | 1,846 | 414 | 265,741 | 0.642  (0.559, 0.717) |
| 26 | 26 | 0.66491 | 97.97% | 0.652  (0.627, 0.676) | 43.1% | 865 | 864 | 321 | 222,838 | 0.631  (0.529, 0.723) |
| 27 | 27 | 0.66505 | 98.05% | 0.653  (0.629, 0.677) | 41.3% | 404 | 402 | 145 | 47,178 | 0.630  (0.506, 0.739) |
| 28 | 28 | 0.66566 | 98.41% | 0.654  (0.630, 0.678) | 41.3% | 403 | 401 | 145 | 47,034 | 0.632  (0.503, 0.746) |
| 29 | 29 | 0.66609 | 98.66% | 0.654  (0.630, 0.678) | 44.6% | 845 | 844 | 179 | 53,621 | 0.643  (0.524, 0.747) |
| 30 | 30 | 0.66607 | 98.66% | 0.652  (0.627, 0.676) | 43.1% | 845 | 844 | 179 | 53,621 | 0.641  (0.520, 0.747) |
| 31 | 31 | 0.66777 | 99.66% | 0.652  (0.627, 0.676) | 43.1% | 845 | 844 | 179 | 53,621 | 0.642  (0.521, 0.747) |
| 32 | 32 | 0.66705 | 99.23% | 0.652  (0.627, 0.676) | 43.1% | 399 | 397 | 142 | 45,696 | 0.637  (0.489, 0.762) |
| 33 | 33 | 0.66694 | 99.17% | 0.652  (0.627, 0.675) | 43.0% | 399 | 397 | 142 | 45,696 | 0.639  (0.492, 0.764) |
| 34 | 34 | 0.66690 | 99.15% | 0.651  (0.626, 0.675) | 43.0% | 399 | 397 | 142 | 45,696 | 0.635  (0.489, 0.760) |
| 35 | 35 | 0.66687 | 99.13% | 0.651  (0.626, 0.676) | 45.5% | 398 | 397 | 142 | 45,556 | 0.642  (0.489, 0.770) |
| 36 | 36 | 0.66737 | 99.43% | 0.652  (0.627, 0.677) | 45.8% | 398 | 397 | 142 | 45,556 | 0.644  (0.495, 0.770) |
| 37 | 37 | 0.66777 | 99.66% | 0.652  (0.627, 0.677) | 44.9% | 398 | 397 | 142 | 45,556 | 0.642  (0.493, 0.768) |
| 38 | 38 | 0.66711 | 99.27% | 0.652  (0.627, 0.677) | 44.9% | 398 | 397 | 142 | 45,556 | 0.642  (0.490, 0.770) |
| 39 | 39 | 0.66710 | 99.27% | 0.653  (0.628, 0.677) | 45.7% | 397 | 395 | 142 | 45,415 | 0.650  (0.499, 0.776) |
| 40 | 40 | 0.66693 | 99.17% | 0.653  (0.628, 0.677) | 46.5% | 383 | 381 | 135 | 41,735 | 0.652  (0.499, 0.779) |
| 41 | 41 | 0.66680 | 99.09% | 0.653  (0.628, 0.677) | 47.0% | 330 | 328 | 112 | 30,026 | 0.640  (0.491, 0.766) |
| 42 | 42 | 0.66691 | 99.15% | 0.654  (0.629, 0.678) | 46.4% | 383 | 381 | 135 | 41,735 | 0.655  (0.504, 0.781) |
| 43 | 43 | 0.66688 | 99.14% | 0.654  (0.629, 0.678) | 46.9% | 330 | 328 | 112 | 30,026 | 0.640  (0.491, 0.766) |
| 44 | 44 | 0.66679 | 99.08% | 0.654  (0.629, 0.678) | 46.8% | 330 | 328 | 112 | 30,026 | 0.643  (0.495, 0.767) |
| 45 | 45 | 0.66745 | 99.47% | 0.654  (0.629, 0.678) | 46.8% | 330 | 328 | 112 | 30,026 | 0.645  (0.498, 0.768) |
| 46 | 46 | 0.66777 | 99.66% | 0.653  (0.629, 0.677) | 46.6% | 330 | 328 | 112 | 30,026 | 0.635  (0.488, 0.760) |
| 47 | 47 | 0.66813 | 99.88% | 0.653  (0.629, 0.677) | 47.3% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.66820 | 99.92% | 0.653  (0.628, 0.677) | 47.9% | 0 | 0 | 0 | 0 | — |
| 49 | 49 | 0.66814 | 99.88% | 0.653  (0.628, 0.677) | 47.8% | 0 | 0 | 0 | 0 | — |
| 50 | 50 | 0.66823 | 99.94% | 0.653  (0.628, 0.677) | 48.4% | 0 | 0 | 0 | 0 | — |
| 51 | 51 | 0.66821 | 99.93% | 0.653  (0.629, 0.677) | 48.3% | 0 | 0 | 0 | 0 | — |
| 52 | 52 | 0.66821 | 99.92% | 0.654  (0.629, 0.677) | 49.0% | 0 | 0 | 0 | 0 | — |
| 53 | 53 | 0.66818 | 99.91% | 0.654  (0.629, 0.678) | 48.9% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.66817 | 99.90% | 0.654  (0.629, 0.678) | 49.2% | 0 | 0 | 0 | 0 | — |
| 55 | 55 | 0.66839 | 100.03% | 0.654  (0.629, 0.678) | 49.5% | 0 | 0 | 0 | 0 | — |
| 56 | 56 | 0.66834 | 100.00% | 0.654  (0.629, 0.678) | 49.4% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | fev1 |
| 2 | arm, fev1 |
| 3 | pef, pulse, rdw |
| 4 | arm, fev1, pulse, rdw |
| 5 | arm, fev1, ggt, rdw, wbc |
| 6 | arm, fev1, ggt, rbc, rdw, wbc |
| 7 | arm, fev1, ggt, pulse, rbc, rdw, wbc |
| 8 | albumin, arm, ggt, pef, pulse, rbc, rdw, wbc |
| 9 | arm, ggt, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 10 | albumin, arm, ggt, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 11 | albumin, arm, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 12 | albumin, alp, arm, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 13 | albumin, alp, arm, crp, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 14 | a1c, albumin, alp, arm, crp, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 15 | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 16 | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, urine_albumin, urine_creatinine, wbc |
| **17** | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, urine_albumin, urine_creatinine, wbc |
| 18 | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 19 | a1c, albumin, alp, arm, bun, c_peptide, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 20 | a1c, albumin, alp, arm, bun, c_peptide, crp, fev1, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 21 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 22 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, fvc, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 23 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, dbp, fev1, fvc, ggt, hct, ldh, pef, pulse, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 24 | a1c, albumin, alp, arm, bun, creatinine, crp, fev1, ggt, hct, height, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 25 | a1c, albumin, alp, arm, bun, creatinine, crp, fev1, fvc, ggt, hct, height, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 26 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, fev1, fvc, ggt, hct, height, hip, mass, pef, phosphorus, pulse, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 27 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, dbp, fev1, fvc, ggt, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 28 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, folate, fvc, ggt, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 29 | a1c, albumin, alp, arm, bun, creatinine, crp, fev1, folate, fpg, fvc, ggt, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 30 | a1c, albumin, alp, arm, bun, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 31 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 32 | a1c, albumin, alp, arm, bun, c_peptide, chloride, creatinine, crp, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 33 | a1c, albumin, alp, arm, bun, c_peptide, chloride, creatinine, crp, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 34 | a1c, albumin, alp, arm, bun, c_peptide, chloride, creatinine, crp, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 35 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 36 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 37 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | a1c, albumin, alp, arm, bili, bun, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | a1c, albumin, alp, arm, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | a1c, albumin, alp, arm, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | a1c, albumin, alp, arm, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 55 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 56 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

## Women

15,010 participants · 2,910 deaths · 3,770,959 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Gain kept | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.56320 | 39.48% | 0.550  (0.527, 0.574) | 87.8% | 1,838 | 1,838 | 488 | 333,721 | 0.553  (0.495, 0.610) |
| 2 | 2 | 0.59427 | 58.88% | 0.583  (0.560, 0.605) | 58.5% | 4,848 | 4,847 | 1,196 | 1,696,372 | 0.571  (0.536, 0.606) |
| 3 | 3 | 0.60126 | 63.25% | 0.606  (0.584, 0.627) | 49.3% | 4,647 | 4,646 | 1,140 | 1,547,849 | 0.606  (0.569, 0.641) |
| 4 | 4 | 0.61676 | 72.93% | 0.618  (0.596, 0.640) | 40.9% | 2,917 | 2,917 | 458 | 400,152 | 0.654  (0.603, 0.702) |
| 5 | 5 | 0.61796 | 73.68% | 0.623  (0.600, 0.646) | 36.8% | 2,917 | 2,917 | 458 | 400,152 | 0.655  (0.600, 0.707) |
| 6 | 6 | 0.61756 | 73.43% | 0.625  (0.602, 0.647) | 38.4% | 2,915 | 2,915 | 456 | 398,030 | 0.656  (0.600, 0.707) |
| 7 | 7 | 0.62177 | 76.06% | 0.630  (0.605, 0.653) | 39.2% | 2,907 | 2,906 | 453 | 393,858 | 0.666  (0.612, 0.716) |
| 8 | 8 | 0.62777 | 79.81% | 0.626  (0.602, 0.649) | 36.4% | 2,915 | 2,914 | 456 | 398,030 | 0.649  (0.585, 0.707) |
| 9 | 9 | 0.63173 | 82.28% | 0.629  (0.604, 0.652) | 35.1% | 2,907 | 2,905 | 453 | 393,858 | 0.658  (0.601, 0.711) |
| 10 | 10 | 0.63501 | 84.33% | 0.631  (0.606, 0.655) | 36.2% | 2,907 | 2,905 | 453 | 393,858 | 0.661  (0.605, 0.714) |
| 11 | 11 | 0.63506 | 84.37% | 0.632  (0.606, 0.658) | 35.2% | 2,209 | 2,206 | 409 | 346,159 | 0.672  (0.608, 0.729) |
| 12 | 12 | 0.63776 | 86.05% | 0.634  (0.607, 0.660) | 36.0% | 2,209 | 2,206 | 409 | 346,159 | 0.673  (0.609, 0.730) |
| 13 | 13 | 0.63986 | 87.36% | 0.634  (0.608, 0.660) | 35.7% | 2,198 | 2,194 | 404 | 338,681 | 0.673  (0.611, 0.729) |
| 14 | 14 | 0.64318 | 89.43% | 0.636  (0.610, 0.661) | 34.3% | 2,138 | 2,134 | 396 | 327,940 | 0.679  (0.622, 0.730) |
| 15 | 15 | 0.64312 | 89.40% | 0.636  (0.610, 0.662) | 35.1% | 2,138 | 2,134 | 396 | 327,940 | 0.687  (0.630, 0.738) |
| 16 | 16 | 0.64422 | 90.09% | 0.635  (0.609, 0.659) | 36.3% | 2,074 | 2,070 | 393 | 323,084 | 0.675  (0.617, 0.729) |
| 17 | 17 | 0.64687 | 91.74% | 0.633  (0.606, 0.658) | 34.4% | 2,074 | 2,070 | 393 | 323,084 | 0.677  (0.618, 0.731) |
| 18 | 18 | 0.64790 | 92.38% | 0.635  (0.609, 0.661) | 36.4% | 2,023 | 2,018 | 390 | 320,077 | 0.686  (0.630, 0.738) |
| 19 | 19 | 0.64696 | 91.79% | 0.633  (0.606, 0.659) | 34.7% | 2,023 | 2,018 | 390 | 320,077 | 0.687  (0.630, 0.739) |
| 20 | 20 | 0.64822 | 92.58% | 0.632  (0.605, 0.659) | 33.8% | 2,015 | 2,010 | 387 | 316,431 | 0.690  (0.633, 0.742) |
| 21 | 21 | 0.65034 | 93.91% | 0.632  (0.605, 0.659) | 34.7% | 2,013 | 2,008 | 387 | 316,381 | 0.690  (0.633, 0.741) |
| **22** | 22 | 0.65268 | 95.37% | 0.633  (0.606, 0.660) | 35.2% | 2,011 | 2,007 | 385 | 314,419 | 0.690  (0.633, 0.742) |
| 23 | 23 | 0.65449 | 96.50% | 0.635  (0.608, 0.661) | 34.9% | 2,010 | 2,006 | 385 | 314,386 | 0.689  (0.632, 0.741) |
| 24 | 24 | 0.65407 | 96.23% | 0.634  (0.606, 0.661) | 35.6% | 2,010 | 2,006 | 385 | 314,386 | 0.690  (0.634, 0.742) |
| 25 | 25 | 0.65558 | 97.18% | 0.635  (0.608, 0.662) | 35.4% | 2,010 | 2,006 | 385 | 314,386 | 0.694  (0.636, 0.745) |
| 26 | 26 | 0.65631 | 97.63% | 0.637  (0.610, 0.663) | 35.7% | 2,008 | 2,004 | 385 | 314,326 | 0.698  (0.641, 0.749) |
| 27 | 27 | 0.65717 | 98.17% | 0.635  (0.609, 0.661) | 35.6% | 1,996 | 1,992 | 382 | 308,851 | 0.678  (0.613, 0.736) |
| 28 | 28 | 0.65749 | 98.37% | 0.634  (0.608, 0.660) | 35.7% | 1,996 | 1,992 | 382 | 308,851 | 0.679  (0.614, 0.737) |
| 29 | 29 | 0.65889 | 99.25% | 0.636  (0.610, 0.661) | 36.0% | 1,994 | 1,990 | 382 | 308,792 | 0.682  (0.618, 0.739) |
| 30 | 30 | 0.65840 | 98.94% | 0.636  (0.610, 0.661) | 35.9% | 1,994 | 1,990 | 382 | 308,792 | 0.682  (0.619, 0.739) |
| 31 | 31 | 0.65964 | 99.72% | 0.636  (0.610, 0.662) | 36.8% | 1,994 | 1,990 | 382 | 308,792 | 0.685  (0.621, 0.742) |
| 32 | 32 | 0.66052 | 100.26% | 0.636  (0.610, 0.662) | 38.4% | 1,994 | 1,985 | 382 | 308,792 | 0.684  (0.619, 0.743) |
| 33 | 33 | 0.66101 | 100.57% | 0.636  (0.609, 0.662) | 38.7% | 1,994 | 1,985 | 382 | 308,792 | 0.686  (0.622, 0.744) |
| 34 | 34 | 0.66013 | 100.02% | 0.635  (0.609, 0.661) | 38.8% | 1,994 | 1,985 | 382 | 308,792 | 0.684  (0.619, 0.742) |
| 35 | 35 | 0.66021 | 100.07% | 0.636  (0.610, 0.662) | 39.3% | 1,060 | 1,053 | 319 | 283,087 | 0.675  (0.605, 0.738) |
| 36 | 36 | 0.65984 | 99.84% | 0.637  (0.611, 0.663) | 40.0% | 947 | 940 | 279 | 222,915 | 0.683  (0.609, 0.749) |
| 37 | 37 | 0.65965 | 99.72% | 0.637  (0.611, 0.663) | 41.1% | 944 | 937 | 279 | 222,090 | 0.680  (0.607, 0.746) |
| 38 | 38 | 0.65970 | 99.75% | 0.637  (0.611, 0.663) | 41.1% | 944 | 937 | 279 | 222,090 | 0.681  (0.608, 0.746) |
| 39 | 39 | 0.65928 | 99.49% | 0.637  (0.611, 0.663) | 41.0% | 943 | 936 | 279 | 221,811 | 0.679  (0.605, 0.745) |
| 40 | 40 | 0.65923 | 99.46% | 0.637  (0.611, 0.662) | 41.6% | 937 | 930 | 277 | 218,830 | 0.678  (0.604, 0.745) |
| 41 | 41 | 0.65960 | 99.69% | 0.638  (0.612, 0.663) | 43.5% | 937 | 930 | 277 | 218,830 | 0.678  (0.603, 0.744) |
| 42 | 42 | 0.65952 | 99.64% | 0.637  (0.611, 0.662) | 43.5% | 937 | 930 | 277 | 218,830 | 0.674  (0.600, 0.741) |
| 43 | 43 | 0.65954 | 99.66% | 0.639  (0.613, 0.663) | 43.5% | 937 | 928 | 277 | 218,830 | 0.679  (0.604, 0.746) |
| 44 | 44 | 0.66004 | 99.97% | 0.638  (0.612, 0.663) | 43.5% | 937 | 928 | 277 | 218,830 | 0.677  (0.602, 0.743) |
| 45 | 45 | 0.66039 | 100.18% | 0.638  (0.612, 0.663) | 44.0% | 408 | 403 | 126 | 42,832 | 0.740  (0.656, 0.809) |
| 46 | 46 | 0.66025 | 100.10% | 0.637  (0.612, 0.662) | 47.7% | 401 | 396 | 124 | 41,420 | 0.741  (0.657, 0.810) |
| 47 | 47 | 0.66028 | 100.12% | 0.638  (0.612, 0.662) | 47.6% | 401 | 396 | 124 | 41,420 | 0.741  (0.657, 0.811) |
| 48 | 48 | 0.66052 | 100.26% | 0.638  (0.612, 0.662) | 47.6% | 401 | 396 | 124 | 41,420 | 0.741  (0.656, 0.810) |
| 49 | 49 | 0.66058 | 100.30% | 0.637  (0.612, 0.662) | 48.2% | 401 | 396 | 124 | 41,420 | 0.740  (0.655, 0.810) |
| 50 | 50 | 0.66050 | 100.25% | 0.638  (0.612, 0.662) | 48.2% | 401 | 396 | 124 | 41,420 | 0.742  (0.658, 0.810) |
| 51 | 51 | 0.66020 | 100.06% | 0.637  (0.612, 0.662) | 48.2% | 401 | 396 | 124 | 41,420 | 0.742  (0.658, 0.810) |
| 52 | 52 | 0.66022 | 100.08% | 0.638  (0.612, 0.662) | 48.9% | 400 | 395 | 124 | 41,297 | 0.742  (0.659, 0.811) |
| 53 | 53 | 0.66012 | 100.01% | 0.638  (0.612, 0.662) | 49.4% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.66009 | 100.00% | 0.638  (0.612, 0.662) | 49.4% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | c_peptide |
| 2 | thigh, waist |
| 3 | thigh, waist, wbc |
| 4 | arm, fev1, ggt, wbc |
| 5 | arm, fev1, ggt, hb, wbc |
| 6 | arm, fev1, ggt, glucose, hb, wbc |
| 7 | arm, fev1, ggt, hb, urine_albumin, urine_creatinine, wbc |
| 8 | arm, fev1, ggt, glucose, hb, rbc, rdw, wbc |
| 9 | albumin, arm, fev1, ggt, hb, rbc, urine_albumin, urine_creatinine, wbc |
| 10 | albumin, arm, fev1, ggt, hb, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 11 | albumin, alp, arm, fev1, ggt, hb, rbc, triceps, urine_albumin, urine_creatinine, wbc |
| 12 | albumin, alp, arm, fev1, ggt, hb, rbc, rdw, triceps, urine_albumin, urine_creatinine, wbc |
| 13 | albumin, alp, arm, fev1, ggt, hb, hdl, rbc, rdw, triceps, urine_albumin, urine_creatinine, wbc |
| 14 | albumin, arm, fev1, ggt, hb, hdl, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, wbc |
| 15 | albumin, alp, arm, fev1, ggt, hb, hdl, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, wbc |
| 16 | albumin, arm, crp, fev1, ggt, hb, hdl, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 17 | albumin, arm, crp, fev1, ggt, hb, hct, hdl, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 18 | albumin, alp, arm, creatinine, crp, ggt, hb, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 19 | albumin, alp, arm, creatinine, crp, ggt, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 20 | albumin, alp, arm, creatinine, crp, dbp, ggt, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 21 | albumin, alp, arm, creatinine, crp, dbp, ggt, hb, hct, hdl, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| **22** | albumin, alp, arm, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 23 | albumin, alp, arm, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 24 | albumin, alp, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 25 | albumin, alp, arm, bun, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 26 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 27 | albumin, alp, arm, bun, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 28 | albumin, alp, arm, bun, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 29 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 30 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 31 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 32 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 33 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, ldh, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 34 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 35 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 36 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 37 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tc, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tc, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tc, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tc, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tc, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tc, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tc, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, alt, arm, ast, bili, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, insulin, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, insulin, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, insulin, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, serum_tg, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
