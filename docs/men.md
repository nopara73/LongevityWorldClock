# Men · 22 inputs, 25 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#years/men) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#bends/men) · [Input definitions](measurements.md)

**No participant had every measurement.** The performance of the complete equation is unknown. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.658  (0.635, 0.679)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Resting pulse}) + f_{2}(\text{Upper arm circumference}) \\
&{}+ f_{3}(\text{Peak expiratory flow}) + f_{4}(\text{Glycated hemoglobin}) \\
&{}+ f_{5}(\text{Hematocrit}) + f_{6}(\text{Red cell count}) \\
&{}+ f_{7}(\text{Mean corpuscular volume}) \\
&{}+ f_{8}(\text{Red cell distribution width}) + f_{9}(\text{White cell count}) \\
&{}+ f_{10}(\text{Serum creatinine}) + f_{11}(\text{Blood urea nitrogen}) \\
&{}+ f_{12}(\text{Total calcium}) + f_{13}(\text{Urine albumin-to-creatinine ratio}) \\
&{}+ f_{14}(\text{Alkaline phosphatase}) + f_{15}(\text{Serum albumin}) \\
&{}+ f_{16}(\text{Total protein}) + f_{17}(\text{Gamma-glutamyltransferase}) \\
&{}+ f_{18}(\text{Triceps skinfold}) + f_{19}(\text{Rate-corrected QT interval}) \\
&{}+ f_{20}(\text{QT interval}) + f_{21}(\text{Prothrombin time}) \\
&{}+ f_{22}(\text{C-reactive protein}) + f_{23}(\text{Spot urine albumin}) \\
&{}+ f_{24}(\text{Mid-arm muscle circumference}) \\
&{}+ f_{25}(\text{Albumin-adjusted calcium})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-26.2/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.0156099** and a reading of **24.1 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#years/men) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Glycated hemoglobin | % | 5.3 |
| Serum albumin | g/dL | 4.2 |
| Alkaline phosphatase | U/L | 74 |
| Upper arm circumference | cm | 32 |
| Blood urea nitrogen | mg/dL | 16 |
| Total calcium | mg/dL | 9.4 |
| Serum creatinine | mg/dL | 1 |
| C-reactive protein | mg/L | 1.2 |
| Heart rate on the same ECG | beats/min | 68 |
| Gamma-glutamyltransferase | U/L | 21 |
| Hematocrit | % | 45 |
| Peak expiratory flow | L/min | 520 |
| Prothrombin time | s | 12 |
| Resting pulse | beats/min | 68 |
| QT interval on a resting ECG | ms | 390 |
| Red cell count | million/µL | 5 |
| Red cell distribution width, CV | % | 13 |
| Total protein | g/dL | 7.2 |
| Triceps skinfold | mm | 13 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| White cell count | 10³/µL | 6 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| MCV | 10 × Hematocrit ÷ Red cell count | 10 × 45 ÷ 5 | 90 fL |
| Urine albumin / creatinine | 100 × Spot urine albumin ÷ Spot urine creatinine | 100 × 9 ÷ 120 | 7.5 mg/g |
| QTc (Bazett) | QT interval on a resting ECG ÷ √(60 ÷ Heart rate on the same ECG) | 390 ÷ √(60 ÷ 68) | 415.19 ms |
| Arm muscle estimate | Upper arm circumference − π × Triceps skinfold ÷ 10 | 32 − π × 13 ÷ 10 | 27.916 cm |
| Adjusted calcium | Total calcium + 0.8 × (4 − Serum albumin) | 9.4 + 0.8 × (4 − 4.2) | 9.24 mg/dL |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | Resting pulse | beats/min | 68 | −0.017489 | 5/5 |
| f2 | Upper arm circumference | cm | 32 | +0.007091 | 5/5 |
| f3 | Peak flow | L/min | 520 | +0.032690 | 5/5 |
| f4 | HbA1c | % | 5.3 | −0.004571 | 3/5 |
| f5 | Hematocrit | % | 45 | +0.000615 | 5/5 |
| f6 | Red cell count | million/µL | 5 | −0.003938 | 5/5 |
| f7 | MCV | fL | 90 | −0.001977 | 5/5 |
| f8 | Red cell width, CV | % | 13 | +0.045046 | 5/5 |
| f9 | White cell count | 10³/µL | 6 | −0.019266 | 5/5 |
| f10 | Serum creatinine | mg/dL | 1 | 0.000000 | 2/5 |
| f11 | Blood urea nitrogen | mg/dL | 16 | −0.027241 | 5/5 |
| f12 | Total calcium | mg/dL | 9.4 | −0.000391 | 5/5 |
| f13 | Urine albumin / creatinine | mg/g | 7.5 | +0.028245 | 5/5 |
| f14 | Alkaline phosphatase | U/L | 74 | +0.008393 | 3/5 |
| f15 | Serum albumin | g/dL | 4.2 | +0.034613 | 5/5 |
| f16 | Total protein | g/dL | 7.2 | 0.000000 | 5/5 |
| f17 | GGT | U/L | 21 | −0.015592 | 5/5 |
| f18 | Triceps skinfold | mm | 13 | −0.003263 | 5/5 |
| f19 | QTc (Bazett) | ms | 415.19 | −0.052964 | 4/5 |
| f20 | QT interval | ms | 390 | +0.007729 | 4/5 |
| f21 | Prothrombin time | s | 12 | −0.023250 | 2/5 |
| f22 | C-reactive protein | mg/L | 1.2 | −0.029247 | 5/5 |
| f23 | Spot urine albumin | mg/L | 9 | −0.000138 | 5/5 |
| f24 | Arm muscle estimate | cm | 27.916 | +0.006909 | 5/5 |
| f25 | Adjusted calcium | mg/dL | 9.24 | +0.012386 | 5/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 72.50413 | 12.30929 | 34 to 220 | 54, 64, 72, 80, 96 |
| f2 | identity | 33.34234 | 4.021333 | 17.6 to 65.1 | 27.2, 30.7, 33.1, 35.7, 40.4 |
| f3 | identity | 554.1735 | 128.4223 | 53.16 to 1141.44 | 310, 481.8, 567.3, 641.28, 744.18 |
| f4 | ln | 1.703604 | 0.1372277 | 3.2 to 18 | 4.7, 5.1, 5.4, 5.7, 7.1 |
| f5 | identity | 44.70465 | 3.223153 | 19 to 68 | 39.2, 42.8, 44.9, 46.9, 49.95 |
| f6 | identity | 4.960415 | 0.4164805 | 2.14 to 7.98 | 4.26, 4.7, 4.97, 5.23, 5.63 |
| f7 | identity | 90.26385 | 4.898179 | 58.5586 to 145.062 | 82.707, 87.276, 90.177, 93.191, 98.265 |
| f8 | ln | 2.542876 | 0.06398341 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f9 | identity | 7.316984 | 2.096468 | 1.5 to 99.99 | 4.5, 5.8, 7, 8.45, 11.1 |
| f10 | identity | 1.019432 | 0.2225554 | 0.1 to 17.3924 | 0.74, 0.872, 1, 1.1, 1.4 |
| f11 | identity | 14.30604 | 4.646854 | 2 to 108 | 8, 11, 14, 17, 23 |
| f12 | identity | 9.470996 | 0.3824857 | 6.5 to 12.7 | 8.8, 9.2, 9.5, 9.7, 10.1 |
| f13 | ln | 1.846195 | 1.096965 | 0.0985222 to 9.25000e+04 | 1.7647, 3.5294, 5.1402, 9.0369, 51.601 |
| f14 | identity | 72.95406 | 22.11627 | 14 to 1378 | 43, 57, 70, 85, 113 |
| f15 | identity | 4.427316 | 0.3459836 | 0.9 to 6.1 | 3.9, 4.2, 4.4, 4.7, 5 |
| f16 | identity | 7.241787 | 0.4694622 | 4.6 to 11 | 6.5, 6.9, 7.2, 7.5, 8 |
| f17 | identity | 34.02315 | 33.89875 | 4 to 2274 | 11, 17, 24, 37, 89 |
| f18 | identity | 13.90135 | 6.60613 | 2 to 61 | 5.5, 9, 12.5, 17, 26.9 |
| f19 | identity | 428.7131 | 23.88417 | 306 to 558 | 392.23, 412.39, 427.58, 443.39, 470.65 |
| f20 | identity | 402.1901 | 32.4794 | 300 to 550 | 352, 380, 400, 423, 459 |
| f21 | identity | 13.78571 | 2.865274 | 11.1 to 22 | 11.1, 11.7, 12.85, 14.6, 22 |
| f22 | ln | 0.6428404 | 1.054064 | 0.04 to 200 | 0.3, 1, 2.1, 3.1, 11 |
| f23 | identity | 27.56727 | 114.5917 | 0.2 to 1.69200e+04 | 1.1, 38.85, 76.6 |
| f24 | identity | 28.65739 | 3.000362 | 12.3319 to 45.9363 | 23.818, 26.687, 28.608, 30.596, 33.69 |
| f25 | identity | 9.152461 | 0.3328925 | 6.84 to 12.08 | 8.6, 8.94, 9.16, 9.36, 9.7 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | -0.036347, -0.029243, 0, 0.048616, 0.181161 | 0.000000, 0.109437 |
| f2 | 0.096974, 0.023662, 0, 0.011333, 0.106774 | 0.094570, 0.098911 |
| f3 | 0.270818, 0.062820, 0, -0.046367, -0.061325 | 0.176796, 0.000000 |
| f4 | -0.014634, -0.011311, 0, 0.017286, 0.135630 | 0.000000, 0.085024 |
| f5 | 0.010343, -0.005815, 0, 0.017584, 0.059745 | 0.020789, 0.048482 |
| f6 | 0.162323, 0.046710, 0, -0.025897, -0.034132 | 0.119533, 0.000000 |
| f7 | -0.033375, -0.024984, 0, 0.041028, 0.132536 | 0.000000, 0.093905 |
| f8 | -0.037460, -0.029698, 0, 0.058135, 0.246014 | 0.000000, 0.149458 |
| f9 | -0.025911, -0.021570, 0, 0.043561, 0.144824 | 0.000000, 0.084177 |
| f10 | 0.180740, 0.061163, 0, -0.055505, 0.072686 | 0.231152, 0.183270 |
| f11 | 0.123391, 0.055526, 0, -0.037182, -0.054308 | 0.108764, 0.000000 |
| f12 | 0.021675, 0.003064, 0, 0.005537, 0.032386 | 0.020909, 0.030036 |
| f13 | -0.026915, -0.018989, 0, 0.044683, 0.242408 | 0.000000, 0.136344 |
| f14 | -0.022250, -0.018558, 0, 0.036435, 0.129118 | 0.000000, 0.078332 |
| f15 | 0.104484, 0.034613, 0, -0.029648, -0.034728 | 0.085812, 0.000000 |
| f16 | -0.029940, -0.023700, 0, 0.040339, 0.134824 | 0.000000, 0.095421 |
| f17 | -0.017592, -0.017123, -0.013744, 0, 0.118319 | 0.000000, 0.092002 |
| f18 | 0.069837, 0.030569, 0, -0.017313, 0.024996 | 0.077021, 0.044550 |
| f19 | -0.081894, -0.062188, 0, 0.064184, 0.238215 | 0.000000, 0.172500 |
| f20 | 0.048949, 0.016785, 0, -0.013131, -0.017643 | 0.039955, 0.000000 |
| f21 | -0.024097, -0.023838, -0.019309, 0, 0.195569 | 0.000000, 0.091835 |
| f22 | -0.048022, -0.035684, 0, 0.027503, 0.139587 | 0.000000, 0.099492 |
| f23 | -0.000139, 0, 0.000695 | 0.000000, 0.002531 |
| f24 | 0.108775, 0.030938, 0, 0.024228, 0.196227 | 0.086974, 0.201853 |
| f25 | -0.032172, -0.024221, 0, 0.033827, 0.107162 | 0.000000, 0.075760 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 4 readings. The score could be evaluated in 7,146 internal holdout participants, with C = 0.643  (0.610, 0.675). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
