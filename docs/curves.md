# What do the curves say?

9 of 19 fitted terms change direction within the measured range. A turning point in one term need not be the lowest point in the score. It can also move when we repeat the fit.

## Two ways an isolated curve can mislead

**Women’s waist.** For a waist of 70 versus 85 cm, the waist term falls from +0.0316 to −0.0095. The sum of all 5 affected terms rises from −0.1753 to −0.0149. Height and weight stay at 163 cm and 62 kg. The [other terms](women.md) are waist divided by height, A Body Shape Index, conicity index and waist divided by the square root of weight.

**Red cell distribution width.** Red cell distribution width reaches a fitted minimum at 12.02% in women. A turn appeared in all five refits in women and none in men. Those refits share most of their participants. See the [women’s terms](women.md).

## What changed when we allowed more bending?

We gave the three comparisons equal weight and took the smoothest setting within one standard error of the best. One term in men and five in women changed. Compared with a common penalty, the change in internal test C was −0.0012  (−0.0054, +0.0030) in men and −0.0017  (−0.0036, +0.0002) in women (95% CIs). The [previous release](screen-history.md) used different inputs. We keep that comparison separate.

| Sex | Check | People | Deaths | Pairs | Shared C | Revised C | Paired change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|
| Men | Internal | 11,556 | 3,203 | 61,045 | 0.6425 | 0.6412 | −0.0012  (−0.0054, +0.0030) |
| Men | Internal, any outer value | 11,556 | 3,203 | 24,597 | 0.6918 | 0.6899 | −0.0019  (−0.0070, +0.0032) |
| Men | Internal, all inputs measured | 3,474 | 903 | 16,062 | 0.6800 | 0.6766 | −0.0034  (−0.0147, +0.0079) |
| Men | Internal, measured with outer value | 3,474 | 903 | 11,380 | 0.6855 | 0.6825 | −0.0029  (−0.0121, +0.0062) |
| Men | Later | 4,794 | 162 | 5,421 | 0.7031 | 0.7038 | +0.0007  (−0.0034, +0.0049) |
| Men | Later, any outer value | 4,794 | 162 | 4,128 | 0.7624 | 0.7624 | 0.0000  (−0.0001, +0.0002) |
| Men | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Men | Later, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Internal | 13,454 | 2,609 | 59,349 | 0.6083 | 0.6066 | −0.0017  (−0.0036, +0.0002) |
| Women | Internal, any outer value | 13,454 | 2,609 | 36,547 | 0.6486 | 0.6467 | −0.0019  (−0.0044, +0.0006) |
| Women | Internal, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Internal, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Later | 5,158 | 81 | 2,820 | 0.7309 | 0.7305 | −0.0004  (−0.0042, +0.0034) |
| Women | Later, any outer value | 5,158 | 81 | 2,365 | 0.7455 | 0.7454 | −0.0001  (−0.0044, +0.0041) |
| Women | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Later, measured with outer value | 0 | 0 | 0 | — | — | — |

The settings tables count how many of five development refits show any turn. A high count does not establish the location or importance of a minimum. The refits use overlapping data.

## How the choices were made

A smaller penalty allows more bending. We tried the shared penalty and four successive tenfold reductions. Each row compares models where only that term's penalty changes. We averaged concordance over three regions with equal weight, using only development folds and measured values for the term. The last column describes the joint fit. See [the selection rule](risk-curves.md) and [panel sizes](panel.md).

### Men

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FEV1 | 50 | 3,763 | 14,138 | 481 | 0.7186 | 0.7186 | 0/5 | Flat at high end |
| Peak flow | 0.05 | 3,588 | 14,902 | 766 | 0.7180 | 0.7264 | 1/5 | Flat at high end |
| RDW | 50 | 814 | 19,562 | 5,771 | 0.7041 | 0.7041 | 0/5 | Flat at low end |
| Urine ACR | 50 | 3,624 | 17,763 | 5,302 | 0.7038 | 0.7038 | 0/5 | Flat at low end |
| Serum albumin | 50 | 11,799 | 34,008 | 3,070 | 0.6431 | 0.6431 | 1/5 | Flat at high end |

[All grid and fold results](../results/curvature-men.json) · [Shared smoothing](../results/formula-shared-men.json) · [Tuned equation](men.md) · [Holdout audit](../results/audit-men.json)

### Women

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Systolic pressure | 0.1 | 1,972 | 29,119 | 8,680 | 0.6586 | 0.6586 | 5/5 | min at 122.19 mmHg |
| Waist | 0.01 | 1,499 | 23,181 | 2,772 | 0.6684 | 0.6719 | 5/5 | min at 83.33 cm |
| Waist / height | 0.01 | 1,358 | 22,548 | 3,311 | 0.6714 | 0.6720 | 5/5 | min at 0.56 ratio |
| FEV1 | 0.1 | 3,666 | 14,088 | 392 | 0.6768 | 0.6768 | 1/5 | Flat at high end |
| Peak flow | 0.1 | 3,502 | 15,121 | 515 | 0.6688 | 0.6688 | 3/5 | min at 485.72 L/min |
| RDW | 0.1 | 665 | 20,891 | 3,410 | 0.6734 | 0.6734 | 5/5 | min at 12.02 % |
| Urine ACR | 0.1 | 3,823 | 16,505 | 4,664 | 0.6955 | 0.6955 | 4/5 | min at 3.72 mg/g |
| Serum albumin | 0.1 | 6,135 | 37,397 | 5,239 | 0.6577 | 0.6577 | 2/5 | Flat at high end |
| ESR | 0.01 | 1,219 | 10,783 | 3,054 | 0.6335 | 0.6343 | 5/5 | min at 12.42 mm/h |
| Serum glucose | 0.1 | 1,382 | 18,651 | 5,156 | 0.6914 | 0.6914 | 5/5 | min at 84.86 mg/dL |
| CRP | 0.01 | 332 | 22,503 | 3,484 | 0.7072 | 0.7119 | 5/5 | min at 2.19 mg/L |
| Body shape index | 0.1 | 1,703 | 20,354 | 4,094 | 0.6647 | 0.6647 | 1/5 | Flat at low end |
| Conicity index | 0.1 | 1,334 | 21,452 | 3,560 | 0.6723 | 0.6723 | 0/5 | Flat at both ends |
| Weight-adjusted waist | 0.01 | 1,160 | 20,953 | 4,199 | 0.6843 | 0.6854 | 3/5 | Flat at both ends |

[All grid and fold results](../results/curvature-women.json) · [Shared smoothing](../results/formula-shared-women.json) · [Tuned equation](women.md) · [Holdout audit](../results/audit-women.json)

## Measured outer values against the middle

For each term, compare a person at or beyond the stated knot with someone strictly between that term’s two outer knots. Both must have that term measured. The other tests can include estimates. Each C scores the whole equation. The counts give people and deaths in the outer band, then those with at least one valid comparison. The same participant can enter many pairs. Cutoffs are rounded for display.

The survey-based paired intervals are pointwise. There is no multiplicity correction or adjustment for fit selection. A dash means there were no comparable pairs. We omit intervals when sampling variation cannot be estimated. A difference of zero can occur when no pair changed rank. The audit files also report the fraction of pairs in which the outer participant died first.

<details>
<summary>Men · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| FEV1 | ≤ 2.234 L | 286 | 179 | 235 | 3,167 | 0.7533 | 0.7517 | −0.0015  (−0.0045, +0.0015) |
| FEV1 | ≥ 5.103 L | 123 | 5 | 85 | 609 | 0.5591 | 0.5529 | −0.0061  (−0.0329, +0.0207) |
| Peak flow | ≤ 310 L/min | 247 | 181 | 229 | 3,381 | 0.7391 | 0.7393 | +0.0002  (−0.0081, +0.0085) |
| Peak flow | ≥ 744.18 L/min | 159 | 13 | 94 | 823 | 0.5951 | 0.5969 | +0.0017  (−0.0243, +0.0277) |
| RDW | ≤ 11.7 % | 359 | 34 | 167 | 840 | 0.6683 | 0.6658 | −0.0025  (−0.0123, +0.0073) |
| RDW | ≥ 14.3 % | 618 | 295 | 450 | 5,762 | 0.7325 | 0.7314 | −0.0010  (−0.0045, +0.0024) |
| Urine ACR | ≤ 1.7647 mg/g | 433 | 96 | 375 | 4,040 | 0.6345 | 0.6187 | −0.0158  (−0.0338, +0.0022) |
| Urine ACR | ≥ 51.601 mg/g | 535 | 293 | 436 | 5,088 | 0.7612 | 0.7604 | −0.0008  (−0.0042, +0.0026) |
| Serum albumin | ≤ 3.9 g/dL | 979 | 526 | 829 | 11,635 | 0.7473 | 0.7461 | −0.0012  (−0.0067, +0.0043) |
| Serum albumin | ≥ 5 g/dL | 501 | 68 | 299 | 2,818 | 0.6685 | 0.6734 | +0.0049  (−0.0070, +0.0167) |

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
| RDW | ≥ 14.3 % | 894 | 82 | 363 | 2,474 | 0.8120 | 0.8117 | −0.0003  (−0.0009, +0.0004) |
| Urine ACR | ≤ 1.7647 mg/g | 28 | 1 | 7 | 58 | 0.6107 | 0.6107 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 51.601 mg/g | 403 | 50 | 241 | 1,754 | 0.8219 | 0.8220 | +0.0001  (−0.0002, +0.0005) |
| Serum albumin | ≤ 3.9 g/dL | 730 | 57 | 230 | 1,901 | 0.8017 | 0.8018 | +0.0001  (−0.0002, +0.0005) |
| Serum albumin | ≥ 5 g/dL | 93 | 2 | 20 | 65 | 0.7339 | 0.7339 | 0.0000 (CI unavailable) |

</details>

<details>
<summary>Women · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 96.667 mmHg | 529 | 53 | 289 | 2,224 | 0.6286 | 0.6177 | −0.0109  (−0.0305, +0.0087) |
| Systolic pressure | ≥ 164 mmHg | 716 | 307 | 644 | 7,582 | 0.6361 | 0.6342 | −0.0019  (−0.0057, +0.0019) |
| Waist | ≤ 70.5 cm | 350 | 36 | 224 | 1,347 | 0.6461 | 0.6396 | −0.0065  (−0.0373, +0.0243) |
| Waist | ≥ 122.3 cm | 491 | 107 | 287 | 2,783 | 0.6747 | 0.6744 | −0.0003  (−0.0043, +0.0036) |
| Waist / height | ≤ 0.43448 ratio | 310 | 22 | 189 | 1,177 | 0.7067 | 0.6887 | −0.0179  (−0.0501, +0.0143) |
| Waist / height | ≥ 0.75959 ratio | 540 | 119 | 338 | 3,110 | 0.7038 | 0.7038 | 0.0000  (−0.0038, +0.0038) |
| FEV1 | ≤ 1.593 L | 289 | 198 | 247 | 4,058 | 0.7542 | 0.7531 | −0.0012  (−0.0037, +0.0013) |
| FEV1 | ≥ 3.738 L | 144 | 3 | 68 | 438 | 0.5541 | 0.5536 | −0.0005  (−0.0053, +0.0044) |
| Peak flow | ≤ 218.7 L/min | 280 | 188 | 262 | 3,946 | 0.7260 | 0.7246 | −0.0014  (−0.0041, +0.0013) |
| Peak flow | ≥ 536.4 L/min | 157 | 3 | 75 | 400 | 0.6517 | 0.6516 | −0.0001  (−0.0004, +0.0002) |
| RDW | ≤ 11.6 % | 361 | 25 | 147 | 565 | 0.5450 | 0.5439 | −0.0011  (−0.0043, +0.0021) |
| RDW | ≥ 15.1 % | 540 | 134 | 313 | 3,248 | 0.7442 | 0.7391 | −0.0051  (−0.0133, +0.0031) |
| Urine ACR | ≤ 2.3481 mg/g | 427 | 76 | 348 | 3,208 | 0.5781 | 0.5724 | −0.0057  (−0.0174, +0.0061) |
| Urine ACR | ≥ 55.942 mg/g | 527 | 226 | 390 | 4,274 | 0.7784 | 0.7796 | +0.0012  (−0.0027, +0.0052) |
| Serum albumin | ≤ 3.6 g/dL | 770 | 178 | 474 | 5,165 | 0.6862 | 0.6868 | +0.0006  (−0.0027, +0.0039) |
| Serum albumin | ≥ 4.8 g/dL | 744 | 105 | 531 | 5,103 | 0.6003 | 0.5981 | −0.0022  (−0.0080, +0.0035) |
| ESR | ≤ 4 mm/h | 109 | 23 | 100 | 1,059 | 0.4846 | 0.4838 | −0.0008  (−0.0040, +0.0024) |
| ESR | ≥ 40 mm/h | 113 | 63 | 103 | 2,418 | 0.6635 | 0.6644 | +0.0009  (−0.0020, +0.0037) |
| Serum glucose | ≤ 74 mg/dL | 456 | 50 | 196 | 1,465 | 0.7061 | 0.7025 | −0.0035  (−0.0199, +0.0128) |
| Serum glucose | ≥ 137 mg/dL | 543 | 216 | 392 | 4,201 | 0.7291 | 0.7297 | +0.0006  (−0.0010, +0.0021) |
| CRP | ≤ 0.3 mg/L | 332 | 27 | 116 | 380 | 0.6675 | 0.6814 | +0.0139  (−0.0190, +0.0468) |
| CRP | ≥ 16.6 mg/L | 412 | 127 | 282 | 3,050 | 0.7653 | 0.7659 | +0.0006  (−0.0018, +0.0031) |
| Body shape index | ≤ 0.071557 m¹¹ᐟ⁶/kg²ᐟ³ | 389 | 32 | 237 | 1,452 | 0.6801 | 0.6762 | −0.0039  (−0.0092, +0.0015) |
| Body shape index | ≥ 0.089171 m¹¹ᐟ⁶/kg²ᐟ³ | 559 | 216 | 436 | 4,119 | 0.6834 | 0.6846 | +0.0013  (−0.0039, +0.0064) |
| Conicity index | ≤ 1.1178 ratio | 307 | 23 | 202 | 1,160 | 0.6093 | 0.5922 | −0.0170  (−0.0457, +0.0116) |
| Conicity index | ≥ 1.4399 ratio | 557 | 185 | 412 | 3,929 | 0.6889 | 0.6930 | +0.0041  (−0.0027, +0.0108) |
| Weight-adjusted waist | ≤ 9.5282 cm/√kg | 296 | 17 | 195 | 1,050 | 0.5916 | 0.5781 | −0.0135  (−0.0403, +0.0133) |
| Weight-adjusted waist | ≥ 12.496 cm/√kg | 600 | 197 | 466 | 4,110 | 0.7028 | 0.7016 | −0.0012  (−0.0065, +0.0041) |

</details>

<details>
<summary>Women · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 96.667 mmHg | 173 | 2 | 23 | 78 | 0.5840 | 0.5840 | 0.0000 (CI unavailable) |
| Systolic pressure | ≥ 164 mmHg | 193 | 11 | 96 | 517 | 0.8155 | 0.8157 | +0.0002  (−0.0004, +0.0009) |
| Waist | ≤ 70.5 cm | 117 | 1 | 12 | 40 | 0.9039 | 0.9039 | 0.0000 (CI unavailable) |
| Waist | ≥ 122.3 cm | 482 | 10 | 137 | 558 | 0.8419 | 0.8419 | 0.0000 (CI unavailable) |
| Waist / height | ≤ 0.43448 ratio | 97 | 1 | 10 | 39 | 0.9613 | 0.9613 | 0.0000 (CI unavailable) |
| Waist / height | ≥ 0.75959 ratio | 513 | 8 | 162 | 493 | 0.7611 | 0.7613 | +0.0002  (−0.0004, +0.0008) |
| FEV1 | ≤ 1.593 L | 0 | 0 | 0 | 0 | — | — | — |
| FEV1 | ≥ 3.738 L | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≤ 218.7 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 536.4 L/min | 0 | 0 | 0 | 0 | — | — | — |
| RDW | ≤ 11.6 % | 3 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 15.1 % | 754 | 28 | 190 | 996 | 0.8154 | 0.8137 | −0.0017  (−0.0059, +0.0025) |
| Urine ACR | ≤ 2.3481 mg/g | 35 | 0 | 4 | 4 | 0.4714 | 0.4714 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 55.942 mg/g | 345 | 18 | 139 | 647 | 0.8633 | 0.8617 | −0.0015  (−0.0042, +0.0012) |
| Serum albumin | ≤ 3.6 g/dL | 476 | 15 | 87 | 616 | 0.8345 | 0.8351 | +0.0006  (+0.0002, +0.0010) |
| Serum albumin | ≥ 4.8 g/dL | 118 | 1 | 33 | 87 | 0.7125 | 0.7318 | +0.0193  (−0.0287, +0.0673) |
| ESR | ≤ 4 mm/h | 0 | 0 | 0 | 0 | — | — | — |
| ESR | ≥ 40 mm/h | 0 | 0 | 0 | 0 | — | — | — |
| Serum glucose | ≤ 74 mg/dL | 156 | 3 | 38 | 121 | 0.8455 | 0.8486 | +0.0031  (+0.0005, +0.0057) |
| Serum glucose | ≥ 137 mg/dL | 376 | 15 | 151 | 601 | 0.7673 | 0.7682 | +0.0010  (−0.0186, +0.0205) |
| CRP | ≤ 0.3 mg/L | 275 | 5 | 40 | 244 | 0.5993 | 0.5985 | −0.0009  (−0.0034, +0.0017) |
| CRP | ≥ 16.6 mg/L | 235 | 9 | 63 | 370 | 0.9210 | 0.9210 | 0.0000 (CI unavailable) |
| Body shape index | ≤ 0.071557 m¹¹ᐟ⁶/kg²ᐟ³ | 104 | 1 | 11 | 17 | 0.8674 | 0.8674 | 0.0000 (CI unavailable) |
| Body shape index | ≥ 0.089171 m¹¹ᐟ⁶/kg²ᐟ³ | 265 | 13 | 122 | 512 | 0.7438 | 0.7389 | −0.0048  (−0.0173, +0.0076) |
| Conicity index | ≤ 1.1178 ratio | 69 | 0 | 8 | 9 | 1.0000 | 1.0000 | 0.0000 (CI unavailable) |
| Conicity index | ≥ 1.4399 ratio | 419 | 12 | 158 | 568 | 0.7741 | 0.7707 | −0.0034  (−0.0125, +0.0056) |
| Weight-adjusted waist | ≤ 9.5282 cm/√kg | 65 | 0 | 9 | 9 | 0.9774 | 0.9774 | 0.0000 (CI unavailable) |
| Weight-adjusted waist | ≥ 12.496 cm/√kg | 418 | 14 | 169 | 601 | 0.8075 | 0.8060 | −0.0015  (−0.0063, +0.0033) |

</details>

## Can this procedure detect a known shape?

These are [separate simulations](../lwc/known_shapes.py). We ran 40 independent repeats for each shape and signal strength, with 8,000 synthetic training records and 4,000 new test records each. We applied the two penalty settings to the same synthetic records. The labels identify settings only. They do not describe sex differences in biology.

We generated independent standard normal inputs x, y and z. The time to an event was exponential with rate exp(h) / 200 and administrative censoring at 50. Ages 20–79 and five waves were drawn uniformly. Inputs were complete. For the strong case h = 0.75x² + q(y) + 1.3 max(0.3 − z, 0) − 2. For the modest case we divided h by four.

The first test follows a centered U. The second follows one of the two curves below. Recovery counts runs that ranked the true bottom below both points one population standard deviation away. For the true plateau we count any spurious turn, however small. The final column gives mean C on new synthetic records. Each arrow shows shared → revised.

### Asymmetric J

Here q(y) = 0.15(y + 0.7)² below −0.7 and 0.6(y + 0.7)² above it. At equal distances from the minimum the right side rises four times as far as the left.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 0 → 26 | 0 → 3 | 0.837 → 0.844 |
| Strong | Women | 40 → 40 | 40 → 40 | 38 → 37 | 0.846 → 0.846 |
| Modest | Men | 40 → 40 | 13 → 19 | 4 → 6 | 0.625 → 0.625 |
| Modest | Women | 40 → 40 | 37 → 37 | 29 → 29 | 0.626 → 0.625 |

### What if we let all the curves bend freely?

We then refitted the same synthetic samples with all curvature penalties set to zero. We kept the penalties on effect size, the spline knots and the endpoint constraints. With the curvature penalty removed, both settings recovered 40 of 40 strong J curves and produced a false turn on 36 of 40 true plateaus.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 | 40 | 36 | 0.846 |
| Strong | Women | 40 | 40 | 36 | 0.846 |
| Modest | Men | 39 | 35 | 28 | 0.625 |
| Modest | Women | 40 | 36 | 28 | 0.625 |

### How close was the plateau to flat?

A tiny reversal counts as a turn. A smooth decline can miss the plateau entirely without turning. To check the size of the error, compare the fitted contribution at the start of the true plateau (z = 0.3) and well inside it (z = 2). The true difference is zero. These are median absolute differences in score units in the same J simulations.

| Signal | Settings | Shared | Revised | No curvature penalty |
|---|---|---:|---:|---:|
| Strong | Men | 0.256 | 0.293 | 0.083 |
| Strong | Women | 0.045 | 0.049 | 0.061 |
| Modest | Men | 0.075 | 0.075 | 0.076 |
| Modest | Women | 0.061 | 0.063 | 0.065 |

With a strong signal, removing the curvature penalty made the fitted plateau closer to flat for the men's settings and less flat for the women's. The two endpoints can miss bends in between.

### Offset U

Here q(y) = 0.6(y + 0.7)² on both sides. This was the first experiment. The minimum is off-center, but the rises are symmetric. We added the J experiment after recognizing that difference. Neither experiment affected the fitted equations.

| Signal | Settings | U recovered | Offset U recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 40 → 40 | 0 → 4 | 0.833 → 0.842 |
| Strong | Women | 40 → 40 | 40 → 40 | 34 → 34 | 0.843 → 0.843 |
| Modest | Men | 40 → 40 | 37 → 37 | 9 → 14 | 0.629 → 0.629 |
| Modest | Women | 40 → 40 | 40 → 40 | 33 → 33 | 0.629 → 0.629 |

These [simulations](../results/known-shapes.json) with three independent, fully observed variables cannot establish whether any particular survey curve turns.

[Return to the equations](../README.md)
