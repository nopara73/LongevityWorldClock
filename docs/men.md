# Men · 20 inputs, 22 curves

[Follow a complete example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.3#years/men) · [Explore every curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.3#bends/men) · [Input definitions](measurements.md)

434 holdout participants had every measurement. On these people the C-index was **0.665  (0.604, 0.721)**. The interval is a 95% confidence interval. Across the whole internal holdout, estimating missing tests from auxiliary data gave a C-index of **0.655  (0.631, 0.679)**.

The expression in parentheses adds the measured contributions to form a unitless mortality score. A larger sum predicts earlier death in a comparable pair. At each reference age $a$, $\widehat{F}$ estimates the fraction with lower scores. Adding these fractions to 18 gives [biological age in years](years.md). We use each survey respondent’s age to simulate 1,024 profiles when tests are missing. Each age has equal weight, with an upward projection from 80 onward. Your own age never enters the calculation.

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Mean systolic blood pressure}) + f_{2}(\text{Resting pulse}) \\
&{}+ f_{3}(\text{Upper arm circumference}) + f_{4}(\text{Peak expiratory flow}) \\
&{}+ f_{5}(\text{Glycated hemoglobin}) + f_{6}(\text{Hematocrit}) \\
&{}+ f_{7}(\text{Red cell count}) + f_{8}(\text{Mean corpuscular volume}) \\
&{}+ f_{9}(\text{Red cell distribution width}) + f_{10}(\text{White cell count}) \\
&{}+ f_{11}(\text{Blood urea nitrogen}) + f_{12}(\text{Total calcium}) \\
&{}+ f_{13}(\text{Urine albumin-to-creatinine ratio}) \\
&{}+ f_{14}(\text{Alkaline phosphatase}) + f_{15}(\text{Serum albumin}) \\
&{}+ f_{16}(\text{Total protein}) + f_{17}(\text{Gamma-glutamyltransferase}) \\
&{}+ f_{18}(\text{Rate-corrected QT interval}) + f_{19}(\text{QT interval}) \\
&{}+ f_{20}(\text{C-reactive protein}) + f_{21}(\text{Spot urine albumin}) \\
&{}+ f_{22}(\text{Albumin-adjusted calcium})
\end{aligned}
\right)\,\mathrm{d}a
```

[Open latest calculator](https://nopara73.github.io/LongevityWorldClock/) · [Download this version](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-26.3/Longevity-World-Clock.html) · [Full-precision functions](../results/formula-primary-men.json) · [Years table](../results/years-men.json) · [Measurement protocols](measurements.md) · [Curve checks](curves.md)

## Worked example

The example in the calculator gives a score of **+0.0162664** and a reading of **25.8 years**. [Follow every step](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.3#years/men) from the readings below to the result.

| Measurement | Unit | Example |
|---|---|---:|
| Glycated hemoglobin | % | 5.3 |
| Serum albumin | g/dL | 4.2 |
| Alkaline phosphatase | U/L | 74 |
| Upper arm circumference | cm | 32 |
| Blood urea nitrogen | mg/dL | 16 |
| Total calcium | mg/dL | 9.4 |
| C-reactive protein | mg/L | 1.2 |
| Heart rate on the same ECG | beats/min | 68 |
| Gamma-glutamyltransferase | U/L | 21 |
| Hematocrit | % | 45 |
| Peak expiratory flow | L/min | 520 |
| Resting pulse | beats/min | 68 |
| QT interval on a resting ECG | ms | 390 |
| Red cell count | million/µL | 5 |
| Red cell distribution width, CV | % | 13 |
| Mean seated systolic pressure | mmHg | 122 |
| Total protein | g/dL | 7.2 |
| Spot urine albumin | mg/L | 9 |
| Spot urine creatinine | mg/dL | 120 |
| White cell count | 10³/µL | 6 |

## How the curves add up

| Derived measurement | Calculation in the units above | Example | Result |
|---|---|---|---:|
| MCV | 10 × Hematocrit ÷ Red cell count | 10 × 45 ÷ 5 | 90 fL |
| Urine albumin / creatinine | 100 × Spot urine albumin ÷ Spot urine creatinine | 100 × 9 ÷ 120 | 7.5 mg/g |
| QTc (Bazett) | QT interval on a resting ECG ÷ √(60 ÷ Heart rate on the same ECG) | 390 ÷ √(60 ÷ 68) | 415.19 ms |
| Adjusted calcium | Total calcium + 0.8 × (4 − Serum albumin) | 9.4 + 0.8 × (4 − 4.2) | 9.24 mg/dL |

Each row below adds one value to the score. The last column counts the development folds in which that term appeared at the chosen budget.

| Term | Measurement | Unit | Example | Contribution | Folds |
|---|---|---|---:|---:|---:|
| f1 | Systolic pressure | mmHg | 122 | −0.001144 | 3/5 |
| f2 | Resting pulse | beats/min | 68 | −0.015945 | 5/5 |
| f3 | Upper arm circumference | cm | 32 | +0.007404 | 5/5 |
| f4 | Peak flow | L/min | 520 | +0.025391 | 5/5 |
| f5 | HbA1c | % | 5.3 | −0.004358 | 5/5 |
| f6 | Hematocrit | % | 45 | +0.000341 | 5/5 |
| f7 | Red cell count | million/µL | 5 | −0.001836 | 5/5 |
| f8 | MCV | fL | 90 | −0.001100 | 5/5 |
| f9 | Red cell width, CV | % | 13 | +0.039908 | 5/5 |
| f10 | White cell count | 10³/µL | 6 | −0.012430 | 5/5 |
| f11 | Blood urea nitrogen | mg/dL | 16 | −0.022542 | 4/5 |
| f12 | Total calcium | mg/dL | 9.4 | −0.000430 | 4/5 |
| f13 | Urine albumin / creatinine | mg/g | 7.5 | +0.028874 | 5/5 |
| f14 | Alkaline phosphatase | U/L | 74 | +0.008521 | 4/5 |
| f15 | Serum albumin | g/dL | 4.2 | +0.024432 | 5/5 |
| f16 | Total protein | g/dL | 7.2 | 0.000000 | 5/5 |
| f17 | GGT | U/L | 21 | −0.018513 | 5/5 |
| f18 | QTc (Bazett) | ms | 415.19 | −0.031236 | 4/5 |
| f19 | QT interval | ms | 390 | +0.007908 | 4/5 |
| f20 | C-reactive protein | mg/L | 1.2 | −0.025855 | 5/5 |
| f21 | Spot urine albumin | mg/L | 9 | −0.000408 | 5/5 |
| f22 | Adjusted calcium | mg/dL | 9.24 | +0.009284 | 4/5 |

![All men’s component curves](assets/men.svg)

## Numerical definition

For each term, transform the raw input as shown and standardize it with $z=(T(x)-c)/s$. Interpolate the ordinates with a natural cubic spline in $z$. Outside the first or last knot $b$, use the boundary height and the corresponding nonnegative outward slope $a_b$.

```math
h(z)=h(b)+a_b\tanh\!\left(\lvert z-b\rvert\right)
```

The same bounded curve continues beyond the training range. Its accuracy there is unknown. Values below are rounded for inspection. Use the linked JSON for calculation. Each interval stores four polynomial coefficients in descending powers of distance from the left knot in $z$. The sum has no additional intercept.

| Term | Transform | Center | Scale | Training range | Knot positions in original units |
|---|---|---:|---:|---|---|
| f1 | identity | 126.4364 | 17.27284 | 64.6667 to 254.667 | 103.33, 114.67, 124, 135.33, 159.33 |
| f2 | identity | 72.50418 | 12.30929 | 34 to 220 | 54, 64, 72, 80, 96 |
| f3 | identity | 33.34232 | 4.021327 | 17.6 to 65.1 | 27.2, 30.7, 33.1, 35.7, 40.4 |
| f4 | identity | 554.172 | 128.4225 | 53.16 to 1141.44 | 310, 481.8, 567.3, 641.28, 744.18 |
| f5 | ln | 1.703604 | 0.1372277 | 3.2 to 18 | 4.7, 5.1, 5.4, 5.7, 7.1 |
| f6 | identity | 44.70467 | 3.223151 | 19 to 68 | 39.2, 42.8, 44.9, 46.9, 49.95 |
| f7 | identity | 4.960418 | 0.4164803 | 2.14 to 7.98 | 4.26, 4.7, 4.97, 5.23, 5.63 |
| f8 | identity | 90.26384 | 4.898181 | 58.5586 to 145.062 | 82.707, 87.276, 90.177, 93.191, 98.265 |
| f9 | ln | 2.542876 | 0.06398348 | 10.7 to 30.9 | 11.7, 12.2, 12.6, 13.1, 14.3 |
| f10 | identity | 7.316992 | 2.09647 | 1.5 to 99.99 | 4.5, 5.8, 7, 8.45, 11.1 |
| f11 | identity | 14.30607 | 4.646858 | 2 to 108 | 8, 11, 14, 17, 23 |
| f12 | identity | 9.470997 | 0.3824871 | 6.5 to 12.7 | 8.8, 9.2, 9.5, 9.7, 10.1 |
| f13 | ln | 1.846192 | 1.096967 | 0.0985222 to 9.25000e+04 | 1.7647, 3.5294, 5.1402, 9.0369, 51.601 |
| f14 | identity | 72.95428 | 22.11632 | 14 to 1378 | 43, 57, 70, 85, 113 |
| f15 | identity | 4.427316 | 0.3459844 | 0.9 to 6.1 | 3.9, 4.2, 4.4, 4.7, 5 |
| f16 | identity | 7.241789 | 0.4694624 | 4.6 to 11 | 6.5, 6.9, 7.2, 7.5, 8 |
| f17 | identity | 34.0233 | 33.8989 | 4 to 2274 | 11, 17, 24, 37, 89 |
| f18 | identity | 428.7131 | 23.88417 | 306 to 558 | 392.23, 412.39, 427.58, 443.39, 470.65 |
| f19 | identity | 402.1901 | 32.4794 | 300 to 550 | 352, 380, 400, 423, 459 |
| f20 | ln | 0.6428404 | 1.054064 | 0.04 to 200 | 0.3, 1, 2.1, 3.1, 11 |
| f21 | identity | 27.56727 | 114.5918 | 0.2 to 1.69200e+04 | 1.1, 38.85, 76.6 |
| f22 | identity | 9.152463 | 0.3328937 | 6.84 to 12.08 | 8.6, 8.94, 9.16, 9.36, 9.7 |

| Term | Ordinates in knot order | Outward slopes (low, high) |
|---|---|---|
| f1 | -0.000515, -0.003051, 0, 0.012113, 0.066262 | 0.005967, 0.045177 |
| f2 | -0.032535, -0.026320, 0, 0.046863, 0.180719 | 0.000000, 0.111501 |
| f3 | 0.104318, 0.025229, 0, 0.012447, 0.102502 | 0.102032, 0.091835 |
| f4 | 0.185903, 0.049684, 0, -0.026596, -0.034181 | 0.109300, 0.000000 |
| f5 | -0.012715, -0.010547, 0, 0.016954, 0.134643 | 0.001896, 0.084691 |
| f6 | 0.051604, 0.003694, 0, 0.014610, 0.059326 | 0.053071, 0.052975 |
| f7 | 0.141776, 0.031354, 0, -0.006554, 0.017624 | 0.120158, 0.034326 |
| f8 | -0.012904, -0.011930, 0, 0.027131, 0.101530 | 0.003552, 0.079194 |
| f9 | -0.032524, -0.025816, 0, 0.051672, 0.224354 | 0.000000, 0.138362 |
| f10 | -0.016561, -0.013864, 0, 0.029652, 0.094056 | 0.000000, 0.052335 |
| f11 | 0.128855, 0.054815, 0, -0.029621, -0.031397 | 0.120445, 0.011213 |
| f12 | 0.032558, 0.004702, 0, 0.007395, 0.044762 | 0.031383, 0.042033 |
| f13 | -0.027418, -0.019367, 0, 0.045285, 0.225417 | 0.000000, 0.120470 |
| f14 | -0.022269, -0.018599, 0, 0.037143, 0.131435 | 0.000000, 0.079589 |
| f15 | 0.088321, 0.024432, 0, -0.012476, -0.013889 | 0.081860, 0.000000 |
| f16 | -0.003002, -0.008032, 0, 0.025612, 0.105644 | 0.009833, 0.084628 |
| f17 | -0.020915, -0.020351, -0.016293, 0, 0.132109 | 0.000000, 0.101595 |
| f18 | -0.045817, -0.035905, 0, 0.054959, 0.173254 | 0.000000, 0.109015 |
| f19 | 0.056574, 0.017724, 0, -0.013387, -0.018007 | 0.049542, 0.000000 |
| f20 | -0.040674, -0.030963, 0, 0.028125, 0.149885 | 0.000000, 0.109374 |
| f21 | -0.000412, 0, 0.002061 | 0.000000, 0.007506 |
| f22 | -0.021668, -0.016525, 0, 0.026258, 0.087945 | 0.000000, 0.064685 |

## Alternative with more measured cases

The separate [common panel](../results/formula-common-men.json) uses 4 readings. The score could be evaluated in 7,146 internal holdout participants, with C = 0.643  (0.610, 0.675). These participants differ from those in the full comparison. Only the primary equation has a reference in years.

[Run either equation locally](reproduce.md)

[How training works](model.md) · [All comparisons](performance.md) · [Return to the README](../README.md)
