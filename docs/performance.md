# Test the equations on people held out of training

We set aside people before fitting the equations. The most direct test uses only those who supplied every reading the calculator asks for.

### With every input measured

| Sex | Inputs | People | Deaths | Pairs | C (95% interval) |
|---|---:|---:|---:|---:|---:|
| Men | 22 | 0 | 0 | 0 | — |
| Women | 27 | 0 | 0 | 0 | — |

A dash means there were no usable comparisons. Where no one had a complete set of readings, performance of the complete equation remains unknown.

### How much can we check directly?

We took the largest part of each equation measured together in development. On held-out people with those readings, we compared that sum with the result after estimating the missing terms. We kept the fitted coefficients fixed.

| Sex | Measured inputs | Terms omitted | People | Deaths | Measured part C (95% interval) | With estimates C (95% interval) |
|---|---:|---:|---:|---:|---:|---:|
| Men | 21 | [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#test/1064/men) | 431 | 246 | 0.645  (0.581, 0.705) | 0.648  (0.582, 0.709) |
| Women | 25 | [Magnesium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#test/133/women), [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#test/135/women) | 2,009 | 385 | 0.697  (0.641, 0.749) | 0.698  (0.639, 0.751) |

The partial sums have no conversion to years. Compare the same pairs in [men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#direct/men) and [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#direct/women).

### The least observed term in each equation

Step 12 can use a test taken after admission. To learn how the tests fit together we need them at the same visit. The last two columns refer to the follow-up window selected in Step 12.

| Sex | Biomarker | Measured at joint training visit | Deaths in Step 12 | Months |
|---|---:|---:|---:|---:|
| Men | [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#test/1064/men) | 14 | 1 of 25 | 7 |
| Women | [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#test/135/women) | 4,154 | 1,032 of 3,927 | 219 |

Prothrombin time came from a single hospital cohort. With so few observations its contribution could be unstable. An estimate from other tests cannot tell us how well the actual measurement works in the general population.

### With missing readings estimated

We could compare the selected panel with the full panel on the same people by using their other tests to fill gaps. The percentage estimates how many contributions to the selected equation came from missing readings.

| Sex | Sample | People | Estimated | Selected C (95% interval) | Full C (95% interval) |
|---|---:|---:|---:|---:|---:|
| Men | Internal | 13,443 | 42.8% | 0.658  (0.635, 0.679) | 0.660  (0.635, 0.684) |
| Men | Later surveys | 4,795 | 27.8% | 0.656  (0.534, 0.761) | 0.689  (0.582, 0.780) |
| Women | Internal | 15,011 | 40.4% | 0.638  (0.612, 0.664) | 0.646  (0.621, 0.671) |
| Women | Later surveys | 5,158 | 22.6% | 0.773  (0.611, 0.881) | 0.758  (0.592, 0.871) |

In the internal test the selected panel retained **98.7% (94.0% to 104.1%)** of the full panel’s gain over chance in men and **94.6% (88.9% to 99.8%)** in women. These are estimates with 95% confidence intervals. The 95% target was a selection rule in development.

The later US surveys had shorter follow-up. Neither test provides independent confirmation. Earlier results from both groups informed the design. The intervals account for participants appearing in multiple comparisons and for the sampling design. They leave uncertainty about missing measurements and panel selection unresolved.

[Sensitivity to age and study mix](sensitivity.md) · [Performance at every budget](full-results.md) · [Individual curves](curves.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#results/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#results/women)

[Next → Convert the mortality score to years](years.md)
