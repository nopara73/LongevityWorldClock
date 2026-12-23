# What do the curves say?

23 of 37 fitted terms change direction within the measured range. A turning point in one term need not be the lowest point in the score. It can also move when we repeat the fit.

## Two ways an isolated curve can mislead

**Waist in the women’s equation.** One tape reading enters the score five times. In the women’s example, changing waist from 78 to 88 cm moves the waist term from −0.0311 to −0.0101. All five waist terms together go from −0.3073 to +0.0164. The total score changes by +0.3237. See the [equation and worked calculations](women.md).

**Red cell distribution width.** The fitted term turned in 1 of five refits in men and 5 of five in women. The refits share most of their participants. Even a recurring bend cannot establish a clinical target.

## What changed when we allowed more bending?

We gave the three comparisons equal weight and took the smoothest setting within one standard error of the best. We changed the penalty on 1 terms in men and 3 in women. Compared with a common penalty, the change in internal test C was −0.0021  (−0.0056, +0.0014) in men and −0.0005  (−0.0022, +0.0012) in women (95% CIs).

| Sex | Check | People | Deaths | Pairs | Shared C | Separate penalties · C | Paired change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|
| Men | Internal | 13,449 | 3,612 | 63,619 | 0.6460 | 0.6438 | −0.0021  (−0.0056, +0.0014) |
| Men | Internal, any outer value | 13,449 | 3,612 | 45,080 | 0.6787 | 0.6763 | −0.0025  (−0.0074, +0.0025) |
| Men | Internal, all inputs measured | 2,418 | 453 | 3,978 | 0.7082 | 0.7064 | −0.0017  (−0.0125, +0.0090) |
| Men | Internal, measured with outer value | 2,418 | 453 | 3,727 | 0.7270 | 0.7254 | −0.0016  (−0.0138, +0.0106) |
| Men | Later | 4,798 | 162 | 5,421 | 0.7082 | 0.7064 | −0.0017  (−0.0082, +0.0047) |
| Men | Later, any outer value | 4,798 | 162 | 5,171 | 0.7135 | 0.7127 | −0.0008  (−0.0073, +0.0057) |
| Men | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Men | Later, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Internal | 14,013 | 2,701 | 60,264 | 0.6128 | 0.6123 | −0.0005  (−0.0022, +0.0012) |
| Women | Internal, any outer value | 14,013 | 2,701 | 46,610 | 0.6411 | 0.6408 | −0.0003  (−0.0020, +0.0014) |
| Women | Internal, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Internal, measured with outer value | 0 | 0 | 0 | — | — | — |
| Women | Later | 5,158 | 81 | 2,820 | 0.7451 | 0.7433 | −0.0018  (−0.0097, +0.0061) |
| Women | Later, any outer value | 5,158 | 81 | 2,619 | 0.7473 | 0.7454 | −0.0019  (−0.0103, +0.0065) |
| Women | Later, all inputs measured | 0 | 0 | 0 | — | — | — |
| Women | Later, measured with outer value | 0 | 0 | 0 | — | — | — |

The settings tables count how many of five development refits show any turn. A high count does not establish the location or importance of a minimum. The refits use overlapping data.

## How the choices were made

A smaller penalty allows more bending. We tried the shared penalty and four successive tenfold reductions. Each row compares models where only that term's penalty changes. We averaged concordance over three regions with equal weight, using only development folds and measured values for the term. The last column describes the joint fit. See [the selection rule](risk-curves.md) and [panel sizes](panel.md).

### Men

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Resting pulse | 10 | 2,589 | 30,088 | 6,039 | 0.6967 | 0.6967 | 1/5 | Flat at low end |
| Waist | 10 | 2,243 | 23,708 | 2,342 | 0.7122 | 0.7122 | 5/5 | min at 95.07 cm |
| BMI | 10 | 7,813 | 51,735 | 3,546 | 0.6820 | 0.6820 | 5/5 | min at 27.08 kg/m² |
| Upper arm circumference | 10 | 10,367 | 48,028 | 2,930 | 0.6877 | 0.6877 | 5/5 | min at 35.08 cm |
| Waist / height | 10 | 2,014 | 23,245 | 2,774 | 0.7292 | 0.7292 | 5/5 | min at 0.51 ratio |
| FEV1 | 10 | 3,763 | 14,152 | 481 | 0.6979 | 0.6979 | 0/5 | Flat at high end |
| Peak flow | 10 | 3,588 | 14,916 | 766 | 0.7257 | 0.7257 | 0/5 | Flat at high end |
| Hematocrit | 10 | 8,509 | 42,162 | 6,007 | 0.6761 | 0.6761 | 5/5 | min at 43.69 % |
| RDW | 10 | 815 | 19,589 | 5,766 | 0.6900 | 0.6900 | 1/5 | Flat at low end |
| Urine ACR | 10 | 3,628 | 17,773 | 5,307 | 0.7111 | 0.7111 | 0/5 | Flat at low end |
| Alkaline phosphatase | 0.1 | 1,016 | 18,467 | 5,826 | 0.7043 | 0.7067 | 5/5 | min at 55.28 U/L |
| Serum albumin | 10 | 11,879 | 34,218 | 3,073 | 0.6608 | 0.6608 | 1/5 | Flat at high end |
| GGT | 10 | 836 | 8,864 | 1,902 | 0.7334 | 0.7334 | 0/5 | Flat at low end |
| Body shape index | 10 | 1,666 | 20,771 | 4,438 | 0.6873 | 0.6873 | 2/5 | Flat at low end |
| Conicity index | 10 | 1,669 | 21,718 | 3,636 | 0.6886 | 0.6886 | 2/5 | Flat at low end |
| Weight-adjusted waist | 10 | 1,494 | 21,250 | 4,411 | 0.6946 | 0.6946 | 0/5 | Flat at low end |
| GNRI | 10 | 10,057 | 34,639 | 2,701 | 0.6634 | 0.6634 | 0/5 | Flat at high end |

[All grid and fold results](../results/curvature-men.json) · [Shared smoothing](../results/formula-shared-men.json) · [Tuned equation](men.md) · [Holdout audit](../results/audit-men.json)

### Women

| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Systolic pressure | 0.1 | 1,978 | 29,176 | 8,670 | 0.6690 | 0.6690 | 5/5 | min at 111.99 mmHg, max at 124.24 mmHg, min at 126.79 mmHg |
| Resting pulse | 0.001 | 2,651 | 27,404 | 4,660 | 0.6828 | 0.6830 | 4/5 | min at 63.05 beats/min, max at 78.87 beats/min, min at 82.95 beats/min |
| Waist | 0.1 | 1,500 | 23,191 | 2,772 | 0.6857 | 0.6857 | 5/5 | min at 78.35 cm |
| Upper arm circumference | 0.1 | 6,364 | 50,155 | 5,300 | 0.6676 | 0.6676 | 5/5 | min at 29.39 cm, max at 30.39 cm, min at 34.66 cm |
| Waist / height | 0.1 | 1,313 | 22,604 | 3,315 | 0.6861 | 0.6861 | 2/5 | Flat at low end |
| Peak flow | 0.1 | 3,504 | 15,124 | 517 | 0.6813 | 0.6813 | 5/5 | min at 478.28 L/min |
| HDL cholesterol | 0.1 | 4,520 | 25,599 | 2,703 | 0.6620 | 0.6620 | 5/5 | min at 61.96 mg/dL |
| Hemoglobin | 0.1 | 6,053 | 41,578 | 6,892 | 0.6710 | 0.6710 | 5/5 | min at 12.57 g/dL, max at 13.58 g/dL, min at 14.32 g/dL |
| RDW | 0.1 | 665 | 20,902 | 3,410 | 0.6861 | 0.6861 | 5/5 | min at 11.99 % |
| Serum albumin | 0.1 | 6,140 | 37,420 | 5,242 | 0.6584 | 0.6584 | 4/5 | min at 4.34 g/dL |
| GGT | 0.1 | 483 | 8,164 | 2,244 | 0.6881 | 0.6881 | 5/5 | min at 15.98 U/L |
| ESR | 0.1 | 1,219 | 10,783 | 3,054 | 0.6460 | 0.6460 | 5/5 | min at 12.42 mm/h |
| Uric acid | 0.1 | 2,464 | 20,459 | 4,751 | 0.6663 | 0.6663 | 5/5 | max at 4.60 mg/dL, min at 5.57 mg/dL |
| Serum glucose | 0.1 | 1,386 | 18,658 | 5,156 | 0.7023 | 0.7023 | 5/5 | min at 81.75 mg/dL, max at 91.36 mg/dL, min at 99.41 mg/dL |
| Lymphocytes | 0.1 | 2,196 | 19,320 | 3,499 | 0.6786 | 0.6786 | 5/5 | min at 1.88 10³/µL |
| CRP | 0.1 | 335 | 22,516 | 3,486 | 0.7185 | 0.7185 | 5/5 | min at 2.19 mg/L |
| Body shape index | 0.1 | 1,707 | 20,360 | 4,095 | 0.6764 | 0.6764 | 5/5 | min at 0.07 m¹¹ᐟ⁶/kg²ᐟ³, max at 0.08 m¹¹ᐟ⁶/kg²ᐟ³, min at 0.08 m¹¹ᐟ⁶/kg²ᐟ³ |
| Conicity index | 0.1 | 1,336 | 21,447 | 3,574 | 0.6701 | 0.6701 | 1/5 | Flat at both ends |
| Weight-adjusted waist | 0.01 | 1,158 | 20,966 | 4,199 | 0.6859 | 0.6864 | 3/5 | Flat at both ends |
| GNRI | 0.0001 | 6,910 | 35,208 | 4,252 | 0.6550 | 0.6557 | 5/5 | min at 100.05 points, max at 104.23 points |

[All grid and fold results](../results/curvature-women.json) · [Shared smoothing](../results/formula-shared-women.json) · [Tuned equation](women.md) · [Holdout audit](../results/audit-women.json)

## Measured outer values against the middle

For each term, compare a person at or beyond the stated knot with someone strictly between that term’s two outer knots. Both must have that term measured. The other tests can include estimates. Each C scores the whole equation. The counts give people and deaths in the outer band, then those with at least one valid comparison. The same participant can enter many pairs. Cutoffs are rounded for display.

The survey-based paired intervals are pointwise. There is no multiplicity correction or adjustment for fit selection. A dash means there were no comparable pairs. We omit intervals when sampling variation cannot be estimated. A difference of zero can occur when no pair changed rank. The audit files also report the fraction of pairs in which the outer participant died first.

<details>
<summary>Men · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Separate penalties · C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Resting pulse | ≤ 54 beats/min | 468 | 110 | 344 | 2,370 | 0.7240 | 0.7234 | −0.0006  (−0.0091, +0.0079) |
| Resting pulse | ≥ 96 beats/min | 445 | 164 | 352 | 5,263 | 0.6949 | 0.6917 | −0.0032  (−0.0115, +0.0052) |
| Waist | ≤ 76.7 cm | 442 | 72 | 259 | 2,128 | 0.6262 | 0.6228 | −0.0035  (−0.0125, +0.0056) |
| Waist | ≥ 125.1 cm | 382 | 100 | 238 | 1,954 | 0.7453 | 0.7458 | +0.0005  (−0.0016, +0.0026) |
| BMI | ≤ 20.117 kg/m² | 604 | 217 | 450 | 7,010 | 0.6464 | 0.6476 | +0.0012  (−0.0059, +0.0083) |
| BMI | ≥ 36.448 kg/m² | 609 | 144 | 368 | 3,436 | 0.7034 | 0.7155 | +0.0121  (−0.0061, +0.0302) |
| Upper arm circumference | ≤ 27.2 cm | 706 | 346 | 588 | 9,789 | 0.6820 | 0.6793 | −0.0026  (−0.0105, +0.0052) |
| Upper arm circumference | ≥ 40.4 cm | 502 | 89 | 294 | 2,714 | 0.6301 | 0.6421 | +0.0120  (−0.0110, +0.0351) |
| Waist / height | ≤ 0.4403 ratio | 412 | 61 | 242 | 1,952 | 0.6338 | 0.6369 | +0.0031  (−0.0168, +0.0230) |
| Waist / height | ≥ 0.70992 ratio | 441 | 127 | 288 | 2,482 | 0.7212 | 0.7242 | +0.0030  (−0.0026, +0.0086) |
| FEV1 | ≤ 2.234 L | 286 | 179 | 235 | 3,167 | 0.7377 | 0.7392 | +0.0014  (−0.0025, +0.0054) |
| FEV1 | ≥ 5.103 L | 123 | 5 | 85 | 609 | 0.7011 | 0.7066 | +0.0055  (−0.0424, +0.0533) |
| Peak flow | ≤ 310 L/min | 247 | 181 | 229 | 3,381 | 0.7290 | 0.7310 | +0.0020  (−0.0021, +0.0061) |
| Peak flow | ≥ 744.18 L/min | 159 | 13 | 94 | 823 | 0.7625 | 0.7548 | −0.0077  (−0.0421, +0.0267) |
| Hematocrit | ≤ 39.2 % | 706 | 347 | 566 | 7,792 | 0.7029 | 0.7030 | +0.0001  (−0.0038, +0.0040) |
| Hematocrit | ≥ 49.95 % | 552 | 193 | 421 | 6,299 | 0.7056 | 0.7054 | −0.0002  (−0.0013, +0.0009) |
| RDW | ≤ 11.7 % | 360 | 35 | 168 | 850 | 0.7363 | 0.7335 | −0.0028  (−0.0244, +0.0187) |
| RDW | ≥ 14.3 % | 623 | 299 | 450 | 5,762 | 0.7392 | 0.7391 | 0.0000  (−0.0058, +0.0057) |
| Urine ACR | ≤ 1.7647 mg/g | 434 | 97 | 376 | 4,052 | 0.6404 | 0.6158 | −0.0246  (−0.0488, −0.0003) |
| Urine ACR | ≥ 51.601 mg/g | 535 | 293 | 436 | 5,088 | 0.7774 | 0.7760 | −0.0014  (−0.0126, +0.0098) |
| Alkaline phosphatase | ≤ 43 U/L | 321 | 47 | 175 | 731 | 0.6574 | 0.7000 | +0.0425  (−0.0234, +0.1085) |
| Alkaline phosphatase | ≥ 113 U/L | 508 | 237 | 445 | 5,845 | 0.6937 | 0.6719 | −0.0218  (−0.0465, +0.0029) |
| Serum albumin | ≤ 3.9 g/dL | 1,044 | 548 | 855 | 11,712 | 0.7382 | 0.7356 | −0.0026  (−0.0098, +0.0046) |
| Serum albumin | ≥ 5 g/dL | 508 | 70 | 305 | 2,835 | 0.6522 | 0.6413 | −0.0110  (−0.0441, +0.0222) |
| GGT | ≤ 11 U/L | 309 | 56 | 167 | 737 | 0.6273 | 0.6292 | +0.0019  (−0.0036, +0.0073) |
| GGT | ≥ 89 U/L | 398 | 142 | 280 | 1,784 | 0.7629 | 0.7623 | −0.0006  (−0.0076, +0.0063) |
| Body shape index | ≤ 0.074203 m¹¹ᐟ⁶/kg²ᐟ³ | 450 | 36 | 244 | 1,708 | 0.7328 | 0.7387 | +0.0059  (−0.0055, +0.0173) |
| Body shape index | ≥ 0.088806 m¹¹ᐟ⁶/kg²ᐟ³ | 517 | 297 | 469 | 4,522 | 0.7275 | 0.7281 | +0.0006  (−0.0036, +0.0049) |
| Conicity index | ≤ 1.1524 ratio | 439 | 35 | 253 | 1,746 | 0.7182 | 0.7195 | +0.0013  (−0.0068, +0.0094) |
| Conicity index | ≥ 1.4404 ratio | 443 | 210 | 362 | 3,329 | 0.7019 | 0.7037 | +0.0018  (−0.0034, +0.0071) |
| Weight-adjusted waist | ≤ 9.4502 cm/√kg | 415 | 35 | 236 | 1,649 | 0.6938 | 0.6954 | +0.0016  (−0.0077, +0.0109) |
| Weight-adjusted waist | ≥ 11.934 cm/√kg | 528 | 262 | 449 | 4,109 | 0.6888 | 0.6876 | −0.0012  (−0.0048, +0.0024) |
| GNRI | ≤ 98.282 points | 730 | 404 | 620 | 9,632 | 0.7364 | 0.7344 | −0.0020  (−0.0098, +0.0058) |
| GNRI | ≥ 116.15 points | 443 | 58 | 271 | 2,471 | 0.6289 | 0.6160 | −0.0128  (−0.0502, +0.0245) |

</details>

<details>
<summary>Men · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Separate penalties · C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Resting pulse | ≤ 54 beats/min | 296 | 12 | 159 | 762 | 0.7080 | 0.7017 | −0.0064  (−0.0232, +0.0105) |
| Resting pulse | ≥ 96 beats/min | 175 | 10 | 80 | 446 | 0.7721 | 0.7692 | −0.0029  (−0.0145, +0.0087) |
| Waist | ≤ 76.7 cm | 205 | 4 | 40 | 197 | 0.6465 | 0.6465 | 0.0000 (CI unavailable) |
| Waist | ≥ 125.1 cm | 404 | 13 | 175 | 780 | 0.6682 | 0.6690 | +0.0008  (−0.0015, +0.0031) |
| BMI | ≤ 20.117 kg/m² | 177 | 15 | 59 | 584 | 0.7462 | 0.7462 | 0.0000 (CI unavailable) |
| BMI | ≥ 36.448 kg/m² | 561 | 18 | 196 | 908 | 0.6584 | 0.6621 | +0.0037  (−0.0078, +0.0153) |
| Upper arm circumference | ≤ 27.2 cm | 222 | 17 | 95 | 705 | 0.7296 | 0.7307 | +0.0011  (−0.0022, +0.0045) |
| Upper arm circumference | ≥ 40.4 cm | 497 | 7 | 154 | 521 | 0.5884 | 0.5958 | +0.0074  (−0.0113, +0.0261) |
| Waist / height | ≤ 0.4403 ratio | 202 | 4 | 33 | 198 | 0.6624 | 0.6624 | 0.0000 (CI unavailable) |
| Waist / height | ≥ 0.70992 ratio | 451 | 17 | 208 | 906 | 0.6608 | 0.6573 | −0.0035  (−0.0144, +0.0073) |
| FEV1 | ≤ 2.234 L | 0 | 0 | 0 | 0 | — | — | — |
| FEV1 | ≥ 5.103 L | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≤ 310 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 744.18 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Hematocrit | ≤ 39.2 % | 362 | 52 | 200 | 1,882 | 0.8080 | 0.8089 | +0.0009  (−0.0012, +0.0030) |
| Hematocrit | ≥ 49.95 % | 196 | 9 | 63 | 419 | 0.7760 | 0.7699 | −0.0060  (−0.0246, +0.0126) |
| RDW | ≤ 11.7 % | 2 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 14.3 % | 894 | 82 | 363 | 2,474 | 0.8248 | 0.8218 | −0.0031  (−0.0096, +0.0034) |
| Urine ACR | ≤ 1.7647 mg/g | 28 | 1 | 7 | 58 | 0.6517 | 0.6517 | 0.0000 (CI unavailable) |
| Urine ACR | ≥ 51.601 mg/g | 403 | 50 | 241 | 1,754 | 0.8406 | 0.8404 | −0.0002  (−0.0010, +0.0007) |
| Alkaline phosphatase | ≤ 43 U/L | 188 | 3 | 79 | 252 | 0.7379 | 0.7566 | +0.0187  (−0.0370, +0.0745) |
| Alkaline phosphatase | ≥ 113 U/L | 233 | 17 | 115 | 721 | 0.7728 | 0.7725 | −0.0003  (−0.0013, +0.0006) |
| Serum albumin | ≤ 3.9 g/dL | 730 | 57 | 230 | 1,901 | 0.7792 | 0.7742 | −0.0050  (−0.0181, +0.0081) |
| Serum albumin | ≥ 5 g/dL | 93 | 2 | 20 | 65 | 0.7790 | 0.7790 | 0.0000 (CI unavailable) |
| GGT | ≤ 11 U/L | 211 | 6 | 89 | 347 | 0.7921 | 0.7923 | +0.0002  (−0.0005, +0.0010) |
| GGT | ≥ 89 U/L | 241 | 17 | 108 | 775 | 0.8176 | 0.8150 | −0.0025  (−0.0110, +0.0059) |
| Body shape index | ≤ 0.074203 m¹¹ᐟ⁶/kg²ᐟ³ | 246 | 1 | 36 | 83 | 0.9147 | 0.9147 | 0.0000 (CI unavailable) |
| Body shape index | ≥ 0.088806 m¹¹ᐟ⁶/kg²ᐟ³ | 291 | 30 | 191 | 1,132 | 0.7268 | 0.7269 | +0.0001  (−0.0002, +0.0005) |
| Conicity index | ≤ 1.1524 ratio | 212 | 1 | 32 | 85 | 0.8880 | 0.8880 | 0.0000 (CI unavailable) |
| Conicity index | ≥ 1.4404 ratio | 377 | 27 | 214 | 1,231 | 0.7139 | 0.7106 | −0.0033  (−0.0128, +0.0063) |
| Weight-adjusted waist | ≤ 9.4502 cm/√kg | 197 | 2 | 28 | 102 | 0.6871 | 0.6871 | 0.0000 (CI unavailable) |
| Weight-adjusted waist | ≥ 11.934 cm/√kg | 430 | 34 | 262 | 1,373 | 0.7179 | 0.7152 | −0.0027  (−0.0103, +0.0048) |
| GNRI | ≤ 98.282 points | 488 | 42 | 164 | 1,441 | 0.7970 | 0.7896 | −0.0075  (−0.0230, +0.0081) |
| GNRI | ≥ 116.15 points | 78 | 2 | 16 | 62 | 0.7782 | 0.7782 | 0.0000 (CI unavailable) |

</details>

<details>
<summary>Women · Internal</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Separate penalties · C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 97 mmHg | 551 | 53 | 302 | 2,256 | 0.6346 | 0.6328 | −0.0018  (−0.0104, +0.0068) |
| Systolic pressure | ≥ 164 mmHg | 721 | 309 | 648 | 7,583 | 0.6425 | 0.6417 | −0.0008  (−0.0030, +0.0015) |
| Resting pulse | ≤ 58 beats/min | 521 | 104 | 349 | 2,469 | 0.6515 | 0.6509 | −0.0005  (−0.0023, +0.0013) |
| Resting pulse | ≥ 98 beats/min | 509 | 136 | 334 | 4,352 | 0.6667 | 0.6651 | −0.0016  (−0.0092, +0.0060) |
| Waist | ≤ 70.5 cm | 351 | 36 | 225 | 1,348 | 0.6026 | 0.6043 | +0.0017  (−0.0082, +0.0117) |
| Waist | ≥ 122.3 cm | 494 | 107 | 288 | 2,784 | 0.6936 | 0.6912 | −0.0024  (−0.0055, +0.0007) |
| Upper arm circumference | ≤ 24.3 cm | 624 | 140 | 448 | 5,126 | 0.6645 | 0.6641 | −0.0005  (−0.0037, +0.0027) |
| Upper arm circumference | ≥ 40.7 cm | 759 | 157 | 481 | 4,922 | 0.6726 | 0.6720 | −0.0006  (−0.0027, +0.0015) |
| Waist / height | ≤ 0.43427 ratio | 310 | 21 | 188 | 1,150 | 0.6322 | 0.6360 | +0.0039  (−0.0062, +0.0140) |
| Waist / height | ≥ 0.75959 ratio | 543 | 119 | 339 | 3,112 | 0.7264 | 0.7247 | −0.0017  (−0.0048, +0.0015) |
| Peak flow | ≤ 218.7 L/min | 280 | 188 | 262 | 3,946 | 0.6907 | 0.6874 | −0.0033  (−0.0102, +0.0036) |
| Peak flow | ≥ 536.4 L/min | 157 | 3 | 75 | 400 | 0.6556 | 0.6620 | +0.0064  (−0.0092, +0.0219) |
| HDL cholesterol | ≤ 34 mg/dL | 624 | 152 | 435 | 4,188 | 0.6818 | 0.6817 | −0.0001  (−0.0055, +0.0054) |
| HDL cholesterol | ≥ 85 mg/dL | 565 | 98 | 343 | 2,477 | 0.5814 | 0.5831 | +0.0018  (−0.0019, +0.0055) |
| Hemoglobin | ≤ 11.5 g/dL | 838 | 175 | 503 | 5,140 | 0.6745 | 0.6739 | −0.0006  (−0.0034, +0.0022) |
| Hemoglobin | ≥ 15.4 g/dL | 517 | 165 | 403 | 5,770 | 0.6356 | 0.6342 | −0.0014  (−0.0049, +0.0021) |
| RDW | ≤ 11.6 % | 364 | 25 | 150 | 568 | 0.5971 | 0.5988 | +0.0017  (−0.0106, +0.0139) |
| RDW | ≥ 15.1 % | 544 | 137 | 314 | 3,249 | 0.7498 | 0.7524 | +0.0026  (−0.0007, +0.0058) |
| Serum albumin | ≤ 3.6 g/dL | 794 | 180 | 476 | 5,169 | 0.6875 | 0.6870 | −0.0005  (−0.0037, +0.0026) |
| Serum albumin | ≥ 4.8 g/dL | 748 | 105 | 535 | 5,107 | 0.6005 | 0.6006 | +0.0001  (−0.0033, +0.0035) |
| GGT | ≤ 8 U/L | 424 | 18 | 136 | 372 | 0.6541 | 0.6623 | +0.0081  (−0.0108, +0.0270) |
| GGT | ≥ 59 U/L | 383 | 99 | 259 | 1,489 | 0.7158 | 0.7132 | −0.0026  (−0.0081, +0.0030) |
| ESR | ≤ 4 mm/h | 109 | 23 | 100 | 1,059 | 0.5404 | 0.5399 | −0.0005  (−0.0084, +0.0075) |
| ESR | ≥ 40 mm/h | 113 | 63 | 103 | 2,418 | 0.6933 | 0.6890 | −0.0043  (−0.0116, +0.0031) |
| Uric acid | ≤ 3 mg/dL | 577 | 86 | 327 | 2,549 | 0.5896 | 0.5921 | +0.0025  (−0.0027, +0.0077) |
| Uric acid | ≥ 7 mg/dL | 522 | 234 | 430 | 4,636 | 0.6792 | 0.6799 | +0.0008  (−0.0027, +0.0042) |
| Serum glucose | ≤ 74 mg/dL | 457 | 50 | 202 | 1,471 | 0.7121 | 0.7136 | +0.0015  (−0.0020, +0.0050) |
| Serum glucose | ≥ 137 mg/dL | 543 | 216 | 392 | 4,201 | 0.7276 | 0.7279 | +0.0003  (−0.0010, +0.0016) |
| Lymphocytes | ≤ 1.2 10³/µL | 436 | 122 | 271 | 2,009 | 0.6839 | 0.6829 | −0.0010  (−0.0058, +0.0038) |
| Lymphocytes | ≥ 3.5 10³/µL | 465 | 96 | 297 | 2,927 | 0.6642 | 0.6651 | +0.0009  (−0.0030, +0.0049) |
| CRP | ≤ 0.3 mg/L | 352 | 29 | 117 | 381 | 0.6674 | 0.6656 | −0.0018  (−0.0066, +0.0030) |
| CRP | ≥ 16.66 mg/L | 415 | 129 | 284 | 3,049 | 0.7506 | 0.7473 | −0.0033  (−0.0127, +0.0061) |
| Body shape index | ≤ 0.071557 m¹¹ᐟ⁶/kg²ᐟ³ | 390 | 32 | 241 | 1,456 | 0.5658 | 0.5632 | −0.0026  (−0.0074, +0.0022) |
| Body shape index | ≥ 0.089171 m¹¹ᐟ⁶/kg²ᐟ³ | 559 | 216 | 436 | 4,119 | 0.6730 | 0.6736 | +0.0006  (−0.0046, +0.0057) |
| Conicity index | ≤ 1.1177 ratio | 308 | 23 | 204 | 1,162 | 0.5221 | 0.5203 | −0.0017  (−0.0064, +0.0029) |
| Conicity index | ≥ 1.4399 ratio | 559 | 185 | 412 | 3,929 | 0.6984 | 0.6976 | −0.0008  (−0.0025, +0.0008) |
| Weight-adjusted waist | ≤ 9.5282 cm/√kg | 298 | 17 | 197 | 1,052 | 0.5101 | 0.5123 | +0.0022  (−0.0070, +0.0113) |
| Weight-adjusted waist | ≥ 12.496 cm/√kg | 601 | 197 | 466 | 4,110 | 0.6937 | 0.6929 | −0.0008  (−0.0024, +0.0009) |
| GNRI | ≤ 95.304 points | 868 | 204 | 545 | 5,989 | 0.7110 | 0.7082 | −0.0028  (−0.0092, +0.0036) |
| GNRI | ≥ 113.17 points | 579 | 80 | 417 | 4,112 | 0.5940 | 0.5937 | −0.0003  (−0.0048, +0.0042) |

</details>

<details>
<summary>Women · Later</summary>

| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Separate penalties · C | Change (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Systolic pressure | ≤ 97 mmHg | 174 | 2 | 23 | 78 | 0.5962 | 0.5962 | 0.0000 (CI unavailable) |
| Systolic pressure | ≥ 164 mmHg | 193 | 11 | 96 | 517 | 0.8239 | 0.8239 | 0.0000 (CI unavailable) |
| Resting pulse | ≤ 58 beats/min | 373 | 8 | 138 | 361 | 0.7658 | 0.7675 | +0.0017  (−0.0030, +0.0063) |
| Resting pulse | ≥ 98 beats/min | 161 | 4 | 41 | 204 | 0.8509 | 0.8509 | 0.0000 (CI unavailable) |
| Waist | ≤ 70.5 cm | 117 | 1 | 12 | 40 | 0.9800 | 0.9800 | 0.0000 (CI unavailable) |
| Waist | ≥ 122.3 cm | 482 | 10 | 137 | 558 | 0.8098 | 0.8133 | +0.0035  (−0.0058, +0.0128) |
| Upper arm circumference | ≤ 24.3 cm | 189 | 4 | 41 | 200 | 0.7989 | 0.7989 | 0.0000 (CI unavailable) |
| Upper arm circumference | ≥ 40.7 cm | 462 | 4 | 103 | 293 | 0.6022 | 0.6097 | +0.0075  (−0.0142, +0.0291) |
| Waist / height | ≤ 0.43427 ratio | 97 | 1 | 10 | 39 | 0.9241 | 0.9698 | +0.0457  (−0.1085, +0.1999) |
| Waist / height | ≥ 0.75959 ratio | 513 | 8 | 162 | 493 | 0.7621 | 0.7672 | +0.0051  (−0.0088, +0.0190) |
| Peak flow | ≤ 218.7 L/min | 0 | 0 | 0 | 0 | — | — | — |
| Peak flow | ≥ 536.4 L/min | 0 | 0 | 0 | 0 | — | — | — |
| HDL cholesterol | ≤ 34 mg/dL | 185 | 6 | 58 | 304 | 0.8215 | 0.8223 | +0.0008  (−0.0014, +0.0030) |
| HDL cholesterol | ≥ 85 mg/dL | 326 | 6 | 132 | 325 | 0.7767 | 0.7805 | +0.0037  (−0.0060, +0.0134) |
| Hemoglobin | ≤ 11.5 g/dL | 436 | 17 | 99 | 598 | 0.7136 | 0.7167 | +0.0032  (−0.0058, +0.0122) |
| Hemoglobin | ≥ 15.4 g/dL | 127 | 5 | 45 | 213 | 0.8390 | 0.8390 | 0.0000 (CI unavailable) |
| RDW | ≤ 11.6 % | 3 | 0 | 0 | 0 | — | — | — |
| RDW | ≥ 15.1 % | 754 | 28 | 190 | 996 | 0.8119 | 0.8134 | +0.0015  (−0.0023, +0.0052) |
| Serum albumin | ≤ 3.6 g/dL | 476 | 15 | 87 | 616 | 0.8517 | 0.8549 | +0.0032  (−0.0048, +0.0111) |
| Serum albumin | ≥ 4.8 g/dL | 118 | 1 | 33 | 87 | 0.9035 | 0.9035 | 0.0000 (CI unavailable) |
| GGT | ≤ 8 U/L | 251 | 1 | 30 | 74 | 0.5561 | 0.5561 | 0.0000 (CI unavailable) |
| GGT | ≥ 59 U/L | 282 | 15 | 95 | 587 | 0.9232 | 0.9286 | +0.0054  (−0.0031, +0.0140) |
| ESR | ≤ 4 mm/h | 0 | 0 | 0 | 0 | — | — | — |
| ESR | ≥ 40 mm/h | 0 | 0 | 0 | 0 | — | — | — |
| Uric acid | ≤ 3 mg/dL | 248 | 4 | 56 | 203 | 0.4695 | 0.4494 | −0.0201  (−0.0680, +0.0278) |
| Uric acid | ≥ 7 mg/dL | 293 | 18 | 117 | 555 | 0.8506 | 0.8558 | +0.0052  (−0.0087, +0.0192) |
| Serum glucose | ≤ 74 mg/dL | 156 | 3 | 38 | 121 | 0.8502 | 0.8502 | 0.0000 (CI unavailable) |
| Serum glucose | ≥ 137 mg/dL | 376 | 15 | 151 | 601 | 0.8028 | 0.8028 | 0.0000 (CI unavailable) |
| Lymphocytes | ≤ 1.2 10³/µL | 222 | 9 | 88 | 349 | 0.6492 | 0.6513 | +0.0021  (−0.0138, +0.0181) |
| Lymphocytes | ≥ 3.5 10³/µL | 356 | 6 | 113 | 331 | 0.7307 | 0.7398 | +0.0091  (−0.0155, +0.0337) |
| CRP | ≤ 0.3 mg/L | 275 | 5 | 40 | 244 | 0.5446 | 0.5398 | −0.0048  (−0.0171, +0.0075) |
| CRP | ≥ 16.66 mg/L | 235 | 9 | 63 | 370 | 0.9218 | 0.9218 | 0.0000 (CI unavailable) |
| Body shape index | ≤ 0.071557 m¹¹ᐟ⁶/kg²ᐟ³ | 104 | 1 | 11 | 17 | 0.8674 | 0.8674 | 0.0000 (CI unavailable) |
| Body shape index | ≥ 0.089171 m¹¹ᐟ⁶/kg²ᐟ³ | 265 | 13 | 122 | 512 | 0.7271 | 0.7248 | −0.0024  (−0.0091, +0.0044) |
| Conicity index | ≤ 1.1177 ratio | 69 | 0 | 8 | 9 | 1.0000 | 1.0000 | 0.0000 (CI unavailable) |
| Conicity index | ≥ 1.4399 ratio | 419 | 12 | 158 | 568 | 0.7934 | 0.7955 | +0.0021  (−0.0078, +0.0121) |
| Weight-adjusted waist | ≤ 9.5282 cm/√kg | 65 | 0 | 9 | 9 | 0.9774 | 0.9774 | 0.0000 (CI unavailable) |
| Weight-adjusted waist | ≥ 12.496 cm/√kg | 418 | 14 | 169 | 601 | 0.8140 | 0.8161 | +0.0021  (−0.0079, +0.0121) |
| GNRI | ≤ 95.304 points | 505 | 15 | 90 | 615 | 0.8461 | 0.8492 | +0.0031  (−0.0048, +0.0111) |
| GNRI | ≥ 113.17 points | 91 | 1 | 28 | 78 | 0.9145 | 0.9145 | 0.0000 (CI unavailable) |

</details>

## Can this procedure detect a known shape?

These are [separate simulations](../lwc/known_shapes.py). We ran 40 independent repeats for each shape and signal strength, with 8,000 synthetic training records and 4,000 new test records each. We applied the two penalty settings to the same synthetic records. The labels identify settings only. They do not describe sex differences in biology.

We generated independent standard normal inputs x, y and z. The time to an event was exponential with rate exp(h) / 200 and administrative censoring at 50. Ages 20–79 and five waves were drawn uniformly. Inputs were complete. For the strong case h = 0.75x² + q(y) + 1.3 max(0.3 − z, 0) − 2. For the modest case we divided h by four.

The first test follows a centered U. The second follows one of the two curves below. Recovery counts runs that ranked the true bottom below both points one population standard deviation away. For the true plateau we count any spurious turn, however small. The final column gives mean C on new synthetic records. Each arrow shows shared penalty → term-specific penalties.

### Asymmetric J

Here q(y) = 0.15(y + 0.7)² below −0.7 and 0.6(y + 0.7)² above it. At equal distances from the minimum the right side rises four times as far as the left.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 0 → 26 | 0 → 5 | 0.838 → 0.845 |
| Strong | Women | 40 → 40 | 40 → 40 | 36 → 36 | 0.846 → 0.846 |
| Modest | Men | 40 → 40 | 15 → 20 | 5 → 8 | 0.625 → 0.625 |
| Modest | Women | 40 → 40 | 37 → 36 | 28 → 28 | 0.625 → 0.625 |

### What if we let all the curves bend freely?

We then refitted the same synthetic samples with all curvature penalties set to zero. We kept the penalties on effect size, the spline knots and the endpoint constraints. With the curvature penalty removed, both settings recovered 40 of 40 strong J curves and produced a false turn on 36 of 40 true plateaus.

| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 | 40 | 36 | 0.846 |
| Strong | Women | 40 | 40 | 36 | 0.846 |
| Modest | Men | 40 | 36 | 28 | 0.625 |
| Modest | Women | 40 | 36 | 28 | 0.625 |

### How close was the plateau to flat?

A tiny reversal counts as a turn. A smooth decline can miss the plateau entirely without turning. To check the size of the error, compare the fitted contribution at the start of the true plateau (z = 0.3) and well inside it (z = 2). The true difference is zero. These are median absolute differences in score units in the same J simulations.

| Signal | Settings | Shared | Per term | No curvature penalty |
|---|---|---:|---:|---:|
| Strong | Men | 0.243 | 0.270 | 0.074 |
| Strong | Women | 0.075 | 0.075 | 0.074 |
| Modest | Men | 0.072 | 0.072 | 0.074 |
| Modest | Women | 0.073 | 0.073 | 0.074 |

The two endpoints can miss bends in between.

### Offset U

Here q(y) = 0.6(y + 0.7)² on both sides. This was the first experiment. The minimum is off-center, but the rises are symmetric. We added the J experiment after recognizing that difference. Neither experiment affected the fitted equations.

| Signal | Settings | U recovered | Offset U recovered | False turns on plateau | Test C |
|---|---|---:|---:|---:|---:|
| Strong | Men | 40 → 40 | 40 → 40 | 0 → 4 | 0.833 → 0.842 |
| Strong | Women | 40 → 40 | 40 → 40 | 34 → 33 | 0.843 → 0.843 |
| Modest | Men | 40 → 40 | 37 → 37 | 10 → 17 | 0.629 → 0.629 |
| Modest | Women | 39 → 39 | 40 → 40 | 33 → 33 | 0.628 → 0.628 |

These [simulations](../results/known-shapes.json) with three independent, fully observed variables cannot establish whether any particular survey curve turns.

[Return to the equations](../README.md)
