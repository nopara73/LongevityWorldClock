# Men · 7 inputs, 6 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#years/men) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#bends/men) · [Input definitions](measurements.md)

1,819 holdout participants had every measurement. On these people the C-index was **0.678  (0.616, 0.734)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.682  (0.644, 0.718)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Waist circumference}) + f_{2}(\text{Peak expiratory flow}) \\
&{}+ f_{3}(\text{Red cell distribution width}) \\
&{}+ f_{4}(\text{Urine albumin-to-creatinine ratio}) + f_{5}(\text{Serum albumin}) \\
&{}+ f_{6}(\text{Waist-to-thigh ratio})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.11/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **+0.3411614** and a reading of **46.6 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#years/men) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Peak expiratory flow | L/min | 520 |
| Red cell distribution width, CV | % | 13 |
| Thigh circumference | cm | 55 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| Waist circumference | cm | 90 |

## How the curves add up

For the urine albumin-to-creatinine ratio in mg/g, multiply urine albumin in mg/L by 100 and divide by urine creatinine in mg/dL. Divide waist by mid-thigh circumference in cm. Use L/min for peak flow.

Each row adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | Waist | cm | 90 | +0.005158 | 4/5 |
| f2 | Peak flow | L/min | 520 | +0.098027 | 4/5 |
| f3 | Red cell width, CV | % | 13 | +0.133359 | 5/5 |
| f4 | Urine albumin / creatinine | mg/g | 7.5 | +0.117761 | 5/5 |
| f5 | Serum albumin | g/dL | 4.2 | +0.097915 | 5/5 |
| f6 | Waist / thigh | ratio | 1.6364 | −0.111059 | 2/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 99.0651 | 14.8176 | 55.5 to 178.2 | 77.2, 88.7, 97.6, 107.7, 125.9 |
| f2 | identity | 564.4838 | 121.2109 | 53.16 to 1141.44 | 348.6, 494.4, 575.46, 645.36, 747.48 |
| f3 | ln | 2.542777 | 0.06381712 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f4 | ln | 1.84635 | 1.097085 | 0.0985222 to 9.25000e+04 | 1.7647, 3.5294, 5.1402, 9.0411, 51.601 |
| f5 | identity | 4.376541 | 0.3183715 | 0.9 to 6.1 | 3.8, 4.2, 4.4, 4.6, 4.9 |
| f6 | identity | 1.848438 | 0.1967832 | 1.01902 to 3.67692 | 1.5462, 1.7045, 1.8369, 1.9785, 2.1962 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | 0.030845, 0.007122, 0, 0.018583, 0.123018 | 0.034029, 0.101256 |
| f2 | 0.474681, 0.148133, 0, -0.092637, -0.122309 | 0.285011, 0.000000 |
| f3 | -0.119028, -0.093929, 0, 0.170691, 0.680546 | 0.000000, 0.397856 |
| f4 | -0.117541, -0.082732, 0, 0.181304, 0.766818 | 0.000000, 0.365764 |
| f5 | 0.470837, 0.097915, 0, -0.046902, -0.060406 | 0.339616, 0.000000 |
| f6 | -0.115161, -0.092962, 0, 0.138957, 0.329229 | 0.000000, 0.162564 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 5 readings. The score could be evaluated in 6,914 internal holdout participants, with C = 0.660  (0.612, 0.704). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
