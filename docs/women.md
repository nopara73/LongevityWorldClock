# Women · 21 inputs, 26 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#bends/women) · [Input definitions](measurements.md)

2,013 holdout participants had every measurement. On these people the C-index was **0.698  (0.641, 0.749)**. The interval is a 95% confidence interval. **[Unsuitable during pregnancy](interpretation.md#pregnancy).** Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.635  (0.608, 0.662)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{🩺}\enspace\text{Mean systolic blood pressure}) \\
{}+{}&g_{2}(\text{🩺}\enspace\text{Mean seated diastolic pressure}) \\
{}+{}&g_{26}(\text{🩺}\enspace\text{Pulse pressure}) \\
{}+{}&g_{3}(\text{⌚}\enspace\text{Resting pulse}) \\
{}+{}&g_{4}(\text{📏}\enspace\text{Mid-upper arm circumference}) \\
{}+{}&g_{21}(\text{🗜️}\enspace\text{Triceps skinfold}) \\
{}+{}&g_{25}(\text{📏}\enspace\text{🗜️}\enspace\text{Mid-arm muscle circumference}) \\
{}+{}&g_{5}(\text{💨}\enspace\text{Baseline peak expiratory flow}) \\
{}+{}&g_{6}(\text{🩸}\enspace\text{HDL cholesterol}) \\
{}+{}&g_{7}(\text{🩸}\enspace\text{Hemoglobin}) \\
{}+{}&g_{8}(\text{🩸}\enspace\text{Hematocrit}) \\
{}+{}&g_{9}(\text{🩸}\enspace\text{Red cell count}) \\
{}+{}&g_{10}(\text{🩸}\enspace\text{Mean corpuscular volume}) \\
{}+{}&g_{11}(\text{🩸}\enspace\text{Mean corpuscular hemoglobin}) \\
{}+{}&g_{12}(\text{🩸}\enspace\text{Mean corpuscular hemoglobin concentration}) \\
{}+{}&g_{13}(\text{🩸}\enspace\text{Red cell distribution width (CV)}) \\
{}+{}&g_{14}(\text{🩸}\enspace\text{White blood cell count}) \\
{}+{}&g_{15}(\text{🩸}\enspace\text{Blood urea nitrogen}) \\
{}+{}&g_{17}(\text{🩸}\enspace\text{Alkaline phosphatase}) \\
{}+{}&g_{18}(\text{🩸}\enspace\text{Serum albumin}) \\
{}+{}&g_{19}(\text{🩸}\enspace\text{Gamma-glutamyltransferase}) \\
{}+{}&g_{20}(\text{🩸}\enspace\text{Total 25-hydroxyvitamin D}) \\
{}+{}&g_{22}(\text{🩸}\enspace\text{Random blood glucose}) \\
{}+{}&g_{23}(\text{🩸}\enspace\text{C-reactive protein}) \\
{}+{}&g_{16}(\text{🧪}\enspace\text{Spot urine albumin-to-creatinine ratio}) \\
{}+{}&g_{24}(\text{🧪}\enspace\text{Spot urine albumin})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-29.1/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.1248974** and a reading of **19.2 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Alkaline phosphatase | U/L | 74 |
| Mid-upper arm circumference | cm | 28 |
| Blood urea nitrogen | mg/dL | 16 |
| C-reactive protein | mg/L | 1.2 |
| Mean seated diastolic pressure | mmHg | 74 |
| Gamma-glutamyltransferase | U/L | 21 |
| Random blood glucose | mg/dL | 94 |
| Hemoglobin | g/dL | 13.3 |
| Hematocrit | % | 40 |
| HDL cholesterol | mg/dL | 63 |
| Baseline peak expiratory flow | L/min | 410 |
| Resting pulse | beats/min | 68 |
| Red cell count | million/µL | 4.48 |
| Red cell distribution width (RDW-CV) | % | 13 |
| Mean seated systolic pressure | mmHg | 118 |
| Triceps skinfold | mm | 19 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| Total 25-hydroxyvitamin D | nmol/L | 72 |
| White blood cell count | 10³/µL | 6 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| MCV | 10 × Hematocrit ÷ Red cell count | 10 × 40 ÷ 4.48 | 89.286 fL |
| MCH | 10 × Hemoglobin ÷ Red cell count | 10 × 13.3 ÷ 4.48 | 29.687 pg |
| MCHC | 100 × Hemoglobin ÷ Hematocrit | 100 × 13.3 ÷ 40 | 33.25 g/dL |
| Spot urine ACR | 100 × Spot urine albumin ÷ Spot urine creatinine | 100 × 9 ÷ 120 | 7.5 mg/g |
| Arm muscle estimate | Mid-upper arm circumference − π × Triceps skinfold ÷ 10 | 28 − π × 19 ÷ 10 | 22.031 cm |
| Pulse pressure | Mean seated systolic pressure − Mean seated diastolic pressure | 118 − 74 | 44 mmHg |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Systolic pressure | mmHg | 118 | −0.000166 | 5/5 |
| g2 | Diastolic pressure | mmHg | 74 | −0.003746 | 4/5 |
| g3 | Resting pulse | beats/min | 68 | −0.077832 | 4/5 |
| g4 | Mid-upper arm circumference | cm | 28 | −0.001501 | 4/5 |
| g5 | Baseline peak flow | L/min | 410 | −0.009118 | 4/5 |
| g6 | HDL cholesterol | mg/dL | 63 | −0.017387 | 5/5 |
| g7 | Hemoglobin | g/dL | 13.3 | +0.006539 | 5/5 |
| g8 | Hematocrit | % | 40 | 0.000000 | 5/5 |
| g9 | Red cell count | million/µL | 4.48 | +0.003666 | 5/5 |
| g10 | MCV | fL | 89.286 | −0.011767 | 5/5 |
| g11 | MCH | pg | 29.687 | −0.056059 | 5/5 |
| g12 | MCHC | g/dL | 33.25 | +0.059401 | 5/5 |
| g13 | RDW-CV | % | 13 | +0.041810 | 5/5 |
| g14 | White cell count | 10³/µL | 6 | −0.037566 | 5/5 |
| g15 | Blood urea nitrogen | mg/dL | 16 | −0.055883 | 4/5 |
| g16 | Spot urine ACR | mg/g | 7.5 | +0.004713 | 5/5 |
| g17 | Alkaline phosphatase | U/L | 74 | +0.016829 | 4/5 |
| g18 | Serum albumin | g/dL | 4.2 | +0.010662 | 4/5 |
| g19 | GGT | U/L | 21 | −0.012193 | 5/5 |
| g20 | Vitamin D | nmol/L | 72 | −0.030125 | 2/5 |
| g21 | Triceps skinfold | mm | 19 | +0.037804 | 5/5 |
| g22 | Random blood glucose | mg/dL | 94 | +0.012149 | 3/5 |
| g23 | C-reactive protein | mg/L | 1.2 | +0.010917 | 4/5 |
| g24 | Spot urine albumin | mg/L | 9 | −0.001214 | 5/5 |
| g25 | Arm muscle estimate | cm | 22.031 | −0.021782 | 4/5 |
| g26 | Pulse pressure | mmHg | 44 | +0.006953 | 4/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 123.3 | 20.6201 | 58 to 300 | 97, 108, 119.33, 135, 164 |
| g2 | identity | 73.90804 | 11.96102 | 20 to 154 | 55.333, 66, 73.333, 81, 95 |
| g3 | identity | 76.02095 | 12.11228 | 33 to 224 | 58, 68, 76, 84, 98 |
| g4 | identity | 31.30888 | 5.070072 | 15.5 to 67.2 | 24.3, 27.7, 30.5, 34.2, 40.7 |
| g5 | identity | 390.6408 | 95.7182 | 37.56 to 784.32 | 218.7, 331.62, 398.58, 456.06, 536.4 |
| g6 | identity | 56.05847 | 15.72972 | 8 to 191 | 34, 45, 54, 65, 85 |
| g7 | identity | 13.49963 | 1.174209 | 4.95 to 22.5 | 11.5, 12.8, 13.55, 14.3, 15.4 |
| g8 | identity | 39.97362 | 3.254251 | 16.3 to 63 | 34.7, 38, 40, 42, 45.2 |
| g9 | identity | 4.457058 | 0.3826589 | 1.69 to 6.7 | 3.84, 4.2, 4.45, 4.7, 5.11 |
| g10 | identity | 89.76254 | 5.645734 | 50.5938 to 139.665 | 80.46, 86.702, 90.04, 93.22, 98.356 |
| g11 | identity | 30.385 | 2.222869 | 13.6364 to 46.5116 | 26.59, 29.298, 30.575, 31.754, 33.584 |
| g12 | identity | 33.80712 | 1.062459 | 23.8095 to 52.2581 | 31.984, 33.181, 33.864, 34.5, 35.45 |
| g13 | ln | 2.557283 | 0.08420556 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g14 | identity | 7.323921 | 2.134692 | 1.56 to 73.5 | 4.4, 5.8, 7, 8.5, 11.3 |
| g15 | identity | 12.52828 | 4.602858 | 0.8 to 89 | 6, 9, 12, 15, 21 |
| g16 | ln | 2.110792 | 1.000864 | 0.137599 to 1.73481e+04 | 2.3494, 4.6658, 6.9767, 12.241, 55.942 |
| g17 | identity | 70.94082 | 24.48594 | 7 to 907 | 39, 54, 67, 83, 117 |
| g18 | identity | 4.243495 | 0.3692113 | 1.2 to 5.7 | 3.6, 4, 4.3, 4.5, 4.8 |
| g19 | identity | 23.25809 | 24.11189 | 3 to 1154 | 8, 12, 16, 24, 59 |
| g20 | identity | 67.88545 | 28.25189 | 5.49 to 400.1 | 27.8, 47.1, 64.9, 83.8, 121 |
| g21 | identity | 24.50485 | 8.302528 | 3 to 65 | 11.8, 18.4, 24, 30, 38.8 |
| g22 | ln | 4.532065 | 0.2190297 | 18 to 617 | 74, 83, 89, 98, 137 |
| g23 | ln | 0.948552 | 1.149573 | 0.04 to 296 | 0.3, 1.7, 2.1, 5.4, 16.66 |
| g24 | identity | 18.48195 | 55.6829 | 0.2 to 2.44400e+04 | 1, 13.6, 60 |
| g25 | identity | 23.04183 | 3.008349 | 5.11947 to 54.0053 | 18.96, 20.961, 22.592, 24.623, 28.649 |
| g26 | identity | 49.34715 | 16.18903 | 6 to 175 | 28.667, 38, 46, 57, 81.5 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.045835, 0.008354, 0, 0.013276, 0.090948 | 0.083123, 0.066213 |
| g2 | 0.032760, 0.014767, 0, -0.043093, 0.104354 | 0.025143, 0.195374 |
| g3 | -0.101620, -0.077832, 0, 0.028115, 0.131505 | 0.003918, 0.113532 |
| g4 | 0.082798, 0.001170, 0, 0.008807, 0.061725 | 0.155708, 0.052409 |
| g5 | 0.216461, 0.048420, 0, -0.041755, -0.029068 | 0.168386, 0.042147 |
| g6 | 0.176565, 0.051190, 0, -0.016558, 0.068254 | 0.201952, 0.092949 |
| g7 | 0.009771, 0.009329, 0, -0.023107, 0.098268 | 0.000506, 0.183161 |
| g8 | 0.036723, 0.006645, 0, -0.002675, 0.120854 | 0.037429, 0.167495 |
| g9 | 0.142806, -0.025868, 0, 0.012082, 0.018017 | 0.249076, 0.006986 |
| g10 | 0.006316, -0.037027, 0, 0.057076, 0.128246 | 0.070049, 0.069007 |
| g11 | -0.032323, -0.078832, 0, 0.024762, 0.093025 | 0.109964, 0.103982 |
| g12 | 0.107528, 0.066761, 0, 0.031333, 0.139879 | 0.000579, 0.129780 |
| g13 | -0.073654, -0.058142, 0, 0.092915, 0.210128 | 0.000000, 0.059482 |
| g14 | -0.021872, -0.040323, 0, 0.098711, 0.277803 | 0.051936, 0.130594 |
| g15 | 0.142138, 0.053375, 0, -0.054550, 0.058908 | 0.152821, 0.148027 |
| g16 | -0.018282, -0.034526, 0, 0.023238, 0.236051 | 0.063802, 0.185248 |
| g17 | -0.016025, -0.016465, 0, 0.045265, 0.191392 | 0.007547, 0.114856 |
| g18 | 0.148099, 0.042087, 0, -0.014059, -0.018429 | 0.109876, 0.000000 |
| g19 | -0.018211, -0.023318, -0.024514, 0, 0.179698 | 0.033511, 0.133786 |
| g20 | 0.095174, 0.054086, 0, -0.078567, -0.120813 | 0.056257, 0.000000 |
| g21 | 0.264766, 0.047728, 0, -0.059365, -0.066090 | 0.333090, 0.022497 |
| g22 | 0.030964, -0.027206, 0, 0.016135, 0.142164 | 0.178470, 0.111180 |
| g23 | 0.024064, 0.003079, 0, 0.113694, 0.245979 | 0.005590, 0.114824 |
| g24 | -0.001632, 0, 0.062287 | 0.000000, 0.101306 |
| g25 | 0.062217, -0.039506, 0, 0.080614, 0.232725 | 0.215378, 0.112105 |
| g26 | 0.155883, 0.053141, 0, 0.037211, 0.166072 | 0.188405, 0.080065 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 7 readings. The score could be evaluated in 7,384 internal holdout participants, with C = 0.593  (0.550, 0.634). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
