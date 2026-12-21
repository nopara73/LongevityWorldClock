# Men · 15 inputs, 15 curves

**No participant had every measurement.** Cystatin C and grip strength came from different survey cycles. The performance of the complete equation is unknown. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.699  (0.662, 0.733)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}\!\left(\text{Mean systolic blood pressure}\right) + f_{2}\!\left(\text{Waist circumference}\right) \\
&{}+ f_{3}\!\left(\text{Handgrip strength}\right) + f_{4}\!\left(\text{Sleep regularity index}\right) \\
&{}+ f_{5}\!\left(\text{Forced expiratory volume in one second}\right) \\
&{}+ f_{6}\!\left(\text{Peak expiratory flow}\right) + f_{7}\!\left(\text{Glycated hemoglobin}\right) \\
&{}+ f_{8}\!\left(\text{Red cell distribution width}\right) + f_{9}\!\left(\text{Serum cystatin C}\right) \\
&{}+ f_{10}\!\left(100\,\frac{\text{Urine albumin}}{\text{Urine creatinine}}\right) + f_{11}\!\left(\text{Serum albumin}\right) \\
&{}+ f_{12}\!\left(\text{C-reactive protein}\right) + f_{13}\!\left(\text{Mean gum attachment loss}\right) \\
&{}+ f_{14}\!\left(\frac{\text{Handgrip strength}}{\text{Body mass}}\right) + f_{15}\!\left(\frac{\text{Waist circumference}}{\sqrt{\text{Body mass}}}\right)
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.8/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

Use Python 3.12 at the repository root. This fictional profile scores **+0.2073939** and reads **45.9 reference years**. Supply every field in the listed units. The scorer refuses unknown keys and unsupported term values.

```sh
python -m lwc.score --sex men --fields
python -m lwc.score --sex men --input examples/men.json
```

| JSON field | Measurement | Unit | Example |
|---|---|---|---:|
| `a1c` | Glycated hemoglobin | % | 5.4 |
| `albumin` | Serum albumin | g/dL | 4.2 |
| `attachment` | Mean clinical attachment loss | mm | 1.4 |
| `crp` | C-reactive protein | mg/L | 1.5 |
| `cystatin` | Cystatin C | mg/L | 0.9 |
| `fev1` | Forced expiratory volume in 1 second | L | 3.6 |
| `grip` | Best hand grip | kgf | 43 |
| `mass` | Body weight | kg | 78 |
| `pef` | Peak expiratory flow | L/min | 520 |
| `rdw` | Red cell distribution width, CV | % | 13 |
| `sbp` | Mean seated systolic pressure | mmHg | 120 |
| `sri` | Sleep regularity index | points | 75 |
| `urine_albumin` | Spot urine albumin | mg/L | 9 |
| `urine_creatinine` | Spot urine creatinine | mg/dL | 120 |
| `waist` | Waist circumference | cm | 90 |

## How the curves add up

For the urine albumin-to-creatinine ratio in mg/g, multiply urine albumin in mg/L by 100 and divide by urine creatinine in mg/dL. Use handgrip strength in kgf, body mass in kg and waist circumference in cm. Weight-adjusted waist divides the circumference by the square root of body mass. The same reading can enter several curves.

Each row adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | Systolic pressure | mmHg | 120 | −0.002172 | 5/5 |
| f2 | Waist | cm | 90 | −0.002327 | 5/5 |
| f3 | Hand grip | kgf | 43 | +0.041021 | 5/5 |
| f4 | Sleep regularity | points | 75 | −0.016701 | 5/5 |
| f5 | FEV1 | L | 3.6 | +0.007686 | 5/5 |
| f6 | Peak flow | L/min | 520 | +0.032037 | 5/5 |
| f7 | HbA1c | % | 5.4 | 0.000000 | 5/5 |
| f8 | Red cell width, CV | % | 13 | +0.041423 | 5/5 |
| f9 | Cystatin C | mg/L | 0.9 | +0.046261 | 5/5 |
| f10 | Urine albumin / creatinine | mg/g | 7.5 | +0.026164 | 5/5 |
| f11 | Serum albumin | g/dL | 4.2 | +0.044634 | 5/5 |
| f12 | C-reactive protein | mg/L | 1.5 | −0.017819 | 5/5 |
| f13 | Attachment loss | mm | 1.4 | +0.016959 | 5/5 |
| f14 | Grip / mass | kgf/kg | 0.55128 | −0.004723 | 3/5 |
| f15 | Waist / square root of mass | cm/√kg | 10.19 | −0.005050 | 3/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

Stop outside the training range. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 123.1934 | 15.21299 | 64.6667 to 254.667 | 102.67, 112.67, 121, 130.67, 152 |
| f2 | identity | 99.0651 | 14.8176 | 55.5 to 178.2 | 77.2, 88.7, 97.6, 107.7, 125.9 |
| f3 | identity | 47.24236 | 8.922924 | 11.6 to 85.8 | 32.4, 41.5, 47.2, 52.8, 62.5 |
| f4 | identity | 59.77515 | 16.18162 | -29.0646 to 100 | 29.593, 50.971, 62.102, 71.997, 81.511 |
| f5 | identity | 3.747872 | 0.8554932 | 0.584 to 6.923 | 2.234, 3.212, 3.797, 4.327, 5.103 |
| f6 | identity | 564.4838 | 121.2114 | 53.16 to 1141.44 | 348.6, 494.4, 575.46, 645.36, 747.48 |
| f7 | ln | 1.698266 | 0.1359507 | 3.2 to 18 | 4.7, 5.1, 5.4, 5.6, 7 |
| f8 | ln | 2.542778 | 0.06381705 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f9 | ln | -0.2474995 | 0.1967842 | 0.163 to 6.45 | 0.593, 0.689, 0.767, 0.857, 1.09 |
| f10 | ln | 1.846354 | 1.097085 | 0.0985222 to 9.25000e+04 | 1.7647, 3.5294, 5.1402, 9.0418, 51.601 |
| f11 | identity | 4.376542 | 0.3183719 | 0.9 to 6.1 | 3.8, 4.2, 4.4, 4.6, 4.9 |
| f12 | ln | 0.6093057 | 1.059999 | 0.1 to 200 | 0.3, 1, 2.1, 3, 10.6 |
| f13 | identity | 1.280599 | 1.109773 | 0 to 12.75 | 0.10714, 0.53571, 1.0385, 1.6591, 3.4167 |
| f14 | identity | 0.5482423 | 0.1283902 | 0.132285 to 1.06347 | 0.33777, 0.45976, 0.54211, 0.63898, 0.76779 |
| f15 | identity | 10.67142 | 0.7505718 | 8.23883 to 14.7935 | 9.419, 10.159, 10.67, 11.181, 11.93 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | -0.017055, -0.013821, 0, 0.026248, 0.107217 | 0.000000, 0.062486 |
| f2 | -0.003161, -0.002556, 0, 0.005923, 0.023181 | 0.000000, 0.015517 |
| f3 | 0.182914, 0.058354, 0, -0.034836, -0.047563 | 0.129728, 0.000278 |
| f4 | 0.096733, 0.027857, 0, -0.014961, -0.017521 | 0.055092, 0.000000 |
| f5 | 0.079901, 0.025452, 0, -0.014686, -0.019186 | 0.050179, 0.000000 |
| f6 | 0.164520, 0.049143, 0, -0.027565, -0.036091 | 0.101791, 0.000000 |
| f7 | -0.012673, -0.009754, 0, 0.009061, 0.097034 | 0.000000, 0.061578 |
| f8 | -0.034025, -0.027008, 0, 0.053418, 0.223082 | 0.000000, 0.133961 |
| f9 | -0.024659, -0.019102, 0, 0.030336, 0.117173 | 0.000000, 0.075976 |
| f10 | -0.025035, -0.017651, 0, 0.041520, 0.229873 | 0.000000, 0.130851 |
| f11 | 0.170684, 0.044634, 0, -0.027677, -0.036352 | 0.108697, 0.000000 |
| f12 | -0.045239, -0.033451, 0, 0.022618, 0.122042 | 0.000000, 0.089115 |
| f13 | -0.015956, -0.013997, 0, 0.031796, 0.166548 | 0.000000, 0.093789 |
| f14 | 0.193105, 0.058947, 0, -0.033989, -0.042077 | 0.153700, 0.000000 |
| f15 | -0.006874, -0.005261, 0, 0.007778, 0.020839 | 0.000000, 0.013394 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 5 readings. The score could be evaluated in 6,914 internal holdout participants, with C = 0.660  (0.612, 0.704). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

```sh
python -m lwc.score --sex men --family common --input examples/common-men.json
```

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
