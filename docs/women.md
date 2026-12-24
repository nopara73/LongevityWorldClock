# Women · 17 inputs, 20 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#years/women) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#bends/women) · [Input definitions](measurements.md)

**No participant had every measurement.** The performance of the complete equation is unknown. **[Unsuitable during pregnancy](interpretation.md#pregnancy).** Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.612  (0.589, 0.635)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) + g_{2}(\text{Resting pulse}) \\
&{}+ g_{3}(\text{Waist circumference}) + g_{4}(\text{Upper arm circumference}) \\
&{}+ g_{5}(\text{Waist-to-height ratio}) + g_{6}(\text{Peak expiratory flow}) \\
&{}+ g_{7}(\text{HDL cholesterol}) + g_{8}(\text{Hemoglobin}) \\
&{}+ g_{9}(\text{Red cell distribution width}) + g_{10}(\text{Serum albumin}) \\
&{}+ g_{11}(\text{Gamma-glutamyltransferase}) \\
&{}+ g_{12}(\text{Erythrocyte sedimentation rate}) + g_{13}(\text{Serum uric acid}) \\
&{}+ g_{14}(\text{Serum glucose}) + g_{15}(\text{Absolute lymphocyte count}) \\
&{}+ g_{16}(\text{C-reactive protein}) + g_{17}(\text{A Body Shape Index (ABSI)}) \\
&{}+ g_{18}(\text{Conicity index}) + g_{19}(\text{Weight-adjusted waist index}) \\
&{}+ g_{20}(\text{Geriatric Nutritional Risk Index})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-24.2/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-women.json) · [Years table](../results/years-women.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **−0.3889570** and a reading of **21.6 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#years/women) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Upper arm circumference | cm | 28 |
| C-reactive protein | mg/L | 1.2 |
| Erythrocyte sedimentation rate | mm/h | 12 |
| Gamma-glutamyltransferase | U/L | 21 |
| Serum glucose | mg/dL | 94 |
| Hemoglobin | g/dL | 13.3 |
| HDL cholesterol | mg/dL | 63 |
| Standing height | cm | 163 |
| Absolute lymphocyte count | 10³/µL | 2.1 |
| Body weight | kg | 62 |
| Peak expiratory flow | L/min | 410 |
| Resting pulse | beats/min | 68 |
| Red cell distribution width, CV | % | 13 |
| Mean seated systolic pressure | mmHg | 118 |
| Serum uric acid | mg/dL | 4.6 |
| Waist circumference | cm | 78 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| Waist / height | Waist circumference ÷ Standing height | 78 ÷ 163 | 0.47853 ratio |
| Body shape index | (Waist circumference ÷ 100) ÷ ((Body weight ÷ (Standing height ÷ 100)²)^(2/3) × √(Standing height ÷ 100)) | (78 ÷ 100) ÷ ((62 ÷ (163 ÷ 100)²)^(2/3) × √(163 ÷ 100)) | 0.074815 m¹¹ᐟ⁶/kg²ᐟ³ |
| Conicity index | (Waist circumference ÷ 100) ÷ (0.109 × √(100 × Body weight ÷ Standing height)) | (78 ÷ 100) ÷ (0.109 × √(100 × 62 ÷ 163)) | 1.1603 ratio |
| Waist / square root of mass | Waist circumference ÷ √Body weight | 78 ÷ √62 | 9.906 cm/√kg |
| GNRI | 14.89 × Serum albumin + 41.7 × min(1, Body weight ÷ (Standing height − 100 − (Standing height − 150) ÷ 2.5)) | 14.89 × 4.2 + 41.7 × min(1, 62 ÷ (163 − 100 − (163 − 150) ÷ 2.5)) | 104.24 points |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| g1 | Systolic pressure | mmHg | 118 | −0.001863 | 5/5 |
| g2 | Resting pulse | beats/min | 68 | −0.085977 | 4/5 |
| g3 | Waist | cm | 78 | −0.031146 | 5/5 |
| g4 | Upper arm circumference | cm | 28 | +0.019508 | 5/5 |
| g5 | Waist / height | ratio | 0.47853 | −0.007576 | 5/5 |
| g6 | Peak flow | L/min | 410 | −0.010720 | 5/5 |
| g7 | HDL cholesterol | mg/dL | 63 | −0.004805 | 3/5 |
| g8 | Hemoglobin | g/dL | 13.3 | −0.027544 | 5/5 |
| g9 | Red cell width, CV | % | 13 | +0.028878 | 4/5 |
| g10 | Serum albumin | g/dL | 4.2 | +0.010249 | 5/5 |
| g11 | GGT | U/L | 21 | −0.017177 | 5/5 |
| g12 | Sedimentation rate | mm/h | 12 | −0.016551 | 5/5 |
| g13 | Uric acid | mg/dL | 4.6 | 0.000000 | 5/5 |
| g14 | Serum glucose | mg/dL | 94 | +0.000949 | 5/5 |
| g15 | Lymphocytes | 10³/µL | 2.1 | 0.000000 | 4/5 |
| g16 | C-reactive protein | mg/L | 1.2 | +0.023371 | 5/5 |
| g17 | Body shape index | m¹¹ᐟ⁶/kg²ᐟ³ | 0.074815 | −0.121288 | 5/5 |
| g18 | Conicity index | ratio | 1.1603 | −0.076264 | 5/5 |
| g19 | Waist / square root of mass | cm/√kg | 9.906 | −0.071000 | 5/5 |
| g20 | GNRI | points | 104.24 | 0.000000 | 5/5 |

![All women’s component curves](assets/women.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept. For a measured sedimentation rate of 0 mm/h, the limiting value from above is the left boundary height plus its outward slope. This is an extrapolation.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| g1 | identity | 123.3 | 20.62012 | 58 to 300 | 97, 108, 119.33, 135, 164 |
| g2 | identity | 76.02085 | 12.11228 | 33 to 224 | 58, 68, 76, 84, 98 |
| g3 | identity | 93.01239 | 16.00691 | 39 to 176.7 | 70.5, 81, 91, 103, 122.3 |
| g4 | identity | 31.3089 | 5.070079 | 15.5 to 67.2 | 24.3, 27.7, 30.5, 34.2, 40.7 |
| g5 | identity | 0.5777805 | 0.1007517 | 0.263514 to 1.13711 | 0.43427, 0.5, 0.56811, 0.64303, 0.75959 |
| g6 | identity | 390.6408 | 95.7182 | 37.56 to 784.32 | 218.7, 331.62, 398.58, 456.06, 536.4 |
| g7 | identity | 56.05853 | 15.72971 | 8 to 191 | 34, 45, 54, 65, 85 |
| g8 | identity | 13.49964 | 1.174209 | 4.95 to 22.5 | 11.5, 12.8, 13.55, 14.3, 15.4 |
| g9 | ln | 2.55728 | 0.08420518 | 9.7 to 31.8 | 11.6, 12.2, 12.7, 13.4, 15.1 |
| g10 | identity | 4.243492 | 0.3692082 | 1.2 to 5.7 | 3.6, 4, 4.3, 4.5, 4.8 |
| g11 | identity | 23.25813 | 24.11175 | 3 to 1154 | 8, 12, 16, 24, 59 |
| g12 | ln | 2.698754 | 0.6789537 | 1 to 72 | 4, 10, 16, 24, 40 |
| g13 | identity | 4.716473 | 1.218532 | 0.2 to 13.1 | 3, 3.9, 4.6, 5.4, 7 |
| g14 | ln | 4.532061 | 0.2190272 | 18 to 617 | 74, 83, 89, 98, 137 |
| g15 | identity | 2.20063 | 0.7009556 | 0.288 to 69.825 | 1.2, 1.7, 2.1, 2.6, 3.5 |
| g16 | ln | 0.9485441 | 1.149586 | 0.04 to 296 | 0.3, 1.7, 2.1, 5.4, 16.66 |
| g17 | identity | 0.08014947 | 0.005313033 | 0.0366744 to 0.129894 | 0.071557, 0.076532, 0.080047, 0.083667, 0.089171 |
| g18 | identity | 1.275746 | 0.09812127 | 0.578534 to 2.13321 | 1.1177, 1.2041, 1.2744, 1.3448, 1.4399 |
| g19 | identity | 10.96436 | 0.9090794 | 5.18352 to 19.2369 | 9.5282, 10.303, 10.942, 11.58, 12.496 |
| g20 | identity | 104.2736 | 5.493633 | 71.7437 to 125.084 | 95.304, 101.26, 104.24, 107.55, 113.17 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| g1 | 0.096215, -0.002020, 0, 0.010864, 0.264294 | 0.234216, 0.241005 |
| g2 | -0.095007, -0.085977, 0, 0.004746, 0.148146 | 0.035373, 0.176361 |
| g3 | -0.022033, -0.029438, 0, 0.025100, 0.054152 | 0.027949, 0.023660 |
| g4 | 0.404843, 0.033022, 0, -0.042058, 0.091795 | 0.699211, 0.170039 |
| g5 | -0.007921, -0.006791, 0, 0.012188, 0.028442 | 0.000000, 0.012916 |
| g6 | 0.230860, 0.041324, 0, -0.054590, -0.036213 | 0.199504, 0.060315 |
| g7 | 0.179916, 0.025428, 0, -0.003315, 0.083350 | 0.270333, 0.092951 |
| g8 | 0.045151, -0.122953, 0, -0.071921, 0.219179 | 0.300835, 0.473931 |
| g9 | -0.052526, -0.060765, 0, 0.056136, 0.193865 | 0.057763, 0.108021 |
| g10 | 0.209750, 0.058526, 0, 0.005776, 0.010670 | 0.152267, 0.000000 |
| g11 | -0.012697, -0.024428, -0.032393, 0, 0.182563 | 0.070216, 0.117127 |
| g12 | 0.105993, -0.008605, 0, 0.087801, 0.168290 | 0.104618, 0.086747 |
| g13 | -0.084289, -0.057774, 0, -0.059371, 0.128712 | 0.000000, 0.245119 |
| g14 | 0.014324, -0.031931, 0, -0.005704, 0.204291 | 0.158525, 0.215735 |
| g15 | 0.121739, 0.003198, 0, 0.021823, 0.192077 | 0.212002, 0.167144 |
| g16 | 0.038529, 0.008835, 0, 0.091712, 0.225308 | 0.000000, 0.123863 |
| g17 | -0.128439, -0.093650, 0, -0.003325, 0.026327 | 0.007483, 0.053603 |
| g18 | -0.078432, -0.060373, 0, 0.036681, 0.045405 | 0.000000, 0.000000 |
| g19 | -0.073027, -0.055559, 0, 0.020250, 0.023128 | 0.000000, 0.000000 |
| g20 | 0.036291, -0.075171, 0, -0.109144, -0.180320 | 0.216221, 0.000000 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-women.json) uses 7 readings. The score could be evaluated in 6,997 internal holdout participants, with C = 0.614  (0.580, 0.646). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
