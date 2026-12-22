# Men · 6 inputs, 5 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#years/men) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#bends/men) · [Input definitions](measurements.md)

3,474 holdout participants had every measurement. On these people the C-index was **0.677  (0.626, 0.723)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.641  (0.616, 0.666)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Forced expiratory volume in one second}) \\
&{}+ f_{2}(\text{Peak expiratory flow}) + f_{3}(\text{Red cell distribution width}) \\
&{}+ f_{4}(\text{Urine albumin-to-creatinine ratio}) + f_{5}(\text{Serum albumin})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-22.12/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **+0.2811277** and a reading of **51.8 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#years/men) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Forced expiratory volume in 1 second | L | 3.7 |
| Peak expiratory flow | L/min | 520 |
| Red cell distribution width, CV | % | 13 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |

## How the curves add up

Multiply urine albumin in mg/L by 100 and divide by urine creatinine in mg/dL. Divide waist by thigh using centimetres for both. Estimate mid-arm muscle circumference in cm by subtracting π times the triceps skinfold in mm divided by 10 from arm circumference in cm.

Each row adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | FEV1 | L | 3.7 | +0.012956 | 5/5 |
| f2 | Peak flow | L/min | 520 | +0.042797 | 3/5 |
| f3 | Red cell width, CV | % | 13 | +0.075631 | 5/5 |
| f4 | Urine albumin / creatinine | mg/g | 7.5 | +0.064608 | 5/5 |
| f5 | Serum albumin | g/dL | 4.2 | +0.085137 | 5/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 3.747877 | 0.8554709 | 0.584 to 6.923 | 2.234, 3.212, 3.797, 4.327, 5.103 |
| f2 | identity | 554.1586 | 128.4336 | 53.16 to 1141.44 | 310, 481.8, 567.3, 641.28, 744.18 |
| f3 | ln | 2.542776 | 0.06381647 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f4 | ln | 1.846381 | 1.097078 | 0.0985222 to 9.25000e+04 | 1.7647, 3.5294, 5.1402, 9.0418, 51.601 |
| f5 | identity | 4.434714 | 0.3403169 | 0.9 to 6.1 | 3.9, 4.2, 4.4, 4.7, 5 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | 0.267345, 0.088961, 0, -0.051714, -0.067506 | 0.161574, 0.000000 |
| f2 | 0.295977, 0.073540, 0, -0.089071, -0.120568 | 0.192578, 0.000000 |
| f3 | -0.063673, -0.050403, 0, 0.097868, 0.427907 | 0.000000, 0.264686 |
| f4 | -0.063210, -0.044516, 0, 0.101173, 0.503667 | 0.000000, 0.269920 |
| f5 | 0.313799, 0.085137, 0, -0.049666, -0.056405 | 0.290126, 0.000000 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 5 readings. The score could be evaluated in 6,914 internal holdout participants, with C = 0.660  (0.612, 0.704). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
