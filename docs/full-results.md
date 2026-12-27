# Performance at every measurement budget

> This page describes the [v2026-12-27.5 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-27.5). For the current screening through Step 13, see the [survival study](../research/README.md).

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

The five-fold column selected the budget. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

13,443 participants · 3,610 deaths · 3,575,298 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5762 | 0.597  (0.576, 0.619) | 71.3% | 3,852 | 3,851 | 1,002 | 1,409,397 | 0.597  (0.554, 0.638) |
| 2 | 2 | 0.5954 | 0.592  (0.571, 0.613) | 53.3% | 3,743 | 3,742 | 966 | 1,312,825 | 0.589  (0.547, 0.630) |
| 3 | 3 | 0.6038 | 0.622  (0.601, 0.642) | 50.3% | 3,489 | 3,489 | 903 | 1,197,194 | 0.628  (0.584, 0.671) |
| 4 | 4 | 0.6122 | 0.620  (0.599, 0.640) | 42.5% | 3,531 | 3,530 | 903 | 1,160,694 | 0.629  (0.586, 0.671) |
| 5 | 5 | 0.6269 | 0.630  (0.610, 0.650) | 44.5% | 2,551 | 2,550 | 487 | 316,829 | 0.626  (0.570, 0.679) |
| 6 | 6 | 0.6293 | 0.637  (0.616, 0.658) | 41.2% | 2,455 | 2,455 | 463 | 302,021 | 0.641  (0.580, 0.698) |
| 7 | 7 | 0.6409 | 0.636  (0.615, 0.656) | 39.0% | 2,551 | 2,550 | 487 | 316,829 | 0.618  (0.557, 0.675) |
| 8 | 8 | 0.6442 | 0.641  (0.619, 0.663) | 46.5% | 0 | 0 | 0 | 0 | — |
| 9 | 9 | 0.6496 | 0.649  (0.626, 0.671) | 39.8% | 2,441 | 2,441 | 460 | 297,473 | 0.639  (0.569, 0.703) |
| 10 | 10 | 0.6547 | 0.649  (0.626, 0.672) | 38.5% | 2,441 | 2,441 | 460 | 297,473 | 0.637  (0.565, 0.704) |
| 11 | 11 | 0.6583 | 0.646  (0.622, 0.670) | 36.3% | 2,441 | 2,441 | 460 | 297,473 | 0.633  (0.556, 0.704) |
| 12 | 12 | 0.6579 | 0.648  (0.626, 0.670) | 37.0% | 2,441 | 2,441 | 460 | 297,473 | 0.646  (0.580, 0.707) |
| 13 | 13 | 0.6580 | 0.649  (0.627, 0.671) | 37.1% | 2,437 | 2,437 | 460 | 297,042 | 0.647  (0.580, 0.708) |
| 14 | 14 | 0.6590 | 0.655  (0.631, 0.679) | 37.8% | 1,915 | 1,915 | 424 | 280,151 | 0.638  (0.556, 0.713) |
| 15 | 15 | 0.6601 | 0.655  (0.631, 0.679) | 37.7% | 1,913 | 1,913 | 424 | 280,059 | 0.633  (0.550, 0.709) |
| 16 | 16 | 0.6612 | 0.654  (0.629, 0.678) | 36.8% | 1,901 | 1,901 | 424 | 279,513 | 0.631  (0.548, 0.707) |
| 17 | 17 | 0.6624 | 0.655  (0.631, 0.678) | 37.3% | 1,901 | 1,901 | 424 | 279,513 | 0.639  (0.563, 0.709) |
| 18 | 18 | 0.6630 | 0.653  (0.629, 0.676) | 37.7% | 1,901 | 1,900 | 424 | 279,513 | 0.643  (0.566, 0.713) |
| 19 | 19 | 0.6634 | 0.654  (0.630, 0.677) | 37.0% | 1,866 | 1,865 | 419 | 273,441 | 0.642  (0.567, 0.711) |
| **20** | 20 | 0.6645 | 0.653  (0.629, 0.677) | 41.2% | 434 | 434 | 247 | 75,660 | 0.664  (0.601, 0.722) |
| 21 | 21 | 0.6660 | 0.655  (0.631, 0.678) | 42.3% | 431 | 430 | 246 | 74,892 | 0.669  (0.606, 0.726) |
| 22 | 22 | 0.6658 | 0.657  (0.634, 0.679) | 41.7% | 431 | 430 | 246 | 74,892 | 0.666  (0.602, 0.725) |
| 23 | 23 | 0.6692 | 0.657  (0.633, 0.680) | 41.0% | 431 | 430 | 246 | 74,892 | 0.664  (0.601, 0.723) |
| 24 | 24 | 0.6693 | 0.658  (0.634, 0.680) | 42.7% | 190 | 188 | 104 | 14,088 | 0.706  (0.617, 0.781) |
| 25 | 25 | 0.6690 | 0.657  (0.634, 0.680) | 43.1% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6681 | 0.658  (0.635, 0.681) | 44.6% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6683 | 0.658  (0.635, 0.681) | 44.7% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6678 | 0.659  (0.635, 0.681) | 46.2% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6686 | 0.659  (0.636, 0.682) | 45.9% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6689 | 0.659  (0.636, 0.682) | 45.9% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6699 | 0.660  (0.637, 0.683) | 46.3% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6693 | 0.658  (0.633, 0.681) | 43.6% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6697 | 0.657  (0.632, 0.681) | 46.3% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6700 | 0.658  (0.633, 0.683) | 46.6% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6703 | 0.656  (0.631, 0.681) | 45.0% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6703 | 0.656  (0.631, 0.681) | 46.2% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.6707 | 0.657  (0.632, 0.681) | 46.3% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.6706 | 0.657  (0.632, 0.682) | 45.9% | 0 | 0 | 0 | 0 | — |
| 39 | 39 | 0.6706 | 0.657  (0.632, 0.682) | 47.0% | 0 | 0 | 0 | 0 | — |
| 40 | 40 | 0.6703 | 0.657  (0.632, 0.681) | 47.0% | 0 | 0 | 0 | 0 | — |
| 41 | 41 | 0.6705 | 0.658  (0.633, 0.682) | 47.2% | 0 | 0 | 0 | 0 | — |
| 42 | 42 | 0.6707 | 0.659  (0.634, 0.683) | 47.2% | 0 | 0 | 0 | 0 | — |
| 43 | 43 | 0.6706 | 0.658  (0.633, 0.682) | 47.9% | 0 | 0 | 0 | 0 | — |
| 44 | 44 | 0.6706 | 0.658  (0.633, 0.682) | 47.8% | 0 | 0 | 0 | 0 | — |
| 45 | 45 | 0.6705 | 0.658  (0.632, 0.682) | 47.0% | 0 | 0 | 0 | 0 | — |
| 46 | 46 | 0.6703 | 0.658  (0.633, 0.682) | 48.7% | 0 | 0 | 0 | 0 | — |
| 47 | 47 | 0.6704 | 0.658  (0.633, 0.682) | 48.6% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.6702 | 0.659  (0.634, 0.683) | 49.3% | 0 | 0 | 0 | 0 | — |
| 49 | 49 | 0.6699 | 0.659  (0.634, 0.683) | 48.5% | 0 | 0 | 0 | 0 | — |
| 50 | 50 | 0.6699 | 0.659  (0.634, 0.683) | 48.9% | 0 | 0 | 0 | 0 | — |
| 51 | 51 | 0.6703 | 0.659  (0.634, 0.683) | 49.5% | 0 | 0 | 0 | 0 | — |
| 52 | 52 | 0.6705 | 0.660  (0.635, 0.684) | 48.9% | 0 | 0 | 0 | 0 | — |
| 53 | 53 | 0.6705 | 0.660  (0.635, 0.684) | 49.5% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.6708 | 0.660  (0.635, 0.684) | 49.8% | 0 | 0 | 0 | 0 | — |
| 55 | 55 | 0.6714 | 0.660  (0.634, 0.684) | 49.7% | 0 | 0 | 0 | 0 | — |
| 56 | 56 | 0.6718 | 0.659  (0.634, 0.684) | 49.6% | 0 | 0 | 0 | 0 | — |
| 57 | 57 | 0.6721 | 0.659  (0.634, 0.684) | 49.9% | 0 | 0 | 0 | 0 | — |
| 58 | 58 | 0.6720 | 0.659  (0.634, 0.684) | 50.4% | 0 | 0 | 0 | 0 | — |
| 59 | 59 | 0.6721 | 0.659  (0.634, 0.684) | 50.3% | 0 | 0 | 0 | 0 | — |
| 60 | 60 | 0.6720 | 0.659  (0.634, 0.683) | 50.8% | 0 | 0 | 0 | 0 | — |
| 61 | 61 | 0.6722 | 0.659  (0.633, 0.683) | 51.1% | 0 | 0 | 0 | 0 | — |
| 62 | 62 | 0.6722 | 0.659  (0.633, 0.683) | 51.6% | 0 | 0 | 0 | 0 | — |
| 63 | 63 | 0.6723 | 0.659  (0.634, 0.684) | 51.5% | 0 | 0 | 0 | 0 | — |
| 64 | 64 | 0.6720 | 0.659  (0.634, 0.684) | 51.8% | 0 | 0 | 0 | 0 | — |
| 65 | 65 | 0.6720 | 0.659  (0.634, 0.684) | 52.3% | 0 | 0 | 0 | 0 | — |
| 66 | 66 | 0.6720 | 0.660  (0.634, 0.684) | 52.0% | 0 | 0 | 0 | 0 | — |
| 67 | 67 | 0.6720 | 0.660  (0.635, 0.684) | 52.2% | 0 | 0 | 0 | 0 | — |
| 68 | 68 | 0.6721 | 0.659  (0.634, 0.684) | 52.4% | 0 | 0 | 0 | 0 | — |
| 69 | 69 | 0.6722 | 0.660  (0.634, 0.684) | 52.7% | 0 | 0 | 0 | 0 | — |
| 70 | 70 | 0.6721 | 0.660  (0.634, 0.684) | 52.6% | 0 | 0 | 0 | 0 | — |
| 71 | 71 | 0.6720 | 0.660  (0.634, 0.684) | 52.7% | 0 | 0 | 0 | 0 | — |
| 72 | 72 | 0.6721 | 0.660  (0.634, 0.684) | 53.1% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | fev1 |
| 2 | fev1, pulse |
| 3 | pef, pulse, rdw |
| 4 | arm, fev1, pulse, rdw |
| 5 | arm, fev1, ggt, pulse, rdw |
| 6 | albumin, arm, ggt, pef, pulse, rdw |
| 7 | arm, fev1, ggt, pulse, rbc, rdw, wbc |
| 8 | arm, ggt, pef, pt, pulse, rbc, rdw, wbc |
| 9 | albumin, arm, ggt, pef, pulse, rdw, urine_albumin, urine_creatinine, wbc |
| 10 | albumin, arm, ggt, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 11 | albumin, arm, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 12 | albumin, alp, arm, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 13 | a1c, albumin, alp, arm, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 14 | a1c, albumin, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 15 | a1c, albumin, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, total_protein, urine_albumin, urine_creatinine, wbc |
| 16 | a1c, albumin, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, urine_albumin, urine_creatinine, wbc |
| 17 | a1c, albumin, alp, arm, bun, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, urine_albumin, urine_creatinine, wbc |
| 18 | a1c, albumin, alp, arm, bun, calcium, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, urine_albumin, urine_creatinine, wbc |
| 19 | a1c, albumin, alp, arm, bun, calcium, crp, ggt, hct, pef, pulse, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| **20** | a1c, albumin, alp, arm, bun, calcium, crp, ecg_rate, ggt, hct, pef, pulse, qt, rbc, rdw, sbp, total_protein, urine_albumin, urine_creatinine, wbc |
| 21 | a1c, albumin, alp, arm, bun, calcium, crp, ecg_rate, fev1, ggt, hct, pef, pulse, qt, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 22 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, fev1, ggt, hct, pef, pulse, qt, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 23 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, fev1, ggt, hct, pef, pulse, qt, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 24 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, fev1, ggt, hct, pef, pulse, qt, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 25 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, fev1, ggt, hct, pef, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 26 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, fev1, ggt, hct, pef, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 27 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, fev1, ggt, hct, ldh, pef, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 28 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, ggt, hct, ldh, pef, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 29 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 30 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 31 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hct, ldh, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 32 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hct, height, ldh, mass, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 33 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hct, height, hip, ldh, mass, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 34 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 35 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 36 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 37 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | a1c, albumin, alp, arm, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | a1c, albumin, alp, arm, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, arm, bicarb, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, arm, bicarb, bili, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 55 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 56 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 57 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 58 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 59 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 60 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 61 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 62 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 63 | a1c, albumin, alp, alt, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 64 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 65 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 66 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 67 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 68 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, ferritin, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 69 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, ferritin, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 70 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, ferritin, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 71 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, ferritin, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 72 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, ferritin, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, monocytes, morning_albumin, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

## Women

15,010 participants · 2,910 deaths · 3,770,959 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5619 | 0.554  (0.531, 0.577) | 87.8% | 1,838 | 1,838 | 488 | 333,721 | 0.553  (0.495, 0.610) |
| 2 | 2 | 0.5866 | 0.580  (0.558, 0.601) | 58.5% | 4,848 | 4,847 | 1,196 | 1,696,372 | 0.565  (0.532, 0.597) |
| 3 | 3 | 0.6020 | 0.588  (0.566, 0.610) | 56.9% | 4,592 | 4,591 | 1,124 | 1,505,237 | 0.562  (0.526, 0.597) |
| 4 | 4 | 0.6138 | 0.617  (0.596, 0.638) | 40.9% | 2,917 | 2,917 | 458 | 400,152 | 0.650  (0.601, 0.697) |
| 5 | 5 | 0.6183 | 0.622  (0.600, 0.643) | 36.8% | 2,917 | 2,917 | 458 | 400,152 | 0.655  (0.600, 0.706) |
| 6 | 6 | 0.6201 | 0.625  (0.603, 0.646) | 38.4% | 2,915 | 2,915 | 456 | 398,030 | 0.655  (0.601, 0.704) |
| 7 | 7 | 0.6193 | 0.626  (0.604, 0.648) | 47.2% | 0 | 0 | 0 | 0 | — |
| 8 | 8 | 0.6221 | 0.630  (0.607, 0.652) | 37.5% | 2,907 | 2,906 | 453 | 393,858 | 0.653  (0.598, 0.704) |
| 9 | 9 | 0.6261 | 0.629  (0.605, 0.652) | 43.4% | 0 | 0 | 0 | 0 | — |
| 10 | 10 | 0.6296 | 0.626  (0.602, 0.648) | 40.2% | 0 | 0 | 0 | 0 | — |
| 11 | 11 | 0.6343 | 0.622  (0.597, 0.647) | 41.1% | 0 | 0 | 0 | 0 | — |
| 12 | 12 | 0.6362 | 0.624  (0.598, 0.649) | 34.8% | 2,821 | 2,820 | 443 | 379,418 | 0.665  (0.612, 0.714) |
| 13 | 13 | 0.6363 | 0.625  (0.598, 0.651) | 35.6% | 2,746 | 2,744 | 439 | 374,941 | 0.675  (0.623, 0.722) |
| 14 | 14 | 0.6382 | 0.626  (0.599, 0.652) | 35.8% | 2,743 | 2,741 | 439 | 374,858 | 0.676  (0.623, 0.725) |
| 15 | 15 | 0.6409 | 0.628  (0.600, 0.655) | 36.4% | 2,743 | 2,742 | 439 | 374,858 | 0.681  (0.631, 0.728) |
| 16 | 16 | 0.6418 | 0.633  (0.606, 0.659) | 36.9% | 2,743 | 2,741 | 439 | 374,858 | 0.686  (0.635, 0.734) |
| 17 | 17 | 0.6437 | 0.636  (0.609, 0.662) | 36.1% | 2,093 | 2,090 | 398 | 332,050 | 0.688  (0.628, 0.742) |
| 18 | 18 | 0.6463 | 0.634  (0.606, 0.661) | 35.9% | 2,082 | 2,079 | 393 | 324,661 | 0.684  (0.623, 0.738) |
| 19 | 19 | 0.6457 | 0.633  (0.605, 0.660) | 36.7% | 2,080 | 2,077 | 392 | 323,278 | 0.684  (0.624, 0.739) |
| 20 | 20 | 0.6468 | 0.633  (0.606, 0.660) | 37.7% | 2,021 | 2,018 | 388 | 318,107 | 0.682  (0.621, 0.737) |
| 21 | 21 | 0.6481 | 0.634  (0.607, 0.661) | 39.9% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6495 | 0.638  (0.611, 0.664) | 41.0% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6511 | 0.636  (0.608, 0.662) | 39.2% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6513 | 0.640  (0.612, 0.666) | 40.7% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6523 | 0.640  (0.613, 0.666) | 41.1% | 0 | 0 | 0 | 0 | — |
| **26** | 26 | 0.6543 | 0.639  (0.612, 0.664) | 40.0% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6538 | 0.640  (0.613, 0.666) | 40.4% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6544 | 0.641  (0.615, 0.667) | 40.0% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6551 | 0.644  (0.617, 0.670) | 43.1% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6569 | 0.643  (0.616, 0.669) | 42.1% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6584 | 0.644  (0.618, 0.670) | 41.7% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6578 | 0.644  (0.617, 0.670) | 42.7% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6580 | 0.644  (0.618, 0.669) | 43.0% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6586 | 0.644  (0.618, 0.669) | 41.2% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6584 | 0.645  (0.619, 0.670) | 42.0% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6600 | 0.645  (0.619, 0.670) | 42.1% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.6603 | 0.645  (0.619, 0.670) | 42.0% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.6607 | 0.644  (0.619, 0.669) | 41.9% | 0 | 0 | 0 | 0 | — |
| 39 | 39 | 0.6605 | 0.642  (0.616, 0.667) | 47.2% | 0 | 0 | 0 | 0 | — |
| 40 | 40 | 0.6612 | 0.642  (0.617, 0.667) | 47.1% | 0 | 0 | 0 | 0 | — |
| 41 | 41 | 0.6609 | 0.641  (0.615, 0.667) | 47.1% | 0 | 0 | 0 | 0 | — |
| 42 | 42 | 0.6606 | 0.642  (0.617, 0.667) | 48.7% | 0 | 0 | 0 | 0 | — |
| 43 | 43 | 0.6609 | 0.642  (0.617, 0.666) | 48.6% | 0 | 0 | 0 | 0 | — |
| 44 | 44 | 0.6610 | 0.642  (0.617, 0.667) | 48.6% | 0 | 0 | 0 | 0 | — |
| 45 | 45 | 0.6611 | 0.643  (0.618, 0.667) | 48.6% | 0 | 0 | 0 | 0 | — |
| 46 | 46 | 0.6609 | 0.643  (0.618, 0.668) | 49.0% | 0 | 0 | 0 | 0 | — |
| 47 | 47 | 0.6610 | 0.643  (0.618, 0.667) | 49.6% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.6606 | 0.643  (0.618, 0.668) | 50.0% | 0 | 0 | 0 | 0 | — |
| 49 | 49 | 0.6608 | 0.643  (0.618, 0.668) | 50.4% | 0 | 0 | 0 | 0 | — |
| 50 | 50 | 0.6606 | 0.643  (0.618, 0.667) | 50.9% | 0 | 0 | 0 | 0 | — |
| 51 | 51 | 0.6609 | 0.643  (0.618, 0.667) | 50.6% | 0 | 0 | 0 | 0 | — |
| 52 | 52 | 0.6611 | 0.644  (0.619, 0.668) | 50.8% | 0 | 0 | 0 | 0 | — |
| 53 | 53 | 0.6609 | 0.644  (0.619, 0.668) | 50.6% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.6613 | 0.646  (0.621, 0.670) | 50.2% | 0 | 0 | 0 | 0 | — |
| 55 | 55 | 0.6613 | 0.646  (0.621, 0.670) | 50.7% | 0 | 0 | 0 | 0 | — |
| 56 | 56 | 0.6614 | 0.646  (0.621, 0.670) | 50.6% | 0 | 0 | 0 | 0 | — |
| 57 | 57 | 0.6616 | 0.646  (0.621, 0.670) | 50.7% | 0 | 0 | 0 | 0 | — |
| 58 | 58 | 0.6619 | 0.646  (0.621, 0.670) | 50.7% | 0 | 0 | 0 | 0 | — |
| 59 | 59 | 0.6618 | 0.646  (0.621, 0.670) | 51.0% | 0 | 0 | 0 | 0 | — |
| 60 | 60 | 0.6617 | 0.646  (0.621, 0.670) | 51.3% | 0 | 0 | 0 | 0 | — |
| 61 | 61 | 0.6618 | 0.646  (0.621, 0.670) | 51.8% | 0 | 0 | 0 | 0 | — |
| 62 | 62 | 0.6618 | 0.646  (0.621, 0.670) | 52.3% | 0 | 0 | 0 | 0 | — |
| 63 | 63 | 0.6620 | 0.646  (0.621, 0.670) | 52.8% | 0 | 0 | 0 | 0 | — |
| 64 | 64 | 0.6617 | 0.646  (0.621, 0.670) | 53.3% | 0 | 0 | 0 | 0 | — |
| 65 | 65 | 0.6618 | 0.646  (0.621, 0.670) | 53.2% | 0 | 0 | 0 | 0 | — |
| 66 | 66 | 0.6619 | 0.646  (0.621, 0.670) | 53.7% | 0 | 0 | 0 | 0 | — |
| 67 | 67 | 0.6618 | 0.645  (0.620, 0.670) | 53.7% | 0 | 0 | 0 | 0 | — |
| 68 | 68 | 0.6617 | 0.646  (0.621, 0.670) | 54.2% | 0 | 0 | 0 | 0 | — |
| 69 | 69 | 0.6616 | 0.646  (0.621, 0.670) | 54.1% | 0 | 0 | 0 | 0 | — |
| 70 | 70 | 0.6616 | 0.646  (0.621, 0.670) | 54.5% | 0 | 0 | 0 | 0 | — |
| 71 | 71 | 0.6616 | 0.646  (0.621, 0.670) | 54.9% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | c_peptide |
| 2 | thigh, waist |
| 3 | crp, thigh, waist |
| 4 | arm, fev1, ggt, wbc |
| 5 | arm, fev1, ggt, hb, wbc |
| 6 | arm, fev1, ggt, glucose, hb, wbc |
| 7 | arm, fev1, ggt, glucose, hb, inr, wbc |
| 8 | albumin, arm, fev1, ggt, hb, urine_albumin, urine_creatinine, wbc |
| 9 | arm, fev1, ggt, glucose, hb, inr, pulse, sbp, wbc |
| 10 | arm, fev1, ggt, glucose, hb, inr, pulse, rbc, sbp, wbc |
| 11 | arm, crp, ggt, glucose, hb, inr, pef, pulse, rbc, sbp, wbc |
| 12 | albumin, arm, fev1, ggt, hct, pulse, rbc, sbp, urate, urine_albumin, urine_creatinine, wbc |
| 13 | albumin, alp, arm, ggt, hb, pef, pulse, rbc, sbp, urate, urine_albumin, urine_creatinine, wbc |
| 14 | a1c, albumin, alp, arm, ggt, hb, pef, pulse, rbc, sbp, urate, urine_albumin, urine_creatinine, wbc |
| 15 | a1c, albumin, alp, arm, bun, ggt, hct, pef, pulse, rbc, sbp, urate, urine_albumin, urine_creatinine, wbc |
| 16 | a1c, albumin, alp, arm, bun, ggt, hb, pef, pulse, rbc, rdw, sbp, urate, urine_albumin, urine_creatinine, wbc |
| 17 | a1c, albumin, alp, arm, bun, ggt, hb, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 18 | a1c, albumin, alp, arm, bun, ggt, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 19 | a1c, albumin, alp, arm, bun, crp, ggt, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 20 | albumin, alp, arm, bun, crp, ggt, glucose, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 21 | albumin, alp, arm, bun, crp, esr, ggt, glucose, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 22 | albumin, alp, arm, bun, crp, esr, fev1, folate, ggt, glucose, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 23 | albumin, alp, arm, bun, crp, esr, fev1, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 24 | albumin, alp, arm, bun, crp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 25 | albumin, alp, arm, bun, crp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| **26** | albumin, alp, arm, bun, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 27 | albumin, alp, arm, bun, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, lymphocytes, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 28 | albumin, alp, arm, bun, creatinine, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, lymphocytes, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 29 | albumin, alp, arm, bun, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 30 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 31 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, iron, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 32 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, hb, hct, hdl, iron, lymphocytes, magnesium, ogtt, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 33 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, iron, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, thigh, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 34 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 35 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hcy, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 36 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 37 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tg, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tg, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tg, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tg, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tg, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, sodium, tg, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, sodium, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, arm, axis, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, arm, axis, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, arm, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 55 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 56 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 57 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 58 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 59 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 60 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 61 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 62 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 63 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 64 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 65 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 66 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 67 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 68 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 69 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, platelets, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 70 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, platelets, potassium, pr, pt, pth, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 71 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, platelets, potassium, pr, pt, pth, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
