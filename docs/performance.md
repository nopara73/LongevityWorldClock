# Test the equations on people held out of training

We set aside people before fitting the equations. The most direct test uses only those who supplied every reading the calculator asks for.

### With every input measured

| Sex | Sample | Inputs | People | Deaths | Pairs | C (95% interval) |
|---|---:|---:|---:|---:|---:|---:|
| Men | Internal | 10 | 1,914 | 430 | 287,441 | 0.663  (0.605, 0.716) |
| Men | Later | 10 | 0 | 0 | 0 | — |
| Women | Internal | 12 | 1,102 | 338 | 310,850 | 0.611  (0.534, 0.682) |
| Women | Later | 12 | 0 | 0 | 0 | — |

A dash means there were no usable comparisons. [Inspect the complete records for men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#direct/men) or [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#direct/women).

### The least observed term in each equation

Some terms rely on far fewer readings than others. The middle column counts people with a reading in the joint training sample. The last two refer to the follow-up window selected in Step 12.

| Sex | Biomarker | Measured at joint training visit | Deaths in Step 12 | Months |
|---|---:|---:|---:|---:|
| Men | [Peak expiratory flow (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/84/men) | 9,159 | 1,011 of 6,478 | 130 |
| Women | [Peak expiratory flow (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/84/women) | 9,995 | 637 of 8,682 | 105 |

### With missing readings estimated

We could compare the selected panel with the full panel on the same people by using their other tests to fill gaps. The percentage estimates how many contributions to the selected equation came from missing readings.

| Sex | Sample | People | Estimated | Selected C (95% interval) | Full C (95% interval) |
|---|---:|---:|---:|---:|---:|
| Men | Internal | 13,247 | 35.3% | 0.617  (0.597, 0.638) | 0.614  (0.591, 0.636) |
| Men | Later surveys | 4,761 | 28.4% | 0.667  (0.545, 0.771) | 0.668  (0.545, 0.772) |
| Women | Internal | 14,804 | 39.8% | 0.600  (0.576, 0.624) | 0.607  (0.584, 0.630) |
| Women | Later surveys | 5,109 | 36.1% | 0.745  (0.651, 0.820) | 0.744  (0.648, 0.821) |

In the internal test the selected panel retained **103.3% (96.7% to 111.3%)** of the full panel’s gain over chance in men and **93.8% (86.7% to 100.1%)** in women. These are estimates with 95% confidence intervals. The 95% target was a selection rule in development.

The later US surveys had shorter follow-up. Neither test provides independent confirmation. Earlier results from both groups informed the design. The intervals account for participants appearing in multiple comparisons and for the sampling design. They leave uncertainty about missing measurements and panel selection unresolved.

[Sensitivity to age and study mix](sensitivity.md) · [Performance at every budget](full-results.md) · [Individual curves](curves.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#results/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#results/women)

[Next → Convert the mortality score to years](years.md)
