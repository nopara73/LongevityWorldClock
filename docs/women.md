# Women · 14 inputs, 16 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#bends/women) · [Input definitions](measurements.md)

**No participant had every measurement.** The performance of the complete equation is unknown. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.610  (0.589, 0.630)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) + g_{2}(\text{Waist circumference}) \\
&{}+ g_{3}(\text{Forced expiratory volume in one second}) \\
&{}+ g_{4}(\text{Peak expiratory flow}) + g_{5}(\text{Fasting plasma glucose}) \\
&{}+ g_{6}(\text{Fasting triglycerides}) + g_{7}(\text{Red cell distribution width}) \\
&{}+ g_{8}(\text{Urine albumin-to-creatinine ratio}) + g_{9}(\text{Serum albumin}) \\
&{}+ g_{10}(\text{Erythrocyte sedimentation rate}) + g_{11}(\text{C-reactive protein}) \\
&{}+ g_{12}(\text{Blood cadmium}) + g_{13}(\text{Triglyceride-glucose index}) \\
&{}+ g_{14}(\text{Waist-to-thigh ratio}) + g_{15}(\text{Lipid accumulation product}) \\
&{}+ g_{16}(\text{Triglyceride-glucose index times waist})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-22.10/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.1084292** and a reading of **22.2 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Blood cadmium | µg/L | 0.31 |
| C-reactive protein | mg/L | 1.2 |
| Erythrocyte sedimentation rate | mm/h | 12 |
| Forced expiratory volume in 1 second | L | 2.8 |
| Fasting plasma glucose | mg/dL | 91 |
| Peak expiratory flow | L/min | 410 |
| Red cell distribution width, CV | % | 13 |
| Mean seated systolic pressure | mmHg | 118 |
| Fasting triglycerides | mg/dL | 98 |
| Thigh circumference | cm | 53 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| Waist circumference | cm | 78 |

## How the curves add up

Multiply urine albumin in mg/L by 100 and divide by urine creatinine in mg/dL. Divide waist by thigh using centimetres for both. For the triglyceride–glucose index (TyG), take the natural log of fasting triglycerides × fasting glucose ÷ 2, both in mg/dL. Multiply TyG by waist in cm for TyG–waist. For lipid accumulation product, subtract 58 from waist in cm. If the difference is zero or negative, use 1 instead. Multiply by fasting triglycerides in mg/dL and by 0.01129.

Each row adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Systolic pressure | mmHg | 118 | +0.002032 | 3/5 |
| g2 | Waist | cm | 78 | −0.006989 | 5/5 |
| g3 | FEV1 | L | 2.8 | −0.003167 | 4/5 |
| g4 | Peak flow | L/min | 410 | −0.009205 | 5/5 |
| g5 | Fasting glucose | mg/dL | 91 | −0.004030 | 3/5 |
| g6 | Fasting triglycerides | mg/dL | 98 | −0.003940 | 3/5 |
| g7 | Red cell width, CV | % | 13 | +0.026609 | 5/5 |
| g8 | Urine albumin / creatinine | mg/g | 7.5 | +0.006435 | 5/5 |
| g9 | Serum albumin | g/dL | 4.2 | +0.009356 | 5/5 |
| g10 | Sedimentation rate | mm/h | 12 | −0.018148 | 5/5 |
| g11 | C-reactive protein | mg/L | 1.2 | −0.002062 | 5/5 |
| g12 | Blood cadmium | µg/L | 0.31 | −0.011943 | 4/5 |
| g13 | TyG index | index | 8.4027 | −0.008208 | 3/5 |
| g14 | Waist / thigh | ratio | 1.4717 | −0.055470 | 5/5 |
| g15 | Lipid accumulation | cm·mmol/L | 22.128 | −0.016880 | 3/5 |
| g16 | TyG × waist | index·cm | 655.41 | −0.012818 | 3/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 123.2234 | 20.58286 | 58 to 300 | 96.667, 108, 119, 134.67, 164 |
| g2 | identity | 93.01873 | 16.00657 | 39 to 176.7 | 70.5, 81, 91, 103, 122.3 |
| g3 | identity | 2.720203 | 0.6522842 | 0.318 to 4.832 | 1.593, 2.278, 2.757, 3.173, 3.738 |
| g4 | identity | 390.6175 | 95.7228 | 37.56 to 784.32 | 218.7, 331.5, 398.58, 456, 536.4 |
| g5 | ln | 4.571389 | 0.1806565 | 31 to 440 | 79.9, 87.4, 93.9, 101.5, 128 |
| g6 | ln | 4.690382 | 0.5388904 | 18 to 2549 | 47, 74, 106, 156, 274 |
| g7 | ln | 2.55727 | 0.08419307 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g8 | ln | 2.110788 | 1.001038 | 0.137599 to 1.73481e+04 | 2.3481, 4.6645, 6.9767, 12.245, 55.942 |
| g9 | identity | 4.246263 | 0.3672715 | 1.2 to 5.7 | 3.6, 4, 4.3, 4.5, 4.8 |
| g10 | ln | 2.698754 | 0.6789537 | 1 to 72 | 4, 10, 16, 24, 40 |
| g11 | ln | 0.9591597 | 1.139972 | 0.1 to 296 | 0.3, 1.7, 2.1, 5.5, 16.6 |
| g12 | ln | -0.9148138 | 0.7544466 | 0.07 to 10.8 | 0.14, 0.23, 0.39, 0.6, 1.65 |
| g13 | identity | 8.546709 | 0.6159625 | 6.52503 to 12.4411 | 7.6353, 8.1053, 8.4951, 8.9346, 9.6205 |
| g14 | identity | 1.745079 | 0.2134957 | 1.05277 to 3.17241 | 1.4442, 1.5875, 1.7196, 1.8763, 2.134 |
| g15 | ln | 3.656784 | 0.8630143 | 0.397408 to 1623.81 | 9.0659, 21.511, 40.171, 72.82, 146.41 |
| g16 | identity | 800.7493 | 171.991 | 429.799 to 1638.91 | 563.9, 668.61, 778.12, 913.58, 1112.5 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.129103, 0.040748, 0, 0.002082, 0.151638 | 0.179476, 0.133941 |
| g2 | 0.000063, -0.008031, 0, 0.026851, 0.087394 | 0.017874, 0.053326 |
| g3 | 0.172911, 0.045218, 0, -0.025955, -0.033746 | 0.139096, 0.000000 |
| g4 | 0.215939, 0.061142, 0, -0.039711, -0.052165 | 0.144995, 0.000000 |
| g5 | 0.014906, -0.004195, 0, 0.021570, 0.164617 | 0.050557, 0.132137 |
| g6 | -0.023665, -0.018033, 0, 0.012669, 0.028620 | 0.000000, 0.015695 |
| g7 | -0.039483, -0.035524, 0, 0.063739, 0.230504 | 0.011764, 0.122754 |
| g8 | -0.031582, -0.040082, 0, 0.042694, 0.332422 | 0.051984, 0.239757 |
| g9 | 0.292737, 0.049223, 0, -0.019983, -0.027612 | 0.271873, 0.000000 |
| g10 | 0.130649, -0.011388, 0, 0.082260, 0.171470 | 0.135163, 0.105732 |
| g11 | 0.017876, -0.002370, 0, 0.079463, 0.215919 | 0.021859, 0.144903 |
| g12 | -0.018809, -0.020456, 0, 0.035423, 0.193313 | 0.008975, 0.135857 |
| g13 | -0.076275, -0.055346, 0, -0.023437, 0.052133 | 0.000000, 0.112415 |
| g14 | -0.055539, -0.045784, 0, 0.073202, 0.176739 | 0.000000, 0.080065 |
| g15 | -0.021888, -0.017421, 0, 0.019430, 0.044332 | 0.001279, 0.031510 |
| g16 | -0.014126, -0.012167, 0, 0.028339, 0.081476 | 0.000000, 0.047900 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 9 readings. The score could be evaluated in 6,929 internal holdout participants, with C = 0.612  (0.578, 0.646). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
