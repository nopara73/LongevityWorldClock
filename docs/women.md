# Women · 12 inputs, 11 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#bends/women) · [Input definitions](measurements.md)

**No participant had every measurement.** The performance of the complete equation is unknown. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.607  (0.586, 0.628)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) + g_{2}(\text{Waist circumference}) \\
&{}+ g_{3}(\text{Forced expiratory volume in one second}) \\
&{}+ g_{4}(\text{Peak expiratory flow}) + g_{5}(\text{Red cell distribution width}) \\
&{}+ g_{6}(\text{Urine albumin-to-creatinine ratio}) + g_{7}(\text{Serum albumin}) \\
&{}+ g_{8}(\text{Erythrocyte sedimentation rate}) + g_{9}(\text{Serum glucose}) \\
&{}+ g_{10}(\text{C-reactive protein}) + g_{11}(\text{Waist-to-thigh ratio})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-22.8/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.0501288** and a reading of **23.0 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| C-reactive protein | mg/L | 1.2 |
| Erythrocyte sedimentation rate | mm/h | 12 |
| Forced expiratory volume in 1 second | L | 2.8 |
| Serum glucose | mg/dL | 91 |
| Peak expiratory flow | L/min | 410 |
| Red cell distribution width, CV | % | 13 |
| Mean seated systolic pressure | mmHg | 118 |
| Thigh circumference | cm | 53 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| Waist circumference | cm | 78 |

## How the curves add up

For the urine albumin-to-creatinine ratio in mg/g, multiply urine albumin in mg/L by 100 and divide by urine creatinine in mg/dL. Divide waist by mid-thigh circumference in cm. Use L/min for peak flow. Use L/s for mean flow during the middle 50% of forced expiration.

Each row adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Systolic pressure | mmHg | 118 | +0.000934 | 3/5 |
| g2 | Waist | cm | 78 | −0.011527 | 5/5 |
| g3 | FEV1 | L | 2.8 | −0.002679 | 3/5 |
| g4 | Peak flow | L/min | 410 | −0.010313 | 4/5 |
| g5 | Red cell width, CV | % | 13 | +0.029599 | 5/5 |
| g6 | Urine albumin / creatinine | mg/g | 7.5 | +0.005826 | 5/5 |
| g7 | Serum albumin | g/dL | 4.2 | +0.007889 | 5/5 |
| g8 | Sedimentation rate | mm/h | 12 | −0.018003 | 5/5 |
| g9 | Serum glucose | mg/dL | 91 | +0.006466 | 3/5 |
| g10 | C-reactive protein | mg/L | 1.2 | +0.003118 | 4/5 |
| g11 | Waist / thigh | ratio | 1.4717 | −0.061440 | 4/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 123.2234 | 20.58285 | 58 to 300 | 96.667, 108, 119, 134.67, 164 |
| g2 | identity | 93.01873 | 16.00657 | 39 to 176.7 | 70.5, 81, 91, 103, 122.3 |
| g3 | identity | 2.720203 | 0.6522842 | 0.318 to 4.832 | 1.593, 2.278, 2.757, 3.173, 3.738 |
| g4 | identity | 390.6175 | 95.7228 | 37.56 to 784.32 | 218.7, 331.5, 398.58, 456, 536.4 |
| g5 | ln | 2.55727 | 0.08419307 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g6 | ln | 2.110788 | 1.001038 | 0.137599 to 1.73481e+04 | 2.3481, 4.6645, 6.9767, 12.245, 55.942 |
| g7 | identity | 4.246258 | 0.3672702 | 1.2 to 5.7 | 3.6, 4, 4.3, 4.5, 4.8 |
| g8 | ln | 2.698754 | 0.6789537 | 1 to 72 | 4, 10, 16, 24, 40 |
| g9 | ln | 4.532134 | 0.2190829 | 18 to 617 | 74, 83, 89, 98, 137 |
| g10 | ln | 0.9591597 | 1.139972 | 0.1 to 296 | 0.3, 1.7, 2.1, 5.5, 16.6 |
| g11 | identity | 1.745079 | 0.2134957 | 1.05277 to 3.17241 | 1.4442, 1.5875, 1.7196, 1.8763, 2.134 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.119386, 0.029266, 0, 0.012899, 0.191080 | 0.189785, 0.157475 |
| g2 | -0.000434, -0.013048, 0, 0.038014, 0.109791 | 0.028306, 0.060520 |
| g3 | 0.173286, 0.022079, 0, -0.034455, -0.047713 | 0.182394, 0.000000 |
| g4 | 0.217732, 0.063583, 0, -0.044670, -0.049581 | 0.143894, 0.014579 |
| g5 | -0.037665, -0.041007, 0, 0.069061, 0.240850 | 0.031045, 0.125466 |
| g6 | -0.026299, -0.028360, 0, 0.050958, 0.340957 | 0.026673, 0.228529 |
| g7 | 0.286160, 0.040097, 0, -0.026266, -0.037210 | 0.280665, 0.000000 |
| g8 | 0.115606, -0.013977, 0, 0.070786, 0.163306 | 0.126797, 0.118659 |
| g9 | 0.031129, -0.033121, 0, 0.010123, 0.238765 | 0.202803, 0.215378 |
| g10 | 0.015760, -0.000054, 0, 0.098257, 0.247586 | 0.010399, 0.151205 |
| g11 | -0.061515, -0.050820, 0, 0.083216, 0.194058 | 0.000000, 0.083251 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 9 readings. The score could be evaluated in 6,929 internal holdout participants, with C = 0.612  (0.578, 0.646). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
