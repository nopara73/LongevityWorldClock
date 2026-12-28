# How often did the two judgments agree?

We sent 117 sets of curves and source extracts to GPT-6.3 Astra twice. Each call started with an empty history. The first run determined eligibility. We kept the second for this comparison alone. Both returned all 212 sex-specific answers. None was missing.

An opposing recommendation excluded an association. A switch between support and silence leaves the decision unchanged.

| Group | Same verdict | Same pass or exclude decision |
|---|---:|---:|
| Overall | 210/212 (99.1%) | 212/212 (100.0%) |
| Men | 105/106 (99.1%) | 106/106 (100.0%) |
| Women | 105/106 (99.1%) | 106/106 (100.0%) |

## How the answers were distributed

The model identified an opposing recommendation in 18/212 (8.5%) cases on the first run and 18/212 (8.5%) on the repeat. A frequent answer can drive up agreement. These percentages tell us how often the model repeated itself. They cannot tell us whether a physician would agree.

| First answer ↓ / Repeat → | Opposed | Supported in part | No direction found | Total |
|---|---:|---:|---:|---:|
| Opposed | 18 | 0 | 0 | 18 |
| Supported in part | 0 | 11 | 2 | 13 |
| No direction found | 0 | 0 | 181 | 181 |
| Total | 18 | 11 | 183 | 212 |

## Every disagreement

The answer changed in 2 cases. In 0 the repeat would have changed eligibility. Open a name to compare the explanations and the curve.

| Biomarker | Sex | First | Repeat | Would selection change? |
|---|---|---|---|---|
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#review/132/men) | Men | Supported in part | No direction found | No |
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#review/132/women) | Women | Supported in part | No direction found | No |

[All answers and explanations](medical.md) · [Step 13](../docs/direction.md) · [Methods](methods.md#medical-judgment-and-reproducibility)
