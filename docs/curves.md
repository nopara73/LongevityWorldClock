# When does a fitted curve turn?

The [earlier release](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.2) used one smoothing setting per sex. We kept the input lists and let each curve choose how much to bend. Four terms selected less smoothing. The full scores showed **no clear gain in mortality prediction**. We had seen both holdouts before proposing this revision. These paired checks are exploratory.

## The two examples that prompted the check

**Men’s systolic pressure.** Below about 102.7 mmHg the pressure contribution is constant. On 1,928 low versus middle development pairs the full score ranked 70.7% correctly with the original smoothing and 69.4% with the best more flexible pressure curve. Only 15 men below 90 mmHg had a matched partner at 110 to under 130 in the internal holdout and 3 in later waves. The equation gives no further reward below the flat point. These records cannot establish whether very low pressure is safe.

**Men’s grip.** Grip appears on its own and divided by body weight. The direct grip term turned in 3 of 5 overlapping refits. Its final rise from the minimum near 61.65 kgf was only 0.00029 score units. Of 74 men at or above 62.5 kgf in the internal holdout, 18 contributed 36 comparisons with the middle. The high group had one death. The later surveys lack this measurement. The turn gives no basis for a training target.

With the example measurements and body mass set to 80 kg, increasing grip from 60 to 80 kgf changes the reading from 38.142 to 38.149 years. Both grip terms change. The extra decimals show how little the formula moves. [Fictional example](../examples/men.json)

## Same people, same age and survey, same follow-up

| Sex | Check | People | Deaths | Pairs | Shared C | Revised C | Paired change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|
| Men | Internal | 7,738 | 1,899 | 29,139 | 0.7010 | 0.6990 | −0.0019  (−0.0084, +0.0045) |
| Men | Internal, any outer value | 7,738 | 1,899 | 25,693 | 0.7037 | 0.7020 | −0.0017  (−0.0096, +0.0062) |
| Men | Internal, all inputs measured | 0 | 0 | 0 | — | — | — |
| Men | Internal, measured with outer value | 0 | 0 | 0 | — | — | — |
| Men | Later | 4,794 | 162 | 5,421 | 0.7204 | 0.7203 | −0.0001  (−0.0155, +0.0154) |
| Men | Later, any outer value | 4,794 | 162 | 4,964 | 0.7165 | 0.7179 | +0.0014  (−0.0154, +0.0182) |
| Men | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Men | Later, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Internal | 8,354 | 1,549 | 26,424 | 0.6452 | 0.6449 | −0.0003  (−0.0061, +0.0056) |
| Women | Internal, any outer value | 8,354 | 1,549 | 20,596 | 0.6670 | 0.6670 | 0.0000  (−0.0067, +0.0067) |
| Women | Internal, all inputs measured | 764 | 211 | 1,666 | 0.6297 | 0.6380 | +0.0082  (−0.0301, +0.0466) |
| Women | Internal, measured with outer value | 764 | 211 | 1,316 | 0.6695 | 0.6831 | +0.0137  (−0.0337, +0.0610) |
| Women | Later | 5,160 | 81 | 2,821 | 0.7445 | 0.7426 | −0.0019  (−0.0115, +0.0077) |
| Women | Later, any outer value | 5,160 | 81 | 1,912 | 0.7697 | 0.7700 | +0.0003  (−0.0111, +0.0118) |
| Women | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Later, measured with outer value | 0 | 0 | 0 | — | — | — |

Change means revised minus shared. The first two rows of each period can use estimated terms. An outer pair has at least one observed term strictly beyond an outer knot for either person. Counts of people and deaths refer to the eligible sample before pair restriction. See [the age comparison](years.md) for changes in reference years.

## How the choices were made

A smaller penalty allows more bending. We tried 10, 1, 0.1, 0.01 and 0.001. Each row compares the panel when only that term’s smoothing setting changes. The C columns average three comparisons with equal weight, using only development folds and measured values of that term. The final column describes the joint refit. Turn counts describe overlapping training samples with settings held fixed. See [the selection rule](model.md) and [original budget search](performance.md).

### Men

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Systolic pressure | 10 | 1,928 | 17,655 | 5,836 | 0.7021 | 0.7021 | 0/5 | Flat at low end |
| Waist | 10 | 2,106 | 21,788 | 2,109 | 0.7208 | 0.7208 | 0/5 | Flat at low end |
| Hand grip | 0.1 | 276 | 651 | 34 | 0.6588 | 0.7132 | 3/5 | min at 61.65 kgf |
| Sleep regularity | 10 | 153 | 577 | 30 | 0.7114 | 0.7114 | 0/5 | Flat at high end |
| FEV1 | 10 | 3,763 | 14,138 | 481 | 0.7207 | 0.7207 | 0/5 | Flat at high end |
| Peak flow | 10 | 4,177 | 13,178 | 696 | 0.7420 | 0.7420 | 0/5 | Flat at high end |
| HbA1c | 10 | 3,022 | 18,749 | 4,496 | 0.7078 | 0.7078 | 0/5 | Flat at low end |
| RDW | 10 | 814 | 19,562 | 5,771 | 0.7101 | 0.7101 | 0/5 | Flat at low end |
| Cystatin C | 10 | 110 | 2,041 | 708 | 0.7245 | 0.7245 | 0/5 | Flat at low end |
| Urine ACR | 10 | 3,624 | 17,763 | 5,302 | 0.7202 | 0.7202 | 0/5 | Flat at low end |
| Serum albumin | 10 | 6,465 | 17,064 | 1,272 | 0.7139 | 0.7139 | 0/5 | Flat at high end |
| CRP | 10 | 613 | 20,402 | 3,888 | 0.7115 | 0.7115 | 0/5 | Flat at low end |
| Attachment loss | 10 | 684 | 10,884 | 2,953 | 0.7476 | 0.7476 | 0/5 | Flat at low end |
| Grip / mass | 1 | 213 | 687 | 60 | 0.7191 | 0.7200 | 4/5 | Flat at high end |
| Weight-adjusted waist | 10 | 1,370 | 19,542 | 4,005 | 0.7120 | 0.7120 | 0/5 | Flat at low end |

[All grid and fold results](../results/curvature-men.json) · [Previous equation](../results/formula-shared-men.json) · [Revised equation](men.md) · [Holdout audit](../results/audit-men.json)

### Women

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Waist | 10 | 1,327 | 20,643 | 2,424 | 0.6849 | 0.6849 | 0/5 | Flat at low end |
| Peak flow | 10 | 3,970 | 13,543 | 498 | 0.6811 | 0.6811 | 0/5 | Flat at high end |
| Fasting glucose | 10 | 332 | 3,499 | 1,044 | 0.6924 | 0.6924 | 0/5 | Flat at low end |
| RDW | 1 | 665 | 20,891 | 3,410 | 0.6733 | 0.6821 | 0/5 | Flat at low end |
| Urine ACR | 10 | 3,817 | 16,512 | 4,665 | 0.6982 | 0.6982 | 0/5 | Flat at low end |
| Serum albumin | 10 | 5,045 | 17,185 | 1,461 | 0.6687 | 0.6687 | 0/5 | Flat at high end |
| Attachment loss | 1 | 624 | 10,087 | 2,394 | 0.6875 | 0.6932 | 0/5 | Flat at low end |
| Waist / thigh | 10 | 1,020 | 16,302 | 4,182 | 0.6814 | 0.6814 | 0/5 | Flat at low end |

[All grid and fold results](../results/curvature-women.json) · [Previous equation](../results/formula-shared-women.json) · [Revised equation](women.md) · [Holdout audit](../results/audit-women.json)

## Measured outer values against the middle

For each term, compare a person at or beyond the stated knot with someone strictly between that term’s two outer knots. Both must have that term measured. The other tests can include estimates. Each C scores the whole equation. The counts give people and deaths in the outer band, then those with at least one valid comparison. The same participant can enter many pairs. Cutoffs are rounded for display.

The survey-based paired intervals are pointwise. There is no multiplicity correction or adjustment for fit selection. A dash means there were no comparable pairs. We omit intervals when sampling variation cannot be estimated. A difference of zero can occur when no pair changed rank. The audit files also report the fraction of pairs in which the outer participant died first.

<details>
<summary>Men · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 102.67 mmHg | 358 | 76 | 246 | 1,827 | 0.6954 | 0.6984 | +0.0030  (−0.0122, +0.0182) |
| Systolic pressure | ≥ 152 mmHg | 516 | 272 | 437 | 4,841 | 0.7085 | 0.7170 | +0.0085  (−0.0036, +0.0205) |
| Waist | ≤ 77.2 cm | 422 | 66 | 250 | 2,173 | 0.6621 | 0.6718 | +0.0097  (−0.0149, +0.0343) |
| Waist | ≥ 125.9 cm | 360 | 93 | 224 | 1,829 | 0.7697 | 0.7562 | −0.0135  (−0.0345, +0.0074) |
| Hand grip | ≤ 32.4 kgf | 102 | 32 | 64 | 265 | 0.8686 | 0.8420 | −0.0266  (−0.1132, +0.0601) |
| Hand grip | ≥ 62.5 kgf | 74 | 1 | 18 | 36 | 0.7735 | 0.7735 | 0.0000 (CI unavailable) |
| Sleep regularity | ≤ 29.593 points | 79 | 13 | 34 | 117 | 0.8117 | 0.7651 | −0.0466  (−0.1947, +0.1015) |
| Sleep regularity | ≥ 81.511 points | 39 | 1 | 10 | 19 | 0.7363 | 0.7363 | 0.0000 (CI unavailable) |
| FEV1 | ≤ 2.234 L | 286 | 179 | 235 | 3,167 | 0.7743 | 0.7660 | −0.0083  (−0.0387, +0.0221) |
| FEV1 | ≥ 5.103 L | 123 | 5 | 85 | 609 | 0.6034 | 0.6181 | +0.0146  (−0.0225, +0.0518) |
| Peak flow | ≤ 348.6 L/min | 281 | 193 | 246 | 3,923 | 0.7618 | 0.7636 | +0.0018  (−0.0103, +0.0139) |
| Peak flow | ≥ 747.48 L/min | 149 | 12 | 87 | 738 | 0.6673 | 0.6586 | −0.0087  (−0.0237, +0.0064) |
| HbA1c | ≤ 4.7 % | 415 | 76 | 271 | 2,676 | 0.6937 | 0.6943 | +0.0005  (−0.0135, +0.0145) |
| HbA1c | ≥ 7 % | 494 | 239 | 395 | 4,401 | 0.7342 | 0.7276 | −0.0066  (−0.0228, +0.0097) |
| RDW | ≤ 11.7 % | 359 | 34 | 167 | 840 | 0.7576 | 0.7609 | +0.0032  (−0.0275, +0.0339) |
| RDW | ≥ 14.3 % | 618 | 295 | 450 | 5,762 | 0.7360 | 0.7343 | −0.0017  (−0.0088, +0.0053) |
| Cystatin C | ≤ 0.593 mg/L | 88 | 7 | 49 | 152 | 0.6792 | 0.6781 | −0.0011  (−0.0487, +0.0465) |
| Cystatin C | ≥ 1.09 mg/L | 112 | 90 | 108 | 628 | 0.7021 | 0.7000 | −0.0021  (−0.0095, +0.0054) |
| Urine ACR | ≤ 1.7647 mg/g | 433 | 96 | 375 | 4,040 | 0.6524 | 0.6430 | −0.0094  (−0.0339, +0.0151) |
| Urine ACR | ≥ 51.601 mg/g | 535 | 293 | 436 | 5,088 | 0.7773 | 0.7754 | −0.0020  (−0.0066, +0.0026) |
| Serum albumin | ≤ 3.8 g/dL | 525 | 293 | 445 | 5,901 | 0.7611 | 0.7586 | −0.0025  (−0.0094, +0.0044) |
| Serum albumin | ≥ 4.9 g/dL | 409 | 45 | 203 | 1,445 | 0.6970 | 0.7012 | +0.0042  (−0.0087, +0.0172) |
| CRP | ≤ 0.3 mg/L | 380 | 40 | 163 | 583 | 0.7327 | 0.7350 | +0.0022  (−0.0174, +0.0219) |
| CRP | ≥ 10.6 mg/L | 384 | 190 | 315 | 3,824 | 0.7419 | 0.7434 | +0.0015  (−0.0030, +0.0060) |
| Attachment loss | ≤ 0.10714 mm | 259 | 20 | 160 | 1,038 | 0.6406 | 0.6501 | +0.0095  (−0.0132, +0.0322) |
| Attachment loss | ≥ 3.4167 mm | 372 | 176 | 255 | 2,879 | 0.7873 | 0.7826 | −0.0047  (−0.0249, +0.0156) |
| Grip / mass | ≤ 0.33777 kgf/kg | 61 | 18 | 36 | 181 | 0.8286 | 0.8002 | −0.0284  (−0.1676, +0.1107) |
| Grip / mass | ≥ 0.76779 kgf/kg | 83 | 0 | 20 | 23 | 0.7952 | 0.7952 | 0.0000 (CI unavailable) |
| Weight-adjusted waist | ≤ 9.419 cm/√kg | 377 | 30 | 216 | 1,484 | 0.6724 | 0.6728 | +0.0004  (−0.0410, +0.0418) |
| Weight-adjusted waist | ≥ 11.93 cm/√kg | 468 | 239 | 391 | 3,705 | 0.7337 | 0.7319 | −0.0017  (−0.0090, +0.0055) |

</details>

<details>
<summary>Men · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 102.67 mmHg | 198 | 10 | 67 | 382 | 0.8626 | 0.8592 | −0.0034  (−0.0120, +0.0053) |
| Systolic pressure | ≥ 152 mmHg | 400 | 30 | 269 | 1,341 | 0.7170 | 0.7100 | −0.0069  (−0.0410, +0.0271) |
| Waist | ≤ 77.2 cm | 223 | 4 | 42 | 203 | 0.8469 | 0.8598 | +0.0129  (−0.0191, +0.0448) |
| Waist | ≥ 125.9 cm | 388 | 12 | 167 | 719 | 0.5896 | 0.5992 | +0.0096  (−0.0625, +0.0818) |
| Hand grip | ≤ 32.4 kgf | 0 | 0 | 0 | 0 | — | — | — |
| Hand grip | ≥ 62.5 kgf | 0 | 0 | 0 | 0 | — | — | — |
| Sleep regularity | ≤ 29.593 points | 0 | 0 | 0 | 0 | — | — | — |
| Sleep regularity | ≥ 81.511 points | 0 | 0 | 0 | 0 | — | — | — |
| FEV1 | ≤ 2.234 L | 0 | 0 | 0 | 0 | — | — | — |
| FEV1 | ≥ 5.103 L | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≤ 348.6 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 747.48 L/min | 0 | 0 | 0 | 0 | — | — | — |
| HbA1c | ≤ 4.7 % | 137 | 3 | 30 | 156 | 0.9601 | 0.9601 | 0.0000 (CI unavailable) |
| HbA1c | ≥ 7 % | 483 | 29 | 296 | 1,345 | 0.6186 | 0.6242 | +0.0056  (−0.0073, +0.0185) |
| RDW | ≤ 11.7 % | 2 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 14.3 % | 894 | 82 | 363 | 2,474 | 0.8141 | 0.8152 | +0.0010  (−0.0102, +0.0122) |
| Cystatin C | ≤ 0.593 mg/L | 0 | 0 | 0 | 0 | — | — | — |
| Cystatin C | ≥ 1.09 mg/L | 0 | 0 | 0 | 0 | — | — | — |
| Urine ACR | ≤ 1.7647 mg/g | 28 | 1 | 7 | 58 | 0.6477 | 0.6679 | +0.0202  (−0.0042, +0.0447) |
| Urine ACR | ≥ 51.601 mg/g | 403 | 50 | 241 | 1,754 | 0.8182 | 0.8276 | +0.0094  (−0.0366, +0.0554) |
| Serum albumin | ≤ 3.8 g/dL | 464 | 47 | 182 | 1,673 | 0.8200 | 0.8235 | +0.0035  (−0.0119, +0.0189) |
| Serum albumin | ≥ 4.9 g/dL | 199 | 3 | 43 | 141 | 0.8068 | 0.8119 | +0.0051  (−0.0340, +0.0441) |
| CRP | ≤ 0.3 mg/L | 320 | 5 | 109 | 325 | 0.5786 | 0.5614 | −0.0172  (−0.0539, +0.0194) |
| CRP | ≥ 10.6 mg/L | 251 | 28 | 121 | 1,029 | 0.8315 | 0.8268 | −0.0047  (−0.0249, +0.0155) |
| Attachment loss | ≤ 0.10714 mm | 0 | 0 | 0 | 0 | — | — | — |
| Attachment loss | ≥ 3.4167 mm | 0 | 0 | 0 | 0 | — | — | — |
| Grip / mass | ≤ 0.33777 kgf/kg | 0 | 0 | 0 | 0 | — | — | — |
| Grip / mass | ≥ 0.76779 kgf/kg | 0 | 0 | 0 | 0 | — | — | — |
| Weight-adjusted waist | ≤ 9.419 cm/√kg | 187 | 2 | 26 | 100 | 0.5711 | 0.6173 | +0.0463  (−0.0370, +0.1295) |
| Weight-adjusted waist | ≥ 11.93 cm/√kg | 432 | 34 | 264 | 1,378 | 0.7028 | 0.7147 | +0.0119  (−0.0263, +0.0500) |

</details>

<details>
<summary>Women · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Waist | ≤ 70.4 cm | 291 | 27 | 188 | 1,158 | 0.6173 | 0.6438 | +0.0265  (−0.0110, +0.0641) |
| Waist | ≥ 122.9 cm | 452 | 93 | 258 | 2,406 | 0.6815 | 0.6749 | −0.0066  (−0.0161, +0.0029) |
| Peak flow | ≤ 239.88 L/min | 286 | 193 | 255 | 4,445 | 0.7353 | 0.7309 | −0.0044  (−0.0161, +0.0074) |
| Peak flow | ≥ 538.08 L/min | 150 | 3 | 71 | 381 | 0.7017 | 0.7090 | +0.0073  (−0.0833, +0.0980) |
| Fasting glucose | ≤ 80 mg/dL | 194 | 16 | 70 | 268 | 0.5124 | 0.5403 | +0.0279  (−0.1045, +0.1603) |
| Fasting glucose | ≥ 130 mg/dL | 247 | 85 | 133 | 763 | 0.6868 | 0.6761 | −0.0107  (−0.0408, +0.0193) |
| RDW | ≤ 11.6 % | 361 | 25 | 147 | 565 | 0.5542 | 0.5635 | +0.0094  (−0.0331, +0.0519) |
| RDW | ≥ 15.1 % | 540 | 134 | 313 | 3,248 | 0.7759 | 0.7691 | −0.0068  (−0.0230, +0.0093) |
| Urine ACR | ≤ 2.3474 mg/g | 427 | 76 | 348 | 3,208 | 0.6123 | 0.6090 | −0.0033  (−0.0181, +0.0115) |
| Urine ACR | ≥ 55.942 mg/g | 527 | 226 | 390 | 4,274 | 0.7671 | 0.7757 | +0.0086  (−0.0043, +0.0215) |
| Serum albumin | ≤ 3.6 g/dL | 722 | 159 | 421 | 4,240 | 0.7131 | 0.7206 | +0.0075  (−0.0058, +0.0208) |
| Serum albumin | ≥ 4.7 g/dL | 432 | 61 | 229 | 1,566 | 0.6474 | 0.6572 | +0.0097  (−0.0121, +0.0316) |
| Attachment loss | ≤ 0.041667 mm | 241 | 6 | 120 | 450 | 0.6430 | 0.6621 | +0.0191  (−0.0352, +0.0735) |
| Attachment loss | ≥ 2.5833 mm | 312 | 133 | 213 | 2,162 | 0.7321 | 0.7501 | +0.0180  (−0.0069, +0.0430) |
| Waist / thigh | ≤ 1.4442 ratio | 215 | 13 | 150 | 894 | 0.5890 | 0.5984 | +0.0094  (−0.0375, +0.0563) |
| Waist / thigh | ≥ 2.134 ratio | 341 | 194 | 295 | 4,111 | 0.6801 | 0.6756 | −0.0045  (−0.0181, +0.0091) |

</details>

<details>
<summary>Women · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Waist | ≤ 70.4 cm | 110 | 1 | 17 | 45 | 0.9212 | 0.8145 | −0.1067  (−0.4398, +0.2263) |
| Waist | ≥ 122.9 cm | 451 | 8 | 129 | 454 | 0.7854 | 0.7872 | +0.0018  (−0.0060, +0.0095) |
| Peak flow | ≤ 239.88 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 538.08 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Fasting glucose | ≤ 80 mg/dL | 40 | 1 | 6 | 16 | 0.9210 | 0.9210 | 0.0000 (CI unavailable) |
| Fasting glucose | ≥ 130 mg/dL | 255 | 6 | 68 | 161 | 0.8485 | 0.8666 | +0.0181  (−0.0179, +0.0541) |
| RDW | ≤ 11.6 % | 3 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 15.1 % | 754 | 28 | 190 | 996 | 0.8306 | 0.8352 | +0.0046  (−0.0013, +0.0105) |
| Urine ACR | ≤ 2.3474 mg/g | 35 | 0 | 4 | 4 | 0.4714 | 0.4714 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 55.942 mg/g | 345 | 18 | 139 | 647 | 0.8563 | 0.8582 | +0.0019  (−0.0098, +0.0136) |
| Serum albumin | ≤ 3.6 g/dL | 476 | 15 | 82 | 595 | 0.8366 | 0.8321 | −0.0044  (−0.0245, +0.0157) |
| Serum albumin | ≥ 4.7 g/dL | 255 | 3 | 60 | 221 | 0.7920 | 0.7747 | −0.0174  (−0.0457, +0.0110) |
| Attachment loss | ≤ 0.041667 mm | 0 | 0 | 0 | 0 | — | — | — |
| Attachment loss | ≥ 2.5833 mm | 0 | 0 | 0 | 0 | — | — | — |
| Waist / thigh | ≤ 1.4442 ratio | 0 | 0 | 0 | 0 | — | — | — |
| Waist / thigh | ≥ 2.134 ratio | 0 | 0 | 0 | 0 | — | — | — |

</details>

## What if we change just one curve?

Replace one term of the previous equation with its revised contribution. Leave every other contribution fixed, including related ratios. Reuse exactly the same pairs as above. The changed count includes ties gained or lost. This isolates the effect of replacing a term, without retraining or changing anyone’s measurements.

For example, replacing systolic pressure alone changed 0 of 6,668 internal comparisons at the two ends. Replacing all the curves changed 100 of those same comparisons. A change in the whole panel can come from other tests.

<details>
<summary>Men · Internal · One curve at a time</summary>

| Term | Band | Pairs | Ranks changed | Shared C | One curve replaced | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 102.67 mmHg | 1,827 | 0 | 0.6954 | 0.6954 | 0.0000 (CI unavailable) |
| Systolic pressure | ≥ 152 mmHg | 4,841 | 0 | 0.7085 | 0.7085 | 0.0000 (CI unavailable) |
| Waist | ≤ 77.2 cm | 2,173 | 1 | 0.6621 | 0.6621 | −0.0001  (−0.0004, +0.0002) |
| Waist | ≥ 125.9 cm | 1,829 | 3 | 0.7697 | 0.7713 | +0.0015  (−0.0031, +0.0061) |
| Hand grip | ≤ 32.4 kgf | 265 | 13 | 0.8686 | 0.8846 | +0.0161  (−0.0050, +0.0371) |
| Hand grip | ≥ 62.5 kgf | 36 | 0 | 0.7735 | 0.7735 | 0.0000 (CI unavailable) |
| Sleep regularity | ≤ 29.593 points | 117 | 0 | 0.8117 | 0.8117 | 0.0000 (CI unavailable) |
| Sleep regularity | ≥ 81.511 points | 19 | 0 | 0.7363 | 0.7363 | 0.0000 (CI unavailable) |
| FEV1 | ≤ 2.234 L | 3,167 | 7 | 0.7743 | 0.7792 | +0.0049  (−0.0112, +0.0210) |
| FEV1 | ≥ 5.103 L | 609 | 1 | 0.6034 | 0.6029 | −0.0005  (−0.0021, +0.0010) |
| Peak flow | ≤ 348.6 L/min | 3,923 | 10 | 0.7618 | 0.7679 | +0.0061  (−0.0074, +0.0196) |
| Peak flow | ≥ 747.48 L/min | 738 | 0 | 0.6673 | 0.6673 | 0.0000 (CI unavailable) |
| HbA1c | ≤ 4.7 % | 2,676 | 5 | 0.6937 | 0.6948 | +0.0010  (−0.0012, +0.0033) |
| HbA1c | ≥ 7 % | 4,401 | 22 | 0.7342 | 0.7338 | −0.0004  (−0.0147, +0.0139) |
| RDW | ≤ 11.7 % | 840 | 2 | 0.7576 | 0.7578 | +0.0002  (−0.0002, +0.0006) |
| RDW | ≥ 14.3 % | 5,762 | 13 | 0.7360 | 0.7361 | 0.0000  (−0.0014, +0.0015) |
| Cystatin C | ≤ 0.593 mg/L | 152 | 0 | 0.6792 | 0.6792 | 0.0000 (CI unavailable) |
| Cystatin C | ≥ 1.09 mg/L | 628 | 0 | 0.7021 | 0.7021 | 0.0000 (CI unavailable) |
| Urine ACR | ≤ 1.7647 mg/g | 4,040 | 6 | 0.6524 | 0.6527 | +0.0002  (−0.0010, +0.0014) |
| Urine ACR | ≥ 51.601 mg/g | 5,088 | 9 | 0.7773 | 0.7766 | −0.0007  (−0.0025, +0.0010) |
| Serum albumin | ≤ 3.8 g/dL | 5,901 | 15 | 0.7611 | 0.7633 | +0.0021  (−0.0013, +0.0055) |
| Serum albumin | ≥ 4.9 g/dL | 1,445 | 2 | 0.6970 | 0.6969 | 0.0000  (−0.0001, +0.0001) |
| CRP | ≤ 0.3 mg/L | 583 | 1 | 0.7327 | 0.7345 | +0.0018  (−0.0050, +0.0085) |
| CRP | ≥ 10.6 mg/L | 3,824 | 4 | 0.7419 | 0.7422 | +0.0003  (−0.0011, +0.0017) |
| Attachment loss | ≤ 0.10714 mm | 1,038 | 0 | 0.6406 | 0.6406 | 0.0000 (CI unavailable) |
| Attachment loss | ≥ 3.4167 mm | 2,879 | 1 | 0.7873 | 0.7889 | +0.0015  (−0.0026, +0.0057) |
| Grip / mass | ≤ 0.33777 kgf/kg | 181 | 6 | 0.8286 | 0.8622 | +0.0336  (−0.0371, +0.1043) |
| Grip / mass | ≥ 0.76779 kgf/kg | 23 | 1 | 0.7952 | 0.8038 | +0.0086  (−0.0287, +0.0459) |
| Weight-adjusted waist | ≤ 9.419 cm/√kg | 1,484 | 1 | 0.6724 | 0.6723 | −0.0001  (−0.0004, +0.0003) |
| Weight-adjusted waist | ≥ 11.93 cm/√kg | 3,705 | 5 | 0.7337 | 0.7322 | −0.0015  (−0.0050, +0.0021) |

</details>

<details>
<summary>Men · Later · One curve at a time</summary>

| Term | Band | Pairs | Ranks changed | Shared C | One curve replaced | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 102.67 mmHg | 382 | 0 | 0.8626 | 0.8626 | 0.0000 (CI unavailable) |
| Systolic pressure | ≥ 152 mmHg | 1,341 | 0 | 0.7170 | 0.7170 | 0.0000 (CI unavailable) |
| Waist | ≤ 77.2 cm | 203 | 0 | 0.8469 | 0.8469 | 0.0000 (CI unavailable) |
| Waist | ≥ 125.9 cm | 719 | 3 | 0.5896 | 0.5885 | −0.0011  (−0.0053, +0.0031) |
| Hand grip | ≤ 32.4 kgf | 0 | — | — | — | — |
| Hand grip | ≥ 62.5 kgf | 0 | — | — | — | — |
| Sleep regularity | ≤ 29.593 points | 0 | — | — | — | — |
| Sleep regularity | ≥ 81.511 points | 0 | — | — | — | — |
| FEV1 | ≤ 2.234 L | 0 | — | — | — | — |
| FEV1 | ≥ 5.103 L | 0 | — | — | — | — |
| Peak flow | ≤ 348.6 L/min | 0 | — | — | — | — |
| Peak flow | ≥ 747.48 L/min | 0 | — | — | — | — |
| HbA1c | ≤ 4.7 % | 156 | 0 | 0.9601 | 0.9601 | 0.0000 (CI unavailable) |
| HbA1c | ≥ 7 % | 1,345 | 2 | 0.6186 | 0.6197 | +0.0012  (−0.0024, +0.0047) |
| RDW | ≤ 11.7 % | 0 | — | — | — | — |
| RDW | ≥ 14.3 % | 2,474 | 6 | 0.8141 | 0.8147 | +0.0006  (−0.0029, +0.0041) |
| Cystatin C | ≤ 0.593 mg/L | 0 | — | — | — | — |
| Cystatin C | ≥ 1.09 mg/L | 0 | — | — | — | — |
| Urine ACR | ≤ 1.7647 mg/g | 58 | 0 | 0.6477 | 0.6477 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 51.601 mg/g | 1,754 | 4 | 0.8182 | 0.8179 | −0.0002  (−0.0056, +0.0051) |
| Serum albumin | ≤ 3.8 g/dL | 1,673 | 5 | 0.8200 | 0.8200 | 0.0000  (−0.0023, +0.0022) |
| Serum albumin | ≥ 4.9 g/dL | 141 | 1 | 0.8068 | 0.8013 | −0.0055  (−0.0147, +0.0036) |
| CRP | ≤ 0.3 mg/L | 325 | 2 | 0.5786 | 0.5860 | +0.0073  (−0.0095, +0.0242) |
| CRP | ≥ 10.6 mg/L | 1,029 | 4 | 0.8315 | 0.8305 | −0.0010  (−0.0036, +0.0016) |
| Attachment loss | ≤ 0.10714 mm | 0 | — | — | — | — |
| Attachment loss | ≥ 3.4167 mm | 0 | — | — | — | — |
| Grip / mass | ≤ 0.33777 kgf/kg | 0 | — | — | — | — |
| Grip / mass | ≥ 0.76779 kgf/kg | 0 | — | — | — | — |
| Weight-adjusted waist | ≤ 9.419 cm/√kg | 100 | 0 | 0.5711 | 0.5711 | 0.0000 (CI unavailable) |
| Weight-adjusted waist | ≥ 11.93 cm/√kg | 1,378 | 2 | 0.7028 | 0.7043 | +0.0015  (−0.0026, +0.0056) |

</details>

<details>
<summary>Women · Internal · One curve at a time</summary>

| Term | Band | Pairs | Ranks changed | Shared C | One curve replaced | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Waist | ≤ 70.4 cm | 1,158 | 2 | 0.6173 | 0.6194 | +0.0021  (−0.0028, +0.0070) |
| Waist | ≥ 122.9 cm | 2,406 | 7 | 0.6815 | 0.6833 | +0.0019  (−0.0016, +0.0054) |
| Peak flow | ≤ 239.88 L/min | 4,445 | 21 | 0.7353 | 0.7341 | −0.0011  (−0.0042, +0.0019) |
| Peak flow | ≥ 538.08 L/min | 381 | 1 | 0.7017 | 0.6800 | −0.0217  (−0.0821, +0.0387) |
| Fasting glucose | ≤ 80 mg/dL | 268 | 0 | 0.5124 | 0.5124 | 0.0000 (CI unavailable) |
| Fasting glucose | ≥ 130 mg/dL | 763 | 0 | 0.6868 | 0.6868 | 0.0000 (CI unavailable) |
| RDW | ≤ 11.6 % | 565 | 17 | 0.5542 | 0.5560 | +0.0019  (−0.0349, +0.0386) |
| RDW | ≥ 15.1 % | 3,248 | 65 | 0.7759 | 0.7672 | −0.0087  (−0.0270, +0.0095) |
| Urine ACR | ≤ 2.3474 mg/g | 3,208 | 6 | 0.6123 | 0.6118 | −0.0005  (−0.0033, +0.0022) |
| Urine ACR | ≥ 55.942 mg/g | 4,274 | 5 | 0.7671 | 0.7669 | −0.0002  (−0.0014, +0.0009) |
| Serum albumin | ≤ 3.6 g/dL | 4,240 | 18 | 0.7131 | 0.7158 | +0.0027  (−0.0022, +0.0076) |
| Serum albumin | ≥ 4.7 g/dL | 1,566 | 5 | 0.6474 | 0.6460 | −0.0014  (−0.0056, +0.0028) |
| Attachment loss | ≤ 0.041667 mm | 450 | 0 | 0.6430 | 0.6430 | 0.0000 (CI unavailable) |
| Attachment loss | ≥ 2.5833 mm | 2,162 | 62 | 0.7321 | 0.7482 | +0.0161  (−0.0115, +0.0438) |
| Waist / thigh | ≤ 1.4442 ratio | 894 | 0 | 0.5890 | 0.5890 | 0.0000 (CI unavailable) |
| Waist / thigh | ≥ 2.134 ratio | 4,111 | 4 | 0.6801 | 0.6807 | +0.0006  (−0.0010, +0.0022) |

</details>

<details>
<summary>Women · Later · One curve at a time</summary>

| Term | Band | Pairs | Ranks changed | Shared C | One curve replaced | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Waist | ≤ 70.4 cm | 45 | 0 | 0.9212 | 0.9212 | 0.0000 (CI unavailable) |
| Waist | ≥ 122.9 cm | 454 | 2 | 0.7854 | 0.7880 | +0.0026  (−0.0054, +0.0106) |
| Peak flow | ≤ 239.88 L/min | 0 | — | — | — | — |
| Peak flow | ≥ 538.08 L/min | 0 | — | — | — | — |
| Fasting glucose | ≤ 80 mg/dL | 16 | 0 | 0.9210 | 0.9210 | 0.0000 (CI unavailable) |
| Fasting glucose | ≥ 130 mg/dL | 161 | 1 | 0.8485 | 0.8487 | +0.0002  (0.0000, +0.0005) |
| RDW | ≤ 11.6 % | 0 | — | — | — | — |
| RDW | ≥ 15.1 % | 996 | 13 | 0.8306 | 0.8359 | +0.0054  (+0.0002, +0.0105) |
| Urine ACR | ≤ 2.3474 mg/g | 4 | 0 | 0.4714 | 0.4714 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 55.942 mg/g | 647 | 1 | 0.8563 | 0.8565 | +0.0002  (−0.0004, +0.0007) |
| Serum albumin | ≤ 3.6 g/dL | 595 | 2 | 0.8366 | 0.8391 | +0.0025  (−0.0059, +0.0110) |
| Serum albumin | ≥ 4.7 g/dL | 221 | 0 | 0.7920 | 0.7920 | 0.0000 (CI unavailable) |
| Attachment loss | ≤ 0.041667 mm | 0 | — | — | — | — |
| Attachment loss | ≥ 2.5833 mm | 0 | — | — | — | — |
| Waist / thigh | ≤ 1.4442 ratio | 0 | — | — | — | — |
| Waist / thigh | ≥ 2.134 ratio | 0 | — | — | — | — |

</details>

## Can this procedure detect a known shape?

These are [separate simulations](../lwc/known_shapes.py). We ran 40 independent repeats for each shape and signal strength, with 8,000 synthetic training records and 4,000 new test records each. We applied the two penalty settings to the same synthetic records. The labels identify settings only. They do not describe sex differences in biology.

We generated independent standard normal inputs x, y and z. The time to an event was exponential with rate exp(h) / 200 and administrative censoring at 50. Ages 20–79 and five waves were drawn uniformly. Inputs were complete. For the strong case h = 0.75x² + q(y) + 1.3 max(0.3 − z, 0) − 2. For the modest case we divided h by four.

The first test follows a centered U. The second follows one of the two curves below. Recovery counts runs that ranked the true bottom below both points one population standard deviation away. For the true plateau we count any spurious turn, however small. The final column gives mean C on new synthetic records. Each arrow shows shared → revised.

### Asymmetric J

Here q(y) = 0.15(y + 0.7)² below −0.7 and 0.6(y + 0.7)² above it. At equal distances from the minimum the right side rises four times as far as the left.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 0 → 4 | 0 → 0 | 0.800 → 0.838 |
| Strong | Women | 40 → 40 | 0 → 21 | 0 → 0 | 0.819 → 0.842 |
| Modest | Men | 39 → 40 | 0 → 5 | 0 → 0 | 0.611 → 0.623 |
| Modest | Women | 40 → 40 | 0 → 5 | 0 → 2 | 0.619 → 0.624 |

### What if we let all the curves bend freely?

We then refitted the same synthetic samples with all curvature penalties set to zero. We kept the penalties on effect size, the spline knots and the endpoint constraints. Dropping the curvature penalty recovered 40 and 40 strong J curves but created false turns on 39 and 36 of 40 true plateaus with the men’s and women’s settings, respectively.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 | 40 | 39 | 0.845 |
| Strong | Women | 40 | 40 | 36 | 0.846 |
| Modest | Men | 40 | 37 | 32 | 0.625 |
| Modest | Women | 40 | 36 | 28 | 0.625 |

### How close was the plateau to flat?

A tiny reversal counts as a turn. A smooth decline can miss the plateau entirely without turning. To check the size of the error, compare the fitted contribution at the start of the true plateau (z = 0.3) and well inside it (z = 2). The true difference is zero. These are median absolute differences in score units in the same J simulations.

| Signal | Settings | Shared | Revised | No curvature penalty |
|---|---|---:|---:|---:|
| Strong | Men | 0.074 | 0.074 | 0.066 |
| Strong | Women | 0.164 | 0.174 | 0.061 |
| Modest | Men | 0.029 | 0.029 | 0.046 |
| Modest | Women | 0.061 | 0.061 | 0.065 |

With the strong signal, removing the curvature penalty gave **smaller endpoint differences** despite the many false turns. With the modest signal it gave larger differences. This check can miss bends between the two endpoints.

### Offset U

Here q(y) = 0.6(y + 0.7)² on both sides. This was the first experiment. The minimum is off-center, but the rises are symmetric. We added the J experiment after recognizing that difference. Neither experiment affected the fitted equations.

| Signal | Settings | U recovered | Offset U recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 0 → 39 | 0 → 0 | 0.789 → 0.829 |
| Strong | Women | 40 → 40 | 0 → 40 | 0 → 0 | 0.809 → 0.840 |
| Modest | Men | 37 → 40 | 0 → 19 | 0 → 2 | 0.613 → 0.625 |
| Modest | Women | 40 → 40 | 0 → 28 | 0 → 3 | 0.621 → 0.627 |

These [simulations](../results/known-shapes.json) with three independent, fully observed variables cannot establish whether any particular survey curve turns.

[Return to the equations](../README.md)
