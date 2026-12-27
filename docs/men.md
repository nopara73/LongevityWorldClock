# Men · 20 inputs, 22 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#years/men) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#bends/men) · [Input definitions](measurements.md)

434 holdout participants had every measurement. On these people the C-index was **0.666  (0.605, 0.723)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.656  (0.632, 0.679)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Mean systolic blood pressure}) + f_{2}(\text{Resting pulse}) \\
&{}+ f_{3}(\text{Upper arm circumference}) + f_{4}(\text{Peak expiratory flow}) \\
&{}+ f_{5}(\text{Glycated hemoglobin}) + f_{6}(\text{Hematocrit}) \\
&{}+ f_{7}(\text{Red cell count}) + f_{8}(\text{Mean corpuscular volume}) \\
&{}+ f_{9}(\text{Red cell distribution width}) + f_{10}(\text{White cell count}) \\
&{}+ f_{11}(\text{Blood urea nitrogen}) + f_{12}(\text{Total calcium}) \\
&{}+ f_{13}(\text{Urine albumin-to-creatinine ratio}) \\
&{}+ f_{14}(\text{Alkaline phosphatase}) + f_{15}(\text{Serum albumin}) \\
&{}+ f_{16}(\text{Total protein}) + f_{17}(\text{Gamma-glutamyltransferase}) \\
&{}+ f_{18}(\text{Rate-corrected QT interval}) + f_{19}(\text{QT interval}) \\
&{}+ f_{20}(\text{C-reactive protein}) + f_{21}(\text{Spot urine albumin}) \\
&{}+ f_{22}(\text{Albumin-adjusted calcium})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-27.7/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **+0.0180960** and a reading of **25.6 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#years/men) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Glycated hemoglobin | % | 5.3 |
| Serum albumin | g/dL | 4.2 |
| Alkaline phosphatase | U/L | 74 |
| Upper arm circumference | cm | 32 |
| Blood urea nitrogen | mg/dL | 16 |
| Total calcium | mg/dL | 9.4 |
| C-reactive protein | mg/L | 1.2 |
| Heart rate on the same ECG | beats/min | 68 |
| Gamma-glutamyltransferase | U/L | 21 |
| Hematocrit | % | 45 |
| Peak expiratory flow | L/min | 520 |
| Resting pulse | beats/min | 68 |
| QT interval on a resting ECG | ms | 390 |
| Red cell count | million/µL | 5 |
| Red cell distribution width, CV | % | 13 |
| Mean seated systolic pressure | mmHg | 122 |
| Total protein | g/dL | 7.2 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| White cell count | 10³/µL | 6 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| MCV | 10 × Hematocrit ÷ Red cell count | 10 × 45 ÷ 5 | 90 fL |
| Urine albumin / creatinine | 100 × Spot urine albumin ÷ Spot urine creatinine | 100 × 9 ÷ 120 | 7.5 mg/g |
| QTc (Bazett) | QT interval on a resting ECG ÷ √(60 ÷ Heart rate on the same ECG) | 390 ÷ √(60 ÷ 68) | 415.19 ms |
| Adjusted calcium | Total calcium + 0.8 × (4 − Serum albumin) | 9.4 + 0.8 × (4 − 4.2) | 9.24 mg/dL |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | Systolic pressure | mmHg | 122 | −0.001155 | 3/5 |
| f2 | Resting pulse | beats/min | 68 | −0.015937 | 5/5 |
| f3 | Upper arm circumference | cm | 32 | +0.009068 | 5/5 |
| f4 | Peak flow | L/min | 520 | +0.025334 | 5/5 |
| f5 | HbA1c | % | 5.3 | −0.004351 | 5/5 |
| f6 | Hematocrit | % | 45 | +0.000342 | 5/5 |
| f7 | Red cell count | million/µL | 5 | −0.001832 | 5/5 |
| f8 | MCV | fL | 90 | −0.001100 | 5/5 |
| f9 | Red cell width, CV | % | 13 | +0.039764 | 5/5 |
| f10 | White cell count | 10³/µL | 6 | −0.012417 | 5/5 |
| f11 | Blood urea nitrogen | mg/dL | 16 | −0.022473 | 4/5 |
| f12 | Total calcium | mg/dL | 9.4 | −0.000445 | 4/5 |
| f13 | Urine albumin / creatinine | mg/g | 7.5 | +0.028827 | 5/5 |
| f14 | Alkaline phosphatase | U/L | 74 | +0.008517 | 4/5 |
| f15 | Serum albumin | g/dL | 4.2 | +0.024345 | 5/5 |
| f16 | Total protein | g/dL | 7.2 | 0.000000 | 5/5 |
| f17 | GGT | U/L | 21 | −0.018458 | 5/5 |
| f18 | QTc (Bazett) | ms | 415.19 | −0.030861 | 4/5 |
| f19 | QT interval | ms | 390 | +0.007908 | 4/5 |
| f20 | C-reactive protein | mg/L | 1.2 | −0.025837 | 5/5 |
| f21 | Spot urine albumin | mg/L | 9 | −0.000408 | 5/5 |
| f22 | Adjusted calcium | mg/dL | 9.24 | +0.009266 | 4/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 126.4364 | 17.27284 | 64.6667 to 254.667 | 103.33, 114.67, 124, 135.33, 159.33 |
| f2 | identity | 72.50418 | 12.30929 | 34 to 220 | 54, 64, 72, 80, 96 |
| f3 | identity | 33.34232 | 4.021327 | 17.6 to 65.1 | 27.2, 30.7, 33.1, 35.7, 40.4 |
| f4 | identity | 554.172 | 128.4225 | 53.16 to 1141.44 | 310, 481.8, 567.3, 641.28, 744.18 |
| f5 | ln | 1.703604 | 0.1372277 | 3.2 to 18 | 4.7, 5.1, 5.4, 5.7, 7.1 |
| f6 | identity | 44.70467 | 3.223151 | 19 to 68 | 39.2, 42.8, 44.9, 46.9, 49.95 |
| f7 | identity | 4.960418 | 0.4164803 | 2.14 to 7.98 | 4.26, 4.7, 4.97, 5.23, 5.63 |
| f8 | identity | 90.26384 | 4.898181 | 58.5586 to 145.062 | 82.707, 87.276, 90.177, 93.191, 98.265 |
| f9 | ln | 2.542876 | 0.06398348 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f10 | identity | 7.316992 | 2.09647 | 1.5 to 99.99 | 4.5, 5.8, 7, 8.45, 11.1 |
| f11 | identity | 14.30607 | 4.646858 | 2 to 108 | 8, 11, 14, 17, 23 |
| f12 | identity | 9.470997 | 0.3824871 | 6.5 to 12.7 | 8.8, 9.2, 9.5, 9.7, 10.1 |
| f13 | ln | 1.846192 | 1.096967 | 0.0985222 to 9.25000e+04 | 1.7647, 3.5294, 5.1402, 9.0369, 51.601 |
| f14 | identity | 72.95428 | 22.11632 | 14 to 1378 | 43, 57, 70, 85, 113 |
| f15 | identity | 4.427316 | 0.3459844 | 0.9 to 6.1 | 3.9, 4.2, 4.4, 4.7, 5 |
| f16 | identity | 7.241789 | 0.4694624 | 4.6 to 11 | 6.5, 6.9, 7.2, 7.5, 8 |
| f17 | identity | 34.0233 | 33.8989 | 4 to 2274 | 11, 17, 24, 37, 89 |
| f18 | identity | 428.7131 | 23.88417 | 306 to 558 | 392.23, 412.39, 427.58, 443.39, 470.65 |
| f19 | identity | 402.1901 | 32.4794 | 300 to 550 | 352, 380, 400, 423, 459 |
| f20 | ln | 0.6428404 | 1.054064 | 0.04 to 200 | 0.3, 1, 2.1, 3.1, 11 |
| f21 | identity | 27.56727 | 114.5918 | 0.2 to 1.69200e+04 | 1.1, 38.85, 76.6 |
| f22 | identity | 9.152463 | 0.3328937 | 6.84 to 12.08 | 8.6, 8.94, 9.16, 9.36, 9.7 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | -0.000692, -0.003113, 0, 0.012159, 0.066387 | 0.005779, 0.045233 |
| f2 | -0.032526, -0.026311, 0, 0.046803, 0.180410 | 0.000000, 0.111282 |
| f3 | 0.121633, 0.031224, 0, 0.018756, 0.118227 | 0.114381, 0.097537 |
| f4 | 0.185622, 0.049579, 0, -0.026540, -0.034109 | 0.109183, 0.000000 |
| f5 | -0.012714, -0.010535, 0, 0.016926, 0.134465 | 0.001867, 0.084591 |
| f6 | 0.051467, 0.003656, 0, 0.014632, 0.059386 | 0.052974, 0.053020 |
| f7 | 0.141348, 0.031267, 0, -0.006531, 0.017666 | 0.119781, 0.034344 |
| f8 | -0.012951, -0.011934, 0, 0.027101, 0.101328 | 0.003495, 0.078995 |
| f9 | -0.032396, -0.025715, 0, 0.051489, 0.223680 | 0.000000, 0.137990 |
| f10 | -0.016545, -0.013850, 0, 0.029618, 0.093998 | 0.000000, 0.052328 |
| f11 | 0.128545, 0.054674, 0, -0.029524, -0.031159 | 0.120175, 0.011312 |
| f12 | 0.032473, 0.004658, 0, 0.007418, 0.044823 | 0.031351, 0.042066 |
| f13 | -0.027376, -0.019338, 0, 0.045211, 0.225080 | 0.000000, 0.120301 |
| f14 | -0.022270, -0.018599, 0, 0.037125, 0.131461 | 0.000000, 0.079646 |
| f15 | 0.088047, 0.024345, 0, -0.012413, -0.013817 | 0.081627, 0.000000 |
| f16 | -0.003073, -0.008039, 0, 0.025585, 0.105522 | 0.009742, 0.084524 |
| f17 | -0.020853, -0.020291, -0.016246, 0, 0.131926 | 0.000000, 0.101483 |
| f18 | -0.045258, -0.035471, 0, 0.054410, 0.171869 | 0.000000, 0.108317 |
| f19 | 0.056160, 0.017675, 0, -0.013484, -0.018152 | 0.049029, 0.000000 |
| f20 | -0.040660, -0.030947, 0, 0.028075, 0.149486 | 0.000000, 0.109030 |
| f21 | -0.000412, 0, 0.002061 | 0.000000, 0.007506 |
| f22 | -0.021608, -0.016482, 0, 0.026211, 0.087802 | 0.000000, 0.064585 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 4 readings. The score could be evaluated in 7,146 internal holdout participants, with C = 0.643  (0.610, 0.675). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
