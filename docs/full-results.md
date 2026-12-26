# Performance at every measurement budget

> This page describes the [v2026-12-26.2 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-26.2). For the current screening through Step 13, see the [survival study](../research/README.md).

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

The five-fold column selected the budget. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

13,443 participants · 3,610 deaths · 3,575,298 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5762 | 0.597  (0.575, 0.619) | 71.3% | 3,852 | 3,851 | 1,002 | 1,409,397 | 0.597  (0.554, 0.638) |
| 2 | 2 | 0.6015 | 0.598  (0.577, 0.618) | 53.3% | 3,743 | 3,742 | 966 | 1,312,825 | 0.593  (0.551, 0.633) |
| 3 | 3 | 0.6210 | 0.622  (0.601, 0.642) | 50.3% | 3,489 | 3,489 | 903 | 1,197,194 | 0.628  (0.583, 0.671) |
| 4 | 4 | 0.6206 | 0.623  (0.602, 0.644) | 44.1% | 3,431 | 3,431 | 887 | 1,148,282 | 0.626  (0.583, 0.667) |
| 5 | 5 | 0.6285 | 0.631  (0.609, 0.651) | 45.7% | 2,487 | 2,487 | 472 | 311,794 | 0.630  (0.569, 0.687) |
| 6 | 6 | 0.6332 | 0.637  (0.615, 0.659) | 42.1% | 2,487 | 2,487 | 472 | 311,794 | 0.622  (0.555, 0.685) |
| 7 | 7 | 0.6416 | 0.637  (0.615, 0.658) | 50.5% | 0 | 0 | 0 | 0 | — |
| 8 | 8 | 0.6473 | 0.644  (0.622, 0.666) | 42.5% | 2,469 | 2,469 | 468 | 306,143 | 0.630  (0.561, 0.695) |
| 9 | 9 | 0.6516 | 0.644  (0.621, 0.667) | 40.7% | 2,469 | 2,469 | 468 | 306,143 | 0.626  (0.555, 0.692) |
| 10 | 10 | 0.6527 | 0.643  (0.620, 0.666) | 37.9% | 2,469 | 2,469 | 468 | 306,143 | 0.628  (0.552, 0.698) |
| 11 | 11 | 0.6533 | 0.645  (0.621, 0.668) | 36.3% | 2,441 | 2,441 | 460 | 297,473 | 0.632  (0.557, 0.701) |
| 12 | 12 | 0.6579 | 0.644  (0.620, 0.667) | 36.2% | 2,437 | 2,437 | 460 | 297,316 | 0.624  (0.548, 0.694) |
| 13 | 13 | 0.6562 | 0.645  (0.622, 0.667) | 36.9% | 2,437 | 2,437 | 460 | 297,316 | 0.633  (0.566, 0.696) |
| 14 | 14 | 0.6601 | 0.649  (0.624, 0.673) | 40.8% | 0 | 0 | 0 | 0 | — |
| 15 | 15 | 0.6598 | 0.651  (0.626, 0.675) | 40.7% | 0 | 0 | 0 | 0 | — |
| 16 | 16 | 0.6602 | 0.651  (0.627, 0.674) | 41.0% | 0 | 0 | 0 | 0 | — |
| 17 | 17 | 0.6604 | 0.652  (0.626, 0.676) | 44.7% | 0 | 0 | 0 | 0 | — |
| 18 | 18 | 0.6610 | 0.653  (0.628, 0.677) | 41.9% | 434 | 434 | 247 | 75,660 | 0.660  (0.593, 0.721) |
| 19 | 19 | 0.6608 | 0.654  (0.629, 0.678) | 40.9% | 431 | 431 | 246 | 74,892 | 0.658  (0.593, 0.718) |
| 20 | 20 | 0.6637 | 0.653  (0.629, 0.677) | 41.1% | 431 | 431 | 246 | 74,892 | 0.663  (0.600, 0.720) |
| 21 | 21 | 0.6628 | 0.654  (0.630, 0.677) | 43.5% | 0 | 0 | 0 | 0 | — |
| **22** | 22 | 0.6642 | 0.656  (0.633, 0.679) | 42.8% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6666 | 0.656  (0.633, 0.679) | 43.9% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6662 | 0.657  (0.633, 0.680) | 42.0% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6674 | 0.658  (0.634, 0.681) | 42.0% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6668 | 0.658  (0.634, 0.681) | 43.0% | 0 | 0 | 0 | 0 | — |
| 27 | 27 | 0.6676 | 0.658  (0.634, 0.681) | 45.3% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6675 | 0.658  (0.635, 0.681) | 46.7% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6686 | 0.658  (0.635, 0.681) | 45.9% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6684 | 0.659  (0.635, 0.682) | 47.3% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6689 | 0.659  (0.635, 0.682) | 47.2% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6691 | 0.657  (0.633, 0.681) | 45.3% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6692 | 0.654  (0.629, 0.679) | 45.7% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6695 | 0.655  (0.629, 0.679) | 46.8% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6696 | 0.656  (0.630, 0.680) | 45.8% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6705 | 0.656  (0.631, 0.681) | 46.0% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.6707 | 0.656  (0.631, 0.680) | 45.9% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.6708 | 0.656  (0.631, 0.681) | 46.0% | 0 | 0 | 0 | 0 | — |
| 39 | 39 | 0.6713 | 0.656  (0.631, 0.681) | 47.1% | 0 | 0 | 0 | 0 | — |
| 40 | 40 | 0.6708 | 0.657  (0.632, 0.681) | 47.9% | 0 | 0 | 0 | 0 | — |
| 41 | 41 | 0.6708 | 0.656  (0.631, 0.680) | 47.8% | 0 | 0 | 0 | 0 | — |
| 42 | 42 | 0.6706 | 0.657  (0.632, 0.681) | 47.8% | 0 | 0 | 0 | 0 | — |
| 43 | 43 | 0.6716 | 0.657  (0.633, 0.681) | 48.5% | 0 | 0 | 0 | 0 | — |
| 44 | 44 | 0.6712 | 0.657  (0.633, 0.681) | 48.4% | 0 | 0 | 0 | 0 | — |
| 45 | 45 | 0.6715 | 0.657  (0.633, 0.681) | 48.3% | 0 | 0 | 0 | 0 | — |
| 46 | 46 | 0.6713 | 0.658  (0.633, 0.682) | 48.4% | 0 | 0 | 0 | 0 | — |
| 47 | 47 | 0.6714 | 0.657  (0.633, 0.681) | 47.6% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.6709 | 0.658  (0.632, 0.682) | 48.0% | 0 | 0 | 0 | 0 | — |
| 49 | 49 | 0.6710 | 0.658  (0.633, 0.682) | 48.2% | 0 | 0 | 0 | 0 | — |
| 50 | 50 | 0.6712 | 0.658  (0.633, 0.682) | 50.1% | 0 | 0 | 0 | 0 | — |
| 51 | 51 | 0.6717 | 0.658  (0.633, 0.682) | 50.3% | 0 | 0 | 0 | 0 | — |
| 52 | 52 | 0.6717 | 0.658  (0.634, 0.682) | 50.7% | 0 | 0 | 0 | 0 | — |
| 53 | 53 | 0.6720 | 0.659  (0.634, 0.682) | 50.6% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.6720 | 0.659  (0.634, 0.683) | 50.3% | 0 | 0 | 0 | 0 | — |
| 55 | 55 | 0.6723 | 0.660  (0.635, 0.683) | 50.4% | 0 | 0 | 0 | 0 | — |
| 56 | 56 | 0.6723 | 0.659  (0.635, 0.683) | 50.3% | 0 | 0 | 0 | 0 | — |
| 57 | 57 | 0.6718 | 0.659  (0.634, 0.683) | 50.2% | 0 | 0 | 0 | 0 | — |
| 58 | 58 | 0.6719 | 0.659  (0.635, 0.683) | 50.6% | 0 | 0 | 0 | 0 | — |
| 59 | 59 | 0.6723 | 0.659  (0.635, 0.683) | 51.0% | 0 | 0 | 0 | 0 | — |
| 60 | 60 | 0.6725 | 0.659  (0.635, 0.683) | 51.2% | 0 | 0 | 0 | 0 | — |
| 61 | 61 | 0.6722 | 0.659  (0.635, 0.683) | 51.7% | 0 | 0 | 0 | 0 | — |
| 62 | 62 | 0.6722 | 0.659  (0.635, 0.683) | 51.0% | 0 | 0 | 0 | 0 | — |
| 63 | 63 | 0.6725 | 0.659  (0.634, 0.683) | 51.5% | 0 | 0 | 0 | 0 | — |
| 64 | 64 | 0.6724 | 0.660  (0.635, 0.684) | 51.3% | 0 | 0 | 0 | 0 | — |
| 65 | 65 | 0.6725 | 0.659  (0.635, 0.683) | 51.5% | 0 | 0 | 0 | 0 | — |
| 66 | 66 | 0.6726 | 0.659  (0.635, 0.683) | 51.9% | 0 | 0 | 0 | 0 | — |
| 67 | 67 | 0.6726 | 0.659  (0.635, 0.683) | 52.2% | 0 | 0 | 0 | 0 | — |
| 68 | 68 | 0.6725 | 0.660  (0.635, 0.683) | 52.6% | 0 | 0 | 0 | 0 | — |
| 69 | 69 | 0.6726 | 0.660  (0.635, 0.684) | 52.9% | 0 | 0 | 0 | 0 | — |
| 70 | 70 | 0.6725 | 0.660  (0.635, 0.684) | 52.8% | 0 | 0 | 0 | 0 | — |
| 71 | 71 | 0.6724 | 0.660  (0.635, 0.684) | 53.0% | 0 | 0 | 0 | 0 | — |
| 72 | 72 | 0.6724 | 0.660  (0.635, 0.684) | 53.1% | 0 | 0 | 0 | 0 | — |
| 73 | 73 | 0.6724 | 0.660  (0.635, 0.684) | 53.6% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | fev1 |
| 2 | fev1, pulse |
| 3 | pef, pulse, rdw |
| 4 | albumin, pef, pulse, rdw |
| 5 | albumin, ggt, pef, pulse, rdw |
| 6 | albumin, ggt, pef, pulse, rdw, wbc |
| 7 | ggt, pef, pt, pulse, rbc, rdw, wbc |
| 8 | albumin, ggt, pef, pulse, rdw, urine_albumin, urine_creatinine, wbc |
| 9 | albumin, ggt, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 10 | albumin, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 11 | albumin, arm, ggt, hct, pef, pulse, rbc, rdw, urine_albumin, urine_creatinine, wbc |
| 12 | albumin, arm, ggt, hct, pef, pulse, rbc, rdw, total_protein, urine_albumin, urine_creatinine, wbc |
| 13 | albumin, alp, arm, ggt, hct, pef, pulse, rbc, rdw, total_protein, urine_albumin, urine_creatinine, wbc |
| 14 | albumin, arm, bun, ggt, hct, pef, pt, pulse, rbc, rdw, total_protein, urine_albumin, urine_creatinine, wbc |
| 15 | a1c, albumin, arm, bun, ggt, hct, pef, pt, pulse, rbc, rdw, total_protein, urine_albumin, urine_creatinine, wbc |
| 16 | a1c, albumin, alp, arm, bun, ggt, hct, pef, pt, pulse, rbc, rdw, total_protein, urine_albumin, urine_creatinine, wbc |
| 17 | a1c, albumin, arm, bun, ecg_rate, ggt, hct, pef, pt, pulse, qt, rbc, rdw, total_protein, urine_albumin, urine_creatinine, wbc |
| 18 | a1c, albumin, arm, bun, calcium, crp, ecg_rate, ggt, hct, pef, pulse, qt, rbc, rdw, total_protein, urine_albumin, urine_creatinine, wbc |
| 19 | a1c, albumin, arm, bun, calcium, crp, ecg_rate, ggt, hct, pef, pulse, qt, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 20 | a1c, albumin, alp, arm, bun, calcium, crp, ecg_rate, ggt, hct, pef, pulse, qt, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 21 | a1c, albumin, alp, arm, bun, calcium, crp, ecg_rate, ggt, hct, pef, pt, pulse, qt, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| **22** | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, ggt, hct, pef, pt, pulse, qt, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 23 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, fev1, ggt, hct, pef, pt, pulse, qt, rbc, rdw, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 24 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, ggt, hct, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 25 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, ggt, hct, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 26 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, fev1, ggt, hct, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 27 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 28 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 29 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 30 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 31 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 32 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hb, hct, ldh, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, wbc |
| 33 | a1c, albumin, alp, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 34 | a1c, albumin, alp, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 35 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hb, hct, height, hip, ldh, mass, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 36 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 37 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, waist, wbc |
| 38 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | a1c, albumin, alp, arm, bun, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | a1c, albumin, alp, arm, bun, c_peptide, calcium, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | a1c, albumin, alp, arm, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, lymph_pct, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, lymphocytes, mass, monocytes, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, hb, hct, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fvc, ggt, hb, hct, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fvc, ggt, hb, hct, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, arm, bicarb, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, arm, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 55 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 56 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 57 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 58 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 59 | a1c, albumin, alp, arm, ast, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 60 | a1c, albumin, alp, arm, ast, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 61 | a1c, albumin, alp, arm, ast, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 62 | a1c, albumin, alp, alt, arm, ast, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 63 | a1c, albumin, alp, alt, arm, ast, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 64 | a1c, albumin, alp, alt, arm, ast, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 65 | a1c, albumin, alp, alt, arm, ast, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 66 | a1c, albumin, alp, alt, arm, ast, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 67 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 68 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 69 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 70 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 71 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, ferritin, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 72 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, ferritin, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, monocytes, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 73 | a1c, albumin, alp, alt, arm, ast, axis, b12, bicarb, bili, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, ferritin, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, monocytes, morning_albumin, neutrophils, other_grip, pef, phosphorus, platelets, potassium, pt, pulse, qrs, qt, rbc, rdw, sbp, sodium, sri, suprailiac, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

## Women

15,011 participants · 2,910 deaths · 3,771,004 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5620 | 0.554  (0.531, 0.577) | 87.8% | 1,838 | 1,838 | 488 | 333,721 | 0.553  (0.495, 0.610) |
| 2 | 2 | 0.5837 | 0.576  (0.554, 0.598) | 58.5% | 4,848 | 4,847 | 1,196 | 1,696,372 | 0.562  (0.528, 0.595) |
| 3 | 3 | 0.5985 | 0.589  (0.567, 0.611) | 56.9% | 4,592 | 4,591 | 1,124 | 1,505,237 | 0.563  (0.526, 0.599) |
| 4 | 4 | 0.6055 | 0.620  (0.598, 0.641) | 40.9% | 2,917 | 2,917 | 458 | 400,152 | 0.661  (0.611, 0.707) |
| 5 | 5 | 0.6137 | 0.624  (0.602, 0.645) | 36.8% | 2,917 | 2,917 | 458 | 400,152 | 0.664  (0.610, 0.714) |
| 6 | 6 | 0.6174 | 0.626  (0.605, 0.647) | 38.4% | 2,915 | 2,915 | 456 | 398,030 | 0.663  (0.610, 0.713) |
| 7 | 7 | 0.6210 | 0.627  (0.605, 0.649) | 47.2% | 0 | 0 | 0 | 0 | — |
| 8 | 8 | 0.6223 | 0.629  (0.606, 0.652) | 37.5% | 2,907 | 2,906 | 453 | 393,858 | 0.657  (0.602, 0.708) |
| 9 | 9 | 0.6257 | 0.629  (0.605, 0.652) | 43.5% | 0 | 0 | 0 | 0 | — |
| 10 | 10 | 0.6298 | 0.626  (0.602, 0.649) | 40.2% | 0 | 0 | 0 | 0 | — |
| 11 | 11 | 0.6328 | 0.622  (0.596, 0.647) | 41.1% | 0 | 0 | 0 | 0 | — |
| 12 | 12 | 0.6346 | 0.621  (0.595, 0.646) | 41.0% | 0 | 0 | 0 | 0 | — |
| 13 | 13 | 0.6357 | 0.622  (0.594, 0.649) | 35.7% | 2,746 | 2,745 | 439 | 374,941 | 0.674  (0.623, 0.721) |
| 14 | 14 | 0.6382 | 0.625  (0.598, 0.652) | 35.8% | 2,743 | 2,741 | 439 | 374,858 | 0.678  (0.625, 0.726) |
| 15 | 15 | 0.6402 | 0.628  (0.600, 0.654) | 35.1% | 2,093 | 2,091 | 398 | 332,050 | 0.674  (0.614, 0.729) |
| 16 | 16 | 0.6421 | 0.631  (0.604, 0.658) | 35.6% | 2,093 | 2,091 | 398 | 332,050 | 0.683  (0.623, 0.737) |
| 17 | 17 | 0.6435 | 0.636  (0.609, 0.662) | 36.1% | 2,093 | 2,090 | 398 | 332,050 | 0.688  (0.628, 0.742) |
| 18 | 18 | 0.6454 | 0.634  (0.607, 0.661) | 35.9% | 2,082 | 2,079 | 393 | 324,661 | 0.684  (0.624, 0.739) |
| 19 | 19 | 0.6463 | 0.633  (0.606, 0.660) | 36.7% | 2,080 | 2,077 | 392 | 323,278 | 0.685  (0.624, 0.739) |
| 20 | 20 | 0.6471 | 0.634  (0.606, 0.660) | 37.7% | 2,021 | 2,018 | 388 | 318,107 | 0.683  (0.622, 0.738) |
| 21 | 21 | 0.6477 | 0.634  (0.607, 0.661) | 39.9% | 0 | 0 | 0 | 0 | — |
| 22 | 22 | 0.6499 | 0.635  (0.608, 0.662) | 41.3% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6511 | 0.636  (0.608, 0.662) | 39.2% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6505 | 0.640  (0.613, 0.666) | 40.7% | 0 | 0 | 0 | 0 | — |
| 25 | 25 | 0.6523 | 0.640  (0.613, 0.666) | 41.1% | 0 | 0 | 0 | 0 | — |
| 26 | 26 | 0.6537 | 0.639  (0.612, 0.665) | 40.0% | 0 | 0 | 0 | 0 | — |
| **27** | 27 | 0.6544 | 0.640  (0.613, 0.666) | 40.4% | 0 | 0 | 0 | 0 | — |
| 28 | 28 | 0.6561 | 0.639  (0.613, 0.664) | 41.7% | 0 | 0 | 0 | 0 | — |
| 29 | 29 | 0.6567 | 0.640  (0.614, 0.666) | 41.9% | 0 | 0 | 0 | 0 | — |
| 30 | 30 | 0.6580 | 0.641  (0.615, 0.667) | 41.5% | 0 | 0 | 0 | 0 | — |
| 31 | 31 | 0.6584 | 0.642  (0.617, 0.668) | 41.2% | 0 | 0 | 0 | 0 | — |
| 32 | 32 | 0.6594 | 0.646  (0.620, 0.671) | 44.0% | 0 | 0 | 0 | 0 | — |
| 33 | 33 | 0.6597 | 0.644  (0.618, 0.670) | 43.0% | 0 | 0 | 0 | 0 | — |
| 34 | 34 | 0.6607 | 0.643  (0.617, 0.668) | 42.8% | 0 | 0 | 0 | 0 | — |
| 35 | 35 | 0.6604 | 0.643  (0.617, 0.668) | 42.9% | 0 | 0 | 0 | 0 | — |
| 36 | 36 | 0.6603 | 0.644  (0.618, 0.669) | 43.6% | 0 | 0 | 0 | 0 | — |
| 37 | 37 | 0.6601 | 0.644  (0.619, 0.669) | 43.5% | 0 | 0 | 0 | 0 | — |
| 38 | 38 | 0.6598 | 0.644  (0.618, 0.669) | 44.8% | 0 | 0 | 0 | 0 | — |
| 39 | 39 | 0.6600 | 0.645  (0.620, 0.669) | 42.9% | 0 | 0 | 0 | 0 | — |
| 40 | 40 | 0.6601 | 0.643  (0.618, 0.667) | 46.4% | 0 | 0 | 0 | 0 | — |
| 41 | 41 | 0.6600 | 0.643  (0.617, 0.668) | 47.3% | 0 | 0 | 0 | 0 | — |
| 42 | 42 | 0.6600 | 0.642  (0.617, 0.667) | 47.3% | 0 | 0 | 0 | 0 | — |
| 43 | 43 | 0.6599 | 0.642  (0.617, 0.667) | 47.3% | 0 | 0 | 0 | 0 | — |
| 44 | 44 | 0.6609 | 0.642  (0.617, 0.667) | 48.1% | 0 | 0 | 0 | 0 | — |
| 45 | 45 | 0.6612 | 0.643  (0.617, 0.667) | 48.0% | 0 | 0 | 0 | 0 | — |
| 46 | 46 | 0.6613 | 0.643  (0.618, 0.668) | 48.1% | 0 | 0 | 0 | 0 | — |
| 47 | 47 | 0.6612 | 0.644  (0.618, 0.668) | 48.5% | 0 | 0 | 0 | 0 | — |
| 48 | 48 | 0.6608 | 0.644  (0.618, 0.668) | 49.0% | 0 | 0 | 0 | 0 | — |
| 49 | 49 | 0.6608 | 0.643  (0.618, 0.668) | 49.5% | 0 | 0 | 0 | 0 | — |
| 50 | 50 | 0.6611 | 0.643  (0.618, 0.668) | 49.9% | 0 | 0 | 0 | 0 | — |
| 51 | 51 | 0.6613 | 0.644  (0.618, 0.668) | 50.3% | 0 | 0 | 0 | 0 | — |
| 52 | 52 | 0.6614 | 0.643  (0.618, 0.668) | 50.1% | 0 | 0 | 0 | 0 | — |
| 53 | 53 | 0.6616 | 0.644  (0.618, 0.668) | 50.0% | 0 | 0 | 0 | 0 | — |
| 54 | 54 | 0.6616 | 0.644  (0.619, 0.669) | 50.0% | 0 | 0 | 0 | 0 | — |
| 55 | 55 | 0.6615 | 0.645  (0.620, 0.669) | 50.0% | 0 | 0 | 0 | 0 | — |
| 56 | 56 | 0.6614 | 0.646  (0.621, 0.670) | 50.1% | 0 | 0 | 0 | 0 | — |
| 57 | 57 | 0.6619 | 0.646  (0.621, 0.670) | 50.0% | 0 | 0 | 0 | 0 | — |
| 58 | 58 | 0.6620 | 0.646  (0.621, 0.670) | 50.2% | 0 | 0 | 0 | 0 | — |
| 59 | 59 | 0.6620 | 0.646  (0.621, 0.670) | 50.1% | 0 | 0 | 0 | 0 | — |
| 60 | 60 | 0.6620 | 0.646  (0.622, 0.670) | 51.2% | 0 | 0 | 0 | 0 | — |
| 61 | 61 | 0.6622 | 0.646  (0.622, 0.670) | 51.5% | 0 | 0 | 0 | 0 | — |
| 62 | 62 | 0.6621 | 0.646  (0.622, 0.670) | 51.9% | 0 | 0 | 0 | 0 | — |
| 63 | 63 | 0.6621 | 0.646  (0.622, 0.670) | 52.5% | 0 | 0 | 0 | 0 | — |
| 64 | 64 | 0.6623 | 0.646  (0.621, 0.671) | 53.0% | 0 | 0 | 0 | 0 | — |
| 65 | 65 | 0.6622 | 0.646  (0.621, 0.670) | 52.9% | 0 | 0 | 0 | 0 | — |
| 66 | 66 | 0.6620 | 0.646  (0.621, 0.670) | 53.4% | 0 | 0 | 0 | 0 | — |
| 67 | 67 | 0.6622 | 0.646  (0.621, 0.670) | 53.9% | 0 | 0 | 0 | 0 | — |
| 68 | 68 | 0.6620 | 0.646  (0.621, 0.671) | 54.4% | 0 | 0 | 0 | 0 | — |
| 69 | 69 | 0.6619 | 0.646  (0.621, 0.671) | 54.4% | 0 | 0 | 0 | 0 | — |
| 70 | 70 | 0.6619 | 0.646  (0.621, 0.671) | 54.3% | 0 | 0 | 0 | 0 | — |
| 71 | 71 | 0.6619 | 0.646  (0.621, 0.671) | 54.7% | 0 | 0 | 0 | 0 | — |
| 72 | 72 | 0.6618 | 0.646  (0.621, 0.671) | 55.0% | 0 | 0 | 0 | 0 | — |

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
| 12 | arm, crp, ggt, glucose, hb, inr, pef, pulse, rbc, sbp, urate, wbc |
| 13 | albumin, alp, arm, ggt, hct, pef, pulse, rbc, sbp, urate, urine_albumin, urine_creatinine, wbc |
| 14 | a1c, albumin, alp, arm, ggt, hb, pef, pulse, rbc, sbp, urate, urine_albumin, urine_creatinine, wbc |
| 15 | a1c, albumin, alp, arm, ggt, hct, pef, pulse, rbc, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 16 | a1c, albumin, alp, arm, bun, ggt, hct, pef, pulse, rbc, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 17 | a1c, albumin, alp, arm, bun, ggt, hb, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 18 | a1c, albumin, alp, arm, bun, ggt, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 19 | a1c, albumin, alp, arm, bun, crp, ggt, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 20 | albumin, alp, arm, bun, crp, ggt, glucose, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 21 | albumin, alp, arm, bun, crp, esr, ggt, glucose, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 22 | albumin, alp, arm, bun, crp, esr, fev1, ggt, glucose, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 23 | albumin, alp, arm, bun, crp, esr, fev1, ggt, glucose, hb, hct, hdl, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 24 | albumin, alp, arm, bun, crp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, wbc |
| 25 | albumin, alp, arm, bun, crp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 26 | albumin, alp, arm, bun, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| **27** | albumin, alp, arm, bun, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, lymphocytes, magnesium, pef, pulse, rbc, rdw, sbp, triceps, urate, urine_albumin, urine_creatinine, vitd, wbc |
| 28 | albumin, alp, arm, bun, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, magnesium, pef, pulse, rbc, rdw, sbp, thigh, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 29 | albumin, alp, arm, bun, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, lymphocytes, magnesium, pef, pulse, rbc, rdw, sbp, thigh, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 30 | albumin, alp, arm, bun, creatinine, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, lymphocytes, magnesium, pef, pulse, rbc, rdw, sbp, thigh, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 31 | albumin, alp, arm, bun, creatinine, crp, dbp, esr, fev1, folate, ggt, glucose, hb, hct, hdl, iron, lymphocytes, magnesium, pef, pulse, rbc, rdw, sbp, thigh, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 32 | albumin, alp, arm, bun, creatinine, crp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, iron, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, thigh, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 33 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, iron, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, thigh, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 34 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, iron, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 35 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hdl, iron, lymph_pct, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 36 | albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hcy, hdl, iron, lymph_pct, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 37 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hcy, hdl, iron, lymph_pct, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 38 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fvc, ggt, glucose, hb, hct, hcy, hdl, iron, lymph_pct, lymphocytes, magnesium, pef, pulse, qt, rbc, rdw, sbp, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 39 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, ggt, glucose, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 40 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, ggt, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tg, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 41 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tg, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 42 | a1c, albumin, alp, arm, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tg, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 43 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, tg, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 44 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, sri, tg, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 45 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 46 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 47 | a1c, albumin, alp, arm, bicarb, bun, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 48 | a1c, albumin, alp, arm, bicarb, bun, calf, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 49 | a1c, albumin, alp, arm, bicarb, bun, calf, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 50 | a1c, albumin, alp, arm, axis, bicarb, bun, calf, creatinine, crp, dbp, ecg_rate, esr, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 51 | a1c, albumin, alp, arm, axis, bicarb, bun, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 52 | a1c, albumin, alp, arm, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 53 | a1c, albumin, alp, arm, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 54 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 55 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 56 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, ogtt, pef, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 57 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 58 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 59 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 60 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 61 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 62 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 63 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 64 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 65 | a1c, albumin, alp, alt, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 66 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 67 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 68 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 69 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 70 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, platelets, potassium, pr, pt, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 71 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, platelets, potassium, pr, pt, pth, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |
| 72 | a1c, albumin, alp, alt, apoa1, arm, ast, axis, bicarb, bun, c_peptide, calcium, calf, chloride, creatinine, crp, dbp, ecg_rate, esr, fef, fev1, fev6, folate, fpg, fvc, ggt, glucose, grip, hb, hct, hcy, hdl, height, hip, inr, insulin, iron, ldh, lymph_pct, lymphocytes, magnesium, mass, mono_pct, neutrophils, ogtt, pef, phosphorus, platelets, potassium, pr, pt, pth, pulse, qt, rbc, rdw, sbp, sodium, specific_gravity, sri, tc, tg, thigh, tibc, total_protein, triceps, urate, urine_albumin, urine_creatinine, vitd, waist, wbc |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
