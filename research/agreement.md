# How often did the two judgments agree?

> **Published clock · v2026-12-29.1**. This page documents the fitted clocks. The [current screening](../research/selection/README.md) retains [75 biomarkers at Step 13](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/kept) and [53 at Step 14](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept).

We sent 116 sets of curves and source extracts to GPT-6.3 Astra twice. Each call started with an empty history. The first run determined eligibility. We kept the second for this comparison alone. Both returned all 207 sex-specific answers. None was missing.

An opposing recommendation excluded an association. A switch between support and silence leaves the decision unchanged.

| Group | Same verdict | Same pass or exclude decision |
|---|---:|---:|
| Overall | 206/207 (99.5%) | 207/207 (100.0%) |
| Men | 100/101 (99.0%) | 101/101 (100.0%) |
| Women | 106/106 (100.0%) | 106/106 (100.0%) |

## How the answers were distributed

The model identified an opposing recommendation in 16/207 (7.7%) cases on the first run and 16/207 (7.7%) on the repeat. A frequent answer can drive up agreement. These percentages tell us how often the model repeated itself. They cannot tell us whether a physician would agree.

| First answer ↓ / Repeat → | Opposed | Supported in part | No direction found | Total |
|---|---:|---:|---:|---:|
| Opposed | 16 | 0 | 0 | 16 |
| Supported in part | 0 | 12 | 0 | 12 |
| No direction found | 0 | 1 | 178 | 179 |
| Total | 16 | 13 | 178 | 207 |

## Every disagreement

The answer changed in 1 cases. In 0 the repeat would have changed eligibility. Open a name to compare the explanations and the curve.

| Biomarker | Sex | First | Repeat | Would selection change? |
|---|---|---|---|---|
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#review/7074/men) | Men | No direction found | Supported in part | No |

[All answers and explanations](medical.md) · [Step 13](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-29.1/docs/direction.md) · [Methods](methods.md#medical-judgment-and-reproducibility)
