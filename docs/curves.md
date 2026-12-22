# What do the curves say?

19 of 27 fitted terms change direction within the measured range. A turning point in one term need not be the lowest point in the score. It can also move when we repeat the fit.

## Two ways an isolated curve can mislead

**Women’s waist.** For a waist of 70 versus 80 cm, the waist term falls from +0.0006 to −0.0079. The sum of all 4 affected terms rises from −0.0864 to −0.0078. We fixed thigh at 45 cm, fasting glucose at 91 mg/dL and triglycerides at 98 mg/dL. The [other terms](women.md) are the waist-to-thigh ratio, the lipid accumulation product and the triglyceride–glucose index multiplied by waist.

**Women’s triglyceride–glucose index.** The triglyceride–glucose index has a fitted maximum at 8.55 and a minimum at 8.99. Changing either blood reading alters other terms too. See the [women’s terms](women.md).

## What changed when we allowed more bending?

In development we gave low, middle and high comparisons equal weight. The smoothest setting within one standard error of the best kept all men’s penalties unchanged. In women, allowing more curvature for the urine ratio, sedimentation rate and triglyceride–glucose index changed internal test C by +0.0002  (−0.0028, +0.0033) (95% CI). The [previous release](behavior-review.md) used different inputs. We keep that comparison separate.

| Sex | Check | People | Deaths | Pairs | Shared C | Revised C | Paired change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|
| Men | Internal | 11,565 | 3,206 | 61,065 | 0.6551 | 0.6551 | 0.0000  (0.0000, 0.0000) |
| Men | Internal, any outer value | 11,565 | 3,206 | 40,648 | 0.6786 | 0.6786 | 0.0000  (0.0000, 0.0000) |
| Men | Internal, all inputs measured | 1,736 | 687 | 12,507 | 0.7076 | 0.7076 | 0.0000  (0.0000, 0.0000) |
| Men | Internal, measured with outer value | 1,736 | 687 | 10,970 | 0.7079 | 0.7079 | 0.0000  (0.0000, 0.0000) |
| Men | Later | 4,794 | 162 | 5,421 | 0.7201 | 0.7201 | 0.0000  (0.0000, 0.0000) |
| Men | Later, any outer value | 4,794 | 162 | 4,838 | 0.7362 | 0.7362 | 0.0000  (0.0000, 0.0000) |
| Men | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Men | Later, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Internal | 13,468 | 2,612 | 59,381 | 0.6096 | 0.6099 | +0.0002  (−0.0028, +0.0033) |
| Women | Internal, any outer value | 13,468 | 2,612 | 36,416 | 0.6494 | 0.6497 | +0.0003  (−0.0035, +0.0042) |
| Women | Internal, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Internal, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Later | 5,160 | 81 | 2,821 | 0.7438 | 0.7431 | −0.0007  (−0.0054, +0.0040) |
| Women | Later, any outer value | 5,160 | 81 | 2,327 | 0.7524 | 0.7525 | +0.0001  (−0.0037, +0.0040) |
| Women | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Later, measured with outer value | 0 | 0 | 0 | — | — | — |

The settings tables count how many of five development refits show any turn. A high count does not establish the location or importance of a minimum. The refits use overlapping data.

## How the choices were made

A smaller penalty allows more bending. We tried the shared penalty and four successive tenfold reductions. Each row compares models where only that term's penalty changes. We averaged concordance over three regions with equal weight, using only development folds and measured values for the term. The last column describes the joint fit. See [the selection rule](risk-curves.md) and [panel sizes](panel.md).

### Men

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Systolic pressure | 0.1 | 2,906 | 31,442 | 9,049 | 0.6593 | 0.6593 | 5/5 | min at 114.75 mmHg |
| Waist | 0.1 | 2,234 | 23,705 | 2,342 | 0.7011 | 0.7011 | 5/5 | min at 100.96 cm |
| FEV1 | 0.1 | 3,763 | 14,138 | 481 | 0.7075 | 0.7075 | 2/5 | min at 4.23 L |
| Peak flow | 0.1 | 3,572 | 14,919 | 767 | 0.7237 | 0.7237 | 0/5 | Flat at high end |
| HbA1c | 0.1 | 3,120 | 20,557 | 4,802 | 0.6922 | 0.6922 | 5/5 | min at 5.04 % |
| RDW | 0.1 | 814 | 19,562 | 5,771 | 0.6954 | 0.6954 | 5/5 | min at 12.08 % |
| Urine ACR | 0.1 | 3,624 | 17,763 | 5,302 | 0.7062 | 0.7062 | 0/5 | Flat at low end |
| Serum albumin | 0.1 | 11,799 | 34,008 | 3,070 | 0.6515 | 0.6515 | 4/5 | min at 4.50 g/dL |
| CRP | 0.1 | 615 | 21,990 | 4,198 | 0.7122 | 0.7122 | 5/5 | min at 1.34 mg/L |
| Arm muscle estimate | 0.1 | 8,070 | 48,138 | 3,034 | 0.6586 | 0.6586 | 5/5 | min at 29.77 cm |
| Waist / thigh | 0.1 | 1,148 | 16,899 | 3,922 | 0.6446 | 0.6446 | 5/5 | min at 1.74 ratio |

[All grid and fold results](../results/curvature-men.json) · [Shared smoothing](../results/formula-shared-men.json) · [Tuned equation](men.md) · [Holdout audit](../results/audit-men.json)

### Women

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Systolic pressure | 10 | 1,972 | 29,119 | 8,680 | 0.6550 | 0.6550 | 5/5 | min at 126.44 mmHg |
| Waist | 10 | 1,499 | 23,181 | 2,772 | 0.6697 | 0.6697 | 4/5 | min at 81.40 cm |
| FEV1 | 10 | 3,666 | 14,088 | 392 | 0.6740 | 0.6740 | 0/5 | Flat at high end |
| Peak flow | 10 | 3,502 | 15,121 | 515 | 0.6682 | 0.6682 | 2/5 | Flat at high end |
| Fasting glucose | 10 | 398 | 4,107 | 1,195 | 0.6762 | 0.6762 | 5/5 | min at 89.05 mg/dL |
| Fasting triglycerides | 10 | 257 | 5,757 | 1,033 | 0.6145 | 0.6145 | 0/5 | Flat at low end |
| RDW | 10 | 665 | 20,891 | 3,410 | 0.6812 | 0.6812 | 5/5 | min at 11.87 % |
| Urine ACR | 1 | 3,823 | 16,505 | 4,664 | 0.6990 | 0.7008 | 4/5 | min at 3.70 mg/g |
| Serum albumin | 10 | 6,135 | 37,397 | 5,239 | 0.6575 | 0.6575 | 1/5 | Flat at high end |
| ESR | 1 | 1,219 | 10,783 | 3,054 | 0.6326 | 0.6386 | 5/5 | min at 12.11 mm/h |
| CRP | 10 | 332 | 22,503 | 3,484 | 0.7073 | 0.7073 | 4/5 | min at 1.49 mg/L |
| Blood cadmium | 10 | 487 | 4,139 | 683 | 0.6988 | 0.6988 | 5/5 | min at 0.20 µg/L |
| TyG index | 0.1 | 186 | 4,281 | 1,090 | 0.6249 | 0.6278 | 5/5 | max at 8.55 index, min at 8.99 index |
| Waist / thigh | 10 | 1,020 | 16,302 | 4,182 | 0.6754 | 0.6754 | 0/5 | Flat at low end |
| Lipid accumulation | 10 | 298 | 4,685 | 703 | 0.5978 | 0.5978 | 4/5 | min at 11.47 cm·mmol/L |
| TyG × waist | 10 | 239 | 3,610 | 500 | 0.6631 | 0.6631 | 1/5 | Flat at low end |

[All grid and fold results](../results/curvature-women.json) · [Shared smoothing](../results/formula-shared-women.json) · [Tuned equation](women.md) · [Holdout audit](../results/audit-women.json)

## Measured outer values against the middle

For each term, compare a person at or beyond the stated knot with someone strictly between that term’s two outer knots. Both must have that term measured. The other tests can include estimates. Each C scores the whole equation. The counts give people and deaths in the outer band, then those with at least one valid comparison. The same participant can enter many pairs. Cutoffs are rounded for display.

The survey-based paired intervals are pointwise. There is no multiplicity correction or adjustment for fit selection. A dash means there were no comparable pairs. We omit intervals when sampling variation cannot be estimated. A difference of zero can occur when no pair changed rank. The audit files also report the fraction of pairs in which the outer participant died first.

<details>
<summary>Men · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 103.33 mmHg | 486 | 101 | 339 | 2,666 | 0.6746 | 0.6746 | 0.0000 (CI unavailable) |
| Systolic pressure | ≥ 159.33 mmHg | 676 | 360 | 615 | 7,645 | 0.6590 | 0.6590 | 0.0000 (CI unavailable) |
| Waist | ≤ 76.7 cm | 439 | 71 | 256 | 2,114 | 0.6349 | 0.6349 | 0.0000 (CI unavailable) |
| Waist | ≥ 125.1 cm | 382 | 100 | 238 | 1,954 | 0.7508 | 0.7508 | 0.0000 (CI unavailable) |
| FEV1 | ≤ 2.234 L | 286 | 179 | 235 | 3,167 | 0.7626 | 0.7626 | 0.0000 (CI unavailable) |
| FEV1 | ≥ 5.103 L | 123 | 5 | 85 | 609 | 0.6907 | 0.6907 | 0.0000 (CI unavailable) |
| Peak flow | ≤ 310 L/min | 247 | 181 | 229 | 3,381 | 0.7411 | 0.7411 | 0.0000 (CI unavailable) |
| Peak flow | ≥ 744.18 L/min | 159 | 13 | 94 | 823 | 0.7346 | 0.7346 | 0.0000 (CI unavailable) |
| HbA1c | ≤ 4.7 % | 439 | 87 | 293 | 2,834 | 0.7116 | 0.7116 | 0.0000 (CI unavailable) |
| HbA1c | ≥ 7.1 % | 520 | 244 | 423 | 4,591 | 0.7431 | 0.7431 | 0.0000 (CI unavailable) |
| RDW | ≤ 11.7 % | 359 | 34 | 167 | 840 | 0.7478 | 0.7478 | 0.0000 (CI unavailable) |
| RDW | ≥ 14.3 % | 618 | 295 | 450 | 5,762 | 0.7235 | 0.7235 | 0.0000 (CI unavailable) |
| Urine ACR | ≤ 1.7647 mg/g | 433 | 96 | 375 | 4,040 | 0.6599 | 0.6599 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 51.601 mg/g | 535 | 293 | 436 | 5,088 | 0.7787 | 0.7787 | 0.0000 (CI unavailable) |
| Serum albumin | ≤ 3.9 g/dL | 979 | 526 | 829 | 11,635 | 0.7552 | 0.7552 | 0.0000 (CI unavailable) |
| Serum albumin | ≥ 5 g/dL | 501 | 68 | 299 | 2,818 | 0.6483 | 0.6483 | 0.0000 (CI unavailable) |
| CRP | ≤ 0.3 mg/L | 380 | 40 | 163 | 585 | 0.7162 | 0.7162 | 0.0000 (CI unavailable) |
| CRP | ≥ 11 mg/L | 408 | 201 | 342 | 4,037 | 0.7336 | 0.7336 | 0.0000 (CI unavailable) |
| Arm muscle estimate | ≤ 23.818 cm | 530 | 271 | 476 | 6,953 | 0.6136 | 0.6136 | 0.0000 (CI unavailable) |
| Arm muscle estimate | ≥ 33.69 cm | 408 | 83 | 273 | 3,001 | 0.7090 | 0.7090 | 0.0000 (CI unavailable) |
| Waist / thigh | ≤ 1.5462 ratio | 251 | 16 | 175 | 1,137 | 0.7111 | 0.7111 | 0.0000 (CI unavailable) |
| Waist / thigh | ≥ 2.1962 ratio | 286 | 229 | 282 | 3,746 | 0.7324 | 0.7324 | 0.0000 (CI unavailable) |

</details>

<details>
<summary>Men · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 103.33 mmHg | 226 | 10 | 75 | 435 | 0.8228 | 0.8228 | 0.0000 (CI unavailable) |
| Systolic pressure | ≥ 159.33 mmHg | 227 | 20 | 155 | 953 | 0.7173 | 0.7173 | 0.0000 (CI unavailable) |
| Waist | ≤ 76.7 cm | 205 | 4 | 40 | 197 | 0.8380 | 0.8380 | 0.0000 (CI unavailable) |
| Waist | ≥ 125.1 cm | 404 | 13 | 175 | 780 | 0.6949 | 0.6949 | 0.0000 (CI unavailable) |
| FEV1 | ≤ 2.234 L | 0 | 0 | 0 | 0 | — | — | — |
| FEV1 | ≥ 5.103 L | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≤ 310 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 744.18 L/min | 0 | 0 | 0 | 0 | — | — | — |
| HbA1c | ≤ 4.7 % | 137 | 3 | 30 | 158 | 0.9098 | 0.9098 | 0.0000 (CI unavailable) |
| HbA1c | ≥ 7.1 % | 453 | 25 | 274 | 1,220 | 0.7084 | 0.7084 | 0.0000 (CI unavailable) |
| RDW | ≤ 11.7 % | 2 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 14.3 % | 894 | 82 | 363 | 2,474 | 0.8199 | 0.8199 | 0.0000 (CI unavailable) |
| Urine ACR | ≤ 1.7647 mg/g | 28 | 1 | 7 | 58 | 0.4868 | 0.4868 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 51.601 mg/g | 403 | 50 | 241 | 1,754 | 0.8370 | 0.8370 | 0.0000 (CI unavailable) |
| Serum albumin | ≤ 3.9 g/dL | 730 | 57 | 230 | 1,901 | 0.8028 | 0.8028 | 0.0000 (CI unavailable) |
| Serum albumin | ≥ 5 g/dL | 93 | 2 | 20 | 65 | 0.7863 | 0.7863 | 0.0000 (CI unavailable) |
| CRP | ≤ 0.3 mg/L | 320 | 5 | 109 | 328 | 0.5884 | 0.5884 | 0.0000 (CI unavailable) |
| CRP | ≥ 11 mg/L | 233 | 28 | 114 | 1,017 | 0.8439 | 0.8439 | 0.0000 (CI unavailable) |
| Arm muscle estimate | ≤ 23.818 cm | 0 | 0 | 0 | 0 | — | — | — |
| Arm muscle estimate | ≥ 33.69 cm | 0 | 0 | 0 | 0 | — | — | — |
| Waist / thigh | ≤ 1.5462 ratio | 0 | 0 | 0 | 0 | — | — | — |
| Waist / thigh | ≥ 2.1962 ratio | 0 | 0 | 0 | 0 | — | — | — |

</details>

<details>
<summary>Women · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 96.667 mmHg | 529 | 53 | 289 | 2,224 | 0.6230 | 0.6197 | −0.0033  (−0.0176, +0.0110) |
| Systolic pressure | ≥ 164 mmHg | 716 | 307 | 644 | 7,582 | 0.6350 | 0.6354 | +0.0004  (−0.0021, +0.0028) |
| Waist | ≤ 70.5 cm | 350 | 36 | 224 | 1,347 | 0.6579 | 0.6452 | −0.0128  (−0.0511, +0.0256) |
| Waist | ≥ 122.3 cm | 491 | 107 | 287 | 2,783 | 0.6870 | 0.6902 | +0.0032  (−0.0044, +0.0108) |
| FEV1 | ≤ 1.593 L | 289 | 198 | 247 | 4,058 | 0.7591 | 0.7600 | +0.0009  (−0.0038, +0.0057) |
| FEV1 | ≥ 3.738 L | 144 | 3 | 68 | 438 | 0.5434 | 0.5325 | −0.0108  (−0.0441, +0.0224) |
| Peak flow | ≤ 218.7 L/min | 280 | 188 | 262 | 3,946 | 0.7267 | 0.7311 | +0.0044  (−0.0017, +0.0105) |
| Peak flow | ≥ 536.4 L/min | 157 | 3 | 75 | 400 | 0.7441 | 0.7197 | −0.0244  (−0.0707, +0.0219) |
| Fasting glucose | ≤ 79.9 mg/dL | 211 | 22 | 82 | 348 | 0.4015 | 0.3878 | −0.0138  (−0.0510, +0.0235) |
| Fasting glucose | ≥ 128 mg/dL | 275 | 93 | 151 | 859 | 0.6737 | 0.6671 | −0.0067  (−0.0248, +0.0114) |
| Fasting triglycerides | ≤ 47 mg/dL | 237 | 5 | 86 | 228 | 0.7330 | 0.7444 | +0.0113  (−0.0024, +0.0250) |
| Fasting triglycerides | ≥ 274 mg/dL | 228 | 59 | 140 | 841 | 0.6449 | 0.6464 | +0.0015  (−0.0350, +0.0380) |
| RDW | ≤ 11.6 % | 361 | 25 | 147 | 565 | 0.5651 | 0.5550 | −0.0101  (−0.0337, +0.0134) |
| RDW | ≥ 15.1 % | 540 | 134 | 313 | 3,248 | 0.7495 | 0.7526 | +0.0031  (−0.0008, +0.0070) |
| Urine ACR | ≤ 2.3481 mg/g | 427 | 76 | 348 | 3,208 | 0.5874 | 0.5775 | −0.0099  (−0.0371, +0.0173) |
| Urine ACR | ≥ 55.942 mg/g | 527 | 226 | 390 | 4,274 | 0.7839 | 0.7875 | +0.0037  (−0.0019, +0.0092) |
| Serum albumin | ≤ 3.6 g/dL | 770 | 178 | 474 | 5,165 | 0.6948 | 0.6980 | +0.0032  (−0.0040, +0.0104) |
| Serum albumin | ≥ 4.8 g/dL | 744 | 105 | 531 | 5,103 | 0.5993 | 0.6036 | +0.0044  (−0.0039, +0.0126) |
| ESR | ≤ 4 mm/h | 109 | 23 | 100 | 1,059 | 0.4717 | 0.4920 | +0.0203  (−0.0277, +0.0684) |
| ESR | ≥ 40 mm/h | 113 | 63 | 103 | 2,418 | 0.6712 | 0.6650 | −0.0062  (−0.0265, +0.0140) |
| CRP | ≤ 0.3 mg/L | 332 | 27 | 116 | 380 | 0.6872 | 0.6863 | −0.0009  (−0.0069, +0.0050) |
| CRP | ≥ 16.6 mg/L | 412 | 127 | 282 | 3,050 | 0.7690 | 0.7736 | +0.0046  (−0.0022, +0.0113) |
| Blood cadmium | ≤ 0.14 µg/L | 587 | 25 | 181 | 469 | 0.6748 | 0.6593 | −0.0154  (−0.0691, +0.0382) |
| Blood cadmium | ≥ 1.65 µg/L | 238 | 50 | 124 | 562 | 0.7527 | 0.7547 | +0.0021  (−0.0030, +0.0071) |
| TyG index | ≤ 7.6353 index | 206 | 4 | 75 | 193 | 0.7195 | 0.7326 | +0.0131  (−0.0033, +0.0296) |
| TyG index | ≥ 9.6205 index | 223 | 67 | 142 | 793 | 0.5901 | 0.5968 | +0.0067  (−0.0263, +0.0397) |
| Waist / thigh | ≤ 1.4442 ratio | 215 | 13 | 150 | 894 | 0.6034 | 0.6094 | +0.0060  (−0.0073, +0.0193) |
| Waist / thigh | ≥ 2.134 ratio | 341 | 194 | 295 | 4,111 | 0.6937 | 0.6947 | +0.0010  (−0.0020, +0.0040) |
| Lipid accumulation | ≤ 9.0659 cm·mmol/L | 167 | 5 | 80 | 216 | 0.7420 | 0.7628 | +0.0208  (−0.0037, +0.0454) |
| Lipid accumulation | ≥ 146.41 cm·mmol/L | 201 | 53 | 110 | 621 | 0.6783 | 0.6883 | +0.0100  (−0.0243, +0.0443) |
| TyG × waist | ≤ 563.9 index·cm | 149 | 6 | 71 | 195 | 0.6903 | 0.7068 | +0.0165  (−0.0110, +0.0441) |
| TyG × waist | ≥ 1112.5 index·cm | 187 | 46 | 82 | 503 | 0.7518 | 0.7637 | +0.0119  (−0.0216, +0.0454) |

</details>

<details>
<summary>Women · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 96.667 mmHg | 173 | 2 | 23 | 78 | 0.8803 | 0.8803 | 0.0000 (CI unavailable) |
| Systolic pressure | ≥ 164 mmHg | 193 | 11 | 96 | 517 | 0.8051 | 0.8112 | +0.0061  (−0.0056, +0.0177) |
| Waist | ≤ 70.5 cm | 117 | 1 | 12 | 40 | 0.9153 | 0.9153 | 0.0000 (CI unavailable) |
| Waist | ≥ 122.3 cm | 482 | 10 | 137 | 558 | 0.8378 | 0.8387 | +0.0010  (−0.0052, +0.0071) |
| FEV1 | ≤ 1.593 L | 0 | 0 | 0 | 0 | — | — | — |
| FEV1 | ≥ 3.738 L | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≤ 218.7 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 536.4 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Fasting glucose | ≤ 79.9 mg/dL | 31 | 0 | 6 | 6 | 0.6836 | 0.6836 | 0.0000 (CI unavailable) |
| Fasting glucose | ≥ 128 mg/dL | 274 | 6 | 73 | 163 | 0.8548 | 0.8523 | −0.0025  (−0.0291, +0.0240) |
| Fasting triglycerides | ≤ 47 mg/dL | 298 | 5 | 31 | 100 | 0.8591 | 0.8405 | −0.0186  (−0.0480, +0.0108) |
| Fasting triglycerides | ≥ 274 mg/dL | 56 | 0 | 6 | 7 | 0.2013 | 0.2013 | 0.0000 (CI unavailable) |
| RDW | ≤ 11.6 % | 3 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 15.1 % | 754 | 28 | 190 | 996 | 0.8053 | 0.8054 | +0.0001  (−0.0007, +0.0009) |
| Urine ACR | ≤ 2.3481 mg/g | 35 | 0 | 4 | 4 | 0.4714 | 0.4714 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 55.942 mg/g | 345 | 18 | 139 | 647 | 0.8639 | 0.8658 | +0.0019  (−0.0045, +0.0083) |
| Serum albumin | ≤ 3.6 g/dL | 476 | 15 | 87 | 616 | 0.8185 | 0.8211 | +0.0026  (−0.0069, +0.0122) |
| Serum albumin | ≥ 4.8 g/dL | 118 | 1 | 33 | 87 | 0.7878 | 0.7878 | 0.0000 (CI unavailable) |
| ESR | ≤ 4 mm/h | 0 | 0 | 0 | 0 | — | — | — |
| ESR | ≥ 40 mm/h | 0 | 0 | 0 | 0 | — | — | — |
| CRP | ≤ 0.3 mg/L | 275 | 5 | 40 | 244 | 0.6114 | 0.6118 | +0.0004  (−0.0008, +0.0017) |
| CRP | ≥ 16.6 mg/L | 235 | 9 | 63 | 370 | 0.9203 | 0.9208 | +0.0005  (−0.0014, +0.0024) |
| Blood cadmium | ≤ 0.14 µg/L | 407 | 2 | 56 | 113 | 0.6876 | 0.6876 | 0.0000 (CI unavailable) |
| Blood cadmium | ≥ 1.65 µg/L | 168 | 6 | 43 | 195 | 0.6954 | 0.6954 | 0.0000 (CI unavailable) |
| TyG index | ≤ 7.6353 index | 222 | 3 | 26 | 56 | 0.8067 | 0.8007 | −0.0060  (−0.0251, +0.0130) |
| TyG index | ≥ 9.6205 index | 119 | 0 | 20 | 26 | 0.5707 | 0.5707 | 0.0000 (CI unavailable) |
| Waist / thigh | ≤ 1.4442 ratio | 0 | 0 | 0 | 0 | — | — | — |
| Waist / thigh | ≥ 2.134 ratio | 0 | 0 | 0 | 0 | — | — | — |
| Lipid accumulation | ≤ 9.0659 cm·mmol/L | 129 | 1 | 14 | 26 | 0.9694 | 0.9694 | 0.0000 (CI unavailable) |
| Lipid accumulation | ≥ 146.41 cm·mmol/L | 84 | 0 | 12 | 16 | 0.5918 | 0.5918 | 0.0000 (CI unavailable) |
| TyG × waist | ≤ 563.9 index·cm | 92 | 1 | 9 | 21 | 0.9673 | 0.9673 | 0.0000 (CI unavailable) |
| TyG × waist | ≥ 1112.5 index·cm | 173 | 1 | 30 | 39 | 0.5334 | 0.5611 | +0.0276  (−0.0461, +0.1013) |

</details>

## Can this procedure detect a known shape?

These are [separate simulations](../lwc/known_shapes.py). We ran 40 independent repeats for each shape and signal strength, with 8,000 synthetic training records and 4,000 new test records each. We applied the two penalty settings to the same synthetic records. The labels identify settings only. They do not describe sex differences in biology.

We generated independent standard normal inputs x, y and z. The time to an event was exponential with rate exp(h) / 200 and administrative censoring at 50. Ages 20–79 and five waves were drawn uniformly. Inputs were complete. For the strong case h = 0.75x² + q(y) + 1.3 max(0.3 − z, 0) − 2. For the modest case we divided h by four.

The first test follows a centered U. The second follows one of the two curves below. Recovery counts runs that ranked the true bottom below both points one population standard deviation away. For the true plateau we count any spurious turn, however small. The final column gives mean C on new synthetic records. Each arrow shows shared → revised.

### Asymmetric J

Here q(y) = 0.15(y + 0.7)² below −0.7 and 0.6(y + 0.7)² above it. At equal distances from the minimum the right side rises four times as far as the left.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 40 → 40 | 40 → 40 | 0.845 → 0.845 |
| Strong | Women | 40 → 40 | 36 → 36 | 17 → 16 | 0.844 → 0.845 |
| Modest | Men | 40 → 40 | 38 → 38 | 25 → 26 | 0.625 → 0.625 |
| Modest | Women | 40 → 40 | 33 → 33 | 19 → 19 | 0.626 → 0.626 |

### What if we let all the curves bend freely?

We then refitted the same synthetic samples with all curvature penalties set to zero. We kept the penalties on effect size, the spline knots and the endpoint constraints. Without the curvature penalty the men’s settings recovered 40 of 40 strong J curves and produced a false turn on 39 of 40 true plateaus. Without the curvature penalty the women’s settings recovered 40 of 40 strong J curves and produced a false turn on 36 of 40 true plateaus.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 | 40 | 39 | 0.845 |
| Strong | Women | 40 | 40 | 36 | 0.846 |
| Modest | Men | 40 | 37 | 32 | 0.625 |
| Modest | Women | 39 | 35 | 28 | 0.625 |

### How close was the plateau to flat?

A tiny reversal counts as a turn. A smooth decline can miss the plateau entirely without turning. To check the size of the error, compare the fitted contribution at the start of the true plateau (z = 0.3) and well inside it (z = 2). The true difference is zero. These are median absolute differences in score units in the same J simulations.

| Signal | Settings | Shared | Revised | No curvature penalty |
|---|---|---:|---:|---:|
| Strong | Men | 0.027 | 0.028 | 0.066 |
| Strong | Women | 0.269 | 0.275 | 0.083 |
| Modest | Men | 0.037 | 0.037 | 0.046 |
| Modest | Women | 0.052 | 0.054 | 0.076 |

With the strong signal, removing the curvature penalty gave **smaller endpoint differences** despite the many false turns. The ordering with the modest signal depended on the settings. This check can miss bends between the two endpoints.

### Offset U

Here q(y) = 0.6(y + 0.7)² on both sides. This was the first experiment. The minimum is off-center, but the rises are symmetric. We added the J experiment after recognizing that difference. Neither experiment affected the fitted equations.

| Signal | Settings | U recovered | Offset U recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 40 → 40 | 38 → 39 | 0.842 → 0.842 |
| Strong | Women | 40 → 40 | 40 → 40 | 12 → 14 | 0.842 → 0.843 |
| Modest | Men | 40 → 40 | 40 → 40 | 34 → 34 | 0.629 → 0.628 |
| Modest | Women | 40 → 40 | 40 → 40 | 28 → 28 | 0.629 → 0.629 |

These [simulations](../results/known-shapes.json) with three independent, fully observed variables cannot establish whether any particular survey curve turns.

[Return to the equations](../README.md)
