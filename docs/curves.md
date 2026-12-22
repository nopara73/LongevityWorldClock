# What do the curves say?

8 of 17 fitted terms change direction within the measured range. A turning point in one term need not be the lowest point in the score. It can also move when we repeat the fit.

## Two ways an isolated curve can mislead

**Women’s waist.** When waist rises from 70 to 80 cm, its own term falls from +0.0004 to −0.0128. With a 45 cm thigh, the two terms together rise from −0.0561 to +0.0176. See the [two terms](women.md) separately.

**Women’s serum glucose.** The fitted serum glucose curve has one minimum at 82.2 mg/dL. In 4 of 5 refits, it had two minima with a maximum in between. The number of bends depends on the sample. See the [women’s terms](women.md).

## What changed when we allowed more bending?

We reduced smoothing for FEV1 in both sexes, peak flow in men and glucose in women. The change in test C was +0.0012  (−0.0019, +0.0042) in men and +0.0010  (−0.0017, +0.0036) in women (95% intervals). The [previous release](access-changes.md) used different inputs. We keep that comparison separate.

| Sex | Check | People | Deaths | Pairs | Shared C | Revised C | Paired change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|
| Men | Internal | 11,565 | 3,206 | 61,065 | 0.6487 | 0.6499 | +0.0012  (−0.0019, +0.0042) |
| Men | Internal, any outer value | 11,565 | 3,206 | 25,854 | 0.6966 | 0.6990 | +0.0025  (−0.0036, +0.0085) |
| Men | Internal, all inputs measured | 2,931 | 867 | 15,824 | 0.6880 | 0.6913 | +0.0033  (−0.0052, +0.0119) |
| Men | Internal, measured with outer value | 2,931 | 867 | 11,574 | 0.6919 | 0.6960 | +0.0041  (−0.0077, +0.0159) |
| Men | Later | 4,794 | 162 | 5,421 | 0.7111 | 0.7119 | +0.0008  (−0.0039, +0.0054) |
| Men | Later, any outer value | 4,794 | 162 | 4,381 | 0.7287 | 0.7282 | −0.0005  (−0.0026, +0.0015) |
| Men | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Men | Later, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Internal | 13,467 | 2,612 | 59,380 | 0.6061 | 0.6071 | +0.0010  (−0.0017, +0.0036) |
| Women | Internal, any outer value | 13,467 | 2,612 | 35,768 | 0.6511 | 0.6526 | +0.0015  (−0.0008, +0.0038) |
| Women | Internal, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Internal, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Later | 5,160 | 81 | 2,821 | 0.7280 | 0.7255 | −0.0026  (−0.0071, +0.0020) |
| Women | Later, any outer value | 5,160 | 81 | 2,243 | 0.7458 | 0.7451 | −0.0007  (−0.0029, +0.0015) |
| Women | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Later, measured with outer value | 0 | 0 | 0 | — | — | — |

The settings tables count how many of five development refits show any turn. A high count does not establish the location or importance of a minimum. The refits use overlapping data.

## How the choices were made

A smaller penalty allows more bending. We tried the shared penalty and four successive tenfold reductions. Each row compares models where only that term's penalty changes. We averaged concordance over three regions with equal weight, using only development folds and measured values for the term. The last column describes the joint fit. See [the selection rule](model.md) and [panel sizes](performance.md).

### Men

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FEV1 | 1 | 3,763 | 14,138 | 481 | 0.7212 | 0.7240 | 0/5 | Flat at high end |
| Peak flow | 1 | 3,572 | 14,919 | 767 | 0.7250 | 0.7255 | 0/5 | Flat at high end |
| RDW | 10 | 814 | 19,562 | 5,771 | 0.7041 | 0.7041 | 0/5 | Flat at low end |
| Urine ACR | 10 | 3,624 | 17,763 | 5,302 | 0.7063 | 0.7063 | 0/5 | Flat at low end |
| Serum albumin | 10 | 11,799 | 34,008 | 3,070 | 0.6456 | 0.6456 | 2/5 | Flat at high end |
| CRP | 10 | 615 | 21,990 | 4,198 | 0.7104 | 0.7104 | 1/5 | Flat at low end |

[All grid and fold results](../results/curvature-men.json) · [Shared smoothing](../results/formula-shared-men.json) · [Tuned equation](men.md) · [Holdout audit](../results/audit-men.json)

### Women

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Systolic pressure | 1 | 1,972 | 29,119 | 8,680 | 0.6633 | 0.6633 | 5/5 | min at 123.63 mmHg |
| Waist | 1 | 1,499 | 23,181 | 2,772 | 0.6650 | 0.6650 | 4/5 | min at 81.21 cm |
| FEV1 | 0.1 | 3,666 | 14,088 | 392 | 0.6676 | 0.6733 | 2/5 | Flat at high end |
| Peak flow | 1 | 3,502 | 15,121 | 515 | 0.6694 | 0.6694 | 3/5 | min at 497.18 L/min |
| RDW | 1 | 665 | 20,891 | 3,410 | 0.6759 | 0.6759 | 5/5 | min at 11.98 % |
| Urine ACR | 1 | 3,823 | 16,505 | 4,664 | 0.6955 | 0.6955 | 4/5 | min at 3.58 mg/g |
| Serum albumin | 1 | 6,135 | 37,397 | 5,239 | 0.6579 | 0.6579 | 1/5 | Flat at high end |
| ESR | 1 | 1,219 | 10,783 | 3,054 | 0.6367 | 0.6367 | 5/5 | min at 11.72 mm/h |
| Serum glucose | 0.1 | 1,382 | 18,651 | 5,156 | 0.6901 | 0.6935 | 5/5 | min at 82.23 mg/dL |
| CRP | 1 | 332 | 22,503 | 3,484 | 0.7110 | 0.7110 | 4/5 | min at 1.92 mg/L |
| Waist / thigh | 1 | 1,020 | 16,302 | 4,182 | 0.6671 | 0.6671 | 0/5 | Flat at low end |

[All grid and fold results](../results/curvature-women.json) · [Shared smoothing](../results/formula-shared-women.json) · [Tuned equation](women.md) · [Holdout audit](../results/audit-women.json)

## Measured outer values against the middle

For each term, compare a person at or beyond the stated knot with someone strictly between that term’s two outer knots. Both must have that term measured. The other tests can include estimates. Each C scores the whole equation. The counts give people and deaths in the outer band, then those with at least one valid comparison. The same participant can enter many pairs. Cutoffs are rounded for display.

The survey-based paired intervals are pointwise. There is no multiplicity correction or adjustment for fit selection. A dash means there were no comparable pairs. We omit intervals when sampling variation cannot be estimated. A difference of zero can occur when no pair changed rank. The audit files also report the fraction of pairs in which the outer participant died first.

<details>
<summary>Men · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FEV1 | ≤ 2.234 L | 286 | 179 | 235 | 3,167 | 0.7538 | 0.7528 | −0.0010  (−0.0035, +0.0015) |
| FEV1 | ≥ 5.103 L | 123 | 5 | 85 | 609 | 0.5949 | 0.5930 | −0.0019  (−0.0076, +0.0039) |
| Peak flow | ≤ 310 L/min | 247 | 181 | 229 | 3,381 | 0.7405 | 0.7393 | −0.0012  (−0.0029, +0.0006) |
| Peak flow | ≥ 744.18 L/min | 159 | 13 | 94 | 823 | 0.6361 | 0.6450 | +0.0089  (−0.0072, +0.0250) |
| RDW | ≤ 11.7 % | 359 | 34 | 167 | 840 | 0.6858 | 0.7264 | +0.0406  (−0.0524, +0.1336) |
| RDW | ≥ 14.3 % | 618 | 295 | 450 | 5,762 | 0.7238 | 0.7258 | +0.0020  (−0.0028, +0.0068) |
| Urine ACR | ≤ 1.7647 mg/g | 433 | 96 | 375 | 4,040 | 0.6460 | 0.6442 | −0.0018  (−0.0110, +0.0074) |
| Urine ACR | ≥ 51.601 mg/g | 535 | 293 | 436 | 5,088 | 0.7616 | 0.7618 | +0.0002  (−0.0023, +0.0027) |
| Serum albumin | ≤ 3.9 g/dL | 979 | 526 | 829 | 11,635 | 0.7470 | 0.7479 | +0.0009  (−0.0022, +0.0041) |
| Serum albumin | ≥ 5 g/dL | 501 | 68 | 299 | 2,818 | 0.6742 | 0.6736 | −0.0006  (−0.0092, +0.0081) |
| CRP | ≤ 0.3 mg/L | 380 | 40 | 163 | 585 | 0.7021 | 0.7022 | +0.0002  (−0.0086, +0.0089) |
| CRP | ≥ 11 mg/L | 408 | 201 | 342 | 4,037 | 0.7286 | 0.7296 | +0.0010  (−0.0009, +0.0029) |

</details>

<details>
<summary>Men · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FEV1 | ≤ 2.234 L | 0 | 0 | 0 | 0 | — | — | — |
| FEV1 | ≥ 5.103 L | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≤ 310 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 744.18 L/min | 0 | 0 | 0 | 0 | — | — | — |
| RDW | ≤ 11.7 % | 2 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 14.3 % | 894 | 82 | 363 | 2,474 | 0.8192 | 0.8189 | −0.0002  (−0.0027, +0.0023) |
| Urine ACR | ≤ 1.7647 mg/g | 28 | 1 | 7 | 58 | 0.6048 | 0.6048 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 51.601 mg/g | 403 | 50 | 241 | 1,754 | 0.8257 | 0.8245 | −0.0012  (−0.0046, +0.0022) |
| Serum albumin | ≤ 3.9 g/dL | 730 | 57 | 230 | 1,901 | 0.7925 | 0.7931 | +0.0006  (−0.0017, +0.0030) |
| Serum albumin | ≥ 5 g/dL | 93 | 2 | 20 | 65 | 0.8689 | 0.8689 | 0.0000 (CI unavailable) |
| CRP | ≤ 0.3 mg/L | 320 | 5 | 109 | 328 | 0.5221 | 0.5193 | −0.0027  (−0.0089, +0.0035) |
| CRP | ≥ 11 mg/L | 233 | 28 | 114 | 1,017 | 0.8093 | 0.8105 | +0.0012  (−0.0027, +0.0050) |

</details>

<details>
<summary>Women · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 96.667 mmHg | 529 | 53 | 289 | 2,224 | 0.6323 | 0.6392 | +0.0070  (−0.0088, +0.0227) |
| Systolic pressure | ≥ 164 mmHg | 716 | 307 | 644 | 7,582 | 0.6337 | 0.6348 | +0.0011  (−0.0030, +0.0053) |
| Waist | ≤ 70.5 cm | 350 | 36 | 224 | 1,347 | 0.6439 | 0.6533 | +0.0094  (−0.0071, +0.0259) |
| Waist | ≥ 122.3 cm | 491 | 107 | 287 | 2,783 | 0.6765 | 0.6783 | +0.0019  (−0.0077, +0.0114) |
| FEV1 | ≤ 1.593 L | 289 | 198 | 247 | 4,058 | 0.7559 | 0.7586 | +0.0028  (−0.0009, +0.0064) |
| FEV1 | ≥ 3.738 L | 144 | 3 | 68 | 438 | 0.5410 | 0.5550 | +0.0140  (−0.0168, +0.0448) |
| Peak flow | ≤ 218.7 L/min | 280 | 188 | 262 | 3,946 | 0.7244 | 0.7301 | +0.0057  (−0.0022, +0.0136) |
| Peak flow | ≥ 536.4 L/min | 157 | 3 | 75 | 400 | 0.6901 | 0.7111 | +0.0210  (−0.0256, +0.0675) |
| RDW | ≤ 11.6 % | 361 | 25 | 147 | 565 | 0.5758 | 0.5786 | +0.0028  (−0.0038, +0.0095) |
| RDW | ≥ 15.1 % | 540 | 134 | 313 | 3,248 | 0.7522 | 0.7543 | +0.0021  (−0.0044, +0.0085) |
| Urine ACR | ≤ 2.3481 mg/g | 427 | 76 | 348 | 3,208 | 0.5796 | 0.5827 | +0.0031  (−0.0111, +0.0172) |
| Urine ACR | ≥ 55.942 mg/g | 527 | 226 | 390 | 4,274 | 0.7736 | 0.7780 | +0.0044  (−0.0021, +0.0110) |
| Serum albumin | ≤ 3.6 g/dL | 770 | 178 | 474 | 5,165 | 0.6877 | 0.6910 | +0.0034  (−0.0030, +0.0098) |
| Serum albumin | ≥ 4.8 g/dL | 744 | 105 | 531 | 5,103 | 0.5975 | 0.5999 | +0.0025  (−0.0072, +0.0121) |
| ESR | ≤ 4 mm/h | 109 | 23 | 100 | 1,059 | 0.4871 | 0.4837 | −0.0034  (−0.0102, +0.0034) |
| ESR | ≥ 40 mm/h | 113 | 63 | 103 | 2,418 | 0.6643 | 0.6652 | +0.0008  (−0.0014, +0.0031) |
| Serum glucose | ≤ 74 mg/dL | 456 | 50 | 196 | 1,465 | 0.6996 | 0.6939 | −0.0056  (−0.0200, +0.0087) |
| Serum glucose | ≥ 137 mg/dL | 543 | 216 | 392 | 4,201 | 0.7306 | 0.7317 | +0.0011  (−0.0026, +0.0047) |
| CRP | ≤ 0.3 mg/L | 332 | 27 | 116 | 380 | 0.6806 | 0.6779 | −0.0027  (−0.0324, +0.0271) |
| CRP | ≥ 16.6 mg/L | 412 | 127 | 282 | 3,050 | 0.7649 | 0.7662 | +0.0013  (−0.0032, +0.0058) |
| Waist / thigh | ≤ 1.4442 ratio | 215 | 13 | 150 | 894 | 0.6010 | 0.6094 | +0.0084  (−0.0065, +0.0232) |
| Waist / thigh | ≥ 2.134 ratio | 341 | 194 | 295 | 4,111 | 0.6784 | 0.6789 | +0.0006  (−0.0037, +0.0049) |

</details>

<details>
<summary>Women · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 96.667 mmHg | 173 | 2 | 23 | 78 | 0.5841 | 0.5697 | −0.0144  (−0.0594, +0.0306) |
| Systolic pressure | ≥ 164 mmHg | 193 | 11 | 96 | 517 | 0.8102 | 0.8100 | −0.0002  (−0.0015, +0.0011) |
| Waist | ≤ 70.5 cm | 117 | 1 | 12 | 40 | 0.9039 | 0.9039 | 0.0000 (CI unavailable) |
| Waist | ≥ 122.3 cm | 482 | 10 | 137 | 558 | 0.8407 | 0.8394 | −0.0014  (−0.0060, +0.0033) |
| FEV1 | ≤ 1.593 L | 0 | 0 | 0 | 0 | — | — | — |
| FEV1 | ≥ 3.738 L | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≤ 218.7 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 536.4 L/min | 0 | 0 | 0 | 0 | — | — | — |
| RDW | ≤ 11.6 % | 3 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 15.1 % | 754 | 28 | 190 | 996 | 0.8111 | 0.8107 | −0.0004  (−0.0024, +0.0017) |
| Urine ACR | ≤ 2.3481 mg/g | 35 | 0 | 4 | 4 | 0.4714 | 0.4714 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 55.942 mg/g | 345 | 18 | 139 | 647 | 0.8619 | 0.8621 | +0.0002  (−0.0004, +0.0007) |
| Serum albumin | ≤ 3.6 g/dL | 476 | 15 | 87 | 616 | 0.8437 | 0.8433 | −0.0004  (−0.0057, +0.0049) |
| Serum albumin | ≥ 4.8 g/dL | 118 | 1 | 33 | 87 | 0.6965 | 0.7009 | +0.0044  (−0.0066, +0.0154) |
| ESR | ≤ 4 mm/h | 0 | 0 | 0 | 0 | — | — | — |
| ESR | ≥ 40 mm/h | 0 | 0 | 0 | 0 | — | — | — |
| Serum glucose | ≤ 74 mg/dL | 156 | 3 | 38 | 121 | 0.8337 | 0.8337 | 0.0000 (CI unavailable) |
| Serum glucose | ≥ 137 mg/dL | 376 | 15 | 151 | 601 | 0.7502 | 0.7450 | −0.0052  (−0.0156, +0.0052) |
| CRP | ≤ 0.3 mg/L | 275 | 5 | 40 | 244 | 0.5869 | 0.5783 | −0.0086  (−0.0303, +0.0132) |
| CRP | ≥ 16.6 mg/L | 235 | 9 | 63 | 370 | 0.9278 | 0.9278 | 0.0000 (CI unavailable) |
| Waist / thigh | ≤ 1.4442 ratio | 0 | 0 | 0 | 0 | — | — | — |
| Waist / thigh | ≥ 2.134 ratio | 0 | 0 | 0 | 0 | — | — | — |

</details>

## Can this procedure detect a known shape?

These are [separate simulations](../lwc/known_shapes.py). We ran 40 independent repeats for each shape and signal strength, with 8,000 synthetic training records and 4,000 new test records each. We applied the two penalty settings to the same synthetic records. The labels identify settings only. They do not describe sex differences in biology.

We generated independent standard normal inputs x, y and z. The time to an event was exponential with rate exp(h) / 200 and administrative censoring at 50. Ages 20–79 and five waves were drawn uniformly. Inputs were complete. For the strong case h = 0.75x² + q(y) + 1.3 max(0.3 − z, 0) − 2. For the modest case we divided h by four.

The first test follows a centered U. The second follows one of the two curves below. Recovery counts runs that ranked the true bottom below both points one population standard deviation away. For the true plateau we count any spurious turn, however small. The final column gives mean C on new synthetic records. Each arrow shows shared → revised.

### Asymmetric J

Here q(y) = 0.15(y + 0.7)² below −0.7 and 0.6(y + 0.7)² above it. At equal distances from the minimum the right side rises four times as far as the left.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 0 → 26 | 0 → 5 | 0.838 → 0.845 |
| Strong | Women | 40 → 40 | 40 → 40 | 33 → 34 | 0.845 → 0.846 |
| Modest | Men | 40 → 40 | 15 → 20 | 5 → 8 | 0.625 → 0.625 |
| Modest | Women | 40 → 40 | 34 → 35 | 23 → 25 | 0.626 → 0.626 |

### What if we let all the curves bend freely?

We then refitted the same synthetic samples with all curvature penalties set to zero. We kept the penalties on effect size, the spline knots and the endpoint constraints. Dropping the curvature penalty recovered 40 and 40 strong J curves but created false turns on 36 and 36 of 40 true plateaus with the men’s and women’s settings, respectively.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 | 40 | 36 | 0.846 |
| Strong | Women | 40 | 40 | 36 | 0.846 |
| Modest | Men | 40 | 36 | 28 | 0.625 |
| Modest | Women | 40 | 36 | 28 | 0.625 |

### How close was the plateau to flat?

A tiny reversal counts as a turn. A smooth decline can miss the plateau entirely without turning. To check the size of the error, compare the fitted contribution at the start of the true plateau (z = 0.3) and well inside it (z = 2). The true difference is zero. These are median absolute differences in score units in the same J simulations.

| Signal | Settings | Shared | Revised | No curvature penalty |
|---|---|---:|---:|---:|
| Strong | Men | 0.243 | 0.270 | 0.074 |
| Strong | Women | 0.157 | 0.149 | 0.074 |
| Modest | Men | 0.072 | 0.072 | 0.074 |
| Modest | Women | 0.064 | 0.072 | 0.074 |

With the strong signal, removing the curvature penalty gave **smaller endpoint differences** despite the many false turns. The ordering with the modest signal depended on the settings. This check can miss bends between the two endpoints.

### Offset U

Here q(y) = 0.6(y + 0.7)² on both sides. This was the first experiment. The minimum is off-center, but the rises are symmetric. We added the J experiment after recognizing that difference. Neither experiment affected the fitted equations.

| Signal | Settings | U recovered | Offset U recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 40 → 40 | 0 → 4 | 0.833 → 0.842 |
| Strong | Women | 40 → 40 | 40 → 40 | 28 → 29 | 0.843 → 0.843 |
| Modest | Men | 40 → 40 | 37 → 37 | 10 → 17 | 0.629 → 0.629 |
| Modest | Women | 40 → 40 | 40 → 40 | 31 → 31 | 0.629 → 0.629 |

These [simulations](../results/known-shapes.json) with three independent, fully observed variables cannot establish whether any particular survey curve turns.

[Return to the equations](../README.md)
