# Men · 14 inputs, 17 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#years/men) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#bends/men) · [Input definitions](measurements.md)

2,418 holdout participants had every measurement. On these people the C-index was **0.706  (0.645, 0.761)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.644  (0.622, 0.665)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Resting pulse}) + f_{2}(\text{Waist circumference}) \\
&{}+ f_{3}(\text{Body mass index}) + f_{4}(\text{Upper arm circumference}) \\
&{}+ f_{5}(\text{Waist-to-height ratio}) \\
&{}+ f_{6}(\text{Forced expiratory volume in one second}) \\
&{}+ f_{7}(\text{Peak expiratory flow}) + f_{8}(\text{Hematocrit}) \\
&{}+ f_{9}(\text{Red cell distribution width}) \\
&{}+ f_{10}(\text{Urine albumin-to-creatinine ratio}) \\
&{}+ f_{11}(\text{Alkaline phosphatase}) + f_{12}(\text{Serum albumin}) \\
&{}+ f_{13}(\text{Gamma-glutamyltransferase}) \\
&{}+ f_{14}(\text{A Body Shape Index (ABSI)}) + f_{15}(\text{Conicity index}) \\
&{}+ f_{16}(\text{Weight-adjusted waist index}) \\
&{}+ f_{17}(\text{Geriatric Nutritional Risk Index})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-25.5/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **+0.1660713** and a reading of **36.4 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#years/men) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Serum albumin | g/dL | 4.2 |
| Alkaline phosphatase | U/L | 74 |
| Upper arm circumference | cm | 32 |
| Forced expiratory volume in 1 second | L | 3.7 |
| Gamma-glutamyltransferase | U/L | 21 |
| Hematocrit | % | 45 |
| Standing height | cm | 177 |
| Body weight | kg | 78 |
| Peak expiratory flow | L/min | 520 |
| Resting pulse | beats/min | 68 |
| Red cell distribution width, CV | % | 13 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| Waist circumference | cm | 90 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| BMI | Body weight ÷ (Standing height ÷ 100)² | 78 ÷ (177 ÷ 100)² | 24.897 kg/m² |
| Waist / height | Waist circumference ÷ Standing height | 90 ÷ 177 | 0.50847 ratio |
| Urine albumin / creatinine | 100 × Spot urine albumin ÷ Spot urine creatinine | 100 × 9 ÷ 120 | 7.5 mg/g |
| Body shape index | (Waist circumference ÷ 100) ÷ ((Body weight ÷ (Standing height ÷ 100)²)^(2/3) × √(Standing height ÷ 100)) | (90 ÷ 100) ÷ ((78 ÷ (177 ÷ 100)²)^(2/3) × √(177 ÷ 100)) | 0.07934 m¹¹ᐟ⁶/kg²ᐟ³ |
| Conicity index | (Waist circumference ÷ 100) ÷ (0.109 × √(100 × Body weight ÷ Standing height)) | (90 ÷ 100) ÷ (0.109 × √(100 × 78 ÷ 177)) | 1.2438 ratio |
| Waist / square root of mass | Waist circumference ÷ √Body weight | 90 ÷ √78 | 10.19 cm/√kg |
| GNRI | 14.89 × Serum albumin + 41.7 × min(1, Body weight ÷ (Standing height − 100 − (Standing height − 150) ÷ 4)) | 14.89 × 4.2 + 41.7 × min(1, 78 ÷ (177 − 100 − (177 − 150) ÷ 4)) | 104.24 points |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | Resting pulse | beats/min | 68 | −0.021848 | 5/5 |
| f2 | Waist | cm | 90 | +0.001543 | 5/5 |
| f3 | BMI | kg/m² | 24.897 | +0.003510 | 5/5 |
| f4 | Upper arm circumference | cm | 32 | +0.024203 | 5/5 |
| f5 | Waist / height | ratio | 0.50847 | −0.003696 | 5/5 |
| f6 | FEV1 | L | 3.7 | +0.008354 | 4/5 |
| f7 | Peak flow | L/min | 520 | +0.034823 | 4/5 |
| f8 | Hematocrit | % | 45 | +0.001602 | 5/5 |
| f9 | Red cell width, CV | % | 13 | +0.054145 | 5/5 |
| f10 | Urine albumin / creatinine | mg/g | 7.5 | +0.049649 | 5/5 |
| f11 | Alkaline phosphatase | U/L | 74 | +0.015777 | 4/5 |
| f12 | Serum albumin | g/dL | 4.2 | +0.030862 | 5/5 |
| f13 | GGT | U/L | 21 | −0.020549 | 4/5 |
| f14 | Body shape index | m¹¹ᐟ⁶/kg²ᐟ³ | 0.07934 | −0.017018 | 5/5 |
| f15 | Conicity index | ratio | 1.2438 | −0.015325 | 5/5 |
| f16 | Waist / square root of mass | cm/√kg | 10.19 | −0.024344 | 5/5 |
| f17 | GNRI | points | 104.24 | +0.044384 | 5/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 72.50409 | 12.30925 | 34 to 220 | 54, 64, 72, 80, 96 |
| f2 | identity | 98.41131 | 14.69126 | 55.5 to 199.9 | 76.7, 88.2, 97, 107, 125.1 |
| f3 | identity | 27.08264 | 5.095906 | 12.9758 to 74.1169 | 20.117, 23.667, 26.367, 29.673, 36.448 |
| f4 | identity | 33.34223 | 4.021297 | 17.6 to 65.1 | 27.2, 30.7, 33.1, 35.7, 40.4 |
| f5 | identity | 0.5622617 | 0.08174009 | 0.353541 to 1.13903 | 0.4403, 0.50521, 0.55515, 0.61064, 0.70992 |
| f6 | identity | 3.748036 | 0.85546 | 0.584 to 6.923 | 2.234, 3.212, 3.797, 4.327, 5.103 |
| f7 | identity | 554.1638 | 128.4255 | 53.16 to 1141.44 | 310, 481.8, 567.3, 641.28, 744.18 |
| f8 | identity | 44.70476 | 3.223152 | 19 to 68 | 39.2, 42.8, 44.9, 46.9, 49.95 |
| f9 | ln | 2.542878 | 0.06398385 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f10 | ln | 1.846154 | 1.096971 | 0.0985222 to 9.25000e+04 | 1.7647, 3.5294, 5.1402, 9.0369, 51.601 |
| f11 | identity | 72.9551 | 22.11677 | 14 to 1378 | 43, 57, 70, 85, 113 |
| f12 | identity | 4.427313 | 0.3460038 | 0.9 to 6.1 | 3.9, 4.2, 4.4, 4.7, 5 |
| f13 | identity | 34.02304 | 33.89903 | 4 to 2274 | 11, 17, 24, 37, 89 |
| f14 | identity | 0.08151972 | 0.004384843 | 0.0651135 to 0.168977 | 0.074203, 0.078602, 0.081486, 0.084485, 0.088806 |
| f15 | identity | 1.297848 | 0.08627146 | 0.991457 to 2.67986 | 1.1524, 1.2402, 1.2974, 1.3569, 1.4404 |
| f16 | identity | 10.69961 | 0.7453407 | 8.23883 to 22.0496 | 9.4502, 10.192, 10.702, 11.205, 11.934 |
| f17 | identity | 107.2623 | 5.21396 | 55.101 to 128.851 | 98.282, 104.24, 107.22, 110.19, 116.15 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | -0.044155, -0.035823, 0, 0.066540, 0.266688 | 0.000000, 0.168531 |
| f2 | 0.018126, 0.002983, 0, 0.011277, 0.063498 | 0.022396, 0.049387 |
| f3 | 0.034720, 0.009074, 0, 0.004958, 0.055930 | 0.041319, 0.047080 |
| f4 | 0.230736, 0.066301, 0, -0.014923, 0.061078 | 0.207570, 0.088164 |
| f5 | 0.001787, -0.003654, 0, 0.017097, 0.072728 | 0.009533, 0.051228 |
| f6 | 0.179092, 0.058484, 0, -0.032448, -0.042183 | 0.109839, 0.000000 |
| f7 | 0.226994, 0.065825, 0, -0.041378, -0.053807 | 0.126541, 0.000000 |
| f8 | 0.105058, -0.003945, 0, 0.054768, 0.211789 | 0.126056, 0.185504 |
| f9 | -0.043722, -0.034671, 0, 0.070796, 0.337140 | 0.000000, 0.218987 |
| f10 | -0.047983, -0.033835, 0, 0.077734, 0.386561 | 0.000000, 0.206696 |
| f11 | -0.021149, -0.069471, 0, 0.038178, 0.170790 | 0.134630, 0.131913 |
| f12 | 0.112636, 0.030862, 0, -0.017106, -0.019283 | 0.105155, 0.000000 |
| f13 | -0.023162, -0.022549, -0.018128, 0, 0.157231 | 0.000000, 0.122401 |
| f14 | -0.027432, -0.020867, 0, 0.034274, 0.086119 | 0.000000, 0.052275 |
| f15 | -0.020402, -0.015909, 0, 0.033749, 0.095086 | 0.000000, 0.066041 |
| f16 | -0.031924, -0.024300, 0, 0.031868, 0.072518 | 0.000000, 0.039297 |
| f17 | 0.200010, 0.044384, 0, -0.023621, -0.033781 | 0.153820, 0.000000 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 5 readings. The score could be evaluated in 6,922 internal holdout participants, with C = 0.661  (0.614, 0.705). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
