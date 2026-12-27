# Men · 10 inputs, 12 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#years/men) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#bends/men) · [Input definitions](measurements.md)

1,914 holdout participants had every measurement. On these people the C-index was **0.663  (0.605, 0.716)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.617  (0.597, 0.638)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Upper arm circumference}) + f_{2}(\text{Peak expiratory flow}) \\
&{}+ f_{3}(\text{Glycated hemoglobin}) + f_{4}(\text{Hematocrit}) \\
&{}+ f_{5}(\text{Red cell count}) + f_{6}(\text{Mean corpuscular volume}) \\
&{}+ f_{7}(\text{Red cell distribution width}) + f_{8}(\text{Serum creatinine}) \\
&{}+ f_{9}(\text{Alkaline phosphatase}) + f_{10}(\text{Gamma-glutamyltransferase}) \\
&{}+ f_{11}(\text{Triceps skinfold}) + f_{12}(\text{Mid-arm muscle circumference})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-27.8/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **+0.0959493** and a reading of **25.3 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#years/men) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Glycated hemoglobin | % | 5.3 |
| Alkaline phosphatase | U/L | 74 |
| Upper arm circumference | cm | 32 |
| Serum creatinine | mg/dL | 1 |
| Gamma-glutamyltransferase | U/L | 21 |
| Hematocrit | % | 45 |
| Peak expiratory flow | L/min | 520 |
| Red cell count | million/µL | 5 |
| Red cell distribution width, CV | % | 13 |
| Triceps skinfold | mm | 13 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| MCV | 10 × Hematocrit ÷ Red cell count | 10 × 45 ÷ 5 | 90 fL |
| Arm muscle estimate | Upper arm circumference − π × Triceps skinfold ÷ 10 | 32 − π × 13 ÷ 10 | 27.916 cm |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | Upper arm circumference | cm | 32 | +0.002753 | 5/5 |
| f2 | Peak flow | L/min | 520 | +0.041095 | 5/5 |
| f3 | HbA1c | % | 5.3 | −0.006254 | 5/5 |
| f4 | Hematocrit | % | 45 | +0.002827 | 5/5 |
| f5 | Red cell count | million/µL | 5 | −0.003512 | 5/5 |
| f6 | MCV | fL | 90 | −0.003140 | 5/5 |
| f7 | Red cell width, CV | % | 13 | +0.075020 | 5/5 |
| f8 | Serum creatinine | mg/dL | 1 | 0.000000 | 2/5 |
| f9 | Alkaline phosphatase | U/L | 74 | +0.014223 | 5/5 |
| f10 | GGT | U/L | 21 | −0.028416 | 5/5 |
| f11 | Triceps skinfold | mm | 13 | −0.005779 | 5/5 |
| f12 | Arm muscle estimate | cm | 27.916 | +0.007133 | 5/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 33.34211 | 4.021305 | 17.6 to 65.1 | 27.2, 30.7, 33.1, 35.7, 40.4 |
| f2 | identity | 554.1863 | 128.4181 | 53.16 to 1141.44 | 310, 481.8, 567.3, 641.28, 744.18 |
| f3 | ln | 1.703617 | 0.1372323 | 3.2 to 18 | 4.7, 5.1, 5.4, 5.7, 7.1 |
| f4 | identity | 44.70464 | 3.223204 | 19 to 68 | 39.2, 42.8, 44.9, 46.9, 49.95 |
| f5 | identity | 4.960424 | 0.4164853 | 2.14 to 7.98 | 4.26, 4.7, 4.97, 5.23, 5.63 |
| f6 | identity | 90.26359 | 4.898448 | 58.5586 to 145.062 | 82.707, 87.276, 90.177, 93.191, 98.265 |
| f7 | ln | 2.542873 | 0.06398522 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f8 | identity | 1.019465 | 0.2225744 | 0.1 to 17.3924 | 0.74, 0.872, 1, 1.1, 1.4 |
| f9 | identity | 72.95168 | 22.11546 | 14 to 1378 | 43, 57, 70, 85, 113 |
| f10 | identity | 34.02436 | 33.90075 | 4 to 2274 | 11, 17, 24, 37, 89 |
| f11 | identity | 13.9013 | 6.606274 | 2 to 61 | 5.5, 9, 12.5, 17, 26.9 |
| f12 | identity | 28.65721 | 3.00041 | 12.3319 to 45.9363 | 23.818, 26.687, 28.608, 30.593, 33.69 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | 0.073243, 0.014142, 0, 0.022004, 0.142118 | 0.078145, 0.121521 |
| f2 | 0.354622, 0.081977, 0, -0.047193, -0.061322 | 0.229314, 0.000000 |
| f3 | 0.000965, -0.012838, 0, 0.027602, 0.276301 | 0.037470, 0.187557 |
| f4 | 0.000338, -0.035681, 0, 0.072781, 0.230828 | 0.056451, 0.179055 |
| f5 | 0.235567, 0.052038, 0, -0.018035, 0.007562 | 0.200696, 0.041617 |
| f6 | -0.050391, -0.038065, 0, 0.068808, 0.232105 | 0.000000, 0.169468 |
| f7 | -0.064854, -0.051216, 0, 0.097140, 0.432024 | 0.000000, 0.270955 |
| f8 | 0.169927, 0.068876, 0, -0.025865, 0.069330 | 0.180580, 0.115631 |
| f9 | -0.037220, -0.031075, 0, 0.063505, 0.241975 | 0.000000, 0.154224 |
| f10 | -0.032038, -0.031189, -0.025054, 0, 0.209583 | 0.000000, 0.162079 |
| f11 | 0.156187, 0.063639, 0, -0.017228, 0.178009 | 0.184876, 0.177660 |
| f12 | 0.137931, 0.035294, 0, 0.029013, 0.207884 | 0.117780, 0.207273 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 4 readings. The score could be evaluated in 7,043 internal holdout participants, with C = 0.618  (0.581, 0.654). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
