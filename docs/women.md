# Women · 27 inputs, 33 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#bends/women) · [Input definitions](measurements.md)

**No participant had every measurement.** The performance of the complete equation is unknown. **[Unsuitable during pregnancy](interpretation.md#pregnancy).** Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.638  (0.612, 0.664)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) \\
&{}+ g_{2}(\text{Mean seated diastolic pressure}) + g_{3}(\text{Resting pulse}) \\
&{}+ g_{4}(\text{Upper arm circumference}) \\
&{}+ g_{5}(\text{Forced expiratory volume in one second}) \\
&{}+ g_{6}(\text{Peak expiratory flow}) + g_{7}(\text{HDL cholesterol}) \\
&{}+ g_{8}(\text{Hemoglobin}) + g_{9}(\text{Hematocrit}) \\
&{}+ g_{10}(\text{Red cell count}) + g_{11}(\text{Mean corpuscular volume}) \\
&{}+ g_{12}(\text{Mean corpuscular hemoglobin}) \\
&{}+ g_{13}(\text{Mean corpuscular hemoglobin concentration}) \\
&{}+ g_{14}(\text{Red cell distribution width}) + g_{15}(\text{White cell count}) \\
&{}+ g_{16}(\text{Blood urea nitrogen}) \\
&{}+ g_{17}(\text{Urine albumin-to-creatinine ratio}) \\
&{}+ g_{18}(\text{Alkaline phosphatase}) + g_{19}(\text{Serum albumin}) \\
&{}+ g_{20}(\text{Gamma-glutamyltransferase}) \\
&{}+ g_{21}(\text{Total 25-hydroxyvitamin D}) + g_{22}(\text{Serum folate}) \\
&{}+ g_{23}(\text{Serum magnesium}) + g_{24}(\text{Erythrocyte sedimentation rate}) \\
&{}+ g_{25}(\text{Triceps skinfold}) + g_{26}(\text{Serum uric acid}) \\
&{}+ g_{27}(\text{Serum glucose}) + g_{28}(\text{Absolute lymphocyte count}) \\
&{}+ g_{29}(\text{C-reactive protein}) + g_{30}(\text{Spot urine albumin}) \\
&{}+ g_{31}(\text{Mid-arm muscle circumference}) \\
&{}+ g_{32}(\text{Onodera prognostic nutritional index}) \\
&{}+ g_{33}(\text{Pulse pressure})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-26.1/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.0652705** and a reading of **18.3 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Alkaline phosphatase | U/L | 74 |
| Upper arm circumference | cm | 28 |
| Blood urea nitrogen | mg/dL | 16 |
| C-reactive protein | mg/L | 1.2 |
| Mean seated diastolic pressure | mmHg | 74 |
| Erythrocyte sedimentation rate | mm/h | 12 |
| Forced expiratory volume in 1 second | L | 2.8 |
| Serum folate | nmol/L | 29 |
| Gamma-glutamyltransferase | U/L | 21 |
| Serum glucose | mg/dL | 94 |
| Hemoglobin | g/dL | 13.3 |
| Hematocrit | % | 40 |
| HDL cholesterol | mg/dL | 63 |
| Absolute lymphocyte count | 10³/µL | 2.1 |
| Serum magnesium | mg/dL | 2.1 |
| Peak expiratory flow | L/min | 410 |
| Resting pulse | beats/min | 68 |
| Red cell count | million/µL | 4.48 |
| Red cell distribution width, CV | % | 13 |
| Mean seated systolic pressure | mmHg | 118 |
| Triceps skinfold | mm | 19 |
| Serum uric acid | mg/dL | 4.6 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| Total 25-hydroxyvitamin D | nmol/L | 72 |
| White cell count | 10³/µL | 6 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| MCV | 10 × Hematocrit ÷ Red cell count | 10 × 40 ÷ 4.48 | 89.286 fL |
| MCH | 10 × Hemoglobin ÷ Red cell count | 10 × 13.3 ÷ 4.48 | 29.687 pg |
| MCHC | 100 × Hemoglobin ÷ Hematocrit | 100 × 13.3 ÷ 40 | 33.25 g/dL |
| Urine albumin / creatinine | 100 × Spot urine albumin ÷ Spot urine creatinine | 100 × 9 ÷ 120 | 7.5 mg/g |
| Arm muscle estimate | Upper arm circumference − π × Triceps skinfold ÷ 10 | 28 − π × 19 ÷ 10 | 22.031 cm |
| Nutritional index | 10 × Serum albumin + 5 × Absolute lymphocyte count | 10 × 4.2 + 5 × 2.1 | 52.5 points |
| Pulse pressure | Mean seated systolic pressure − Mean seated diastolic pressure | 118 − 74 | 44 mmHg |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Systolic pressure | mmHg | 118 | +0.000616 | 5/5 |
| g2 | Diastolic pressure | mmHg | 74 | −0.000890 | 4/5 |
| g3 | Resting pulse | beats/min | 68 | −0.039969 | 5/5 |
| g4 | Upper arm circumference | cm | 28 | +0.003682 | 5/5 |
| g5 | FEV1 | L | 2.8 | +0.000041 | 4/5 |
| g6 | Peak flow | L/min | 410 | −0.005211 | 5/5 |
| g7 | HDL cholesterol | mg/dL | 63 | −0.002395 | 5/5 |
| g8 | Hemoglobin | g/dL | 13.3 | −0.004867 | 4/5 |
| g9 | Hematocrit | % | 40 | 0.000000 | 4/5 |
| g10 | Red cell count | million/µL | 4.48 | +0.001172 | 5/5 |
| g11 | MCV | fL | 89.286 | −0.006031 | 4/5 |
| g12 | MCH | pg | 29.687 | −0.016629 | 4/5 |
| g13 | MCHC | g/dL | 33.25 | +0.025303 | 3/5 |
| g14 | Red cell width, CV | % | 13 | +0.023961 | 4/5 |
| g15 | White cell count | 10³/µL | 6 | −0.011545 | 4/5 |
| g16 | Blood urea nitrogen | mg/dL | 16 | −0.037215 | 4/5 |
| g17 | Urine albumin / creatinine | mg/g | 7.5 | +0.003095 | 5/5 |
| g18 | Alkaline phosphatase | U/L | 74 | +0.010465 | 4/5 |
| g19 | Serum albumin | g/dL | 4.2 | +0.005188 | 5/5 |
| g20 | GGT | U/L | 21 | −0.008138 | 5/5 |
| g21 | Vitamin D | nmol/L | 72 | −0.017833 | 2/5 |
| g22 | Serum folate | nmol/L | 29 | +0.012252 | 4/5 |
| g23 | Magnesium | mg/dL | 2.1 | −0.002551 | 4/5 |
| g24 | Sedimentation rate | mm/h | 12 | −0.014009 | 5/5 |
| g25 | Triceps skinfold | mm | 19 | +0.020139 | 5/5 |
| g26 | Uric acid | mg/dL | 4.6 | 0.000000 | 5/5 |
| g27 | Serum glucose | mg/dL | 94 | +0.001050 | 3/5 |
| g28 | Lymphocytes | 10³/µL | 2.1 | 0.000000 | 2/5 |
| g29 | C-reactive protein | mg/L | 1.2 | −0.001149 | 5/5 |
| g30 | Spot urine albumin | mg/L | 9 | −0.001190 | 5/5 |
| g31 | Arm muscle estimate | cm | 22.031 | −0.005592 | 5/5 |
| g32 | Nutritional index | points | 52.5 | 0.000000 | 2/5 |
| g33 | Pulse pressure | mmHg | 44 | +0.002980 | 4/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept. For a measured sedimentation rate of 0 mm/h, the limiting value from above is the left boundary height plus its outward slope. This is an extrapolation.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 123.2999 | 20.62001 | 58 to 300 | 97, 108, 119.33, 135, 164 |
| g2 | identity | 73.90784 | 11.96094 | 20 to 154 | 55.333, 66, 73.333, 81, 95 |
| g3 | identity | 76.02077 | 12.11227 | 33 to 224 | 58, 68, 76, 84, 98 |
| g4 | identity | 31.30893 | 5.070089 | 15.5 to 67.2 | 24.3, 27.7, 30.5, 34.2, 40.7 |
| g5 | identity | 2.720545 | 0.6524681 | 0.318 to 4.832 | 1.593, 2.278, 2.757, 3.173, 3.738 |
| g6 | identity | 390.6423 | 95.7181 | 37.56 to 784.32 | 218.7, 331.62, 398.58, 456.06, 536.4 |
| g7 | identity | 56.0586 | 15.72971 | 8 to 191 | 34, 45, 54, 65, 85 |
| g8 | identity | 13.49963 | 1.174208 | 4.95 to 22.5 | 11.5, 12.8, 13.55, 14.3, 15.4 |
| g9 | identity | 39.9736 | 3.254253 | 16.3 to 63 | 34.7, 38, 40, 42, 45.2 |
| g10 | identity | 4.457056 | 0.3826579 | 1.69 to 6.7 | 3.84, 4.2, 4.45, 4.7, 5.11 |
| g11 | identity | 89.76252 | 5.645718 | 50.5938 to 139.665 | 80.46, 86.702, 90.04, 93.22, 98.356 |
| g12 | identity | 30.38502 | 2.222869 | 13.6364 to 46.5116 | 26.59, 29.298, 30.575, 31.754, 33.584 |
| g13 | identity | 33.80715 | 1.062449 | 23.8095 to 52.2581 | 31.985, 33.181, 33.864, 34.5, 35.45 |
| g14 | ln | 2.557281 | 0.08420576 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g15 | identity | 7.323914 | 2.134688 | 1.56 to 73.5 | 4.4, 5.8, 7, 8.5, 11.3 |
| g16 | identity | 12.52827 | 4.602863 | 0.8 to 89 | 6, 9, 12, 15, 21 |
| g17 | ln | 2.110795 | 1.000859 | 0.137599 to 1.73481e+04 | 2.3494, 4.6658, 6.9767, 12.241, 55.942 |
| g18 | identity | 70.94029 | 24.48566 | 7 to 907 | 39, 54, 67, 83, 117 |
| g19 | identity | 4.24349 | 0.3692071 | 1.2 to 5.7 | 3.6, 4, 4.3, 4.5, 4.8 |
| g20 | identity | 23.2581 | 24.11186 | 3 to 1154 | 8, 12, 16, 24, 59 |
| g21 | identity | 67.88502 | 28.25161 | 5.49 to 400.1 | 27.8, 47.1, 64.9, 83.8, 121 |
| g22 | identity | 39.47714 | 25.59696 | 5.44525e-04 to 837.032 | 6.9731, 20.6, 35.196, 53.2, 87.427 |
| g23 | identity | 2.035712 | 0.1660414 | 0.996505 to 3.49992 | 1.7621, 1.9201, 2.0416, 2.1388, 2.309 |
| g24 | ln | 2.698754 | 0.6789537 | 1 to 72 | 4, 10, 16, 24, 40 |
| g25 | identity | 24.50482 | 8.302488 | 3 to 65 | 11.8, 18.4, 24, 30, 38.8 |
| g26 | identity | 4.716475 | 1.218532 | 0.2 to 13.1 | 3, 3.9, 4.6, 5.4, 7 |
| g27 | ln | 4.532062 | 0.2190276 | 18 to 617 | 74, 83, 89, 98, 137 |
| g28 | identity | 2.200627 | 0.7009549 | 0.288 to 69.825 | 1.2, 1.7, 2.1, 2.6, 3.5 |
| g29 | ln | 0.9485441 | 1.149586 | 0.04 to 296 | 0.3, 1.7, 2.1, 5.4, 16.66 |
| g30 | identity | 18.48198 | 55.68316 | 0.2 to 2.44400e+04 | 1, 13.6, 60 |
| g31 | identity | 23.04186 | 3.008354 | 5.11947 to 54.0053 | 18.96, 20.961, 22.592, 24.623, 28.649 |
| g32 | identity | 52.73902 | 5.008217 | 20 to 395.125 | 44.75, 49.5, 52.5, 56, 61 |
| g33 | identity | 49.34716 | 16.18908 | 6 to 175 | 28.667, 38, 46, 57, 81.5 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.038769, 0.012472, 0, 0.008671, 0.086297 | 0.054712, 0.067340 |
| g2 | 0.027607, -0.004669, 0, -0.014920, 0.082688 | 0.053869, 0.123208 |
| g3 | -0.051840, -0.039969, 0, 0.036138, 0.126006 | 0.000000, 0.086871 |
| g4 | 0.028662, 0.004855, 0, 0.003525, 0.022854 | 0.042449, 0.017765 |
| g5 | 0.087550, 0.011474, 0, 0.001966, 0.002936 | 0.088533, 0.000000 |
| g6 | 0.148075, 0.038525, 0, -0.020332, -0.015495 | 0.104169, 0.016869 |
| g7 | 0.117058, 0.028003, 0, -0.000287, 0.057485 | 0.147344, 0.057985 |
| g8 | 0.002760, -0.033662, 0, -0.040168, 0.065004 | 0.074668, 0.178057 |
| g9 | 0.037489, 0.006380, 0, 0.006302, 0.086249 | 0.036726, 0.102895 |
| g10 | 0.106296, 0.000129, 0, 0.009316, 0.052230 | 0.147196, 0.049227 |
| g11 | 0.018260, -0.017441, 0, 0.032367, 0.090424 | 0.050953, 0.064462 |
| g12 | 0.007389, -0.021128, 0, 0.025481, 0.076743 | 0.043970, 0.066668 |
| g13 | 0.068429, 0.028674, 0, 0.009796, 0.074101 | 0.027668, 0.084465 |
| g14 | -0.033728, -0.027141, 0, 0.055670, 0.117320 | 0.000000, 0.025370 |
| g15 | -0.008781, -0.012416, 0, 0.034059, 0.098021 | 0.011655, 0.046854 |
| g16 | 0.128009, 0.052166, 0, -0.036455, 0.031019 | 0.125650, 0.087932 |
| g17 | -0.014168, -0.013124, 0, 0.030023, 0.188018 | 0.007702, 0.121598 |
| g18 | -0.002302, -0.007444, 0, 0.030153, 0.144791 | 0.012997, 0.092750 |
| g19 | 0.082697, 0.022444, 0, -0.005328, -0.006746 | 0.062640, 0.000000 |
| g20 | -0.022022, -0.021490, -0.018068, 0, 0.138999 | 0.000000, 0.108818 |
| g21 | 0.067481, 0.035006, 0, -0.045876, -0.070195 | 0.046822, 0.000000 |
| g22 | 0.116586, 0.043086, 0, 0.005537, 0.016082 | 0.149089, 0.001086 |
| g23 | 0.125475, 0.044509, 0, 0.002586, 0.061459 | 0.087567, 0.070378 |
| g24 | 0.058763, -0.012756, 0, 0.051473, 0.118640 | 0.071199, 0.086203 |
| g25 | 0.181811, 0.026918, 0, -0.023024, -0.001150 | 0.239551, 0.039534 |
| g26 | -0.061760, -0.043982, 0, -0.014609, 0.097988 | 0.000000, 0.134361 |
| g27 | 0.024516, -0.014516, 0, -0.002332, 0.070249 | 0.117401, 0.077578 |
| g28 | 0.050150, 0.002703, 0, 0.026970, 0.098837 | 0.081925, 0.059277 |
| g29 | 0.024358, -0.002136, 0, 0.071875, 0.186072 | 0.027505, 0.116088 |
| g30 | -0.001600, 0, 0.061056 | 0.000000, 0.099303 |
| g31 | 0.075036, 0.000540, 0, 0.046504, 0.168361 | 0.139790, 0.094233 |
| g32 | 0.058773, 0.005983, 0, 0.010716, 0.038956 | 0.068570, 0.030880 |
| g33 | 0.074188, 0.023410, 0, 0.016091, 0.099815 | 0.095486, 0.059987 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 7 readings. The score could be evaluated in 7,384 internal holdout participants, with C = 0.593  (0.550, 0.634). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
