# Performance at every measurement budget

> This page describes the [v2026-12-27.7 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-27.7). For the current screening through Step 13, see the [survival study](../research/README.md).

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

The five-fold column selected the budget. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

13,443 participants · 3,610 deaths · 3,575,298 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5761 | 0.597  (0.576, 0.619) | 71.3% | 3,852 | 3,851 | 1,002 | 1,409,397 | 0.597  (0.554, 0.638) |
| 2 | 2 | 0.5955 | 0.593  (0.571, 0.613) | 53.3% | 3,743 | 3,742 | 966 | 1,312,825 | 0.589  (0.547, 0.630) |
| 3 | 3 | 0.6033 | 0.622  (0.601, 0.642) | 50.3% | 3,489 | 3,489 | 903 | 1,197,194 | 0.628  (0.584, 0.671) |
| 4 | 4 | 0.6122 | 0.620  (0.599, 0.640) | 42.5% | 3,531 | 3,530 | 903 | 1,160,694 | 0.629  (0.586, 0.671) |
| 5 | 5 | 0.6268 | 0.630  (0.610, 0.650) | 44.5% | 2,551 | 2,550 | 487 | 316,829 | 0.626  (0.570, 0.679) |
| 6 | 6 | 0.6293 | 0.637  (0.616, 0.658) | 41.2% | 2,455 | 2,455 | 463 | 302,021 | 0.641  (0.580, 0.698) |
| 7 | 7 | 0.6408 | 0.636  (0.615, 0.656) | 39.0% | 2,551 | 2,550 | 487 | 316,829 | 0.618  (0.557, 0.675) |
| 8 | 8 | 0.6441 | 0.641  (0.619, 0.663) | 46.5% | 0 | 0 | 0 | 0 | — |
| 9 | 9 | 0.6496 | 0.649  (0.626, 0.671) | 39.8% | 2,441 | 2,441 | 460 | 297,473 | 0.639  (0.569, 0.703) |
| 10 | 10 | 0.6547 | 0.649  (0.626, 0.672) | 38.5% | 2,441 | 2,441 | 460 | 297,473 | 0.637  (0.565, 0.704) |
| 11 | 11 | 0.6582 | 0.646  (0.622, 0.670) | 36.3% | 2,441 | 2,441 | 460 | 297,473 | 0.633  (0.556, 0.704) |
| 12 | 12 | 0.6587 | 0.648  (0.626, 0.670) | 37.0% | 2,441 | 2,441 | 460 | 297,473 | 0.646  (0.580, 0.707) |
| 13 | 13 | 0.6580 | 0.649  (0.627, 0.671) | 37.1% | 2,437 | 2,437 | 460 | 297,042 | 0.647  (0.580, 0.708) |
| 14 | 14 | 0.6589 | 0.655  (0.631, 0.679) | 37.8% | 1,915 | 1,915 | 424 | 280,151 | 0.638  (0.556, 0.713) |
| 15 | 15 | 0.6601 | 0.655  (0.631, 0.679) | 37.7% | 1,913 | 1,913 | 424 | 280,059 | 0.633  (0.550, 0.709) |
| 16 | 16 | 0.6615 | 0.654  (0.629, 0.678) | 36.8% | 1,901 | 1,901 | 424 | 279,513 | 0.631  (0.548, 0.707) |
| 17 | 17 | 0.6619 | 0.655  (0.631, 0.678) | 37.3% | 1,901 | 1,901 | 424 | 279,513 | 0.639  (0.563, 0.709) |
| 18 | 18 | 0.6630 | 0.653  (0.629, 0.676) | 37.7% | 1,901 | 1,900 | 424 | 279,513 | 0.643  (0.565, 0.713) |
| 19 | 19 | 0.6634 | 0.654  (0.630, 0.677) | 37.0% | 1,866 | 1,865 | 419 | 273,441 | 0.642  (0.567, 0.711) |
| **20** | 20 | 0.6645 | 0.653  (0.629, 0.676) | 41.2% | 434 | 434 | 247 | 75,660 | 0.664  (0.600, 0.722) |
| 21 | 21 | 0.6659 | 0.655  (0.631, 0.678) | 42.3% | 431 | 430 | 246 | 74,892 | 0.670  (0.607, 0.727) |
| 22 | 22 | 0.6657 | 0.657  (0.634, 0.679) | 41.7% | 431 | 430 | 246 | 74,892 | 0.666  (0.602, 0.725) |
| 23 | 23 | 0.6691 | 0.657  (0.633, 0.679) | 41.0% | 431 | 430 | 246 | 74,892 | 0.665  (0.601, 0.723) |
| 24 | 24 | 0.6688 | 0.657  (0.634, 0.680) | 42.7% | 190 | 188 | 104 | 14,088 | 0.706  (0.617, 0.782) |
| 25 | 25 | 0.6691 | 0.658  (0.635, 0.680) | 45.5% | 190 | 188 | 104 | 14,088 | 0.709  (0.633, 0.776) |
| 26 | 26 | 0.6687 | 0.657  (0.634, 0.680) | 44.8% | 190 | 188 | 104 | 14,088 | 0.713  (0.635, 0.779) |
| 27 | 27 | 0.6683 | 0.658  (0.635, 0.680) | 44.6% | 190 | 188 | 104 | 14,088 | 0.712  (0.632, 0.780) |
| 28 | 28 | 0.6684 | 0.658  (0.635, 0.681) | 48.5% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6679 | 0.659  (0.635, 0.682) | 48.2% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6684 | 0.659  (0.635, 0.682) | 47.5% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6691 | 0.659  (0.635, 0.682) | 47.4% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6686 | 0.660  (0.636, 0.683) | 47.7% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6689 | 0.658  (0.634, 0.681) | 45.8% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6695 | 0.657  (0.632, 0.681) | 47.5% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6702 | 0.657  (0.632, 0.682) | 47.8% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6701 | 0.656  (0.630, 0.681) | 46.2% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.6709 | 0.657  (0.631, 0.681) | 46.3% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.6703 | 0.657  (0.632, 0.681) | 47.1% | 0 | 0 | 0 | 0 | — |
| 39 | 39 | 0.6703 | 0.657  (0.632, 0.681) | 47.0% | 0 | 0 | 0 | 0 | — |
| 40 | 40 | 0.6702 | 0.656  (0.631, 0.681) | 47.0% | 0 | 0 | 0 | 0 | — |
| 41 | 41 | 0.6705 | 0.657  (0.632, 0.681) | 47.2% | 0 | 0 | 0 | 0 | — |
| 42 | 42 | 0.6709 | 0.658  (0.633, 0.682) | 47.2% | 0 | 0 | 0 | 0 | — |
| 43 | 43 | 0.6707 | 0.658  (0.633, 0.682) | 47.9% | 0 | 0 | 0 | 0 | — |
| 44 | 44 | 0.6708 | 0.658  (0.633, 0.683) | 48.9% | 0 | 0 | 0 | 0 | — |
| 45 | 45 | 0.6704 | 0.658  (0.633, 0.682) | 49.5% | 0 | 0 | 0 | 0 | — |
| 46 | 46 | 0.6705 | 0.658  (0.632, 0.682) | 48.7% | 0 | 0 | 0 | 0 | — |
| 47 | 47 | 0.6705 | 0.658  (0.632, 0.682) | 48.6% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.6706 | 0.659  (0.634, 0.683) | 49.3% | 0 | 0 | 0 | 0 | — |
| 49 | 49 | 0.6699 | 0.659  (0.633, 0.683) | 48.5% | 0 | 0 | 0 | 0 | — |
| 50 | 50 | 0.6697 | 0.659  (0.634, 0.683) | 48.9% | 0 | 0 | 0 | 0 | — |
| 51 | 51 | 0.6702 | 0.659  (0.634, 0.683) | 49.5% | 0 | 0 | 0 | 0 | — |
| 52 | 52 | 0.6704 | 0.659  (0.634, 0.684) | 48.9% | 0 | 0 | 0 | 0 | — |
| 53 | 53 | 0.6706 | 0.660  (0.635, 0.684) | 49.5% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.6712 | 0.659  (0.634, 0.683) | 49.3% | 0 | 0 | 0 | 0 | — |
| 55 | 55 | 0.6714 | 0.659  (0.634, 0.683) | 49.2% | 0 | 0 | 0 | 0 | — |
| 56 | 56 | 0.6718 | 0.659  (0.634, 0.683) | 49.6% | 0 | 0 | 0 | 0 | — |
| 57 | 57 | 0.6718 | 0.659  (0.634, 0.683) | 50.1% | 0 | 0 | 0 | 0 | — |
| 58 | 58 | 0.6718 | 0.659  (0.634, 0.683) | 50.0% | 0 | 0 | 0 | 0 | — |
| 59 | 59 | 0.6720 | 0.658  (0.633, 0.683) | 50.5% | 0 | 0 | 0 | 0 | — |
| 60 | 60 | 0.6720 | 0.659  (0.633, 0.683) | 51.0% | 0 | 0 | 0 | 0 | — |
| 61 | 61 | 0.6719 | 0.659  (0.634, 0.683) | 51.5% | 0 | 0 | 0 | 0 | — |
| 62 | 62 | 0.6719 | 0.659  (0.634, 0.683) | 51.4% | 0 | 0 | 0 | 0 | — |
| 63 | 63 | 0.6721 | 0.659  (0.634, 0.684) | 51.8% | 0 | 0 | 0 | 0 | — |
| 64 | 64 | 0.6721 | 0.660  (0.634, 0.684) | 51.5% | 0 | 0 | 0 | 0 | — |
| 65 | 65 | 0.6720 | 0.660  (0.635, 0.684) | 51.7% | 0 | 0 | 0 | 0 | — |
| 66 | 66 | 0.6722 | 0.659  (0.634, 0.684) | 52.0% | 0 | 0 | 0 | 0 | — |
| 67 | 67 | 0.6722 | 0.659  (0.634, 0.684) | 52.3% | 0 | 0 | 0 | 0 | — |
| 68 | 68 | 0.6721 | 0.659  (0.634, 0.684) | 52.2% | 0 | 0 | 0 | 0 | — |
| 69 | 69 | 0.6720 | 0.659  (0.634, 0.684) | 52.2% | 0 | 0 | 0 | 0 | — |
| 70 | 70 | 0.6721 | 0.660  (0.634, 0.684) | 52.7% | 0 | 0 | 0 | 0 | — |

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
| 25 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, fev1, fvc, ggt, hct, ldh, pef, pulse, qt, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 26 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, fev1, fvc, ggt, hct, ldh, pef, pulse, qt, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 27 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, fev1, fvc, ggt, hct, ldh, pef, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 28 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, fvc, ggt, hct, ldh, pef, pt, pulse, qt, rbc, rdw, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 29 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, fvc, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 30 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, fvc, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 31 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 32 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hct, ldh, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 33 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, ldh, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 34 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hct, height, hip, ldh, mass, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 35 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 36 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 37 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | a1c, albumin, alp, arm, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | a1c, albumin, alp, arm, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, arm, bicarb, bun, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, arm, bicarb, bun, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, arm, bicarb, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, arm, bicarb, bili, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 55 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 56 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 57 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 58 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 59 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 60 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 61 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 62 | a1c, albumin, alp, alt, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 63 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 64 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 65 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 66 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 67 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 68 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 69 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 70 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, ferritin, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, monocytes, morning_albumin, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

## Women

15,010 participants · 2,910 deaths · 3,770,959 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5587 | 0.562  (0.542, 0.583) | 52.1% | 7,186 | 7,186 | 1,502 | 1,827,031 | 0.553  (0.524, 0.581) |
| 2 | 2 | 0.5912 | 0.584  (0.562, 0.606) | 58.5% | 4,848 | 4,847 | 1,196 | 1,696,372 | 0.572  (0.536, 0.607) |
| 3 | 3 | 0.6031 | 0.606  (0.584, 0.628) | 49.3% | 4,647 | 4,646 | 1,140 | 1,547,849 | 0.603  (0.565, 0.639) |
| 4 | 4 | 0.6149 | 0.615  (0.592, 0.637) | 40.9% | 2,917 | 2,917 | 458 | 400,152 | 0.648  (0.595, 0.697) |
| 5 | 5 | 0.6178 | 0.620  (0.597, 0.643) | 36.8% | 2,917 | 2,917 | 458 | 400,152 | 0.650  (0.592, 0.704) |
| 6 | 6 | 0.6153 | 0.622  (0.600, 0.645) | 38.4% | 2,915 | 2,915 | 456 | 398,030 | 0.650  (0.593, 0.703) |
| 7 | 7 | 0.6202 | 0.621  (0.599, 0.643) | 40.3% | 0 | 0 | 0 | 0 | — |
| 8 | 8 | 0.6223 | 0.625  (0.601, 0.650) | 36.2% | 2,907 | 2,905 | 453 | 393,858 | 0.654  (0.597, 0.706) |
| 9 | 9 | 0.6274 | 0.627  (0.603, 0.651) | 35.1% | 2,907 | 2,905 | 453 | 393,858 | 0.650  (0.591, 0.704) |
| 10 | 10 | 0.6302 | 0.629  (0.604, 0.654) | 35.2% | 2,860 | 2,858 | 448 | 384,638 | 0.661  (0.605, 0.712) |
| 11 | 11 | 0.6334 | 0.634  (0.608, 0.659) | 34.3% | 2,177 | 2,174 | 405 | 339,125 | 0.667  (0.604, 0.724) |
| 12 | 12 | 0.6352 | 0.632  (0.605, 0.658) | 34.2% | 2,166 | 2,163 | 400 | 331,720 | 0.662  (0.600, 0.719) |
| 13 | 13 | 0.6377 | 0.633  (0.607, 0.659) | 33.5% | 2,138 | 2,135 | 396 | 327,940 | 0.667  (0.608, 0.721) |
| 14 | 14 | 0.6404 | 0.637  (0.611, 0.662) | 34.3% | 2,138 | 2,134 | 396 | 327,940 | 0.674  (0.617, 0.727) |
| 15 | 15 | 0.6423 | 0.634  (0.608, 0.660) | 35.3% | 2,136 | 2,132 | 395 | 326,557 | 0.672  (0.612, 0.728) |
| 16 | 16 | 0.6414 | 0.635  (0.610, 0.661) | 36.1% | 2,074 | 2,071 | 393 | 323,084 | 0.678  (0.620, 0.732) |
| 17 | 17 | 0.6434 | 0.638  (0.613, 0.663) | 36.6% | 2,074 | 2,070 | 393 | 323,084 | 0.680  (0.622, 0.734) |
| 18 | 18 | 0.6439 | 0.636  (0.608, 0.663) | 34.0% | 2,084 | 2,080 | 393 | 324,711 | 0.689  (0.631, 0.742) |
| 19 | 19 | 0.6452 | 0.635  (0.607, 0.661) | 35.0% | 2,023 | 2,019 | 390 | 320,077 | 0.681  (0.622, 0.735) |
| 20 | 20 | 0.6446 | 0.635  (0.608, 0.662) | 35.4% | 2,021 | 2,017 | 388 | 318,107 | 0.683  (0.623, 0.737) |
| 21 | 21 | 0.6487 | 0.634  (0.607, 0.660) | 34.6% | 2,013 | 2,009 | 385 | 314,469 | 0.684  (0.623, 0.738) |
| 22 | 22 | 0.6520 | 0.635  (0.608, 0.661) | 36.6% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6502 | 0.635  (0.608, 0.662) | 37.0% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6533 | 0.637  (0.610, 0.663) | 36.7% | 0 | 0 | 0 | 0 | — |
| **25** | 25 | 0.6545 | 0.637  (0.610, 0.664) | 37.3% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6567 | 0.638  (0.610, 0.665) | 38.9% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6581 | 0.639  (0.612, 0.665) | 38.6% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6576 | 0.639  (0.614, 0.664) | 38.3% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6584 | 0.640  (0.613, 0.665) | 38.5% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6591 | 0.638  (0.612, 0.664) | 38.5% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6592 | 0.640  (0.614, 0.666) | 38.7% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6597 | 0.641  (0.615, 0.666) | 39.5% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6595 | 0.642  (0.616, 0.668) | 40.5% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6603 | 0.643  (0.617, 0.668) | 41.2% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6598 | 0.643  (0.617, 0.669) | 42.6% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6619 | 0.643  (0.616, 0.668) | 42.4% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.6615 | 0.643  (0.617, 0.668) | 42.5% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.6612 | 0.643  (0.617, 0.668) | 42.8% | 0 | 0 | 0 | 0 | — |
| 39 | 39 | 0.6614 | 0.643  (0.618, 0.668) | 44.8% | 0 | 0 | 0 | 0 | — |
| 40 | 40 | 0.6609 | 0.644  (0.619, 0.669) | 45.4% | 0 | 0 | 0 | 0 | — |
| 41 | 41 | 0.6607 | 0.644  (0.619, 0.669) | 45.4% | 0 | 0 | 0 | 0 | — |
| 42 | 42 | 0.6601 | 0.644  (0.619, 0.669) | 46.0% | 0 | 0 | 0 | 0 | — |
| 43 | 43 | 0.6601 | 0.644  (0.619, 0.669) | 45.8% | 0 | 0 | 0 | 0 | — |
| 44 | 44 | 0.6598 | 0.644  (0.618, 0.668) | 49.3% | 0 | 0 | 0 | 0 | — |
| 45 | 45 | 0.6601 | 0.643  (0.618, 0.668) | 49.2% | 0 | 0 | 0 | 0 | — |
| 46 | 46 | 0.6600 | 0.644  (0.618, 0.668) | 49.2% | 0 | 0 | 0 | 0 | — |
| 47 | 47 | 0.6603 | 0.643  (0.618, 0.667) | 49.0% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.6602 | 0.643  (0.618, 0.668) | 49.5% | 0 | 0 | 0 | 0 | — |
| 49 | 49 | 0.6606 | 0.643  (0.618, 0.668) | 49.9% | 0 | 0 | 0 | 0 | — |
| 50 | 50 | 0.6606 | 0.644  (0.619, 0.668) | 49.5% | 0 | 0 | 0 | 0 | — |
| 51 | 51 | 0.6610 | 0.644  (0.620, 0.668) | 49.9% | 0 | 0 | 0 | 0 | — |
| 52 | 52 | 0.6615 | 0.644  (0.619, 0.668) | 49.8% | 0 | 0 | 0 | 0 | — |
| 53 | 53 | 0.6613 | 0.644  (0.619, 0.668) | 49.6% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.6617 | 0.644  (0.619, 0.669) | 49.8% | 0 | 0 | 0 | 0 | — |
| 55 | 55 | 0.6616 | 0.645  (0.620, 0.669) | 49.7% | 0 | 0 | 0 | 0 | — |
| 56 | 56 | 0.6615 | 0.645  (0.620, 0.669) | 50.2% | 0 | 0 | 0 | 0 | — |
| 57 | 57 | 0.6617 | 0.645  (0.620, 0.669) | 50.8% | 0 | 0 | 0 | 0 | — |
| 58 | 58 | 0.6618 | 0.645  (0.620, 0.670) | 51.2% | 0 | 0 | 0 | 0 | — |
| 59 | 59 | 0.6621 | 0.645  (0.620, 0.669) | 51.6% | 0 | 0 | 0 | 0 | — |
| 60 | 60 | 0.6620 | 0.645  (0.619, 0.669) | 51.6% | 0 | 0 | 0 | 0 | — |
| 61 | 61 | 0.6619 | 0.645  (0.619, 0.669) | 51.7% | 0 | 0 | 0 | 0 | — |
| 62 | 62 | 0.6619 | 0.645  (0.619, 0.669) | 52.3% | 0 | 0 | 0 | 0 | — |
| 63 | 63 | 0.6619 | 0.645  (0.619, 0.669) | 52.8% | 0 | 0 | 0 | 0 | — |
| 64 | 64 | 0.6617 | 0.645  (0.619, 0.669) | 52.7% | 0 | 0 | 0 | 0 | — |
| 65 | 65 | 0.6616 | 0.645  (0.620, 0.669) | 53.3% | 0 | 0 | 0 | 0 | — |
| 66 | 66 | 0.6616 | 0.645  (0.619, 0.669) | 53.2% | 0 | 0 | 0 | 0 | — |
| 67 | 67 | 0.6616 | 0.645  (0.620, 0.669) | 53.7% | 0 | 0 | 0 | 0 | — |
| 68 | 68 | 0.6617 | 0.645  (0.620, 0.669) | 54.0% | 0 | 0 | 0 | 0 | — |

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
| 7 | arm, ggt, glucose, hb, inr, sbp, wbc |
| 8 | arm, fev1, ggt, hb, rbc, urine_albumin, urine_creatinine, wbc |
| 9 | albumin, arm, fev1, ggt, hb, rbc, urine_albumin, urine_creatinine, wbc |
| 10 | albumin, arm, fev1, ggt, hb, pulse, rbc, urine_albumin, urine_creatinine, wbc |
| 11 | albumin, arm, fev1, ggt, hb, pulse, rbc, triceps, urine_albumin, urine_creatinine, wbc |
| 12 | albumin, arm, fev1, ggt, hct, hdl, pulse, rbc, triceps, urine_albumin, urine_creatinine, wbc |
| 13 | albumin, arm, fev1, ggt, hct, hdl, pulse, rbc, sbp, triceps, urine_albumin, urine_creatinine, wbc |
| 14 | albumin, arm, fev1, ggt, hb, hdl, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, wbc |
| 15 | albumin, arm, crp, fev1, ggt, hb, hdl, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, wbc |
| 16 | albumin, arm, bun, crp, fev1, ggt, hct, hdl, pulse, rbc, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 17 | albumin, arm, bun, crp, fev1, ggt, hb, hdl, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, wbc |
| 18 | albumin, alp, arm, bun, ggt, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 19 | albumin, arm, bun, crp, ggt, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 20 | albumin, arm, bun, crp, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 21 | albumin, arm, bun, crp, dbp, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 22 | albumin, arm, bun, crp, dbp, esr, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 23 | albumin, alp, arm, bun, crp, dbp, esr, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 24 | albumin, alp, arm, bun, crp, dbp, esr, ggt, glucose, hb, hct, hdl, iron, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| **25** | albumin, alp, arm, bun, crp, dbp, esr, ggt, glucose, hb, hct, hdl, iron, lymphocytes, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 26 | albumin, alp, arm, bun, crp, dbp, esr, ggt, glucose, hb, hct, hdl, iron, lymphocytes, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 27 | albumin, alp, arm, bun, creatinine, crp, dbp, esr, ggt, glucose, hb, hct, hdl, iron, lymphocytes, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 28 | albumin, arm, bun, creatinine, crp, dbp, esr, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 29 | albumin, alp, arm, bun, creatinine, crp, dbp, esr, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, rbc, rdw, sbp, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 30 | albumin, alp, arm, bun, creatinine, crp, dbp, esr, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 31 | albumin, alp, arm, bun, creatinine, crp, dbp, esr, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 32 | albumin, alp, arm, bun, creatinine, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 33 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 34 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 35 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 36 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 37 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hdl, height, hip, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | albumin, alp, arm, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | albumin, alp, arm, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | albumin, alp, arm, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | albumin, alp, alt, arm, ast, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, phosphorus, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, phosphorus, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, pef, phosphorus, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 55 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, pef, phosphorus, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 56 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, ogtt, pef, phosphorus, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 57 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 58 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 59 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 60 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 61 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 62 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 63 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 64 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 65 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 66 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, platelets, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 67 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, platelets, potassium, pr, pt, pth, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 68 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, platelets, potassium, pr, pt, pth, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
