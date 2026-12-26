# Test the equations on people held out of training

We set aside people before fitting the equations. The most direct test uses only those who supplied every reading the calculator asks for.

### With every input measured

| Sex | Inputs | People | Deaths | Pairs | C (95% interval) |
|---|---:|---:|---:|---:|---:|
| Men | 20 | 434 | 247 | 75,660 | 0.665  (0.604, 0.721) |
| Women | 26 | 0 | 0 | 0 | — |

A dash means there were no usable comparisons. Where no one had a complete set of readings, performance of the complete equation remains unknown.

### How much can we check directly?

We took the largest part of each equation measured together in development. On held-out people with those readings, we compared that sum with the result after estimating the missing terms. We kept the fitted coefficients fixed.

| Sex | Measured inputs | Terms omitted | People | Deaths | Measured part C (95% interval) | With estimates C (95% interval) |
|---|---:|---:|---:|---:|---:|---:|
| Men | 20 | None | 434 | 247 | 0.665  (0.604, 0.721) | 0.665  (0.604, 0.721) |
| Women | 24 | [Magnesium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/133/women), [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/135/women) | 2,011 | 385 | 0.695  (0.637, 0.748) | 0.697  (0.637, 0.751) |

The partial sums have no conversion to years. Compare the same pairs in [men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#direct/men) and [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#direct/women).

### The least observed term in each equation

Step 12 can use a test taken after admission. To learn how the tests fit together we need them at the same visit. The last two columns refer to the follow-up window selected in Step 12.

| Sex | Biomarker | Measured at joint training visit | Deaths in Step 12 | Months |
|---|---:|---:|---:|---:|
| Men | [Corrected QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/545/men) | 7,310 | 1,588 of 3,927 | 214 |
| Women | [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/135/women) | 4,154 | 1,032 of 3,927 | 219 |



### With missing readings estimated

We could compare the selected panel with the full panel on the same people by using their other tests to fill gaps. The percentage estimates how many contributions to the selected equation came from missing readings.

| Sex | Sample | People | Estimated | Selected C (95% interval) | Full C (95% interval) |
|---|---:|---:|---:|---:|---:|
| Men | Internal | 13,443 | 41.2% | 0.655  (0.631, 0.679) | 0.660  (0.634, 0.684) |
| Men | Later surveys | 4,795 | 17.9% | 0.658  (0.531, 0.766) | 0.689  (0.579, 0.781) |
| Women | Internal | 15,010 | 40.0% | 0.639  (0.612, 0.664) | 0.646  (0.621, 0.670) |
| Women | Later surveys | 5,158 | 23.7% | 0.774  (0.613, 0.881) | 0.758  (0.593, 0.870) |

In the internal test the selected panel retained **97.2% (93.1% to 101.7%)** of the full panel’s gain over chance in men and **95.1% (89.2% to 100.7%)** in women. These are estimates with 95% confidence intervals. The 95% target was a selection rule in development.

The later US surveys had shorter follow-up. Neither test provides independent confirmation. Earlier results from both groups informed the design. The intervals account for participants appearing in multiple comparisons and for the sampling design. They leave uncertainty about missing measurements and panel selection unresolved.

[Sensitivity to age and study mix](sensitivity.md) · [Performance at every budget](full-results.md) · [Individual curves](curves.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#results/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#results/women)

[Next → Convert the mortality score to years](years.md)
