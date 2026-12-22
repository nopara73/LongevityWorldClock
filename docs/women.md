# Women · 13 inputs, 14 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#bends/women) · [Input definitions](measurements.md)

**No participant had every measurement.** The performance of the complete equation is unknown. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.607  (0.586, 0.626)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) + g_{2}(\text{Waist circumference}) \\
&{}+ g_{3}(\text{Waist-to-height ratio}) \\
&{}+ g_{4}(\text{Forced expiratory volume in one second}) \\
&{}+ g_{5}(\text{Peak expiratory flow}) + g_{6}(\text{Red cell distribution width}) \\
&{}+ g_{7}(\text{Urine albumin-to-creatinine ratio}) + g_{8}(\text{Serum albumin}) \\
&{}+ g_{9}(\text{Erythrocyte sedimentation rate}) + g_{10}(\text{Serum glucose}) \\
&{}+ g_{11}(\text{C-reactive protein}) + g_{12}(\text{A Body Shape Index (ABSI)}) \\
&{}+ g_{13}(\text{Conicity index}) + g_{14}(\text{Weight-adjusted waist index})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-22.12/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.1586097** and a reading of **21.2 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| C-reactive protein | mg/L | 1.2 |
| Erythrocyte sedimentation rate | mm/h | 12 |
| Forced expiratory volume in 1 second | L | 2.8 |
| Serum glucose | mg/dL | 94 |
| Standing height | cm | 163 |
| Body weight | kg | 62 |
| Peak expiratory flow | L/min | 410 |
| Red cell distribution width, CV | % | 13 |
| Mean seated systolic pressure | mmHg | 118 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| Waist circumference | cm | 78 |

## How the curves add up

Multiply urine albumin in mg/L by 100 and divide by urine creatinine in mg/dL. Divide waist by thigh using centimetres for both. For the triglyceride–glucose index (TyG), take the natural log of fasting triglycerides × fasting glucose ÷ 2, both in mg/dL. Multiply TyG by waist in cm for TyG–waist. For lipid accumulation product, subtract 58 from waist in cm. If the difference is zero or negative, use 1 instead. Multiply by fasting triglycerides in mg/dL and by 0.01129.

Each row adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Systolic pressure | mmHg | 118 | +0.000214 | 5/5 |
| g2 | Waist | cm | 78 | −0.002013 | 5/5 |
| g3 | Waist / height | ratio | 0.47853 | +0.009330 | 3/5 |
| g4 | FEV1 | L | 2.8 | −0.002670 | 4/5 |
| g5 | Peak flow | L/min | 410 | −0.009620 | 5/5 |
| g6 | Red cell width, CV | % | 13 | +0.028582 | 5/5 |
| g7 | Urine albumin / creatinine | mg/g | 7.5 | +0.005714 | 5/5 |
| g8 | Serum albumin | g/dL | 4.2 | +0.005594 | 5/5 |
| g9 | Sedimentation rate | mm/h | 12 | −0.014803 | 5/5 |
| g10 | Serum glucose | mg/dL | 94 | +0.003316 | 3/5 |
| g11 | C-reactive protein | mg/L | 1.2 | +0.026986 | 5/5 |
| g12 | Body shape index | m¹¹ᐟ⁶/kg²ᐟ³ | 0.074815 | −0.075904 | 3/5 |
| g13 | Conicity index | ratio | 1.1603 | −0.058759 | 3/5 |
| g14 | Waist / square root of mass | cm/√kg | 9.906 | −0.074578 | 3/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 123.2233 | 20.58268 | 58 to 300 | 96.667, 108, 119, 134.67, 164 |
| g2 | identity | 93.01898 | 16.00658 | 39 to 176.7 | 70.5, 81, 91, 103, 122.3 |
| g3 | identity | 0.5778383 | 0.1007453 | 0.263514 to 1.13711 | 0.43448, 0.5, 0.56814, 0.64308, 0.75959 |
| g4 | identity | 2.720203 | 0.6522845 | 0.318 to 4.832 | 1.593, 2.278, 2.757, 3.173, 3.738 |
| g5 | identity | 390.6185 | 95.72267 | 37.56 to 784.32 | 218.7, 331.5, 398.58, 456, 536.4 |
| g6 | ln | 2.557272 | 0.08419249 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g7 | ln | 2.110782 | 1.001031 | 0.137599 to 1.73481e+04 | 2.3481, 4.6645, 6.9767, 12.245, 55.942 |
| g8 | identity | 4.246252 | 0.3672775 | 1.2 to 5.7 | 3.6, 4, 4.3, 4.5, 4.8 |
| g9 | ln | 2.698754 | 0.6789537 | 1 to 72 | 4, 10, 16, 24, 40 |
| g10 | ln | 4.532139 | 0.2190834 | 18 to 617 | 74, 83, 89, 98, 137 |
| g11 | ln | 0.9591517 | 1.139972 | 0.1 to 296 | 0.3, 1.7, 2.1, 5.5, 16.6 |
| g12 | identity | 0.08015146 | 0.005313227 | 0.0366744 to 0.129894 | 0.071557, 0.076534, 0.080051, 0.08367, 0.089171 |
| g13 | identity | 1.275797 | 0.09811767 | 0.578534 to 2.13321 | 1.1178, 1.2041, 1.2745, 1.3449, 1.4399 |
| g14 | identity | 10.96494 | 0.9090013 | 5.18352 to 19.2369 | 9.5282, 10.303, 10.942, 11.581, 12.496 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.112812, 0.020138, 0, 0.014080, 0.204251 | 0.201218, 0.170475 |
| g2 | 0.029230, -0.008680, 0, 0.025356, 0.061353 | 0.075940, 0.028329 |
| g3 | 0.012497, 0.006825, 0, 0.019134, 0.049954 | 0.006021, 0.023701 |
| g4 | 0.182394, 0.029190, 0, -0.030305, -0.041366 | 0.180368, 0.000000 |
| g5 | 0.197872, 0.054487, 0, -0.042580, -0.038825 | 0.137054, 0.027758 |
| g6 | -0.033289, -0.042104, 0, 0.064556, 0.217360 | 0.044082, 0.111091 |
| g7 | -0.023036, -0.029518, 0, 0.046924, 0.324960 | 0.036892, 0.221735 |
| g8 | 0.264093, 0.028323, 0, -0.029680, -0.042752 | 0.274790, 0.000000 |
| g9 | 0.114554, -0.007087, 0, 0.079139, 0.164774 | 0.112560, 0.100789 |
| g10 | 0.046339, -0.001575, 0, 0.008193, 0.201460 | 0.122598, 0.170243 |
| g11 | 0.044537, 0.010153, 0, 0.111189, 0.251293 | 0.000000, 0.125495 |
| g12 | -0.082594, -0.058752, 0, 0.012110, 0.040018 | 0.000000, 0.037029 |
| g13 | -0.060378, -0.046794, 0, 0.033289, 0.041971 | 0.000000, 0.000000 |
| g14 | -0.076757, -0.057975, 0, 0.014167, 0.014188 | 0.000000, 0.000000 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 9 readings. The score could be evaluated in 6,929 internal holdout participants, with C = 0.612  (0.578, 0.646). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
