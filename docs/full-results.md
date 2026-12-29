# Performance at every measurement budget

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

Gain kept is the share of the full panel’s improvement over chance in five-fold testing. We used the unrounded values for selection. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

13,443 participants · 3,610 deaths · 3,575,298 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Gain kept | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.58241 | 48.87% | 0.597  (0.575, 0.619) | 71.3% | 3,852 | 3,851 | 1,002 | 1,409,397 | 0.597  (0.554, 0.638) |
| 2 | 2 | 0.59689 | 57.46% | 0.606  (0.583, 0.627) | 44.9% | 3,757 | 3,756 | 971 | 1,329,040 | 0.622  (0.580, 0.663) |
| 3 | 3 | 0.60483 | 62.17% | 0.624  (0.602, 0.645) | 50.3% | 3,489 | 3,489 | 903 | 1,197,194 | 0.629  (0.584, 0.671) |
| 4 | 4 | 0.61462 | 67.98% | 0.622  (0.601, 0.643) | 42.5% | 3,531 | 3,530 | 903 | 1,160,694 | 0.632  (0.588, 0.673) |
| 5 | 5 | 0.62715 | 75.41% | 0.634  (0.612, 0.655) | 42.2% | 2,587 | 2,586 | 496 | 327,171 | 0.622  (0.558, 0.682) |
| 6 | 6 | 0.62830 | 76.09% | 0.635  (0.614, 0.657) | 39.6% | 2,587 | 2,586 | 496 | 327,171 | 0.624  (0.558, 0.686) |
| 7 | 7 | 0.64322 | 84.94% | 0.635  (0.613, 0.656) | 39.0% | 2,551 | 2,550 | 487 | 316,829 | 0.612  (0.549, 0.672) |
| 8 | 8 | 0.64627 | 86.75% | 0.641  (0.618, 0.663) | 37.2% | 2,455 | 2,455 | 463 | 302,021 | 0.623  (0.553, 0.689) |
| 9 | 9 | 0.64572 | 86.42% | 0.646  (0.622, 0.668) | 39.9% | 2,441 | 2,441 | 460 | 297,473 | 0.627  (0.558, 0.691) |
| 10 | 10 | 0.65518 | 92.03% | 0.647  (0.623, 0.670) | 38.5% | 2,441 | 2,441 | 460 | 297,473 | 0.628  (0.554, 0.696) |
| 11 | 11 | 0.65544 | 92.19% | 0.646  (0.621, 0.669) | 36.3% | 2,441 | 2,441 | 460 | 297,473 | 0.628  (0.552, 0.698) |
| 12 | 12 | 0.65583 | 92.41% | 0.647  (0.624, 0.669) | 37.0% | 2,441 | 2,441 | 460 | 297,473 | 0.641  (0.575, 0.702) |
| 13 | 13 | 0.65617 | 92.62% | 0.648  (0.626, 0.670) | 38.0% | 1,918 | 1,918 | 424 | 280,554 | 0.642  (0.577, 0.702) |
| 14 | 14 | 0.65727 | 93.27% | 0.652  (0.628, 0.676) | 37.8% | 1,915 | 1,915 | 424 | 280,151 | 0.635  (0.554, 0.709) |
| 15 | 15 | 0.65747 | 93.39% | 0.653  (0.629, 0.675) | 38.3% | 1,915 | 1,915 | 424 | 280,151 | 0.643  (0.571, 0.710) |
| 16 | 16 | 0.65995 | 94.86% | 0.652  (0.629, 0.675) | 37.5% | 1,903 | 1,903 | 424 | 279,605 | 0.642  (0.569, 0.709) |
| **17** | 17 | 0.66048 | 95.17% | 0.651  (0.627, 0.675) | 37.3% | 1,901 | 1,901 | 424 | 279,513 | 0.634  (0.558, 0.704) |
| 18 | 18 | 0.66252 | 96.39% | 0.652  (0.628, 0.675) | 36.7% | 1,866 | 1,866 | 419 | 273,441 | 0.636  (0.564, 0.703) |
| 19 | 19 | 0.66286 | 96.59% | 0.652  (0.628, 0.675) | 39.1% | 412 | 411 | 147 | 48,844 | 0.627  (0.507, 0.734) |
| 20 | 20 | 0.66278 | 96.53% | 0.652  (0.628, 0.675) | 40.5% | 412 | 410 | 147 | 48,844 | 0.629  (0.505, 0.738) |
| 21 | 21 | 0.66529 | 98.03% | 0.654  (0.631, 0.677) | 39.9% | 412 | 410 | 147 | 48,844 | 0.637  (0.515, 0.744) |
| 22 | 22 | 0.66572 | 98.28% | 0.654  (0.630, 0.677) | 42.5% | 412 | 410 | 147 | 48,844 | 0.633  (0.506, 0.743) |
| 23 | 23 | 0.66596 | 98.42% | 0.654  (0.631, 0.677) | 42.6% | 412 | 410 | 147 | 48,844 | 0.639  (0.518, 0.744) |
| 24 | 24 | 0.66626 | 98.60% | 0.655  (0.631, 0.677) | 42.5% | 412 | 410 | 147 | 48,844 | 0.646  (0.523, 0.752) |
| 25 | 25 | 0.66611 | 98.51% | 0.655  (0.632, 0.678) | 42.5% | 411 | 409 | 147 | 48,698 | 0.644  (0.510, 0.758) |
| 26 | 26 | 0.66657 | 98.78% | 0.653  (0.629, 0.676) | 40.7% | 411 | 409 | 147 | 48,698 | 0.641  (0.509, 0.755) |
| 27 | 27 | 0.66505 | 97.88% | 0.654  (0.630, 0.677) | 43.9% | 404 | 402 | 144 | 46,914 | 0.637  (0.503, 0.753) |
| 28 | 28 | 0.66623 | 98.58% | 0.654  (0.630, 0.677) | 41.4% | 403 | 401 | 145 | 47,034 | 0.630  (0.500, 0.743) |
| 29 | 29 | 0.66685 | 98.95% | 0.652  (0.628, 0.676) | 39.9% | 403 | 401 | 145 | 47,034 | 0.629  (0.497, 0.743) |
| 30 | 30 | 0.66720 | 99.16% | 0.651  (0.627, 0.675) | 41.9% | 400 | 398 | 143 | 46,095 | 0.631  (0.488, 0.753) |
| 31 | 31 | 0.66704 | 99.06% | 0.651  (0.626, 0.675) | 42.0% | 400 | 398 | 143 | 46,095 | 0.630  (0.485, 0.754) |
| 32 | 32 | 0.66696 | 99.02% | 0.651  (0.626, 0.675) | 42.0% | 400 | 398 | 143 | 46,095 | 0.629  (0.486, 0.753) |
| 33 | 33 | 0.66672 | 98.87% | 0.652  (0.627, 0.676) | 42.2% | 399 | 397 | 142 | 45,696 | 0.638  (0.491, 0.763) |
| 34 | 34 | 0.66696 | 99.01% | 0.652  (0.627, 0.676) | 44.9% | 398 | 397 | 142 | 45,556 | 0.648  (0.495, 0.775) |
| 35 | 35 | 0.66656 | 98.78% | 0.652  (0.626, 0.676) | 44.9% | 398 | 397 | 142 | 45,556 | 0.642  (0.489, 0.770) |
| 36 | 36 | 0.66740 | 99.28% | 0.652  (0.627, 0.676) | 45.8% | 397 | 395 | 142 | 45,415 | 0.648  (0.495, 0.775) |
| 37 | 37 | 0.66745 | 99.31% | 0.652  (0.627, 0.677) | 44.9% | 397 | 395 | 142 | 45,415 | 0.646  (0.493, 0.774) |
| 38 | 38 | 0.66780 | 99.51% | 0.653  (0.628, 0.677) | 45.2% | 397 | 395 | 142 | 45,415 | 0.648  (0.496, 0.774) |
| 39 | 39 | 0.66765 | 99.43% | 0.653  (0.628, 0.678) | 45.2% | 397 | 395 | 142 | 45,415 | 0.650  (0.497, 0.777) |
| 40 | 40 | 0.66761 | 99.40% | 0.653  (0.628, 0.677) | 45.8% | 342 | 340 | 118 | 32,716 | 0.637  (0.489, 0.762) |
| 41 | 41 | 0.66814 | 99.71% | 0.653  (0.628, 0.677) | 46.5% | 330 | 328 | 112 | 30,026 | 0.637  (0.486, 0.765) |
| 42 | 42 | 0.66781 | 99.52% | 0.654  (0.630, 0.678) | 45.8% | 342 | 340 | 118 | 32,716 | 0.640  (0.494, 0.763) |
| 43 | 43 | 0.66849 | 99.93% | 0.654  (0.629, 0.678) | 46.5% | 330 | 328 | 112 | 30,026 | 0.641  (0.494, 0.766) |
| 44 | 44 | 0.66879 | 100.10% | 0.654  (0.629, 0.678) | 46.3% | 330 | 328 | 112 | 30,026 | 0.634  (0.487, 0.760) |
| 45 | 45 | 0.66913 | 100.30% | 0.654  (0.629, 0.678) | 47.0% | 0 | 0 | 0 | 0 | — |
| 46 | 46 | 0.66892 | 100.18% | 0.654  (0.629, 0.678) | 46.9% | 0 | 0 | 0 | 0 | — |
| 47 | 47 | 0.66860 | 99.99% | 0.654  (0.629, 0.678) | 47.6% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.66876 | 100.08% | 0.653  (0.628, 0.677) | 47.5% | 0 | 0 | 0 | 0 | — |
| 49 | 49 | 0.66873 | 100.06% | 0.653  (0.628, 0.677) | 48.2% | 0 | 0 | 0 | 0 | — |
| 50 | 50 | 0.66869 | 100.04% | 0.654  (0.629, 0.678) | 48.9% | 0 | 0 | 0 | 0 | — |
| 51 | 51 | 0.66885 | 100.14% | 0.654  (0.629, 0.678) | 48.8% | 0 | 0 | 0 | 0 | — |
| 52 | 52 | 0.66852 | 99.94% | 0.654  (0.629, 0.678) | 48.9% | 0 | 0 | 0 | 0 | — |
| 53 | 53 | 0.66844 | 99.89% | 0.654  (0.629, 0.678) | 49.2% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.66864 | 100.01% | 0.654  (0.629, 0.678) | 49.5% | 0 | 0 | 0 | 0 | — |
| 55 | 55 | 0.66870 | 100.05% | 0.654  (0.629, 0.678) | 49.3% | 0 | 0 | 0 | 0 | — |
| 56 | 56 | 0.66862 | 100.00% | 0.654  (0.629, 0.678) | 49.2% | 0 | 0 | 0 | 0 | — |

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
| 14 | a1c, albumin, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 15 | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 16 | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, urine_albumin, urine_creatinine, wbc |
| **17** | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, urine_albumin, urine_creatinine, wbc |
| 18 | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 19 | a1c, albumin, alp, arm, bun, c_peptide, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 20 | a1c, albumin, alp, arm, bun, c_peptide, crp, fev1, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 21 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 22 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, dbp, fev1, fvc, ggt, hct, pef, pulse, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 23 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, dbp, fev1, fvc, ggt, hct, ldh, pef, pulse, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 24 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, dbp, fev1, fvc, ggt, hct, ldh, pef, phosphorus, pulse, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 25 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, folate, fvc, ggt, hct, ldh, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 26 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, folate, fvc, ggt, hb, hct, ldh, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 27 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, fvc, ggt, hct, height, hip, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 28 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, folate, fvc, ggt, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 29 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, folate, fvc, ggt, hb, hct, height, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 30 | a1c, albumin, alp, arm, bun, c_peptide, creatinine, crp, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 31 | a1c, albumin, alp, arm, bun, c_peptide, chloride, creatinine, crp, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 32 | a1c, albumin, alp, arm, bun, c_peptide, chloride, creatinine, crp, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 33 | a1c, albumin, alp, arm, bun, c_peptide, chloride, creatinine, crp, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 34 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 35 | a1c, albumin, alp, arm, bun, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 36 | a1c, albumin, alp, arm, bun, c_peptide, chloride, creatinine, crp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 37 | a1c, albumin, alp, arm, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | a1c, albumin, alp, arm, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | a1c, albumin, alp, arm, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | a1c, albumin, alp, arm, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | a1c, albumin, alp, arm, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, suprailiac, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 55 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 56 | a1c, albumin, alp, alt, arm, ast, b12, bili, bun, c_peptide, chloride, creatinine, crp, dbp, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, other_grip, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, response, sbp, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

## Women

15,010 participants · 2,910 deaths · 3,770,959 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Gain kept | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.56103 | 38.48% | 0.550  (0.527, 0.574) | 87.8% | 1,838 | 1,838 | 488 | 333,721 | 0.553  (0.495, 0.610) |
| 2 | 2 | 0.60045 | 63.33% | 0.582  (0.560, 0.605) | 58.5% | 4,848 | 4,847 | 1,196 | 1,696,372 | 0.571  (0.536, 0.605) |
| 3 | 3 | 0.60062 | 63.44% | 0.605  (0.584, 0.627) | 49.3% | 4,647 | 4,646 | 1,140 | 1,547,849 | 0.605  (0.568, 0.641) |
| 4 | 4 | 0.61203 | 70.63% | 0.618  (0.596, 0.640) | 40.9% | 2,917 | 2,917 | 458 | 400,152 | 0.654  (0.603, 0.701) |
| 5 | 5 | 0.61737 | 74.00% | 0.624  (0.601, 0.646) | 36.8% | 2,917 | 2,917 | 458 | 400,152 | 0.657  (0.601, 0.708) |
| 6 | 6 | 0.61889 | 74.96% | 0.625  (0.602, 0.648) | 38.4% | 2,915 | 2,915 | 456 | 398,030 | 0.655  (0.599, 0.707) |
| 7 | 7 | 0.62429 | 78.36% | 0.623  (0.600, 0.645) | 35.1% | 2,915 | 2,914 | 456 | 398,030 | 0.649  (0.590, 0.705) |
| 8 | 8 | 0.62729 | 80.25% | 0.626  (0.603, 0.650) | 36.4% | 2,915 | 2,914 | 456 | 398,030 | 0.649  (0.587, 0.707) |
| 9 | 9 | 0.62952 | 81.65% | 0.629  (0.604, 0.653) | 35.1% | 2,907 | 2,905 | 453 | 393,858 | 0.659  (0.603, 0.711) |
| 10 | 10 | 0.63479 | 84.98% | 0.631  (0.606, 0.655) | 36.2% | 2,907 | 2,905 | 453 | 393,858 | 0.663  (0.608, 0.713) |
| 11 | 11 | 0.63437 | 84.71% | 0.632  (0.606, 0.658) | 35.2% | 2,209 | 2,206 | 409 | 346,159 | 0.672  (0.609, 0.729) |
| 12 | 12 | 0.63519 | 85.23% | 0.634  (0.607, 0.660) | 36.0% | 2,209 | 2,206 | 409 | 346,159 | 0.674  (0.611, 0.731) |
| 13 | 13 | 0.63838 | 87.24% | 0.635  (0.608, 0.661) | 35.7% | 2,198 | 2,194 | 404 | 338,681 | 0.673  (0.612, 0.729) |
| 14 | 14 | 0.64098 | 88.88% | 0.636  (0.610, 0.662) | 34.3% | 2,138 | 2,134 | 396 | 327,940 | 0.679  (0.623, 0.730) |
| 15 | 15 | 0.64252 | 89.85% | 0.637  (0.610, 0.663) | 35.1% | 2,138 | 2,134 | 396 | 327,940 | 0.687  (0.631, 0.738) |
| 16 | 16 | 0.64352 | 90.48% | 0.635  (0.609, 0.660) | 36.3% | 2,074 | 2,070 | 393 | 323,084 | 0.675  (0.617, 0.728) |
| 17 | 17 | 0.64623 | 92.19% | 0.633  (0.606, 0.659) | 34.4% | 2,074 | 2,070 | 393 | 323,084 | 0.677  (0.618, 0.730) |
| 18 | 18 | 0.64627 | 92.22% | 0.635  (0.608, 0.661) | 34.8% | 2,074 | 2,070 | 393 | 323,084 | 0.686  (0.628, 0.738) |
| 19 | 19 | 0.64772 | 93.13% | 0.634  (0.606, 0.660) | 34.7% | 2,023 | 2,018 | 390 | 320,077 | 0.687  (0.630, 0.739) |
| 20 | 20 | 0.64947 | 94.23% | 0.633  (0.606, 0.659) | 33.8% | 2,015 | 2,010 | 387 | 316,431 | 0.691  (0.632, 0.744) |
| **21** | 21 | 0.65120 | 95.32% | 0.635  (0.608, 0.661) | 34.9% | 2,013 | 2,009 | 385 | 314,469 | 0.697  (0.642, 0.748) |
| 22 | 22 | 0.65216 | 95.93% | 0.634  (0.606, 0.660) | 35.1% | 2,013 | 2,009 | 385 | 314,469 | 0.698  (0.641, 0.750) |
| 23 | 23 | 0.65386 | 97.00% | 0.635  (0.608, 0.662) | 34.9% | 2,012 | 2,008 | 385 | 314,436 | 0.696  (0.637, 0.749) |
| 24 | 24 | 0.65501 | 97.73% | 0.635  (0.608, 0.662) | 35.6% | 2,010 | 2,006 | 385 | 314,386 | 0.694  (0.638, 0.746) |
| 25 | 25 | 0.65577 | 98.20% | 0.637  (0.610, 0.663) | 35.4% | 2,010 | 2,006 | 385 | 314,386 | 0.697  (0.640, 0.750) |
| 26 | 26 | 0.65653 | 98.68% | 0.638  (0.612, 0.664) | 35.7% | 2,008 | 2,004 | 385 | 314,326 | 0.701  (0.643, 0.752) |
| 27 | 27 | 0.65693 | 98.93% | 0.637  (0.611, 0.662) | 35.6% | 1,996 | 1,992 | 382 | 308,851 | 0.681  (0.617, 0.739) |
| 28 | 28 | 0.65804 | 99.63% | 0.638  (0.613, 0.663) | 35.9% | 1,994 | 1,990 | 382 | 308,792 | 0.686  (0.624, 0.742) |
| 29 | 29 | 0.65885 | 100.15% | 0.637  (0.611, 0.663) | 36.0% | 1,994 | 1,990 | 382 | 308,792 | 0.687  (0.625, 0.744) |
| 30 | 30 | 0.65909 | 100.30% | 0.637  (0.612, 0.662) | 35.9% | 1,994 | 1,990 | 382 | 308,792 | 0.688  (0.626, 0.744) |
| 31 | 31 | 0.65891 | 100.18% | 0.638  (0.612, 0.663) | 36.8% | 1,994 | 1,990 | 382 | 308,792 | 0.690  (0.628, 0.746) |
| 32 | 32 | 0.65928 | 100.42% | 0.638  (0.612, 0.663) | 38.4% | 1,994 | 1,985 | 382 | 308,792 | 0.690  (0.626, 0.747) |
| 33 | 33 | 0.66014 | 100.96% | 0.638  (0.611, 0.663) | 38.7% | 1,994 | 1,985 | 382 | 308,792 | 0.690  (0.627, 0.747) |
| 34 | 34 | 0.65903 | 100.26% | 0.637  (0.611, 0.663) | 38.8% | 1,994 | 1,985 | 382 | 308,792 | 0.689  (0.625, 0.746) |
| 35 | 35 | 0.65944 | 100.52% | 0.638  (0.612, 0.664) | 39.6% | 947 | 940 | 279 | 222,915 | 0.686  (0.610, 0.753) |
| 36 | 36 | 0.65858 | 99.97% | 0.639  (0.613, 0.664) | 40.0% | 947 | 940 | 279 | 222,915 | 0.690  (0.617, 0.754) |
| 37 | 37 | 0.65871 | 100.06% | 0.639  (0.613, 0.664) | 41.1% | 944 | 937 | 279 | 222,090 | 0.686  (0.613, 0.751) |
| 38 | 38 | 0.65844 | 99.89% | 0.638  (0.612, 0.663) | 44.9% | 405 | 401 | 124 | 41,907 | 0.742  (0.661, 0.810) |
| 39 | 39 | 0.65818 | 99.72% | 0.638  (0.613, 0.663) | 45.7% | 403 | 399 | 124 | 41,664 | 0.740  (0.659, 0.808) |
| 40 | 40 | 0.65845 | 99.89% | 0.638  (0.613, 0.663) | 46.1% | 401 | 397 | 124 | 41,420 | 0.743  (0.662, 0.810) |
| 41 | 41 | 0.65816 | 99.71% | 0.639  (0.613, 0.664) | 47.6% | 401 | 397 | 124 | 41,420 | 0.741  (0.663, 0.807) |
| 42 | 42 | 0.65855 | 99.96% | 0.640  (0.614, 0.664) | 46.1% | 401 | 396 | 124 | 41,420 | 0.745  (0.663, 0.813) |
| 43 | 43 | 0.65854 | 99.95% | 0.640  (0.615, 0.664) | 47.6% | 401 | 396 | 124 | 41,420 | 0.745  (0.664, 0.811) |
| 44 | 44 | 0.65857 | 99.97% | 0.640  (0.615, 0.664) | 47.5% | 401 | 396 | 124 | 41,420 | 0.746  (0.666, 0.813) |
| 45 | 45 | 0.65888 | 100.17% | 0.640  (0.615, 0.664) | 47.4% | 401 | 396 | 124 | 41,420 | 0.744  (0.661, 0.812) |
| 46 | 46 | 0.65892 | 100.19% | 0.639  (0.614, 0.664) | 47.9% | 401 | 396 | 124 | 41,420 | 0.743  (0.659, 0.812) |
| 47 | 47 | 0.65904 | 100.26% | 0.640  (0.614, 0.664) | 47.9% | 401 | 396 | 124 | 41,420 | 0.741  (0.657, 0.811) |
| 48 | 48 | 0.65904 | 100.27% | 0.639  (0.614, 0.664) | 48.4% | 401 | 396 | 124 | 41,420 | 0.743  (0.659, 0.813) |
| 49 | 49 | 0.65906 | 100.28% | 0.640  (0.614, 0.664) | 48.4% | 401 | 396 | 124 | 41,420 | 0.743  (0.659, 0.812) |
| 50 | 50 | 0.65894 | 100.21% | 0.639  (0.614, 0.664) | 48.4% | 401 | 396 | 124 | 41,420 | 0.744  (0.659, 0.813) |
| 51 | 51 | 0.65887 | 100.16% | 0.640  (0.614, 0.664) | 48.4% | 401 | 396 | 124 | 41,420 | 0.743  (0.659, 0.813) |
| 52 | 52 | 0.65877 | 100.10% | 0.639  (0.614, 0.664) | 49.2% | 400 | 395 | 124 | 41,297 | 0.744  (0.659, 0.814) |
| 53 | 53 | 0.65865 | 100.02% | 0.639  (0.614, 0.664) | 49.2% | 400 | 395 | 124 | 41,297 | 0.744  (0.659, 0.813) |
| 54 | 54 | 0.65862 | 100.00% | 0.639  (0.614, 0.664) | 49.6% | 0 | 0 | 0 | 0 | — |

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
| 7 | arm, fev1, ggt, glucose, hb, rbc, wbc |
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
| 18 | albumin, arm, bun, crp, fev1, ggt, hb, hct, hdl, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 19 | albumin, alp, arm, creatinine, crp, ggt, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 20 | albumin, alp, arm, creatinine, crp, dbp, ggt, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| **21** | albumin, alp, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 22 | albumin, alp, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 23 | albumin, alp, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, iron, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 24 | albumin, alp, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 25 | albumin, alp, arm, bun, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 26 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 27 | albumin, alp, arm, bun, creatinine, crp, dbp, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 28 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 29 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 30 | albumin, alp, arm, bun, creatinine, crp, dbp, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 31 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 32 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 33 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, ldh, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 34 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 35 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 36 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 37 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | albumin, alp, arm, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, alt, arm, ast, bun, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, alt, arm, ast, bun, c_peptide, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, alt, arm, ast, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, insulin, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, insulin, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, serum_tg, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, alt, arm, ast, bili, bun, c_peptide, chloride, creatinine, crp, dbp, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, insulin, iron, ldh, lymph_pct, lymphocytes, mass, pef, phosphorus, platelets, potassium, pulse, rbc, rdw, sbp, serum_tg, tc, tg, thigh, tibc, total_protein, triceps, tsh, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
