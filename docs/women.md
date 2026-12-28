# Women · 22 inputs, 28 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#bends/women) · [Input definitions](measurements.md)

2,011 holdout participants had every measurement. On these people the C-index was **0.690  (0.633, 0.742)**. The interval is a 95% confidence interval. **[Unsuitable during pregnancy](interpretation.md#pregnancy).** Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.634  (0.607, 0.660)**.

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
&{}+ g_{14}(\text{White blood cell count}) + g_{15}(\text{Serum creatinine}) \\
&{}+ g_{16}(\text{Spot urine albumin-to-creatinine ratio}) \\
&{}+ g_{17}(\text{Alkaline phosphatase}) + g_{18}(\text{Serum albumin}) \\
&{}+ g_{19}(\text{Gamma-glutamyltransferase}) \\
&{}+ g_{20}(\text{Total 25-hydroxyvitamin D}) + g_{21}(\text{Triceps skinfold}) \\
&{}+ g_{22}(\text{Random blood glucose}) + g_{23}(\text{Absolute lymphocyte count}) \\
&{}+ g_{24}(\text{C-reactive protein}) + g_{25}(\text{Spot urine albumin}) \\
&{}+ g_{26}(\text{Mid-arm muscle circumference}) \\
&{}+ g_{27}(\text{Onodera prognostic nutritional index}) \\
&{}+ g_{28}(\text{Pulse pressure})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-28.1/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.1325651** and a reading of **19.6 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Alkaline phosphatase | U/L | 74 |
| Mid-upper arm circumference | cm | 28 |
| Serum creatinine | mg/dL | 0.8 |
| C-reactive protein | mg/L | 1.2 |
| Mean seated diastolic pressure | mmHg | 74 |
| Gamma-glutamyltransferase | U/L | 21 |
| Random blood glucose | mg/dL | 94 |
| Hemoglobin | g/dL | 13.3 |
| Hematocrit | % | 40 |
| HDL cholesterol | mg/dL | 63 |
| Absolute lymphocyte count | 10³/µL | 2.1 |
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
| Nutritional index | 10 × Serum albumin + 5 × Absolute lymphocyte count | 10 × 4.2 + 5 × 2.1 | 52.5 points |
| Pulse pressure | Mean seated systolic pressure − Mean seated diastolic pressure | 118 − 74 | 44 mmHg |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Systolic pressure | mmHg | 118 | +0.000128 | 5/5 |
| g2 | Diastolic pressure | mmHg | 74 | −0.001694 | 5/5 |
| g3 | Resting pulse | beats/min | 68 | −0.073907 | 5/5 |
| g4 | Mid-upper arm circumference | cm | 28 | +0.001781 | 5/5 |
| g5 | Baseline peak flow | L/min | 410 | −0.008733 | 4/5 |
| g6 | HDL cholesterol | mg/dL | 63 | −0.015795 | 4/5 |
| g7 | Hemoglobin | g/dL | 13.3 | −0.006313 | 5/5 |
| g8 | Hematocrit | % | 40 | 0.000000 | 5/5 |
| g9 | Red cell count | million/µL | 4.48 | +0.002205 | 5/5 |
| g10 | MCV | fL | 89.286 | −0.012547 | 5/5 |
| g11 | MCH | pg | 29.687 | −0.038506 | 5/5 |
| g12 | MCHC | g/dL | 33.25 | +0.047401 | 5/5 |
| g13 | RDW-CV | % | 13 | +0.041296 | 5/5 |
| g14 | White cell count | 10³/µL | 6 | −0.041410 | 5/5 |
| g15 | Serum creatinine | mg/dL | 0.8 | −0.009501 | 2/5 |
| g16 | Spot urine ACR | mg/g | 7.5 | +0.003863 | 5/5 |
| g17 | Alkaline phosphatase | U/L | 74 | +0.015656 | 5/5 |
| g18 | Serum albumin | g/dL | 4.2 | +0.012315 | 4/5 |
| g19 | GGT | U/L | 21 | −0.011890 | 5/5 |
| g20 | Vitamin D | nmol/L | 72 | −0.029904 | 2/5 |
| g21 | Triceps skinfold | mm | 19 | −0.008949 | 5/5 |
| g22 | Random blood glucose | mg/dL | 94 | +0.007170 | 3/5 |
| g23 | Lymphocyte count | 10³/µL | 2.1 | 0.000000 | 3/5 |
| g24 | C-reactive protein | mg/L | 1.2 | +0.011652 | 4/5 |
| g25 | Spot urine albumin | mg/L | 9 | −0.001136 | 5/5 |
| g26 | Arm muscle estimate | cm | 22.031 | −0.022632 | 5/5 |
| g27 | Nutritional index | points | 52.5 | 0.000000 | 3/5 |
| g28 | Pulse pressure | mmHg | 44 | +0.006886 | 5/5 |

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
| g15 | identity | 0.7994336 | 0.1902262 | 0.26 to 15.4186 | 0.5522, 0.68, 0.776, 0.9, 1.1 |
| g16 | ln | 2.110792 | 1.000864 | 0.137599 to 1.73481e+04 | 2.3494, 4.6658, 6.9767, 12.241, 55.942 |
| g17 | identity | 70.94082 | 24.48594 | 7 to 907 | 39, 54, 67, 83, 117 |
| g18 | identity | 4.243495 | 0.3692113 | 1.2 to 5.7 | 3.6, 4, 4.3, 4.5, 4.8 |
| g19 | identity | 23.25809 | 24.11189 | 3 to 1154 | 8, 12, 16, 24, 59 |
| g20 | identity | 67.88545 | 28.25189 | 5.49 to 400.1 | 27.8, 47.1, 64.9, 83.8, 121 |
| g21 | identity | 24.50485 | 8.302528 | 3 to 65 | 11.8, 18.4, 24, 30, 38.8 |
| g22 | ln | 4.532065 | 0.2190297 | 18 to 617 | 74, 83, 89, 98, 137 |
| g23 | identity | 2.200634 | 0.7009592 | 0.288 to 69.825 | 1.2, 1.7, 2.1, 2.6, 3.5 |
| g24 | ln | 0.948552 | 1.149573 | 0.04 to 296 | 0.3, 1.7, 2.1, 5.4, 16.66 |
| g25 | identity | 18.48195 | 55.6829 | 0.2 to 2.44400e+04 | 1, 13.6, 60 |
| g26 | identity | 23.04183 | 3.008349 | 5.11947 to 54.0053 | 18.96, 20.961, 22.592, 24.623, 28.649 |
| g27 | identity | 52.73905 | 5.008262 | 20 to 395.125 | 44.75, 49.5, 52.5, 56, 61 |
| g28 | identity | 49.34715 | 16.18903 | 6 to 175 | 28.667, 38, 46, 57, 81.5 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.052612, 0.011580, 0, 0.011886, 0.090519 | 0.089778, 0.067356 |
| g2 | 0.006443, -0.033676, 0, -0.051916, 0.078997 | 0.089829, 0.191520 |
| g3 | -0.098423, -0.073907, 0, 0.032439, 0.138601 | 0.000000, 0.113304 |
| g4 | 0.086642, 0.004712, 0, 0.005578, 0.063399 | 0.154403, 0.058676 |
| g5 | 0.211975, 0.045514, 0, -0.040051, -0.023780 | 0.168130, 0.046994 |
| g6 | 0.171743, 0.050888, 0, -0.014505, 0.073402 | 0.193594, 0.094843 |
| g7 | -0.023158, -0.039494, 0, -0.037137, 0.075259 | 0.053962, 0.186923 |
| g8 | 0.033332, 0.006296, 0, -0.006825, 0.125254 | 0.034519, 0.181779 |
| g9 | 0.128504, -0.029550, 0, -0.006397, 0.005267 | 0.239321, 0.026150 |
| g10 | 0.010576, -0.040481, 0, 0.057603, 0.125316 | 0.081774, 0.064261 |
| g11 | -0.017953, -0.052211, 0, 0.035082, 0.105225 | 0.073164, 0.094778 |
| g12 | 0.096748, 0.053304, 0, 0.021398, 0.127324 | 0.014431, 0.134491 |
| g13 | -0.072826, -0.057485, 0, 0.091649, 0.205318 | 0.000000, 0.056838 |
| g14 | -0.055401, -0.046308, 0, 0.094060, 0.245618 | 0.001999, 0.105679 |
| g15 | 0.077866, 0.050050, 0, -0.014042, 0.137412 | 0.020866, 0.189520 |
| g16 | -0.012049, -0.024315, 0, 0.025834, 0.233426 | 0.045538, 0.174614 |
| g17 | -0.012788, -0.015856, 0, 0.042114, 0.185853 | 0.013005, 0.114700 |
| g18 | 0.117458, 0.041566, 0, -0.018903, -0.025162 | 0.074800, 0.000000 |
| g19 | -0.018104, -0.023028, -0.023999, 0, 0.176079 | 0.032602, 0.131332 |
| g20 | 0.098952, 0.056534, 0, -0.076940, -0.117730 | 0.057207, 0.000000 |
| g21 | 0.234836, -0.003199, 0, -0.082002, -0.101672 | 0.396886, 0.027522 |
| g22 | 0.019910, -0.034590, 0, 0.003875, 0.121572 | 0.180477, 0.121311 |
| g23 | 0.092708, 0.003715, 0, 0.031712, 0.135283 | 0.156359, 0.090497 |
| g24 | 0.026244, 0.003441, 0, 0.107394, 0.238519 | 0.006775, 0.116284 |
| g25 | -0.001527, 0, 0.058284 | 0.000000, 0.094795 |
| g26 | 0.060914, -0.041872, 0, 0.081117, 0.230486 | 0.218922, 0.109586 |
| g27 | 0.114352, 0.011023, 0, 0.001555, 0.007477 | 0.136510, 0.006816 |
| g28 | 0.153664, 0.052225, 0, 0.035200, 0.160445 | 0.186334, 0.078403 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 7 readings. The score could be evaluated in 7,384 internal holdout participants, with C = 0.593  (0.550, 0.634). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
