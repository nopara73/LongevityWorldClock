# Women · 12 inputs, 15 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#bends/women) · [Input definitions](measurements.md)

1,102 holdout participants had every measurement. On these people the C-index was **0.611  (0.534, 0.682)**. The interval is a 95% confidence interval. **[Unsuitable during pregnancy](interpretation.md#pregnancy).** Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.600  (0.576, 0.624)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Waist circumference}) + g_{2}(\text{Upper arm circumference}) \\
&{}+ g_{3}(\text{Thigh circumference}) + g_{4}(\text{Peak expiratory flow}) \\
&{}+ g_{5}(\text{Glycated hemoglobin}) + g_{6}(\text{Hematocrit}) \\
&{}+ g_{7}(\text{Red cell count}) + g_{8}(\text{Mean corpuscular volume}) \\
&{}+ g_{9}(\text{Red cell distribution width}) + g_{10}(\text{Serum creatinine}) \\
&{}+ g_{11}(\text{Alkaline phosphatase}) + g_{12}(\text{Gamma-glutamyltransferase}) \\
&{}+ g_{13}(\text{Triceps skinfold}) + g_{14}(\text{Mid-arm muscle circumference}) \\
&{}+ g_{15}(\text{Waist-to-thigh ratio})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-27.8/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.0876560** and a reading of **20.9 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Glycated hemoglobin | % | 5.3 |
| Alkaline phosphatase | U/L | 74 |
| Upper arm circumference | cm | 28 |
| Serum creatinine | mg/dL | 0.8 |
| Gamma-glutamyltransferase | U/L | 21 |
| Hematocrit | % | 40 |
| Peak expiratory flow | L/min | 410 |
| Red cell count | million/µL | 4.48 |
| Red cell distribution width, CV | % | 13 |
| Thigh circumference | cm | 53 |
| Triceps skinfold | mm | 19 |
| Waist circumference | cm | 78 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| MCV | 10 × Hematocrit ÷ Red cell count | 10 × 40 ÷ 4.48 | 89.286 fL |
| Arm muscle estimate | Upper arm circumference − π × Triceps skinfold ÷ 10 | 28 − π × 19 ÷ 10 | 22.031 cm |
| Waist / thigh | Waist circumference ÷ Thigh circumference | 78 ÷ 53 | 1.4717 ratio |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Waist | cm | 78 | −0.047744 | 3/5 |
| g2 | Upper arm circumference | cm | 28 | +0.015581 | 5/5 |
| g3 | Thigh circumference | cm | 53 | +0.001706 | 3/5 |
| g4 | Peak flow | L/min | 410 | −0.007842 | 5/5 |
| g5 | HbA1c | % | 5.3 | 0.000000 | 5/5 |
| g6 | Hematocrit | % | 40 | 0.000000 | 3/5 |
| g7 | Red cell count | million/µL | 4.48 | +0.001636 | 5/5 |
| g8 | MCV | fL | 89.286 | −0.016736 | 3/5 |
| g9 | Red cell width, CV | % | 13 | +0.039811 | 5/5 |
| g10 | Serum creatinine | mg/dL | 0.8 | −0.013596 | 5/5 |
| g11 | Alkaline phosphatase | U/L | 74 | +0.016371 | 5/5 |
| g12 | GGT | U/L | 21 | −0.010629 | 5/5 |
| g13 | Triceps skinfold | mm | 19 | +0.010435 | 5/5 |
| g14 | Arm muscle estimate | cm | 22.031 | −0.019462 | 5/5 |
| g15 | Waist / thigh | ratio | 1.4717 | −0.057184 | 3/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 93.0124 | 16.00653 | 39 to 176.7 | 70.5, 81, 91, 103, 122.3 |
| g2 | identity | 31.30861 | 5.069915 | 15.5 to 67.2 | 24.3, 27.7, 30.5, 34.2, 40.7 |
| g3 | identity | 52.32979 | 7.241746 | 27.5 to 100 | 42.4, 47.2, 51.3, 56.4, 66.2 |
| g4 | identity | 390.5907 | 95.74285 | 37.56 to 784.32 | 218.52, 331.5, 398.58, 456.06, 536.4 |
| g5 | ln | 1.694831 | 0.1368926 | 2 to 17.8 | 4.6, 5.044, 5.3, 5.7, 6.9 |
| g6 | identity | 39.97384 | 3.254268 | 16.3 to 63 | 34.7, 38, 40, 42, 45.2 |
| g7 | identity | 4.457081 | 0.3826608 | 1.69 to 6.7 | 3.84, 4.2, 4.45, 4.7, 5.11 |
| g8 | identity | 89.76253 | 5.645815 | 50.5938 to 139.665 | 80.46, 86.702, 90.04, 93.22, 98.356 |
| g9 | ln | 2.557284 | 0.08420529 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g10 | identity | 0.799476 | 0.1902465 | 0.26 to 15.4186 | 0.5522, 0.68, 0.776, 0.9, 1.1 |
| g11 | identity | 70.94006 | 24.48569 | 7 to 907 | 39, 54, 67, 83, 117 |
| g12 | identity | 23.25838 | 24.11223 | 3 to 1154 | 8, 12, 16, 24, 59 |
| g13 | identity | 24.50518 | 8.302696 | 3 to 65 | 11.8, 18.4, 24, 30, 38.8 |
| g14 | identity | 23.04162 | 3.008273 | 5.11947 to 54.0053 | 18.96, 20.961, 22.592, 24.623, 28.649 |
| g15 | identity | 1.744983 | 0.2134687 | 1.05277 to 3.17241 | 1.4442, 1.5875, 1.7196, 1.8762, 2.134 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | -0.051159, -0.041789, 0, 0.049170, 0.117537 | 0.000000, 0.055132 |
| g2 | 0.095067, 0.019534, 0, 0.004364, 0.086095 | 0.132935, 0.080802 |
| g3 | 0.082439, 0.016739, 0, 0.015422, 0.100710 | 0.115985, 0.073675 |
| g4 | 0.239790, 0.045742, 0, -0.036569, -0.029322 | 0.198230, 0.031041 |
| g5 | -0.016765, -0.011039, 0, 0.016073, 0.207521 | 0.000000, 0.178097 |
| g6 | 0.072984, 0.003329, 0, 0.027973, 0.261034 | 0.088202, 0.295751 |
| g7 | 0.172744, -0.012925, 0, -0.002712, 0.020630 | 0.267432, 0.036160 |
| g8 | 0.018160, -0.054862, 0, 0.077672, 0.198745 | 0.116113, 0.130100 |
| g9 | -0.071310, -0.056176, 0, 0.092055, 0.287575 | 0.000000, 0.134767 |
| g10 | 0.122094, 0.064024, 0, -0.028926, 0.187912 | 0.071906, 0.279442 |
| g11 | -0.028675, -0.025139, 0, 0.043712, 0.246877 | 0.005551, 0.173607 |
| g12 | -0.018269, -0.022383, -0.021685, 0, 0.205456 | 0.029946, 0.165699 |
| g13 | 0.269567, 0.018761, 0, -0.067215, -0.073328 | 0.404228, 0.033003 |
| g14 | 0.061846, -0.031944, 0, 0.088504, 0.265650 | 0.194261, 0.130057 |
| g15 | -0.057255, -0.047217, 0, 0.074147, 0.163502 | 0.000000, 0.064135 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 4 readings. The score could be evaluated in 7,595 internal holdout participants, with C = 0.592  (0.555, 0.628). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
