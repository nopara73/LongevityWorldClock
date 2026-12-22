# Men · 13 inputs, 11 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#years/men) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#bends/men) · [Input definitions](measurements.md)

1,736 holdout participants had every measurement. On these people the C-index was **0.708  (0.657, 0.754)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.655  (0.632, 0.678)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Mean systolic blood pressure}) + f_{2}(\text{Waist circumference}) \\
&{}+ f_{3}(\text{Forced expiratory volume in one second}) \\
&{}+ f_{4}(\text{Peak expiratory flow}) + f_{5}(\text{Glycated hemoglobin}) \\
&{}+ f_{6}(\text{Red cell distribution width}) \\
&{}+ f_{7}(\text{Urine albumin-to-creatinine ratio}) + f_{8}(\text{Serum albumin}) \\
&{}+ f_{9}(\text{C-reactive protein}) + f_{10}(\text{Mid-arm muscle circumference}) \\
&{}+ f_{11}(\text{Waist-to-thigh ratio})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-22.11/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **+0.1734581** and a reading of **38.0 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#years/men) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Glycated hemoglobin | % | 5.3 |
| Serum albumin | g/dL | 4.2 |
| Upper arm circumference | cm | 32 |
| C-reactive protein | mg/L | 1.2 |
| Forced expiratory volume in 1 second | L | 3.7 |
| Peak expiratory flow | L/min | 520 |
| Red cell distribution width, CV | % | 13 |
| Mean seated systolic pressure | mmHg | 122 |
| Thigh circumference | cm | 56 |
| Triceps skinfold | mm | 13 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| Waist circumference | cm | 90 |

## How the curves add up

Multiply urine albumin in mg/L by 100 and divide by urine creatinine in mg/dL. Divide waist by thigh using centimetres for both. Estimate mid-arm muscle circumference in cm by subtracting π times the triceps skinfold in mm divided by 10 from arm circumference in cm.

Each row adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | Systolic pressure | mmHg | 122 | −0.004182 | 4/5 |
| f2 | Waist | cm | 90 | +0.010182 | 5/5 |
| f3 | FEV1 | L | 3.7 | +0.003673 | 5/5 |
| f4 | Peak flow | L/min | 520 | +0.028751 | 5/5 |
| f5 | HbA1c | % | 5.3 | −0.006581 | 4/5 |
| f6 | Red cell width, CV | % | 13 | +0.047641 | 5/5 |
| f7 | Urine albumin / creatinine | mg/g | 7.5 | +0.044613 | 5/5 |
| f8 | Serum albumin | g/dL | 4.2 | +0.040361 | 5/5 |
| f9 | C-reactive protein | mg/L | 1.2 | −0.012735 | 5/5 |
| f10 | Arm muscle estimate | cm | 27.916 | +0.018292 | 5/5 |
| f11 | Waist / thigh | ratio | 1.6071 | +0.003444 | 1/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 126.3929 | 17.24006 | 64.6667 to 254.667 | 103.33, 114.67, 123.5, 135.33, 159.33 |
| f2 | identity | 98.41364 | 14.68743 | 55.5 to 199.9 | 76.7, 88.2, 97, 107, 125.1 |
| f3 | identity | 3.747872 | 0.855491 | 0.584 to 6.923 | 2.234, 3.212, 3.797, 4.327, 5.103 |
| f4 | identity | 554.1491 | 128.4373 | 53.16 to 1141.44 | 310, 481.8, 567.3, 641.28, 744.18 |
| f5 | ln | 1.703539 | 0.1371059 | 3.2 to 18 | 4.7, 5.1, 5.4, 5.7, 7.1 |
| f6 | ln | 2.542777 | 0.06381712 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f7 | ln | 1.84635 | 1.097085 | 0.0985222 to 9.25000e+04 | 1.7647, 3.5294, 5.1402, 9.0411, 51.601 |
| f8 | identity | 4.43473 | 0.3403206 | 0.9 to 6.1 | 3.9, 4.2, 4.4, 4.7, 5 |
| f9 | ln | 0.6428406 | 1.048374 | 0.1 to 200 | 0.3, 1.1, 2.1, 3.08, 11 |
| f10 | identity | 28.65728 | 3.00053 | 12.3319 to 45.9363 | 23.818, 26.687, 28.608, 30.596, 33.69 |
| f11 | identity | 1.848438 | 0.1967832 | 1.01902 to 3.67692 | 1.5462, 1.7045, 1.8369, 1.9785, 2.1962 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | 0.011548, -0.016314, 0, 0.038221, 0.167845 | 0.063148, 0.105499 |
| f2 | 0.038174, 0.013667, 0, 0.002410, 0.053177 | 0.032394, 0.051632 |
| f3 | 0.112166, 0.034185, 0, -0.005189, -0.004935 | 0.070599, 0.000000 |
| f4 | 0.190375, 0.053734, 0, -0.037675, -0.049430 | 0.109195, 0.000000 |
| f5 | -0.003929, -0.016342, 0, 0.018755, 0.151704 | 0.039110, 0.098006 |
| f6 | -0.020237, -0.028838, 0, 0.061935, 0.281446 | 0.031496, 0.177887 |
| f7 | -0.037293, -0.026758, 0, 0.069517, 0.282306 | 0.000000, 0.127985 |
| f8 | 0.227726, 0.040361, 0, 0.001707, 0.004531 | 0.252893, 0.000000 |
| f9 | 0.007020, -0.012036, 0, 0.038375, 0.197092 | 0.018337, 0.134656 |
| f10 | 0.225204, 0.065854, 0, -0.005028, 0.147875 | 0.181467, 0.191219 |
| f11 | 0.015169, -0.009098, 0, 0.043865, 0.103760 | 0.039201, 0.048657 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 5 readings. The score could be evaluated in 6,914 internal holdout participants, with C = 0.660  (0.612, 0.704). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
