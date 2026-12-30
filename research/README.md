# Which measurements are associated with survival?

> **Published clock · v2026-12-29.1**. This page documents the fitted clocks. The [current screening](../research/selection/README.md) retains [75 biomarkers at Step 13](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/kept) and [53 at Step 14](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept).

[Explore all biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3) · [Read the paper](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/paper.pdf) · [Download the interactive study](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-29.1/Mortality-and-medical-evidence.html)

We measured how much of the variation in time lived each biomarker explained after allowing for age. We checked for recommendations pointing against a supported part of each curve. We kept an association unless we found a conflict. The [worked example](../docs/screen.md) follows grip strength from the original observations to the statistical result.

| Requirement | Men | Women | Both | Either |
|---|---:|---:|---:|---:|
| [11 · Linked data](../docs/surveys.md) | 161 | 159 | 159 | 161 |
| [12 · Survival after accounting for age](retained-12.md) | 101 | 106 | 91 | 116 |
| [13 · Medical direction](retained-13.md) | 91 | 100 | 80 | 111 |

A biomarker counts once in “Either” even if it qualified in both sexes. [Every decision](decisions.md) distinguishes a test with too little information from one with a result that fell short.

- [Source access and individual files](sources.md) · [All Step 9 decisions](recommendations.md)
- [Study dates and who counts at each month](follow-up.md)
- [The complete monthly search for grip strength](grip.md)
- [Uncertainty scores and assay limits](rms.md)
- [Statistical methods](methods.md) and [checks of the calculations](checks.md)
- [Step 13](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-29.1/docs/direction.md), [each verdict](medical.md) and [agreement between runs](agreement.md)

We pooled observations across studies. Differences in population and incomplete follow-up can produce misleading associations. A survival difference between people cannot establish what happens when someone changes a measurement.

[Step 14](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-29.1/docs/repeatability.md) eliminates unreliable measurements and combinations that depend on them. [Follow the survivors into the panels](../docs/model.md).

[Technical appendix](reproduce.md)
