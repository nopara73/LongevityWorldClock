# Women · 22 inputs, 27 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.2#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.2#bends/women) · [Input definitions](measurements.md)

2,013 holdout participants had every measurement. On these people the C-index was **0.699  (0.641, 0.751)**. The interval is a 95% confidence interval. **[Unsuitable during pregnancy](interpretation.md#pregnancy).** Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.634  (0.607, 0.661)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) \\
&{}+ g_{2}(\text{Mean seated diastolic pressure}) + g_{3}(\text{Resting pulse}) \\
&{}+ g_{4}(\text{Mid-upper arm circumference}) \\
&{}+ g_{5}(\text{Baseline peak expiratory flow}) + g_{6}(\text{HDL cholesterol}) \\
&{}+ g_{7}(\text{Hemoglobin}) + g_{8}(\text{Hematocrit}) \\
&{}+ g_{9}(\text{Red cell count}) + g_{10}(\text{Mean corpuscular volume}) \\
&{}+ g_{11}(\text{Mean corpuscular hemoglobin}) \\
&{}+ g_{12}(\text{Mean corpuscular hemoglobin concentration}) \\
&{}+ g_{13}(\text{Red cell distribution width (CV)}) \\
&{}+ g_{14}(\text{White blood cell count}) + g_{15}(\text{Blood urea nitrogen}) \\
&{}+ g_{16}(\text{Spot urine albumin-to-creatinine ratio}) \\
&{}+ g_{17}(\text{Alkaline phosphatase}) + g_{18}(\text{Serum albumin}) \\
&{}+ g_{19}(\text{Gamma-glutamyltransferase}) \\
&{}+ g_{20}(\text{Total 25-hydroxyvitamin D}) + g_{21}(\text{Triceps skinfold}) \\
&{}+ g_{22}(\text{Serum uric acid}) + g_{23}(\text{Random blood glucose}) \\
&{}+ g_{24}(\text{C-reactive protein}) + g_{25}(\text{Spot urine albumin}) \\
&{}+ g_{26}(\text{Mid-arm muscle circumference}) + g_{27}(\text{Pulse pressure})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-28.2/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.1185518** and a reading of **19.5 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.2#years/women) from the readings below to the result.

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
| Serum uric acid | mg/dL | 4.6 |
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
| g1 | Systolic pressure | mmHg | 118 | +0.000215 | 5/5 |
| g2 | Diastolic pressure | mmHg | 74 | −0.003204 | 5/5 |
| g3 | Resting pulse | beats/min | 68 | −0.077915 | 5/5 |
| g4 | Mid-upper arm circumference | cm | 28 | +0.000275 | 5/5 |
| g5 | Baseline peak flow | L/min | 410 | −0.008936 | 4/5 |
| g6 | HDL cholesterol | mg/dL | 63 | −0.014312 | 4/5 |
| g7 | Hemoglobin | g/dL | 13.3 | +0.007085 | 5/5 |
| g8 | Hematocrit | % | 40 | 0.000000 | 5/5 |
| g9 | Red cell count | million/µL | 4.48 | +0.004802 | 5/5 |
| g10 | MCV | fL | 89.286 | −0.013081 | 5/5 |
| g11 | MCH | pg | 29.687 | −0.040722 | 5/5 |
| g12 | MCHC | g/dL | 33.25 | +0.048848 | 5/5 |
| g13 | RDW-CV | % | 13 | +0.040451 | 5/5 |
| g14 | White cell count | 10³/µL | 6 | −0.036669 | 5/5 |
| g15 | Blood urea nitrogen | mg/dL | 16 | −0.061395 | 4/5 |
| g16 | Spot urine ACR | mg/g | 7.5 | +0.003901 | 5/5 |
| g17 | Alkaline phosphatase | U/L | 74 | +0.015685 | 5/5 |
| g18 | Serum albumin | g/dL | 4.2 | +0.010936 | 4/5 |
| g19 | GGT | U/L | 21 | −0.011278 | 5/5 |
| g20 | Vitamin D | nmol/L | 72 | −0.029750 | 2/5 |
| g21 | Triceps skinfold | mm | 19 | +0.038639 | 5/5 |
| g22 | Uric acid | mg/dL | 4.6 | 0.000000 | 0/5 |
| g23 | Random blood glucose | mg/dL | 94 | +0.010786 | 3/5 |
| g24 | C-reactive protein | mg/L | 1.2 | +0.011730 | 4/5 |
| g25 | Spot urine albumin | mg/L | 9 | −0.001146 | 5/5 |
| g26 | Arm muscle estimate | cm | 22.031 | −0.020165 | 5/5 |
| g27 | Pulse pressure | mmHg | 44 | +0.006666 | 5/5 |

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
| g22 | identity | 4.716477 | 1.218534 | 0.2 to 13.1 | 3, 3.9, 4.6, 5.4, 7 |
| g23 | ln | 4.532065 | 0.2190297 | 18 to 617 | 74, 83, 89, 98, 137 |
| g24 | ln | 0.948552 | 1.149573 | 0.04 to 296 | 0.3, 1.7, 2.1, 5.4, 16.66 |
| g25 | identity | 18.48195 | 55.6829 | 0.2 to 2.44400e+04 | 1, 13.6, 60 |
| g26 | identity | 23.04183 | 3.008349 | 5.11947 to 54.0053 | 18.96, 20.961, 22.592, 24.623, 28.649 |
| g27 | identity | 49.34715 | 16.18903 | 6 to 175 | 28.667, 38, 46, 57, 81.5 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.051424, 0.011630, 0, 0.010379, 0.091749 | 0.086976, 0.070785 |
| g2 | 0.035698, 0.013431, 0, -0.036356, 0.095896 | 0.031114, 0.173793 |
| g3 | -0.102199, -0.077915, 0, 0.028066, 0.130867 | 0.003188, 0.112885 |
| g4 | 0.084912, 0.003106, 0, 0.007823, 0.057624 | 0.154881, 0.049323 |
| g5 | 0.211599, 0.045826, 0, -0.041403, -0.027263 | 0.167369, 0.044487 |
| g6 | 0.169167, 0.047020, 0, -0.013123, 0.069840 | 0.198198, 0.089622 |
| g7 | 0.010069, 0.010069, 0, -0.026359, 0.093751 | 0.000000, 0.183285 |
| g8 | 0.034032, 0.007105, 0, -0.005979, 0.115281 | 0.033508, 0.166512 |
| g9 | 0.148855, -0.037938, 0, 0.015180, 0.016242 | 0.281082, 0.001251 |
| g10 | 0.009855, -0.042098, 0, 0.060293, 0.129695 | 0.083559, 0.065054 |
| g11 | -0.023602, -0.055370, 0, 0.036092, 0.101317 | 0.072547, 0.086618 |
| g12 | 0.101332, 0.054928, 0, 0.020540, 0.126236 | 0.017015, 0.134516 |
| g13 | -0.072362, -0.057053, 0, 0.089732, 0.207084 | 0.000000, 0.061670 |
| g14 | -0.021635, -0.039370, 0, 0.096818, 0.275505 | 0.050147, 0.131140 |
| g15 | 0.147579, 0.057165, 0, -0.057707, 0.032011 | 0.154252, 0.124986 |
| g16 | -0.012747, -0.023983, 0, 0.026876, 0.234057 | 0.043056, 0.173176 |
| g17 | -0.014237, -0.015632, 0, 0.042256, 0.183387 | 0.009317, 0.111932 |
| g18 | 0.149570, 0.042631, 0, -0.014935, -0.019659 | 0.110902, 0.000000 |
| g19 | -0.014908, -0.020505, -0.022342, 0, 0.167237 | 0.036329, 0.124702 |
| g20 | 0.093476, 0.053303, 0, -0.077606, -0.119343 | 0.054864, 0.000000 |
| g21 | 0.265806, 0.048573, 0, -0.064309, -0.082990 | 0.333391, 0.010280 |
| g22 | -0.062299, -0.046317, 0, 0.022022, 0.141754 | 0.000000, 0.117238 |
| g23 | 0.035361, -0.023242, 0, 0.014695, 0.142554 | 0.174919, 0.112795 |
| g24 | 0.024078, 0.003579, 0, 0.105364, 0.235989 | 0.004325, 0.116558 |
| g25 | -0.001541, 0, 0.058808 | 0.000000, 0.095647 |
| g26 | 0.070548, -0.034835, 0, 0.075806, 0.215641 | 0.219850, 0.101990 |
| g27 | 0.154816, 0.051811, 0, 0.036585, 0.161959 | 0.189963, 0.077738 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 7 readings. The score could be evaluated in 7,384 internal holdout participants, with C = 0.593  (0.550, 0.634). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
