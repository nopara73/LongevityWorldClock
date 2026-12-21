# Women · 9 inputs, 8 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#bends/women) · [Input definitions](measurements.md)

925 holdout participants had every measurement. On these people the C-index was **0.656  (0.572, 0.731)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.642  (0.610, 0.672)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Waist circumference}) + g_{2}(\text{Peak expiratory flow}) \\
&{}+ g_{3}(\text{Fasting plasma glucose}) + g_{4}(\text{Red cell distribution width}) \\
&{}+ g_{5}(\text{Urine albumin-to-creatinine ratio}) + g_{6}(\text{Serum albumin}) \\
&{}+ g_{7}(\text{Mid-expiratory flow}) + g_{8}(\text{Waist-to-thigh ratio})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.12/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.0364993** and a reading of **29.6 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Mid-expiratory flow | L/s | 2.9 |
| Fasting plasma glucose | mg/dL | 91 |
| Peak expiratory flow | L/min | 410 |
| Red cell distribution width, CV | % | 13 |
| Thigh circumference | cm | 53 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| Waist circumference | cm | 78 |

## How the curves add up

For the urine albumin-to-creatinine ratio in mg/g, multiply urine albumin in mg/L by 100 and divide by urine creatinine in mg/dL. Divide waist by mid-thigh circumference in cm. Use L/min for peak flow. Use L/s for mean flow during the middle 50% of forced expiration.

Each row adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Waist | cm | 78 | −0.032367 | 5/5 |
| g2 | Peak flow | L/min | 410 | −0.007608 | 5/5 |
| g3 | Fasting glucose | mg/dL | 91 | −0.010483 | 2/5 |
| g4 | Red cell width, CV | % | 13 | +0.059352 | 5/5 |
| g5 | Urine albumin / creatinine | mg/g | 7.5 | +0.013187 | 5/5 |
| g6 | Serum albumin | g/dL | 4.2 | 0.000000 | 5/5 |
| g7 | Mid-expiratory flow | L/s | 2.9 | −0.008192 | 3/5 |
| g8 | Waist / thigh | ratio | 1.4717 | −0.050388 | 5/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 93.09486 | 16.22594 | 58 to 176.7 | 70.4, 80.7, 91.1, 103.4, 122.9 |
| g2 | identity | 398.6606 | 90.87399 | 37.56 to 784.32 | 239.88, 343.14, 405.06, 459.66, 538.08 |
| g3 | ln | 4.576464 | 0.1831176 | 42.4 to 440 | 80, 88, 94, 102, 130 |
| g4 | ln | 2.557272 | 0.08419279 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g5 | ln | 2.110787 | 1.001033 | 0.137599 to 1.73481e+04 | 2.3481, 4.6645, 6.9767, 12.245, 55.942 |
| g6 | identity | 4.162161 | 0.344589 | 1.2 to 5.6 | 3.6, 4, 4.2, 4.4, 4.7 |
| g7 | identity | 2.684004 | 1.111974 | 0.124 to 9.28 | 0.864, 1.858, 2.685, 3.441, 4.566 |
| g8 | identity | 1.745089 | 0.2134969 | 1.05277 to 3.17241 | 1.4442, 1.5875, 1.7196, 1.8764, 2.134 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.004869, -0.036436, 0, 0.046278, 0.085495 | 0.096741, 0.025872 |
| g2 | 0.360640, 0.108126, 0, -0.070308, -0.092732 | 0.241066, 0.000000 |
| g3 | -0.020828, -0.017550, 0, 0.041081, 0.253107 | 0.004362, 0.182545 |
| g4 | -0.095451, -0.075838, 0, 0.140200, 0.421659 | 0.000000, 0.186990 |
| g5 | -0.073290, -0.053603, 0, 0.124261, 0.595556 | 0.000219, 0.336664 |
| g6 | 0.379309, 0.001697, 0, -0.008599, 0.008130 | 0.439406, 0.035404 |
| g7 | 0.175013, 0.051047, 0, -0.022838, -0.029803 | 0.156694, 0.000000 |
| g8 | -0.050448, -0.041907, 0, 0.076152, 0.194317 | 0.000000, 0.093842 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 9 readings. The score could be evaluated in 6,929 internal holdout participants, with C = 0.612  (0.578, 0.646). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
