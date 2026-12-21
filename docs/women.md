# Women · 9 inputs, 8 curves

764 holdout participants had every measurement. On these people the C-index was **0.638  (0.522, 0.739)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.645  (0.616, 0.673)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Waist circumference}) + g_{2}(\text{Peak expiratory flow}) \\
&{}+ g_{3}(\text{Fasting plasma glucose}) + g_{4}(\text{Red cell distribution width}) \\
&{}+ g_{5}(\text{Urine albumin-to-creatinine ratio}) + g_{6}(\text{Serum albumin}) \\
&{}+ g_{7}(\text{Mean gum attachment loss}) + g_{8}(\text{Waist-to-thigh ratio})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.11/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

Use Python 3.12 at the repository root. This fictional profile scores **+0.0280291** and reads **32.4 reference years**. Supply every field in the listed units. The scorer rejects missing, invalid or extra fields. It lists values beyond the training range under `extrapolated`, including ratios calculated from your inputs.

```sh
python -m lwc.score --sex women --fields
python -m lwc.score --sex women --input examples/women.json
```

| JSON field | Measurement | Unit | Example |
|---|---|---|---:|
| `albumin` | Serum albumin | g/dL | 4.2 |
| `attachment` | Mean clinical attachment loss | mm | 1.1 |
| `fpg` | Fasting plasma glucose | mg/dL | 91 |
| `pef` | Peak expiratory flow | L/min | 410 |
| `rdw` | Red cell distribution width, CV | % | 13 |
| `thigh` | Thigh circumference | cm | 53 |
| `urine_albumin` | Spot urine albumin | mg/L | 9 |
| `urine_creatinine` | Spot urine creatinine | mg/dL | 120 |
| `waist` | Waist circumference | cm | 78 |

## How the curves add up

For the urine albumin-to-creatinine ratio in mg/g, multiply urine albumin in mg/L by 100 and divide by urine creatinine in mg/dL. Waist and thigh are both measured in cm. Their ratio is unitless.

Each row adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Waist | cm | 78 | −0.026072 | 5/5 |
| g2 | Peak flow | L/min | 410 | −0.006942 | 5/5 |
| g3 | Fasting glucose | mg/dL | 91 | −0.007630 | 3/5 |
| g4 | Red cell width, CV | % | 13 | +0.058782 | 5/5 |
| g5 | Urine albumin / creatinine | mg/g | 7.5 | +0.010528 | 5/5 |
| g6 | Serum albumin | g/dL | 4.2 | 0.000000 | 5/5 |
| g7 | Attachment loss | mm | 1.1 | +0.027880 | 5/5 |
| g8 | Waist / thigh | ratio | 1.4717 | −0.028518 | 4/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 93.09428 | 16.22588 | 58 to 176.7 | 70.4, 80.7, 91.1, 103.4, 122.9 |
| g2 | identity | 398.6558 | 90.87427 | 37.56 to 784.32 | 239.88, 343.14, 405.06, 459.66, 538.08 |
| g3 | ln | 4.57646 | 0.1831163 | 42.4 to 440 | 80, 88, 94, 102, 130 |
| g4 | ln | 2.557271 | 0.08419225 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g5 | ln | 2.110784 | 1.001051 | 0.137599 to 1.73481e+04 | 2.3474, 4.6645, 6.9767, 12.245, 55.942 |
| g6 | identity | 4.162166 | 0.3445833 | 1.2 to 5.6 | 3.6, 4, 4.2, 4.4, 4.7 |
| g7 | identity | 0.9927521 | 0.8340691 | 0 to 17 | 0.041667, 0.42857, 0.83333, 1.3125, 2.5833 |
| g8 | identity | 1.745078 | 0.2134963 | 1.05277 to 3.17241 | 1.4442, 1.5875, 1.7196, 1.8763, 2.134 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | -0.027768, -0.023546, 0, 0.045602, 0.135650 | 0.000000, 0.078243 |
| g2 | 0.345206, 0.106149, 0, -0.060027, -0.078152 | 0.224737, 0.000000 |
| g3 | -0.017054, -0.013136, 0, 0.027487, 0.161255 | 0.000000, 0.114101 |
| g4 | -0.093531, -0.074371, 0, 0.139851, 0.433020 | 0.000000, 0.198097 |
| g5 | -0.060727, -0.044113, 0, 0.098232, 0.489593 | 0.000000, 0.283796 |
| g6 | 0.266760, 0.062818, 0, -0.035470, -0.046303 | 0.195775, 0.000000 |
| g7 | -0.030823, -0.026373, 0, 0.056321, 0.323143 | 0.000000, 0.200747 |
| g8 | -0.028552, -0.023721, 0, 0.045577, 0.137734 | 0.000000, 0.079469 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 9 readings. The score could be evaluated in 6,929 internal holdout participants, with C = 0.612  (0.578, 0.646). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

```sh
python -m lwc.score --sex women --family common --input examples/common-women.json
```

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
