# Men · 17 inputs, 18 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#years/men) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#bends/men) · [Input definitions](measurements.md)

1,901 holdout participants had every measurement. On these people the C-index was **0.640  (0.567, 0.706)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.654  (0.630, 0.677)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Mean systolic blood pressure}) + f_{2}(\text{Resting pulse}) \\
&{}+ f_{3}(\text{Mid-upper arm circumference}) \\
&{}+ f_{4}(\text{Baseline peak expiratory flow}) + f_{5}(\text{Glycated hemoglobin}) \\
&{}+ f_{6}(\text{Hematocrit}) + f_{7}(\text{Red cell count}) \\
&{}+ f_{8}(\text{Mean corpuscular volume}) \\
&{}+ f_{9}(\text{Red cell distribution width (CV)}) \\
&{}+ f_{10}(\text{White blood cell count}) + f_{11}(\text{Blood urea nitrogen}) \\
&{}+ f_{12}(\text{Spot urine albumin-to-creatinine ratio}) \\
&{}+ f_{13}(\text{Alkaline phosphatase}) + f_{14}(\text{Serum albumin}) \\
&{}+ f_{15}(\text{Total serum protein}) + f_{16}(\text{Gamma-glutamyltransferase}) \\
&{}+ f_{17}(\text{C-reactive protein}) + f_{18}(\text{Spot urine albumin})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-28.1/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **+0.0176599** and a reading of **25.0 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#years/men) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Glycated hemoglobin | % | 5.3 |
| Serum albumin | g/dL | 4.2 |
| Alkaline phosphatase | U/L | 74 |
| Mid-upper arm circumference | cm | 32 |
| Blood urea nitrogen | mg/dL | 16 |
| C-reactive protein | mg/L | 1.2 |
| Gamma-glutamyltransferase | U/L | 21 |
| Hematocrit | % | 45 |
| Baseline peak expiratory flow | L/min | 520 |
| Resting pulse | beats/min | 68 |
| Red cell count | million/µL | 5 |
| Red cell distribution width (RDW-CV) | % | 13 |
| Mean seated systolic pressure | mmHg | 122 |
| Total serum protein | g/dL | 7.2 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| White blood cell count | 10³/µL | 6 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| MCV | 10 × Hematocrit ÷ Red cell count | 10 × 45 ÷ 5 | 90 fL |
| Spot urine ACR | 100 × Spot urine albumin ÷ Spot urine creatinine | 100 × 9 ÷ 120 | 7.5 mg/g |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | Systolic pressure | mmHg | 122 | −0.001384 | 3/5 |
| f2 | Resting pulse | beats/min | 68 | −0.016544 | 5/5 |
| f3 | Mid-upper arm circumference | cm | 32 | +0.010688 | 5/5 |
| f4 | Baseline peak flow | L/min | 520 | +0.026189 | 5/5 |
| f5 | HbA1c | % | 5.3 | −0.004045 | 5/5 |
| f6 | Hematocrit | % | 45 | +0.000360 | 5/5 |
| f7 | Red cell count | million/µL | 5 | −0.001836 | 5/5 |
| f8 | MCV | fL | 90 | −0.001121 | 5/5 |
| f9 | RDW-CV | % | 13 | +0.042656 | 5/5 |
| f10 | White cell count | 10³/µL | 6 | −0.025768 | 5/5 |
| f11 | Blood urea nitrogen | mg/dL | 16 | −0.020166 | 4/5 |
| f12 | Spot urine ACR | mg/g | 7.5 | +0.029533 | 5/5 |
| f13 | Alkaline phosphatase | U/L | 74 | +0.009003 | 4/5 |
| f14 | Serum albumin | g/dL | 4.2 | +0.016959 | 5/5 |
| f15 | Total serum protein | g/dL | 7.2 | 0.000000 | 4/5 |
| f16 | GGT | U/L | 21 | −0.018940 | 5/5 |
| f17 | C-reactive protein | mg/L | 1.2 | −0.027153 | 5/5 |
| f18 | Spot urine albumin | mg/L | 9 | −0.000771 | 5/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 126.4365 | 17.27289 | 64.6667 to 254.667 | 103.33, 114.67, 124, 135.33, 159.33 |
| f2 | identity | 72.50428 | 12.3093 | 34 to 220 | 54, 64, 72, 80, 96 |
| f3 | identity | 33.34231 | 4.021323 | 17.6 to 65.1 | 27.2, 30.7, 33.1, 35.7, 40.4 |
| f4 | identity | 554.172 | 128.4225 | 53.16 to 1141.44 | 310, 481.8, 567.3, 641.28, 744.18 |
| f5 | ln | 1.703605 | 0.1372276 | 3.2 to 18 | 4.7, 5.1, 5.4, 5.7, 7.1 |
| f6 | identity | 44.70464 | 3.223151 | 19 to 68 | 39.2, 42.8, 44.9, 46.9, 49.95 |
| f7 | identity | 4.960416 | 0.4164806 | 2.14 to 7.98 | 4.26, 4.7, 4.97, 5.23, 5.63 |
| f8 | identity | 90.26382 | 4.898191 | 58.5586 to 145.062 | 82.707, 87.276, 90.177, 93.191, 98.265 |
| f9 | ln | 2.542877 | 0.06398351 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f10 | identity | 7.316997 | 2.096472 | 1.5 to 99.99 | 4.5, 5.8, 7, 8.45, 11.1 |
| f11 | identity | 14.30604 | 4.646863 | 2 to 108 | 8, 11, 14, 17, 23 |
| f12 | ln | 1.846191 | 1.096966 | 0.0985222 to 9.25000e+04 | 1.7647, 3.5294, 5.1402, 9.0369, 51.601 |
| f13 | identity | 72.95393 | 22.11623 | 14 to 1378 | 43, 57, 70, 85, 113 |
| f14 | identity | 4.427311 | 0.3459845 | 0.9 to 6.1 | 3.9, 4.2, 4.4, 4.7, 5 |
| f15 | identity | 7.241777 | 0.4694603 | 4.6 to 11 | 6.5, 6.9, 7.2, 7.5, 8 |
| f16 | identity | 34.02325 | 33.89898 | 4 to 2274 | 11, 17, 24, 37, 89 |
| f17 | ln | 0.6428482 | 1.054056 | 0.04 to 200 | 0.3, 1, 2.1, 3.1, 11 |
| f18 | identity | 27.56707 | 114.5912 | 0.2 to 1.69200e+04 | 1.1, 38.85, 76.6 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | -0.001953, -0.003967, 0, 0.013972, 0.074822 | 0.005377, 0.050613 |
| f2 | -0.033871, -0.027373, 0, 0.048511, 0.190131 | 0.000000, 0.118614 |
| f3 | 0.143380, 0.036766, 0, 0.022071, 0.141233 | 0.134946, 0.117195 |
| f4 | 0.193146, 0.051372, 0, -0.027141, -0.034844 | 0.113879, 0.000000 |
| f5 | -0.009133, -0.009413, 0, 0.016352, 0.135653 | 0.006365, 0.086646 |
| f6 | 0.054073, 0.003749, 0, 0.015217, 0.061185 | 0.055833, 0.054353 |
| f7 | 0.148162, 0.032175, 0, -0.006180, 0.019863 | 0.126592, 0.036605 |
| f8 | -0.011915, -0.011955, 0, 0.027861, 0.104700 | 0.004925, 0.081854 |
| f9 | -0.035029, -0.027791, 0, 0.055174, 0.237817 | 0.000000, 0.146060 |
| f10 | -0.034525, -0.028806, 0, 0.058716, 0.183100 | 0.000000, 0.100569 |
| f11 | 0.122249, 0.051379, 0, -0.026077, -0.021371 | 0.115628, 0.016063 |
| f12 | -0.027896, -0.019711, 0, 0.046438, 0.236074 | 0.000000, 0.127789 |
| f13 | -0.023499, -0.019628, 0, 0.039423, 0.141365 | 0.000000, 0.086425 |
| f14 | 0.063245, 0.016959, 0, -0.006839, -0.005772 | 0.059620, 0.002292 |
| f15 | 0.000256, -0.007634, 0, 0.027659, 0.115802 | 0.013779, 0.093412 |
| f16 | -0.021380, -0.020808, -0.016681, 0, 0.137800 | 0.000000, 0.106336 |
| f17 | -0.042773, -0.032537, 0, 0.029422, 0.156757 | 0.000000, 0.114387 |
| f18 | -0.000778, 0, 0.003892 | 0.000000, 0.014178 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 4 readings. The score could be evaluated in 7,146 internal holdout participants, with C = 0.643  (0.610, 0.675). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
