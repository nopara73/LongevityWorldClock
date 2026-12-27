# Women · 25 inputs, 31 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.6#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.6#bends/women) · [Input definitions](measurements.md)

**No participant had every measurement.** The performance of the complete equation is unknown. **[Unsuitable during pregnancy](interpretation.md#pregnancy).** Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.635  (0.608, 0.662)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) \\
&{}+ g_{2}(\text{Mean seated diastolic pressure}) + g_{3}(\text{Resting pulse}) \\
&{}+ g_{4}(\text{Upper arm circumference}) + g_{5}(\text{Peak expiratory flow}) \\
&{}+ g_{6}(\text{HDL cholesterol}) + g_{7}(\text{Hemoglobin}) \\
&{}+ g_{8}(\text{Hematocrit}) + g_{9}(\text{Red cell count}) \\
&{}+ g_{10}(\text{Mean corpuscular volume}) \\
&{}+ g_{11}(\text{Mean corpuscular hemoglobin}) \\
&{}+ g_{12}(\text{Mean corpuscular hemoglobin concentration}) \\
&{}+ g_{13}(\text{Red cell distribution width}) + g_{14}(\text{White cell count}) \\
&{}+ g_{15}(\text{Blood urea nitrogen}) \\
&{}+ g_{16}(\text{Urine albumin-to-creatinine ratio}) \\
&{}+ g_{17}(\text{Alkaline phosphatase}) + g_{18}(\text{Serum albumin}) \\
&{}+ g_{19}(\text{Gamma-glutamyltransferase}) + g_{20}(\text{Serum iron}) \\
&{}+ g_{21}(\text{Total 25-hydroxyvitamin D}) \\
&{}+ g_{22}(\text{Erythrocyte sedimentation rate}) + g_{23}(\text{Triceps skinfold}) \\
&{}+ g_{24}(\text{Serum uric acid}) + g_{25}(\text{Serum glucose}) \\
&{}+ g_{26}(\text{Absolute lymphocyte count}) + g_{27}(\text{C-reactive protein}) \\
&{}+ g_{28}(\text{Spot urine albumin}) + g_{29}(\text{Mid-arm muscle circumference}) \\
&{}+ g_{30}(\text{Onodera prognostic nutritional index}) \\
&{}+ g_{31}(\text{Pulse pressure})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-27.6/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.2352608** and a reading of **18.9 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.6#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Alkaline phosphatase | U/L | 74 |
| Upper arm circumference | cm | 28 |
| Blood urea nitrogen | mg/dL | 16 |
| C-reactive protein | mg/L | 1.2 |
| Mean seated diastolic pressure | mmHg | 74 |
| Erythrocyte sedimentation rate | mm/h | 12 |
| Gamma-glutamyltransferase | U/L | 21 |
| Serum glucose | mg/dL | 94 |
| Hemoglobin | g/dL | 13.3 |
| Hematocrit | % | 40 |
| HDL cholesterol | mg/dL | 63 |
| Serum iron | µg/dL | 98 |
| Absolute lymphocyte count | 10³/µL | 2.1 |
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
| g1 | Systolic pressure | mmHg | 118 | +0.000128 | 5/5 |
| g2 | Diastolic pressure | mmHg | 74 | −0.001693 | 5/5 |
| g3 | Resting pulse | beats/min | 68 | −0.076599 | 5/5 |
| g4 | Upper arm circumference | cm | 28 | +0.001435 | 5/5 |
| g5 | Peak flow | L/min | 410 | −0.008942 | 4/5 |
| g6 | HDL cholesterol | mg/dL | 63 | −0.013625 | 5/5 |
| g7 | Hemoglobin | g/dL | 13.3 | −0.012410 | 5/5 |
| g8 | Hematocrit | % | 40 | 0.000000 | 5/5 |
| g9 | Red cell count | million/µL | 4.48 | +0.002863 | 5/5 |
| g10 | MCV | fL | 89.286 | −0.015235 | 5/5 |
| g11 | MCH | pg | 29.687 | −0.036713 | 5/5 |
| g12 | MCHC | g/dL | 33.25 | +0.052926 | 5/5 |
| g13 | Red cell width, CV | % | 13 | +0.038603 | 4/5 |
| g14 | White cell count | 10³/µL | 6 | −0.025568 | 4/5 |
| g15 | Blood urea nitrogen | mg/dL | 16 | −0.067646 | 4/5 |
| g16 | Urine albumin / creatinine | mg/g | 7.5 | +0.004299 | 5/5 |
| g17 | Alkaline phosphatase | U/L | 74 | +0.010808 | 3/5 |
| g18 | Serum albumin | g/dL | 4.2 | +0.013054 | 5/5 |
| g19 | GGT | U/L | 21 | −0.011529 | 5/5 |
| g20 | Serum iron | µg/dL | 98 | −0.028699 | 4/5 |
| g21 | Vitamin D | nmol/L | 72 | −0.028719 | 3/5 |
| g22 | Sedimentation rate | mm/h | 12 | −0.022938 | 4/5 |
| g23 | Triceps skinfold | mm | 19 | −0.008512 | 5/5 |
| g24 | Uric acid | mg/dL | 4.6 | 0.000000 | 3/5 |
| g25 | Serum glucose | mg/dL | 94 | +0.002845 | 3/5 |
| g26 | Lymphocytes | 10³/µL | 2.1 | 0.000000 | 4/5 |
| g27 | C-reactive protein | mg/L | 1.2 | +0.012483 | 4/5 |
| g28 | Spot urine albumin | mg/L | 9 | −0.001156 | 5/5 |
| g29 | Arm muscle estimate | cm | 22.031 | −0.020657 | 5/5 |
| g30 | Nutritional index | points | 52.5 | 0.000000 | 4/5 |
| g31 | Pulse pressure | mmHg | 44 | +0.005937 | 5/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept. For a measured sedimentation rate of 0 mm/h, the limiting value from above is the left boundary height plus its outward slope. This is an extrapolation.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 123.2999 | 20.62008 | 58 to 300 | 97, 108, 119.33, 135, 164 |
| g2 | identity | 73.90791 | 11.96096 | 20 to 154 | 55.333, 66, 73.333, 81, 95 |
| g3 | identity | 76.02082 | 12.11227 | 33 to 224 | 58, 68, 76, 84, 98 |
| g4 | identity | 31.30891 | 5.070085 | 15.5 to 67.2 | 24.3, 27.7, 30.5, 34.2, 40.7 |
| g5 | identity | 390.6408 | 95.7182 | 37.56 to 784.32 | 218.7, 331.62, 398.58, 456.06, 536.4 |
| g6 | identity | 56.05856 | 15.72972 | 8 to 191 | 34, 45, 54, 65, 85 |
| g7 | identity | 13.49963 | 1.174209 | 4.95 to 22.5 | 11.5, 12.8, 13.55, 14.3, 15.4 |
| g8 | identity | 39.97362 | 3.254252 | 16.3 to 63 | 34.7, 38, 40, 42, 45.2 |
| g9 | identity | 4.457059 | 0.382658 | 1.69 to 6.7 | 3.84, 4.2, 4.45, 4.7, 5.11 |
| g10 | identity | 89.76253 | 5.645717 | 50.5938 to 139.665 | 80.46, 86.702, 90.04, 93.22, 98.356 |
| g11 | identity | 30.38501 | 2.222865 | 13.6364 to 46.5116 | 26.59, 29.298, 30.575, 31.754, 33.584 |
| g12 | identity | 33.80714 | 1.062447 | 23.8095 to 52.2581 | 31.985, 33.181, 33.864, 34.5, 35.45 |
| g13 | ln | 2.557281 | 0.08420554 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g14 | identity | 7.32392 | 2.13469 | 1.56 to 73.5 | 4.4, 5.8, 7, 8.5, 11.3 |
| g15 | identity | 12.52829 | 4.60286 | 0.8 to 89 | 6, 9, 12, 15, 21 |
| g16 | ln | 2.110792 | 1.000861 | 0.137599 to 1.73481e+04 | 2.3494, 4.6658, 6.9767, 12.241, 55.942 |
| g17 | identity | 70.94044 | 24.48572 | 7 to 907 | 39, 54, 67, 83, 117 |
| g18 | identity | 4.243491 | 0.3692078 | 1.2 to 5.7 | 3.6, 4, 4.3, 4.5, 4.8 |
| g19 | identity | 23.25812 | 24.11176 | 3 to 1154 | 8, 12, 16, 24, 59 |
| g20 | identity | 86.36085 | 36.93647 | 3 to 428 | 34, 61, 82, 107, 154 |
| g21 | identity | 67.8849 | 28.25153 | 5.49 to 400.1 | 27.8, 47.1, 64.9, 83.8, 121 |
| g22 | ln | 2.698754 | 0.6789537 | 1 to 72 | 4, 10, 16, 24, 40 |
| g23 | identity | 24.50482 | 8.302488 | 3 to 65 | 11.8, 18.4, 24, 30, 38.8 |
| g24 | identity | 4.716473 | 1.218531 | 0.2 to 13.1 | 3, 3.9, 4.6, 5.4, 7 |
| g25 | ln | 4.532062 | 0.2190275 | 18 to 617 | 74, 83, 89, 98, 137 |
| g26 | identity | 2.20063 | 0.7009558 | 0.288 to 69.825 | 1.2, 1.7, 2.1, 2.6, 3.5 |
| g27 | ln | 0.9485441 | 1.149586 | 0.04 to 296 | 0.3, 1.7, 2.1, 5.4, 16.66 |
| g28 | identity | 18.48195 | 55.68303 | 0.2 to 2.44400e+04 | 1, 13.6, 60 |
| g29 | identity | 23.04186 | 3.008354 | 5.11947 to 54.0053 | 18.96, 20.961, 22.592, 24.623, 28.649 |
| g30 | identity | 52.73903 | 5.00823 | 20 to 395.125 | 44.75, 49.5, 52.5, 56, 61 |
| g31 | identity | 49.34718 | 16.1891 | 6 to 175 | 28.667, 38, 46, 57, 81.5 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.055749, 0.012751, 0, 0.014641, 0.098979 | 0.093541, 0.070995 |
| g2 | 0.004556, -0.034573, 0, -0.052616, 0.077835 | 0.089044, 0.191600 |
| g3 | -0.088714, -0.076599, 0, 0.036581, 0.144610 | 0.020418, 0.113543 |
| g4 | 0.098869, 0.004756, 0, 0.006456, 0.064573 | 0.177701, 0.058862 |
| g5 | 0.213709, 0.047552, 0, -0.040816, -0.027058 | 0.166634, 0.043306 |
| g6 | 0.181886, 0.048500, 0, -0.012108, 0.077840 | 0.217958, 0.096392 |
| g7 | -0.070708, -0.084744, 0, -0.097130, 0.047812 | 0.091532, 0.276651 |
| g8 | 0.021569, 0.008407, 0, 0.002227, 0.125060 | 0.013268, 0.162737 |
| g9 | 0.128362, -0.027631, 0, 0.003223, 0.018123 | 0.233904, 0.023731 |
| g10 | 0.013644, -0.048409, 0, 0.069102, 0.129535 | 0.098561, 0.046793 |
| g11 | -0.029886, -0.050143, 0, 0.033346, 0.095621 | 0.056159, 0.082994 |
| g12 | 0.099144, 0.059319, 0, 0.020814, 0.126100 | 0.006271, 0.133002 |
| g13 | -0.063397, -0.050336, 0, 0.086241, 0.173139 | 0.000000, 0.033230 |
| g14 | -0.023997, -0.027861, 0, 0.067527, 0.175172 | 0.018419, 0.073864 |
| g15 | 0.166304, 0.064127, 0, -0.062448, 0.018056 | 0.174034, 0.117843 |
| g16 | -0.017463, -0.026352, 0, 0.029006, 0.230868 | 0.040525, 0.167191 |
| g17 | 0.001356, -0.011669, 0, 0.029701, 0.161256 | 0.032477, 0.110925 |
| g18 | 0.143827, 0.046718, 0, -0.018872, -0.024973 | 0.097830, 0.000000 |
| g19 | -0.016626, -0.022251, -0.023363, 0, 0.163610 | 0.037722, 0.120215 |
| g20 | 0.119180, 0.065996, 0, -0.031863, 0.063390 | 0.056498, 0.109026 |
| g21 | 0.080720, 0.048347, 0, -0.075724, -0.116897 | 0.042788, 0.000000 |
| g22 | 0.071715, -0.024365, 0, 0.065259, 0.135313 | 0.100498, 0.084346 |
| g23 | 0.226789, -0.002993, 0, -0.082575, -0.113654 | 0.383319, 0.013450 |
| g24 | -0.092889, -0.066997, 0, -0.008970, 0.121683 | 0.000000, 0.153636 |
| g25 | 0.007494, -0.046220, 0, -0.008345, 0.109893 | 0.195067, 0.141574 |
| g26 | 0.086462, -0.000502, 0, 0.037562, 0.139865 | 0.154680, 0.086414 |
| g27 | 0.021210, 0.004114, 0, 0.097742, 0.215090 | 0.000000, 0.102481 |
| g28 | -0.001553, 0, 0.059280 | 0.000000, 0.096415 |
| g29 | 0.062027, -0.037101, 0, 0.075461, 0.204915 | 0.209163, 0.092059 |
| g30 | 0.090287, 0.010423, 0, 0.009383, 0.028267 | 0.103362, 0.019053 |
| g31 | 0.143736, 0.047562, 0, 0.036246, 0.155856 | 0.177731, 0.073652 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 7 readings. The score could be evaluated in 7,384 internal holdout participants, with C = 0.593  (0.550, 0.634). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
