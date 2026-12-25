# Which measurements are associated with survival?

[Explore all biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.2/) · [Read the paper](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.2/paper.pdf) · [Download the interactive study](https://github.com/nopara73/LongevityWorldClock/releases/download/screening-v2026-12-25.2/Mortality-and-medical-evidence.html)

We measured how much of the variation in time lived each biomarker explained after allowing for age. We then asked a language model whether it would generally recommend the direction of change the association suggests. We repeated that judgment with the same question in a fresh conversation. The [worked example](../docs/screen.md) follows grip strength from the original observations to the statistical result.

| Requirement | Men | Women | Both | Either |
|---|---:|---:|---:|---:|
| [11 · Linked data](../docs/surveys.md) | 169 | 167 | 167 | 169 |
| [12 · Survival after accounting for age](retained-12.md) | 101 | 102 | 91 | 112 |
| [13 · Medical direction](retained-13.md) | 53 | 51 | 42 | 62 |

A biomarker counts once in “Either” even if it qualified in both sexes. [Every decision](decisions.md) distinguishes a test with too little information from one with a result that fell short.

- [Study dates and who counts at each month](follow-up.md)
- [The complete monthly search for grip strength](grip.md)
- [Statistical methods](methods.md) and [checks of the calculations](checks.md)
- [Step 13](../docs/direction.md), [each verdict](medical.md) and [agreement between runs](agreement.md)

We pooled observations across studies. Differences in population and incomplete follow-up can produce misleading associations. A survival difference between people cannot establish what happens when someone changes a measurement.

This study ends at Step 13. The [clock paper and equations](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-25.5) use the v2026-12-25.5 screening.

[Technical appendix](reproduce.md)
