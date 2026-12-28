# Performance at every measurement budget

> This page describes the [v2026-12-27.9 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-27.9). For the current screening through Step 13, see the [survival study](../research/README.md).

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

Gain kept is the share of the full panel’s improvement over chance in five-fold testing. We used the unrounded values for selection. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

13,443 participants · 3,610 deaths · 3,575,298 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Gain kept | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.58212 | 48.80% | 0.597  (0.574, 0.618) | 71.3% | 3,852 | 3,851 | 1,002 | 1,409,397 | 0.597  (0.554, 0.638) |
| 2 | 2 | 0.59694 | 57.60% | 0.605  (0.583, 0.627) | 44.9% | 3,757 | 3,756 | 971 | 1,329,040 | 0.623  (0.581, 0.663) |
| 3 | 3 | 0.60671 | 63.41% | 0.624  (0.602, 0.645) | 50.3% | 3,489 | 3,489 | 903 | 1,197,194 | 0.629  (0.584, 0.671) |
| 4 | 4 | 0.61944 | 70.97% | 0.622  (0.601, 0.643) | 42.5% | 3,531 | 3,530 | 903 | 1,160,694 | 0.631  (0.588, 0.673) |
| 5 | 5 | 0.62681 | 75.35% | 0.634  (0.612, 0.655) | 42.2% | 2,587 | 2,586 | 496 | 327,171 | 0.622  (0.559, 0.682) |
| 6 | 6 | 0.62794 | 76.02% | 0.636  (0.614, 0.657) | 39.6% | 2,587 | 2,586 | 496 | 327,171 | 0.624  (0.558, 0.686) |
| 7 | 7 | 0.64250 | 84.67% | 0.635  (0.613, 0.656) | 39.0% | 2,551 | 2,550 | 487 | 316,829 | 0.612  (0.549, 0.672) |
| 8 | 8 | 0.64142 | 84.04% | 0.641  (0.618, 0.663) | 37.2% | 2,455 | 2,455 | 463 | 302,021 | 0.623  (0.552, 0.689) |
| 9 | 9 | 0.64529 | 86.33% | 0.646  (0.622, 0.668) | 39.9% | 2,441 | 2,441 | 460 | 297,473 | 0.627  (0.558, 0.691) |
| 10 | 10 | 0.65472 | 91.94% | 0.647  (0.622, 0.670) | 38.5% | 2,441 | 2,441 | 460 | 297,473 | 0.628  (0.554, 0.696) |
| 11 | 11 | 0.65363 | 91.29% | 0.646  (0.621, 0.669) | 36.3% | 2,441 | 2,441 | 460 | 297,473 | 0.628  (0.552, 0.698) |
| 12 | 12 | 0.65635 | 92.90% | 0.647  (0.624, 0.669) | 37.0% | 2,441 | 2,441 | 460 | 297,473 | 0.641  (0.575, 0.702) |
| 13 | 13 | 0.65579 | 92.57% | 0.648  (0.626, 0.670) | 38.0% | 1,918 | 1,918 | 424 | 280,554 | 0.641  (0.576, 0.702) |
| 14 | 14 | 0.65696 | 93.27% | 0.649  (0.627, 0.671) | 38.1% | 1,915 | 1,915 | 424 | 280,151 | 0.644  (0.577, 0.705) |
| 15 | 15 | 0.65724 | 93.43% | 0.652  (0.629, 0.675) | 38.3% | 1,915 | 1,915 | 424 | 280,151 | 0.643  (0.571, 0.710) |
| **16** | 16 | 0.65989 | 95.01% | 0.652  (0.628, 0.675) | 37.5% | 1,903 | 1,903 | 424 | 279,605 | 0.642  (0.569, 0.708) |
| 17 | 17 | 0.66046 | 95.34% | 0.651  (0.627, 0.674) | 37.3% | 1,901 | 1,901 | 424 | 279,513 | 0.634  (0.558, 0.703) |
| 18 | 18 | 0.66285 | 96.77% | 0.652  (0.628, 0.675) | 36.7% | 1,866 | 1,866 | 419 | 273,441 | 0.636  (0.563, 0.703) |
| 19 | 19 | 0.66244 | 96.52% | 0.652  (0.628, 0.675) | 39.1% | 412 | 411 | 147 | 48,844 | 0.627  (0.507, 0.733) |
| 20 | 20 | 0.66067 | 95.47% | 0.652  (0.628, 0.675) | 40.5% | 412 | 410 | 147 | 48,844 | 0.629  (0.505, 0.738) |
| 21 | 21 | 0.66403 | 97.47% | 0.654  (0.630, 0.677) | 39.9% | 412 | 410 | 147 | 48,844 | 0.637  (0.515, 0.744) |
| 22 | 22 | 0.66401 | 97.46% | 0.654  (0.630, 0.677) | 42.5% | 412 | 410 | 147 | 48,844 | 0.632  (0.504, 0.744) |
| 23 | 23 | 0.66351 | 97.16% | 0.654  (0.631, 0.677) | 42.6% | 412 | 410 | 147 | 48,844 | 0.641  (0.518, 0.747) |
| 24 | 24 | 0.66395 | 97.42% | 0.653  (0.628, 0.677) | 37.4% | 1,848 | 1,846 | 414 | 265,741 | 0.643  (0.564, 0.715) |
| 25 | 25 | 0.66459 | 97.80% | 0.652  (0.628, 0.676) | 39.6% | 1,848 | 1,846 | 414 | 265,741 | 0.642  (0.559, 0.717) |
| 26 | 26 | 0.66484 | 97.95% | 0.652  (0.627, 0.676) | 43.1% | 866 | 865 | 321 | 223,155 | 0.633  (0.531, 0.724) |
| 27 | 27 | 0.66502 | 98.06% | 0.653  (0.629, 0.676) | 41.3% | 404 | 402 | 145 | 47,178 | 0.630  (0.506, 0.739) |
| 28 | 28 | 0.66529 | 98.22% | 0.654  (0.630, 0.677) | 41.3% | 403 | 401 | 145 | 47,034 | 0.632  (0.503, 0.746) |
| 29 | 29 | 0.66626 | 98.79% | 0.654  (0.629, 0.677) | 44.6% | 845 | 844 | 179 | 53,621 | 0.643  (0.524, 0.747) |
| 30 | 30 | 0.66600 | 98.64% | 0.652  (0.627, 0.675) | 43.1% | 845 | 844 | 179 | 53,621 | 0.641  (0.520, 0.747) |
| 31 | 31 | 0.66762 | 99.60% | 0.651  (0.627, 0.675) | 43.1% | 845 | 844 | 179 | 53,621 | 0.642  (0.521, 0.747) |
| 32 | 32 | 0.66701 | 99.24% | 0.652  (0.627, 0.676) | 43.3% | 825 | 824 | 176 | 52,582 | 0.654  (0.526, 0.763) |
| 33 | 33 | 0.66683 | 99.13% | 0.652  (0.627, 0.676) | 43.3% | 825 | 824 | 176 | 52,582 | 0.651  (0.523, 0.761) |
| 34 | 34 | 0.66642 | 98.89% | 0.652  (0.627, 0.676) | 43.3% | 825 | 824 | 176 | 52,582 | 0.651  (0.526, 0.759) |
| 35 | 35 | 0.66684 | 99.14% | 0.651  (0.626, 0.675) | 45.5% | 398 | 397 | 142 | 45,556 | 0.642  (0.489, 0.770) |
| 36 | 36 | 0.66732 | 99.43% | 0.652  (0.627, 0.676) | 45.8% | 398 | 397 | 142 | 45,556 | 0.644  (0.495, 0.770) |
| 37 | 37 | 0.66705 | 99.26% | 0.652  (0.627, 0.676) | 44.9% | 398 | 397 | 142 | 45,556 | 0.642  (0.493, 0.768) |
| 38 | 38 | 0.66707 | 99.27% | 0.652  (0.627, 0.677) | 44.9% | 398 | 397 | 142 | 45,556 | 0.641  (0.489, 0.769) |
| 39 | 39 | 0.66704 | 99.26% | 0.653  (0.628, 0.677) | 45.7% | 397 | 395 | 142 | 45,415 | 0.650  (0.499, 0.776) |
| 40 | 40 | 0.66685 | 99.14% | 0.653  (0.627, 0.677) | 46.5% | 383 | 381 | 135 | 41,735 | 0.652  (0.498, 0.779) |
| 41 | 41 | 0.66694 | 99.20% | 0.652  (0.628, 0.676) | 47.0% | 330 | 328 | 112 | 30,026 | 0.640  (0.491, 0.766) |
| 42 | 42 | 0.66685 | 99.14% | 0.653  (0.628, 0.678) | 46.4% | 383 | 381 | 135 | 41,735 | 0.656  (0.505, 0.781) |
| 43 | 43 | 0.66694 | 99.19% | 0.653  (0.629, 0.677) | 46.9% | 330 | 328 | 112 | 30,026 | 0.641  (0.492, 0.767) |
| 44 | 44 | 0.66680 | 99.11% | 0.653  (0.628, 0.677) | 46.8% | 330 | 328 | 112 | 30,026 | 0.636  (0.488, 0.762) |
| 45 | 45 | 0.66736 | 99.44% | 0.654  (0.629, 0.677) | 46.8% | 330 | 328 | 112 | 30,026 | 0.645  (0.498, 0.768) |
| 46 | 46 | 0.66795 | 99.80% | 0.653  (0.628, 0.677) | 46.6% | 330 | 328 | 112 | 30,026 | 0.635  (0.488, 0.760) |
| 47 | 47 | 0.66815 | 99.92% | 0.653  (0.628, 0.677) | 47.3% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.66823 | 99.97% | 0.653  (0.628, 0.677) | 47.9% | 0 | 0 | 0 | 0 | — |
| 49 | 49 | 0.66815 | 99.91% | 0.653  (0.628, 0.677) | 47.8% | 0 | 0 | 0 | 0 | — |
| 50 | 50 | 0.66829 | 100.00% | 0.653  (0.628, 0.677) | 48.4% | 0 | 0 | 0 | 0 | — |
| 51 | 51 | 0.66820 | 99.95% | 0.653  (0.628, 0.677) | 48.3% | 0 | 0 | 0 | 0 | — |
| 52 | 52 | 0.66833 | 100.02% | 0.653  (0.628, 0.677) | 48.2% | 0 | 0 | 0 | 0 | — |
| 53 | 53 | 0.66812 | 99.90% | 0.653  (0.629, 0.677) | 48.5% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.66823 | 99.96% | 0.653  (0.628, 0.677) | 48.8% | 0 | 0 | 0 | 0 | — |
| 55 | 55 | 0.66829 | 100.00% | 0.653  (0.628, 0.678) | 48.8% | 0 | 0 | 0 | 0 | — |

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
| **16** | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, urine_albumin, urine_creatinine, wbc |
| 17 | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, urine_albumin, urine_creatinine, wbc |
| 18 | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 19 | a1c, albumin, alp, arm, bun, c_peptide, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 20 | a1c, albumin, alp, arm, bun, c_peptide, crp, fev1, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 21 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 22 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, fvc, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 23 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, fvc, ggt, hct, ldh, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 24 | a1c, albumin, alp, arm, bun, creatinine, crp, fev1, ggt, hct, height, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 25 | a1c, albumin, alp, arm, bun, creatinine, crp, fev1, fvc, ggt, hct, height, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 26 | a1c, albumin, alp, arm, bun, creatinine, crp, fev1, fvc, ggt, hct, height, hip, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 27 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, dbp, fev1, fvc, ggt, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 28 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, folate, fvc, ggt, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 29 | a1c, albumin, alp, arm, bun, creatinine, crp, fev1, folate, fpg, fvc, ggt, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 30 | a1c, albumin, alp, arm, bun, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 31 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 32 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 33 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, ldh, lymph_pct, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 34 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 35 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 36 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 37 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | a1c, albumin, alp, arm, bili, bun, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | a1c, albumin, alp, arm, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | a1c, albumin, alp, arm, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | a1c, albumin, alp, arm, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 55 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

## Women

15,010 participants · 2,910 deaths · 3,770,959 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Gain kept | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.56998 | 43.75% | 0.559  (0.538, 0.580) | 52.1% | 7,186 | 7,186 | 1,502 | 1,827,031 | 0.552  (0.524, 0.581) |
| 2 | 2 | 0.58961 | 56.03% | 0.582  (0.559, 0.604) | 58.5% | 4,848 | 4,847 | 1,196 | 1,696,372 | 0.571  (0.536, 0.606) |
| 3 | 3 | 0.60081 | 63.03% | 0.605  (0.583, 0.626) | 49.3% | 4,647 | 4,646 | 1,140 | 1,547,849 | 0.605  (0.568, 0.641) |
| 4 | 4 | 0.61722 | 73.29% | 0.618  (0.596, 0.640) | 40.9% | 2,917 | 2,917 | 458 | 400,152 | 0.654  (0.603, 0.701) |
| 5 | 5 | 0.61817 | 73.89% | 0.623  (0.600, 0.645) | 36.8% | 2,917 | 2,917 | 458 | 400,152 | 0.655  (0.600, 0.707) |
| 6 | 6 | 0.61720 | 73.28% | 0.625  (0.602, 0.647) | 38.4% | 2,915 | 2,915 | 456 | 398,030 | 0.655  (0.600, 0.707) |
| 7 | 7 | 0.62179 | 76.15% | 0.622  (0.600, 0.645) | 35.1% | 2,915 | 2,914 | 456 | 398,030 | 0.648  (0.588, 0.704) |
| 8 | 8 | 0.62841 | 80.29% | 0.626  (0.603, 0.650) | 36.4% | 2,915 | 2,914 | 456 | 398,030 | 0.649  (0.585, 0.707) |
| 9 | 9 | 0.63120 | 82.04% | 0.629  (0.604, 0.652) | 35.1% | 2,907 | 2,905 | 453 | 393,858 | 0.658  (0.601, 0.711) |
| 10 | 10 | 0.63520 | 84.53% | 0.631  (0.606, 0.655) | 36.2% | 2,907 | 2,905 | 453 | 393,858 | 0.661  (0.605, 0.713) |
| 11 | 11 | 0.63483 | 84.31% | 0.632  (0.606, 0.658) | 35.2% | 2,209 | 2,206 | 409 | 346,159 | 0.672  (0.608, 0.729) |
| 12 | 12 | 0.63844 | 86.56% | 0.634  (0.607, 0.660) | 36.0% | 2,209 | 2,206 | 409 | 346,159 | 0.673  (0.609, 0.730) |
| 13 | 13 | 0.64046 | 87.82% | 0.635  (0.608, 0.661) | 35.7% | 2,198 | 2,194 | 404 | 338,681 | 0.672  (0.610, 0.729) |
| 14 | 14 | 0.64209 | 88.84% | 0.636  (0.610, 0.661) | 34.3% | 2,138 | 2,134 | 396 | 327,940 | 0.679  (0.622, 0.730) |
| 15 | 15 | 0.64423 | 90.18% | 0.636  (0.609, 0.662) | 35.0% | 2,084 | 2,080 | 393 | 324,711 | 0.687  (0.633, 0.737) |
| 16 | 16 | 0.64576 | 91.14% | 0.637  (0.610, 0.662) | 36.0% | 2,025 | 2,021 | 391 | 321,459 | 0.685  (0.630, 0.735) |
| 17 | 17 | 0.64747 | 92.20% | 0.637  (0.611, 0.663) | 35.6% | 2,025 | 2,020 | 391 | 321,459 | 0.688  (0.633, 0.737) |
| 18 | 18 | 0.64694 | 91.87% | 0.636  (0.610, 0.661) | 34.5% | 2,017 | 2,012 | 388 | 317,806 | 0.689  (0.632, 0.741) |
| 19 | 19 | 0.64846 | 92.82% | 0.633  (0.606, 0.659) | 34.7% | 2,023 | 2,018 | 390 | 320,077 | 0.687  (0.630, 0.738) |
| 20 | 20 | 0.65109 | 94.47% | 0.632  (0.605, 0.658) | 33.8% | 2,015 | 2,010 | 387 | 316,431 | 0.690  (0.632, 0.742) |
| 21 | 21 | 0.65183 | 94.93% | 0.634  (0.607, 0.660) | 34.9% | 2,013 | 2,009 | 385 | 314,469 | 0.696  (0.640, 0.747) |
| **22** | 22 | 0.65371 | 96.11% | 0.632  (0.605, 0.659) | 35.1% | 2,013 | 2,009 | 385 | 314,469 | 0.694  (0.636, 0.746) |
| 23 | 23 | 0.65416 | 96.39% | 0.634  (0.607, 0.661) | 34.9% | 2,012 | 2,008 | 385 | 314,436 | 0.690  (0.632, 0.743) |
| 24 | 24 | 0.65443 | 96.56% | 0.634  (0.606, 0.661) | 35.6% | 2,010 | 2,006 | 385 | 314,386 | 0.690  (0.634, 0.742) |
| 25 | 25 | 0.65522 | 97.05% | 0.635  (0.608, 0.662) | 35.4% | 2,010 | 2,006 | 385 | 314,386 | 0.693  (0.636, 0.745) |
| 26 | 26 | 0.65610 | 97.60% | 0.637  (0.610, 0.663) | 35.7% | 2,008 | 2,004 | 385 | 314,326 | 0.698  (0.641, 0.749) |
| 27 | 27 | 0.65703 | 98.18% | 0.635  (0.609, 0.661) | 35.6% | 1,996 | 1,992 | 382 | 308,851 | 0.677  (0.613, 0.736) |
| 28 | 28 | 0.65803 | 98.81% | 0.634  (0.608, 0.660) | 35.7% | 1,996 | 1,992 | 382 | 308,851 | 0.678  (0.613, 0.737) |
| 29 | 29 | 0.65844 | 99.07% | 0.636  (0.609, 0.661) | 36.0% | 1,994 | 1,990 | 382 | 308,792 | 0.682  (0.618, 0.739) |
| 30 | 30 | 0.65895 | 99.39% | 0.636  (0.609, 0.661) | 35.9% | 1,994 | 1,990 | 382 | 308,792 | 0.682  (0.619, 0.738) |
| 31 | 31 | 0.65950 | 99.73% | 0.636  (0.610, 0.662) | 36.8% | 1,994 | 1,990 | 382 | 308,792 | 0.684  (0.621, 0.742) |
| 32 | 32 | 0.66052 | 100.36% | 0.636  (0.610, 0.662) | 38.4% | 1,994 | 1,985 | 382 | 308,792 | 0.684  (0.619, 0.743) |
| 33 | 33 | 0.66093 | 100.62% | 0.636  (0.610, 0.661) | 38.6% | 1,994 | 1,985 | 382 | 308,792 | 0.683  (0.617, 0.742) |
| 34 | 34 | 0.66012 | 100.11% | 0.637  (0.610, 0.662) | 39.4% | 947 | 940 | 279 | 222,915 | 0.681  (0.606, 0.748) |
| 35 | 35 | 0.66008 | 100.09% | 0.637  (0.611, 0.663) | 39.8% | 947 | 940 | 279 | 222,915 | 0.683  (0.610, 0.749) |
| 36 | 36 | 0.65979 | 99.91% | 0.637  (0.611, 0.663) | 40.0% | 947 | 940 | 279 | 222,915 | 0.683  (0.609, 0.749) |
| 37 | 37 | 0.65957 | 99.77% | 0.637  (0.611, 0.663) | 41.1% | 944 | 937 | 279 | 222,090 | 0.679  (0.606, 0.745) |
| 38 | 38 | 0.65902 | 99.43% | 0.636  (0.610, 0.662) | 43.9% | 412 | 408 | 126 | 43,327 | 0.731  (0.647, 0.801) |
| 39 | 39 | 0.65923 | 99.56% | 0.636  (0.610, 0.662) | 44.7% | 410 | 406 | 126 | 43,080 | 0.729  (0.645, 0.800) |
| 40 | 40 | 0.65940 | 99.66% | 0.637  (0.611, 0.662) | 46.4% | 410 | 406 | 126 | 43,080 | 0.728  (0.645, 0.797) |
| 41 | 41 | 0.65940 | 99.67% | 0.637  (0.612, 0.662) | 44.7% | 410 | 405 | 126 | 43,080 | 0.731  (0.648, 0.801) |
| 42 | 42 | 0.65954 | 99.76% | 0.638  (0.612, 0.662) | 46.4% | 410 | 405 | 126 | 43,080 | 0.730  (0.647, 0.800) |
| 43 | 43 | 0.66001 | 100.05% | 0.638  (0.612, 0.662) | 46.3% | 410 | 405 | 126 | 43,080 | 0.732  (0.648, 0.803) |
| 44 | 44 | 0.66007 | 100.09% | 0.637  (0.612, 0.662) | 46.2% | 410 | 405 | 126 | 43,080 | 0.728  (0.641, 0.800) |
| 45 | 45 | 0.66036 | 100.26% | 0.637  (0.612, 0.662) | 46.2% | 410 | 405 | 126 | 43,080 | 0.731  (0.643, 0.803) |
| 46 | 46 | 0.66034 | 100.25% | 0.637  (0.612, 0.662) | 46.8% | 410 | 405 | 126 | 43,080 | 0.730  (0.643, 0.803) |
| 47 | 47 | 0.66027 | 100.21% | 0.637  (0.612, 0.662) | 46.8% | 410 | 405 | 126 | 43,080 | 0.732  (0.645, 0.804) |
| 48 | 48 | 0.66013 | 100.12% | 0.637  (0.612, 0.662) | 46.8% | 410 | 405 | 126 | 43,080 | 0.733  (0.648, 0.803) |
| 49 | 49 | 0.66002 | 100.05% | 0.637  (0.612, 0.662) | 46.8% | 410 | 405 | 126 | 43,080 | 0.734  (0.649, 0.804) |
| 50 | 50 | 0.66000 | 100.04% | 0.638  (0.612, 0.662) | 47.7% | 409 | 404 | 126 | 42,955 | 0.734  (0.649, 0.804) |
| 51 | 51 | 0.65994 | 100.00% | 0.638  (0.612, 0.662) | 48.2% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | crp |
| 2 | thigh, waist |
| 3 | thigh, waist, wbc |
| 4 | arm, fev1, ggt, wbc |
| 5 | arm, fev1, ggt, hb, wbc |
| 6 | arm, fev1, ggt, glucose, hb, wbc |
| 7 | arm, fev1, ggt, glucose, hb, rbc, wbc |
| 8 | arm, fev1, ggt, glucose, hb, rbc, rdw, wbc |
| 9 | albumin, arm, fev1, ggt, hb, rbc, urine_albumin, urine_creatinine, wbc |
| 10 | albumin, arm, fev1, ggt, hb, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 11 | albumin, alp, arm, fev1, ggt, hb, rbc, triceps, urine_albumin, urine_creatinine, wbc |
| 12 | albumin, alp, arm, fev1, ggt, hb, rbc, rdw, triceps, urine_albumin, urine_creatinine, wbc |
| 13 | albumin, alp, arm, fev1, ggt, hb, hdl, rbc, rdw, triceps, urine_albumin, urine_creatinine, wbc |
| 14 | albumin, arm, fev1, ggt, hb, hdl, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, wbc |
| 15 | albumin, alp, arm, ggt, hb, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, wbc |
| 16 | albumin, alp, arm, ggt, hb, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 17 | albumin, alp, arm, creatinine, ggt, hb, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 18 | albumin, alp, arm, creatinine, dbp, ggt, hb, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 19 | albumin, alp, arm, creatinine, crp, ggt, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 20 | albumin, alp, arm, creatinine, crp, dbp, ggt, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 21 | albumin, alp, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| **22** | albumin, alp, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 23 | albumin, alp, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, iron, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 24 | albumin, alp, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 25 | albumin, alp, arm, bun, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 26 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 27 | albumin, alp, arm, bun, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 28 | albumin, alp, arm, bun, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 29 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 30 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 31 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 32 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 33 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 34 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 35 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 36 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 37 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, alt, arm, ast, bun, c_peptide, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, alt, arm, ast, bun, c_peptide, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, alt, arm, ast, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, alt, arm, ast, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, alt, arm, ast, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, insulin, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, alt, arm, ast, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, insulin, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
