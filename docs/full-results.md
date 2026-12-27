# Performance at every measurement budget

This table reports the budget search with one smoothing setting per sex. For the subsequent per-term smoothing check, see the [paired comparisons](curves.md). Each row describes a budget in distinct readings. Derived terms sharing a measurement pay for it once. A larger budget may reuse an earlier panel. The first 95% crossing in development is bold.

The five-fold column selected the budget. The internal holdout column uses the same people for every budget within sex, estimating absent measurements. The final columns restrict each panel to people with all its terms measured. Changes in population make the last column unsuitable for choosing a winner. A dash means no comparable pairs.

Both the research code and the calculator use the same bounded curves beyond the training range. The calculator flags extrapolations. The supported column counts measured cases inside all training ranges.

## Men

13,247 participants · 3,567 deaths · 3,549,193 comparable pairs. [Panel definitions and weights](../results/path-primary-men.json) · [Matched estimates and paired differences](../results/audit-men.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5619 | 0.574  (0.555, 0.593) | 44.2% | 7,387 | 7,387 | 1,806 | 1,929,535 | 0.607  (0.581, 0.632) |
| 2 | 2 | 0.5814 | 0.595  (0.576, 0.614) | 57.2% | 3,583 | 3,583 | 937 | 1,283,084 | 0.636  (0.598, 0.672) |
| 3 | 3 | 0.5910 | 0.603  (0.583, 0.622) | 55.3% | 2,532 | 2,532 | 481 | 323,650 | 0.648  (0.585, 0.706) |
| 4 | 4 | 0.5992 | 0.595  (0.574, 0.616) | 37.6% | 3,583 | 3,583 | 937 | 1,283,084 | 0.622  (0.577, 0.665) |
| 5 | 5 | 0.6081 | 0.596  (0.577, 0.616) | 38.8% | 3,518 | 3,518 | 919 | 1,226,358 | 0.623  (0.586, 0.659) |
| 6 | 6 | 0.6151 | 0.605  (0.586, 0.624) | 35.8% | 3,446 | 3,446 | 892 | 1,163,543 | 0.643  (0.608, 0.677) |
| 7 | 7 | 0.6250 | 0.604  (0.584, 0.623) | 34.4% | 2,861 | 2,861 | 845 | 1,118,173 | 0.639  (0.603, 0.674) |
| 8 | 8 | 0.6294 | 0.609  (0.589, 0.628) | 36.1% | 1,917 | 1,917 | 430 | 287,850 | 0.653  (0.596, 0.706) |
| 9 | 9 | 0.6371 | 0.614  (0.593, 0.634) | 36.3% | 1,914 | 1,914 | 430 | 287,441 | 0.654  (0.593, 0.710) |
| **10** | 10 | 0.6383 | 0.617  (0.597, 0.638) | 35.3% | 1,914 | 1,914 | 430 | 287,441 | 0.663  (0.606, 0.715) |
| 11 | 11 | 0.6385 | 0.616  (0.596, 0.636) | 38.1% | 1,914 | 1,913 | 430 | 287,441 | 0.662  (0.602, 0.717) |
| 12 | 12 | 0.6400 | 0.618  (0.597, 0.639) | 41.5% | 897 | 897 | 334 | 240,402 | 0.656  (0.588, 0.718) |
| 13 | 13 | 0.6409 | 0.617  (0.596, 0.637) | 43.5% | 897 | 896 | 334 | 240,402 | 0.653  (0.584, 0.716) |
| 14 | 14 | 0.6422 | 0.614  (0.593, 0.635) | 40.9% | 897 | 896 | 334 | 240,402 | 0.651  (0.581, 0.716) |
| 15 | 15 | 0.6426 | 0.614  (0.592, 0.635) | 44.2% | 897 | 896 | 334 | 240,402 | 0.649  (0.577, 0.715) |
| 16 | 16 | 0.6422 | 0.614  (0.593, 0.635) | 44.1% | 893 | 892 | 333 | 238,511 | 0.640  (0.562, 0.712) |
| 17 | 17 | 0.6432 | 0.616  (0.594, 0.637) | 43.7% | 893 | 892 | 333 | 238,511 | 0.630  (0.549, 0.705) |
| 18 | 18 | 0.6439 | 0.615  (0.593, 0.636) | 45.6% | 862 | 861 | 318 | 220,237 | 0.630  (0.550, 0.704) |
| 19 | 19 | 0.6448 | 0.614  (0.592, 0.636) | 44.6% | 882 | 881 | 328 | 232,139 | 0.632  (0.547, 0.710) |
| 20 | 20 | 0.6451 | 0.614  (0.592, 0.636) | 46.1% | 852 | 851 | 313 | 214,409 | 0.634  (0.550, 0.711) |
| 21 | 21 | 0.6451 | 0.614  (0.592, 0.636) | 47.6% | 846 | 845 | 308 | 209,866 | 0.631  (0.550, 0.706) |
| 22 | 22 | 0.6452 | 0.614  (0.591, 0.636) | 48.9% | 0 | 0 | 0 | 0 | — |
| 23 | 23 | 0.6450 | 0.614  (0.591, 0.636) | 50.2% | 0 | 0 | 0 | 0 | — |
| 24 | 24 | 0.6449 | 0.614  (0.591, 0.636) | 50.9% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | rdw |
| 2 | pef, rdw |
| 3 | ggt, pef, rdw |
| 4 | hct, pef, rbc, rdw |
| 5 | alp, hct, pef, rbc, rdw |
| 6 | alp, arm, hct, pef, rbc, rdw |
| 7 | alp, arm, hct, pef, rbc, rdw, triceps |
| 8 | alp, arm, ggt, hct, pef, rbc, rdw, triceps |
| 9 | a1c, alp, arm, ggt, hct, pef, rbc, rdw, triceps |
| **10** | a1c, alp, arm, creatinine, ggt, hct, pef, rbc, rdw, triceps |
| 11 | a1c, alp, arm, creatinine, fev1, ggt, hct, pef, rbc, rdw, triceps |
| 12 | a1c, alp, arm, creatinine, ggt, hct, height, hip, pef, rbc, rdw, triceps |
| 13 | a1c, alp, arm, creatinine, fev1, ggt, hct, height, hip, pef, rbc, rdw, triceps |
| 14 | a1c, alp, arm, creatinine, fev1, ggt, hb, hct, height, hip, pef, rbc, rdw, triceps |
| 15 | a1c, alp, arm, creatinine, fev1, fvc, ggt, hb, hct, height, hip, pef, rbc, rdw, triceps |
| 16 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, hb, hct, height, hip, pef, rbc, rdw, triceps |
| 17 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, hb, hct, height, hip, pef, rbc, rdw, triceps, urate |
| 18 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, hb, hct, height, hip, pef, rbc, rdw, suprailiac, triceps, urate |
| 19 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, hb, hct, height, hip, mass, pef, rbc, rdw, triceps, urate, waist |
| 20 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, hb, hct, height, hip, mass, pef, rbc, rdw, suprailiac, triceps, urate, waist |
| 21 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, hb, hct, height, hip, mass, pef, rbc, rdw, suprailiac, thigh, triceps, urate, waist |
| 22 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, grip, hb, hct, height, hip, mass, pef, rbc, rdw, suprailiac, thigh, triceps, urate, waist |
| 23 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, grip, hb, hct, height, hip, mass, other_grip, pef, rbc, rdw, suprailiac, thigh, triceps, urate, waist |
| 24 | a1c, alp, arm, creatinine, ferritin, fev1, folate, fvc, ggt, grip, hb, hct, height, hip, mass, other_grip, pef, rbc, rdw, suprailiac, thigh, triceps, urate, waist |

</details>

## Women

14,804 participants · 2,863 deaths · 3,744,899 comparable pairs. [Panel definitions and weights](../results/path-primary-women.json) · [Matched estimates and paired differences](../results/audit-women.json)

| Budget | Inputs | Five-fold C | Internal C (95% CI) | Est. terms | Measured | Supported | Deaths | Pairs | Measured C (95% CI) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0.5466 | 0.539  (0.519, 0.558) | 14.1% | 12,718 | 12,717 | 2,472 | 3,483,853 | 0.537  (0.516, 0.558) |
| 2 | 2 | 0.5799 | 0.567  (0.544, 0.591) | 57.9% | 4,848 | 4,847 | 1,196 | 1,696,372 | 0.574  (0.538, 0.609) |
| 3 | 3 | 0.5848 | 0.575  (0.553, 0.597) | 48.5% | 4,646 | 4,645 | 1,139 | 1,545,647 | 0.581  (0.543, 0.618) |
| 4 | 4 | 0.5888 | 0.574  (0.552, 0.596) | 40.4% | 4,646 | 4,645 | 1,139 | 1,545,647 | 0.585  (0.552, 0.617) |
| 5 | 5 | 0.5971 | 0.581  (0.558, 0.603) | 41.3% | 4,646 | 4,644 | 1,139 | 1,545,647 | 0.597  (0.561, 0.631) |
| 6 | 6 | 0.6011 | 0.582  (0.558, 0.606) | 42.0% | 4,537 | 4,535 | 1,106 | 1,457,075 | 0.598  (0.557, 0.638) |
| 7 | 7 | 0.6063 | 0.598  (0.573, 0.623) | 33.7% | 3,088 | 3,085 | 748 | 1,103,942 | 0.600  (0.546, 0.652) |
| 8 | 8 | 0.6110 | 0.600  (0.575, 0.624) | 35.6% | 2,159 | 2,157 | 409 | 347,363 | 0.628  (0.555, 0.695) |
| 9 | 9 | 0.6178 | 0.597  (0.571, 0.622) | 34.6% | 3,025 | 3,023 | 742 | 1,095,615 | 0.608  (0.556, 0.658) |
| 10 | 10 | 0.6204 | 0.598  (0.573, 0.622) | 36.2% | 2,157 | 2,156 | 409 | 347,311 | 0.625  (0.552, 0.693) |
| 11 | 11 | 0.6226 | 0.600  (0.575, 0.625) | 35.5% | 2,157 | 2,155 | 409 | 347,311 | 0.630  (0.558, 0.697) |
| **12** | 12 | 0.6253 | 0.600  (0.576, 0.624) | 39.8% | 1,102 | 1,100 | 338 | 310,850 | 0.611  (0.535, 0.682) |
| 13 | 13 | 0.6269 | 0.600  (0.575, 0.624) | 39.7% | 1,102 | 1,100 | 338 | 310,850 | 0.612  (0.537, 0.683) |
| 14 | 14 | 0.6281 | 0.604  (0.580, 0.627) | 40.0% | 1,097 | 1,095 | 336 | 307,645 | 0.628  (0.561, 0.691) |
| 15 | 15 | 0.6287 | 0.606  (0.582, 0.629) | 38.1% | 1,097 | 1,094 | 336 | 307,645 | 0.628  (0.559, 0.693) |
| 16 | 16 | 0.6293 | 0.607  (0.584, 0.629) | 41.9% | 1,097 | 1,094 | 336 | 307,645 | 0.634  (0.568, 0.695) |
| 17 | 17 | 0.6300 | 0.607  (0.584, 0.630) | 43.2% | 1,097 | 1,094 | 336 | 307,645 | 0.636  (0.569, 0.698) |
| 18 | 18 | 0.6305 | 0.607  (0.584, 0.630) | 45.7% | 1,097 | 1,091 | 336 | 307,645 | 0.634  (0.566, 0.696) |
| 19 | 19 | 0.6302 | 0.607  (0.584, 0.630) | 45.4% | 1,088 | 1,082 | 335 | 303,930 | 0.631  (0.565, 0.692) |
| 20 | 20 | 0.6303 | 0.607  (0.584, 0.630) | 45.9% | 1,088 | 1,082 | 335 | 303,930 | 0.631  (0.565, 0.693) |
| 21 | 21 | 0.6303 | 0.607  (0.584, 0.630) | 47.2% | 0 | 0 | 0 | 0 | — |

<details>
<summary>Inputs at each budget</summary>

| Budget | Measurements used by final fit |
|---:|---|
| 1 | arm |
| 2 | thigh, waist |
| 3 | hct, thigh, waist |
| 4 | hct, rbc, thigh, waist |
| 5 | hct, rbc, rdw, thigh, waist |
| 6 | alp, hct, rbc, rdw, thigh, waist |
| 7 | alp, arm, fev1, hb, rbc, rdw, triceps |
| 8 | alp, arm, ggt, hb, pef, rbc, rdw, triceps |
| 9 | a1c, alp, arm, hct, pef, rbc, rdw, triceps, urate |
| 10 | a1c, alp, arm, ggt, hct, pef, rbc, rdw, triceps, urate |
| 11 | a1c, alp, arm, creatinine, ggt, hct, pef, rbc, rdw, triceps, urate |
| **12** | a1c, alp, arm, creatinine, ggt, hct, pef, rbc, rdw, thigh, triceps, waist |
| 13 | a1c, alp, arm, creatinine, ggt, hct, pef, rbc, rdw, thigh, triceps, urate, waist |
| 14 | a1c, alp, arm, creatinine, folate, ggt, hct, pef, rbc, rdw, thigh, triceps, urate, waist |
| 15 | a1c, alp, arm, creatinine, folate, ggt, hb, hct, pef, rbc, rdw, thigh, triceps, urate, waist |
| 16 | a1c, alp, arm, creatinine, folate, ggt, hb, hct, hip, pef, rbc, rdw, thigh, triceps, urate, waist |
| 17 | a1c, alp, arm, creatinine, fev1, folate, ggt, hb, hct, hip, pef, rbc, rdw, thigh, triceps, urate, waist |
| 18 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, hb, hct, hip, pef, rbc, rdw, thigh, triceps, urate, waist |
| 19 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, hb, hct, hip, mass, pef, rbc, rdw, thigh, triceps, urate, waist |
| 20 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, hb, hct, height, hip, mass, pef, rbc, rdw, thigh, triceps, urate, waist |
| 21 | a1c, alp, arm, creatinine, fev1, folate, fvc, ggt, grip, hb, hct, height, hip, mass, pef, rbc, rdw, thigh, triceps, urate, waist |

</details>

[Model details](model.md) · [Reproduce the study](reproduce.md)
