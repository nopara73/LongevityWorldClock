# Women · 26 inputs, 31 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#bends/women) · [Input definitions](measurements.md)

**No participant had every measurement.** The performance of the complete equation is unknown. **[Unsuitable during pregnancy](interpretation.md#pregnancy).** Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.639  (0.612, 0.664)**.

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
&{}+ g_{27}(\text{Serum glucose}) + g_{28}(\text{C-reactive protein}) \\
&{}+ g_{29}(\text{Spot urine albumin}) + g_{30}(\text{Mid-arm muscle circumference}) \\
&{}+ g_{31}(\text{Pulse pressure})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-26.4/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.0329024** and a reading of **18.3 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#years/women) from the readings below to the result.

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
| Pulse pressure | Mean seated systolic pressure − Mean seated diastolic pressure | 118 − 74 | 44 mmHg |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Systolic pressure | mmHg | 118 | +0.000588 | 5/5 |
| g2 | Diastolic pressure | mmHg | 74 | −0.000869 | 2/5 |
| g3 | Resting pulse | beats/min | 68 | −0.040211 | 5/5 |
| g4 | Upper arm circumference | cm | 28 | +0.006856 | 5/5 |
| g5 | FEV1 | L | 2.8 | +0.000010 | 4/5 |
| g6 | Peak flow | L/min | 410 | −0.005174 | 5/5 |
| g7 | HDL cholesterol | mg/dL | 63 | −0.003165 | 5/5 |
| g8 | Hemoglobin | g/dL | 13.3 | −0.001596 | 4/5 |
| g9 | Hematocrit | % | 40 | 0.000000 | 4/5 |
| g10 | Red cell count | million/µL | 4.48 | +0.001113 | 5/5 |
| g11 | MCV | fL | 89.286 | −0.006146 | 4/5 |
| g12 | MCH | pg | 29.687 | −0.017023 | 4/5 |
| g13 | MCHC | g/dL | 33.25 | +0.024942 | 3/5 |
| g14 | Red cell width, CV | % | 13 | +0.023535 | 5/5 |
| g15 | White cell count | 10³/µL | 6 | −0.009860 | 4/5 |
| g16 | Blood urea nitrogen | mg/dL | 16 | −0.039363 | 4/5 |
| g17 | Urine albumin / creatinine | mg/g | 7.5 | +0.003051 | 5/5 |
| g18 | Alkaline phosphatase | U/L | 74 | +0.010605 | 4/5 |
| g19 | Serum albumin | g/dL | 4.2 | +0.004096 | 4/5 |
| g20 | GGT | U/L | 21 | −0.008079 | 5/5 |
| g21 | Vitamin D | nmol/L | 72 | −0.017989 | 3/5 |
| g22 | Serum folate | nmol/L | 29 | +0.013021 | 4/5 |
| g23 | Magnesium | mg/dL | 2.1 | −0.001692 | 4/5 |
| g24 | Sedimentation rate | mm/h | 12 | −0.014650 | 5/5 |
| g25 | Triceps skinfold | mm | 19 | +0.019238 | 5/5 |
| g26 | Uric acid | mg/dL | 4.6 | 0.000000 | 4/5 |
| g27 | Serum glucose | mg/dL | 94 | +0.001092 | 3/5 |
| g28 | C-reactive protein | mg/L | 1.2 | +0.029074 | 5/5 |
| g29 | Spot urine albumin | mg/L | 9 | −0.001199 | 5/5 |
| g30 | Arm muscle estimate | cm | 22.031 | −0.006090 | 5/5 |
| g31 | Pulse pressure | mmHg | 44 | +0.002981 | 2/5 |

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
| g5 | identity | 2.720546 | 0.6524687 | 0.318 to 4.832 | 1.593, 2.278, 2.757, 3.173, 3.738 |
| g6 | identity | 390.6408 | 95.7182 | 37.56 to 784.32 | 218.7, 331.62, 398.58, 456.06, 536.4 |
| g7 | identity | 56.05856 | 15.72972 | 8 to 191 | 34, 45, 54, 65, 85 |
| g8 | identity | 13.49963 | 1.174209 | 4.95 to 22.5 | 11.5, 12.8, 13.55, 14.3, 15.4 |
| g9 | identity | 39.97362 | 3.254252 | 16.3 to 63 | 34.7, 38, 40, 42, 45.2 |
| g10 | identity | 4.457059 | 0.382658 | 1.69 to 6.7 | 3.84, 4.2, 4.45, 4.7, 5.11 |
| g11 | identity | 89.76253 | 5.645717 | 50.5938 to 139.665 | 80.46, 86.702, 90.04, 93.22, 98.356 |
| g12 | identity | 30.38501 | 2.222865 | 13.6364 to 46.5116 | 26.59, 29.298, 30.575, 31.754, 33.584 |
| g13 | identity | 33.80714 | 1.062447 | 23.8095 to 52.2581 | 31.985, 33.181, 33.864, 34.5, 35.45 |
| g14 | ln | 2.557281 | 0.08420554 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g15 | identity | 7.32392 | 2.13469 | 1.56 to 73.5 | 4.4, 5.8, 7, 8.5, 11.3 |
| g16 | identity | 12.52829 | 4.60286 | 0.8 to 89 | 6, 9, 12, 15, 21 |
| g17 | ln | 2.110792 | 1.000861 | 0.137599 to 1.73481e+04 | 2.3494, 4.6658, 6.9767, 12.241, 55.942 |
| g18 | identity | 70.94044 | 24.48572 | 7 to 907 | 39, 54, 67, 83, 117 |
| g19 | identity | 4.243491 | 0.3692078 | 1.2 to 5.7 | 3.6, 4, 4.3, 4.5, 4.8 |
| g20 | identity | 23.25812 | 24.11176 | 3 to 1154 | 8, 12, 16, 24, 59 |
| g21 | identity | 67.8849 | 28.25153 | 5.49 to 400.1 | 27.8, 47.1, 64.9, 83.8, 121 |
| g22 | identity | 39.47692 | 25.59691 | 5.44525e-04 to 837.032 | 6.9731, 20.6, 35.196, 53.2, 87.427 |
| g23 | identity | 2.035712 | 0.1660414 | 0.996505 to 3.49992 | 1.7621, 1.9201, 2.0416, 2.1388, 2.309 |
| g24 | ln | 2.698754 | 0.6789537 | 1 to 72 | 4, 10, 16, 24, 40 |
| g25 | identity | 24.50482 | 8.302488 | 3 to 65 | 11.8, 18.4, 24, 30, 38.8 |
| g26 | identity | 4.716473 | 1.218531 | 0.2 to 13.1 | 3, 3.9, 4.6, 5.4, 7 |
| g27 | ln | 4.532062 | 0.2190275 | 18 to 617 | 74, 83, 89, 98, 137 |
| g28 | ln | 0.9485441 | 1.149586 | 0.04 to 296 | 0.3, 1.7, 2.1, 5.4, 16.66 |
| g29 | identity | 18.48195 | 55.68303 | 0.2 to 2.44400e+04 | 1, 13.6, 60 |
| g30 | identity | 23.04186 | 3.008354 | 5.11947 to 54.0053 | 18.96, 20.961, 22.592, 24.623, 28.649 |
| g31 | identity | 49.34718 | 16.1891 | 6 to 175 | 28.667, 38, 46, 57, 81.5 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.038035, 0.012230, 0, 0.009068, 0.085977 | 0.053648, 0.066455 |
| g2 | 0.027365, -0.004820, 0, -0.014723, 0.082292 | 0.053796, 0.122423 |
| g3 | -0.052171, -0.040211, 0, 0.036254, 0.127723 | 0.000000, 0.088682 |
| g4 | 0.056993, 0.009161, 0, 0.007043, 0.045312 | 0.085665, 0.035256 |
| g5 | 0.087936, 0.011627, 0, 0.001616, 0.002459 | 0.088796, 0.000000 |
| g6 | 0.148423, 0.038473, 0, -0.020229, -0.016179 | 0.104614, 0.015589 |
| g7 | 0.118129, 0.028310, 0, -0.001225, 0.056109 | 0.148666, 0.058071 |
| g8 | 0.024919, -0.006488, 0, 0.000398, 0.081537 | 0.043568, 0.114974 |
| g9 | 0.037437, 0.005454, 0, 0.005019, 0.089303 | 0.038781, 0.109755 |
| g10 | 0.107487, 0.000082, 0, 0.008919, 0.056338 | 0.149075, 0.055089 |
| g11 | 0.017233, -0.017974, 0, 0.032652, 0.090515 | 0.050685, 0.064056 |
| g12 | 0.006161, -0.021702, 0, 0.025660, 0.076495 | 0.043644, 0.065932 |
| g13 | 0.069120, 0.028292, 0, 0.009781, 0.075190 | 0.029220, 0.086171 |
| g14 | -0.033235, -0.026735, 0, 0.054804, 0.118725 | 0.000000, 0.028080 |
| g15 | 0.000411, -0.010071, 0, 0.035665, 0.107822 | 0.023495, 0.053958 |
| g16 | 0.131936, 0.054341, 0, -0.038385, 0.030491 | 0.128186, 0.090367 |
| g17 | -0.014176, -0.012815, 0, 0.029901, 0.188224 | 0.006799, 0.121887 |
| g18 | -0.003701, -0.007898, 0, 0.030417, 0.145335 | 0.011288, 0.092911 |
| g19 | 0.090592, 0.021369, 0, -0.002189, -0.000669 | 0.073390, 0.002773 |
| g20 | -0.021774, -0.021251, -0.017884, 0, 0.140861 | 0.000000, 0.110896 |
| g21 | 0.069549, 0.035815, 0, -0.046142, -0.070525 | 0.048762, 0.000000 |
| g22 | 0.119729, 0.045047, 0, 0.005137, 0.016458 | 0.150834, 0.001742 |
| g23 | 0.121972, 0.042685, 0, 0.004015, 0.065596 | 0.086029, 0.073103 |
| g24 | 0.057822, -0.013733, 0, 0.052260, 0.120633 | 0.071740, 0.087915 |
| g25 | 0.174303, 0.025689, 0, -0.024486, -0.005900 | 0.230170, 0.036302 |
| g26 | -0.034616, -0.025443, 0, 0.009563, 0.114759 | 0.000000, 0.106644 |
| g27 | 0.032117, -0.003898, 0, 0.001265, 0.078335 | 0.096011, 0.072474 |
| g28 | 0.047858, 0.011060, 0, 0.099987, 0.206560 | 0.000000, 0.082209 |
| g29 | -0.001612, 0, 0.061520 | 0.000000, 0.100058 |
| g30 | 0.067507, -0.001654, 0, 0.046117, 0.158860 | 0.130854, 0.085623 |
| g31 | 0.073734, 0.023369, 0, 0.016145, 0.099766 | 0.094589, 0.059851 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 7 readings. The score could be evaluated in 7,384 internal holdout participants, with C = 0.593  (0.550, 0.634). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
