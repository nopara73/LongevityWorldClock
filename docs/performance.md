# Test the equations on people held out of training

We set aside people before fitting the equations. The most direct test uses only those who supplied every reading the calculator asks for.

### With every input measured

| Sex | Sample | Inputs | People | Deaths | Pairs | C (95% interval) |
|---|---:|---:|---:|---:|---:|---:|
| Men | Internal | 17 | 1,901 | 424 | 279,513 | 0.640  (0.567, 0.706) |
| Men | Later | 17 | 0 | 0 | 0 | — |
| Women | Internal | 22 | 2,011 | 385 | 314,419 | 0.690  (0.633, 0.742) |
| Women | Later | 22 | 0 | 0 | 0 | — |

A dash means there were no usable comparisons. [Inspect the complete records for men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#direct/men) or [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#direct/women).

### The least observed term in each equation

Some terms rely on far fewer readings than others. The middle column counts people with a reading in the joint training sample. The last two refer to the follow-up window selected in Step 12.

| Sex | Biomarker | Measured at joint training visit | Deaths in Step 12 | Months |
|---|---:|---:|---:|---:|
| Men | [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#test/84/men) | 9,159 | 1,011 of 6,478 | 130 |
| Women | [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#test/84/women) | 9,995 | 637 of 8,682 | 105 |

### With missing readings estimated

We could compare the selected panel with the full panel on the same people by using their other tests to fill gaps. The percentage estimates how many contributions to the selected equation came from missing readings.

| Sex | Sample | People | Estimated | Selected C (95% interval) | Full C (95% interval) |
|---|---:|---:|---:|---:|---:|
| Men | Internal | 13,443 | 37.3% | 0.654  (0.630, 0.677) | 0.654  (0.629, 0.678) |
| Men | Later surveys | 4,795 | 10.1% | 0.658  (0.529, 0.767) | 0.697  (0.585, 0.790) |
| Women | Internal | 15,010 | 35.2% | 0.634  (0.607, 0.660) | 0.638  (0.612, 0.662) |
| Women | Later surveys | 5,158 | 15.0% | 0.776  (0.633, 0.875) | 0.758  (0.604, 0.865) |

In the internal test the selected panel retained **99.8% (95.5% to 104.4%)** of the full panel’s gain over chance in men and **97.2% (90.0% to 104.2%)** in women. These are estimates with 95% confidence intervals. The 95% target was a selection rule in development.

The later US surveys had shorter follow-up. Neither test provides independent confirmation. Earlier results from both groups informed the design. The intervals account for participants appearing in multiple comparisons and for the sampling design. They leave uncertainty about missing measurements and panel selection unresolved.

[Sensitivity to age and study mix](sensitivity.md) · [Performance at every budget](full-results.md) · [Individual curves](curves.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#results/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#results/women)

[Next → Convert the mortality score to years](years.md)
