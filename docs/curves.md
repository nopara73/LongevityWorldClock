# What do the curves say?

5 of 14 fitted terms change direction within the measured range. A turning point in one term need not be the lowest point in the score. It can also move when we repeat the fit.

## Two ways an isolated curve can mislead

**Men’s waist.** Changing waist from 90 to 100 cm takes the waist term from +0.0052 to +0.0015. At a fixed thigh circumference of 55 cm, the sum of both waist terms goes from −0.1059 to −0.0152. The ordering reverses. See the [two terms](men.md) separately.

**Women’s serum albumin.** Serum albumin in women has two fitted minima, at 4.08 and 4.44 g/dL. All 5 refits turned at least once. Only 2 reproduced the three turns. There is little basis for choosing either minimum as a target. See the [women’s terms](women.md).

## What changed when we allowed more bending?

Only waist and serum albumin in women received a smaller penalty. In the internal test the change in women’s C was −0.0016  (−0.0069, +0.0037) (95% CI). The men’s equation stayed the same. The [previous release](access-changes.md) used different inputs. We keep that comparison separate.

| Sex | Check | People | Deaths | Pairs | Shared C | Revised C | Paired change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|
| Men | Internal | 7,736 | 1,898 | 29,111 | 0.6820 | 0.6820 | 0.0000  (0.0000, 0.0000) |
| Men | Internal, any outer value | 7,736 | 1,898 | 21,884 | 0.6951 | 0.6951 | 0.0000  (0.0000, 0.0000) |
| Men | Internal, all inputs measured | 1,819 | 732 | 13,893 | 0.6777 | 0.6777 | 0.0000  (0.0000, 0.0000) |
| Men | Internal, measured with outer value | 1,819 | 732 | 10,714 | 0.6907 | 0.6907 | 0.0000  (0.0000, 0.0000) |
| Men | Later | 4,794 | 162 | 5,421 | 0.7161 | 0.7161 | 0.0000  (0.0000, 0.0000) |
| Men | Later, any outer value | 4,794 | 162 | 4,252 | 0.7542 | 0.7542 | 0.0000  (0.0000, 0.0000) |
| Men | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Men | Later, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Internal | 8,340 | 1,546 | 26,393 | 0.6433 | 0.6417 | −0.0016  (−0.0069, +0.0037) |
| Women | Internal, any outer value | 8,340 | 1,546 | 20,426 | 0.6667 | 0.6638 | −0.0029  (−0.0094, +0.0036) |
| Women | Internal, all inputs measured | 925 | 310 | 2,799 | 0.6594 | 0.6560 | −0.0034  (−0.0185, +0.0117) |
| Women | Internal, measured with outer value | 925 | 310 | 2,207 | 0.6943 | 0.6873 | −0.0070  (−0.0216, +0.0076) |
| Women | Later | 5,160 | 81 | 2,821 | 0.7346 | 0.7343 | −0.0003  (−0.0139, +0.0134) |
| Women | Later, any outer value | 5,160 | 81 | 1,912 | 0.7625 | 0.7598 | −0.0028  (−0.0209, +0.0154) |
| Women | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Later, measured with outer value | 0 | 0 | 0 | — | — | — |

The settings tables count how many of five development refits show any turn. A high count does not establish the location or importance of a minimum. The refits use overlapping data.

## How the choices were made

A smaller penalty allows more bending. We tried the shared penalty and four successive tenfold reductions. Each row compares models where only that term's penalty changes. We averaged concordance over three regions with equal weight, using only development folds and measured values for the term. The last column describes the joint fit. See [the selection rule](model.md) and [panel sizes](performance.md).

### Men

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Waist | 10 | 2,106 | 21,788 | 2,109 | 0.7048 | 0.7048 | 5/5 | min at 96.73 cm |
| Peak flow | 10 | 4,177 | 13,178 | 696 | 0.7312 | 0.7312 | 0/5 | Flat at high end |
| RDW | 10 | 814 | 19,562 | 5,771 | 0.7075 | 0.7075 | 0/5 | Flat at low end |
| Urine ACR | 10 | 3,624 | 17,763 | 5,302 | 0.7076 | 0.7076 | 0/5 | Flat at low end |
| Serum albumin | 10 | 6,465 | 17,064 | 1,272 | 0.7026 | 0.7026 | 0/5 | Flat at high end |
| Waist / thigh | 10 | 1,148 | 16,899 | 3,922 | 0.6547 | 0.6547 | 0/5 | Flat at low end |

[All grid and fold results](../results/curvature-men.json) · [Shared smoothing](../results/formula-shared-men.json) · [Tuned equation](men.md) · [Holdout audit](../results/audit-men.json)

### Women

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Waist | 0.01 | 1,327 | 20,643 | 2,424 | 0.6744 | 0.6798 | 5/5 | min at 80.79 cm |
| Peak flow | 1 | 3,970 | 13,543 | 498 | 0.6595 | 0.6595 | 1/5 | Flat at high end |
| Fasting glucose | 1 | 332 | 3,499 | 1,044 | 0.6984 | 0.6984 | 2/5 | min at 82.87 mg/dL |
| RDW | 1 | 665 | 20,891 | 3,410 | 0.6632 | 0.6632 | 0/5 | Flat at low end |
| Urine ACR | 1 | 3,823 | 16,505 | 4,664 | 0.6892 | 0.6892 | 2/5 | min at 2.43 mg/g |
| Serum albumin | 0.01 | 5,045 | 17,185 | 1,461 | 0.6546 | 0.6589 | 5/5 | min at 4.08 g/dL, max at 4.23 g/dL, min at 4.44 g/dL |
| Mid-expiratory flow | 1 | 3,050 | 14,450 | 698 | 0.7180 | 0.7180 | 1/5 | Flat at high end |
| Waist / thigh | 1 | 1,020 | 16,302 | 4,182 | 0.6728 | 0.6728 | 0/5 | Flat at low end |

[All grid and fold results](../results/curvature-women.json) · [Shared smoothing](../results/formula-shared-women.json) · [Tuned equation](women.md) · [Holdout audit](../results/audit-women.json)

## Measured outer values against the middle

For each term, compare a person at or beyond the stated knot with someone strictly between that term’s two outer knots. Both must have that term measured. The other tests can include estimates. Each C scores the whole equation. The counts give people and deaths in the outer band, then those with at least one valid comparison. The same participant can enter many pairs. Cutoffs are rounded for display.

The survey-based paired intervals are pointwise. There is no multiplicity correction or adjustment for fit selection. A dash means there were no comparable pairs. We omit intervals when sampling variation cannot be estimated. A difference of zero can occur when no pair changed rank. The audit files also report the fraction of pairs in which the outer participant died first.

<details>
<summary>Men · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Waist | ≤ 77.2 cm | 422 | 66 | 250 | 2,173 | 0.6318 | 0.6318 | 0.0000 (CI unavailable) |
| Waist | ≥ 125.9 cm | 360 | 93 | 224 | 1,829 | 0.7503 | 0.7503 | 0.0000 (CI unavailable) |
| Peak flow | ≤ 348.6 L/min | 281 | 193 | 246 | 3,923 | 0.7504 | 0.7504 | 0.0000 (CI unavailable) |
| Peak flow | ≥ 747.48 L/min | 149 | 12 | 87 | 738 | 0.5849 | 0.5849 | 0.0000 (CI unavailable) |
| RDW | ≤ 11.7 % | 359 | 34 | 167 | 840 | 0.7139 | 0.7139 | 0.0000 (CI unavailable) |
| RDW | ≥ 14.3 % | 618 | 295 | 450 | 5,762 | 0.7299 | 0.7299 | 0.0000 (CI unavailable) |
| Urine ACR | ≤ 1.7647 mg/g | 433 | 96 | 375 | 4,040 | 0.6395 | 0.6395 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 51.601 mg/g | 535 | 293 | 436 | 5,088 | 0.7692 | 0.7692 | 0.0000 (CI unavailable) |
| Serum albumin | ≤ 3.8 g/dL | 525 | 293 | 445 | 5,901 | 0.7518 | 0.7518 | 0.0000 (CI unavailable) |
| Serum albumin | ≥ 4.9 g/dL | 409 | 45 | 203 | 1,445 | 0.6684 | 0.6684 | 0.0000 (CI unavailable) |
| Waist / thigh | ≤ 1.5462 ratio | 251 | 16 | 175 | 1,137 | 0.6935 | 0.6935 | 0.0000 (CI unavailable) |
| Waist / thigh | ≥ 2.1962 ratio | 286 | 229 | 282 | 3,746 | 0.7385 | 0.7385 | 0.0000 (CI unavailable) |

</details>

<details>
<summary>Men · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Waist | ≤ 77.2 cm | 223 | 4 | 42 | 203 | 0.8853 | 0.8853 | 0.0000 (CI unavailable) |
| Waist | ≥ 125.9 cm | 388 | 12 | 167 | 719 | 0.6298 | 0.6298 | 0.0000 (CI unavailable) |
| Peak flow | ≤ 348.6 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 747.48 L/min | 0 | 0 | 0 | 0 | — | — | — |
| RDW | ≤ 11.7 % | 2 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 14.3 % | 894 | 82 | 363 | 2,474 | 0.8135 | 0.8135 | 0.0000 (CI unavailable) |
| Urine ACR | ≤ 1.7647 mg/g | 28 | 1 | 7 | 58 | 0.6796 | 0.6796 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 51.601 mg/g | 403 | 50 | 241 | 1,754 | 0.8259 | 0.8259 | 0.0000 (CI unavailable) |
| Serum albumin | ≤ 3.8 g/dL | 464 | 47 | 182 | 1,673 | 0.8437 | 0.8437 | 0.0000 (CI unavailable) |
| Serum albumin | ≥ 4.9 g/dL | 199 | 3 | 43 | 141 | 0.7667 | 0.7667 | 0.0000 (CI unavailable) |
| Waist / thigh | ≤ 1.5462 ratio | 0 | 0 | 0 | 0 | — | — | — |
| Waist / thigh | ≥ 2.1962 ratio | 0 | 0 | 0 | 0 | — | — | — |

</details>

<details>
<summary>Women · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Waist | ≤ 70.4 cm | 291 | 27 | 188 | 1,158 | 0.6620 | 0.6336 | −0.0284  (−0.0705, +0.0137) |
| Waist | ≥ 122.9 cm | 452 | 93 | 258 | 2,406 | 0.6708 | 0.6755 | +0.0047  (−0.0045, +0.0139) |
| Peak flow | ≤ 239.88 L/min | 286 | 193 | 255 | 4,445 | 0.7282 | 0.7297 | +0.0015  (−0.0064, +0.0093) |
| Peak flow | ≥ 538.08 L/min | 150 | 3 | 71 | 381 | 0.6859 | 0.6679 | −0.0180  (−0.0782, +0.0421) |
| Fasting glucose | ≤ 80 mg/dL | 194 | 16 | 70 | 268 | 0.5832 | 0.5807 | −0.0025  (−0.0105, +0.0055) |
| Fasting glucose | ≥ 130 mg/dL | 247 | 85 | 133 | 763 | 0.6881 | 0.6805 | −0.0076  (−0.0225, +0.0072) |
| RDW | ≤ 11.6 % | 361 | 25 | 147 | 565 | 0.5764 | 0.5846 | +0.0083  (−0.0058, +0.0223) |
| RDW | ≥ 15.1 % | 540 | 134 | 313 | 3,248 | 0.7603 | 0.7581 | −0.0022  (−0.0070, +0.0027) |
| Urine ACR | ≤ 2.3481 mg/g | 427 | 76 | 348 | 3,208 | 0.6031 | 0.5930 | −0.0101  (−0.0306, +0.0104) |
| Urine ACR | ≥ 55.942 mg/g | 527 | 226 | 390 | 4,274 | 0.7673 | 0.7675 | +0.0003  (−0.0020, +0.0026) |
| Serum albumin | ≤ 3.6 g/dL | 722 | 159 | 421 | 4,240 | 0.7089 | 0.6984 | −0.0105  (−0.0207, −0.0003) |
| Serum albumin | ≥ 4.7 g/dL | 432 | 61 | 229 | 1,566 | 0.6151 | 0.6137 | −0.0014  (−0.0306, +0.0278) |
| Mid-expiratory flow | ≤ 0.864 L/s | 218 | 148 | 183 | 3,421 | 0.7542 | 0.7560 | +0.0018  (−0.0050, +0.0086) |
| Mid-expiratory flow | ≥ 4.566 L/s | 174 | 12 | 122 | 882 | 0.5055 | 0.5109 | +0.0054  (−0.0216, +0.0325) |
| Waist / thigh | ≤ 1.4442 ratio | 215 | 13 | 150 | 894 | 0.5955 | 0.5844 | −0.0111  (−0.0408, +0.0187) |
| Waist / thigh | ≥ 2.134 ratio | 341 | 194 | 295 | 4,111 | 0.6764 | 0.6753 | −0.0010  (−0.0065, +0.0044) |

</details>

<details>
<summary>Women · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Waist | ≤ 70.4 cm | 110 | 1 | 17 | 45 | 0.8145 | 0.8145 | 0.0000 (CI unavailable) |
| Waist | ≥ 122.9 cm | 451 | 8 | 129 | 454 | 0.7839 | 0.7800 | −0.0039  (−0.0114, +0.0037) |
| Peak flow | ≤ 239.88 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 538.08 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Fasting glucose | ≤ 80 mg/dL | 40 | 1 | 6 | 16 | 0.9210 | 0.9210 | 0.0000 (CI unavailable) |
| Fasting glucose | ≥ 130 mg/dL | 255 | 6 | 68 | 161 | 0.8485 | 0.8524 | +0.0039  (−0.0079, +0.0157) |
| RDW | ≤ 11.6 % | 3 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 15.1 % | 754 | 28 | 190 | 996 | 0.8203 | 0.8240 | +0.0036  (−0.0107, +0.0180) |
| Urine ACR | ≤ 2.3481 mg/g | 35 | 0 | 4 | 4 | 0.4714 | 0.6528 | +0.1814  (−0.5829, +0.9457) |
| Urine ACR | ≥ 55.942 mg/g | 345 | 18 | 139 | 647 | 0.8515 | 0.8521 | +0.0007  (−0.0037, +0.0051) |
| Serum albumin | ≤ 3.6 g/dL | 476 | 15 | 82 | 595 | 0.8383 | 0.8370 | −0.0013  (−0.0145, +0.0118) |
| Serum albumin | ≥ 4.7 g/dL | 255 | 3 | 60 | 221 | 0.7840 | 0.7768 | −0.0072  (−0.1153, +0.1009) |
| Mid-expiratory flow | ≤ 0.864 L/s | 0 | 0 | 0 | 0 | — | — | — |
| Mid-expiratory flow | ≥ 4.566 L/s | 0 | 0 | 0 | 0 | — | — | — |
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
| Strong | Women | 40 → 40 | 26 → 27 | 5 → 14 | 0.844 → 0.845 |
| Modest | Men | 40 → 40 | 15 → 20 | 5 → 8 | 0.625 → 0.625 |
| Modest | Women | 40 → 40 | 31 → 31 | 18 → 20 | 0.626 → 0.626 |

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
| Strong | Women | 0.191 | 0.183 | 0.061 |
| Modest | Men | 0.072 | 0.072 | 0.074 |
| Modest | Women | 0.050 | 0.049 | 0.065 |

With the strong signal, removing the curvature penalty gave **smaller endpoint differences** despite the many false turns. The ordering with the modest signal depended on the settings. This check can miss bends between the two endpoints.

### Offset U

Here q(y) = 0.6(y + 0.7)² on both sides. This was the first experiment. The minimum is off-center, but the rises are symmetric. We added the J experiment after recognizing that difference. Neither experiment affected the fitted equations.

| Signal | Settings | U recovered | Offset U recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 40 → 40 | 0 → 4 | 0.833 → 0.842 |
| Strong | Women | 40 → 40 | 40 → 40 | 5 → 6 | 0.841 → 0.842 |
| Modest | Men | 40 → 40 | 37 → 37 | 10 → 17 | 0.629 → 0.629 |
| Modest | Women | 40 → 40 | 39 → 39 | 25 → 27 | 0.630 → 0.629 |

These [simulations](../results/known-shapes.json) with three independent, fully observed variables cannot establish whether any particular survey curve turns.

[Return to the equations](../README.md)
