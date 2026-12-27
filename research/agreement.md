# How often did the two judgments agree?

We sent 106 sets of curves and source extracts to GPT-6.3 Astra twice. Each call started with an empty history. The first run determined eligibility. We kept the second for this comparison alone. Both returned all 192 sex-specific answers. None was missing.

An opposing recommendation excluded an association. A switch between support and silence leaves the decision unchanged.

| Group | Same verdict | Same pass or exclude decision |
|---|---:|---:|
| Overall | 189/192 (98.4%) | 191/192 (99.5%) |
| Men | 95/97 (97.9%) | 96/97 (99.0%) |
| Women | 94/95 (98.9%) | 95/95 (100.0%) |

## How the answers were distributed

The model identified an opposing recommendation in 12/192 (6.2%) cases on the first run and 13/192 (6.8%) on the repeat. A frequent answer can drive up agreement. These percentages tell us how often the model repeated itself. They cannot tell us whether a physician would agree.

| First answer ↓ / Repeat → | Opposed | Supported in part | No direction found | Total |
|---|---:|---:|---:|---:|
| Opposed | 12 | 0 | 0 | 12 |
| Supported in part | 0 | 10 | 2 | 12 |
| No direction found | 1 | 0 | 167 | 168 |
| Total | 13 | 10 | 169 | 192 |

## Every disagreement

The answer changed in 3 cases. In 1 the repeat would have changed eligibility. Open a name to compare the explanations and the curve.

| Biomarker | Sex | First | Repeat | Would selection change? |
|---|---|---|---|---|
| [Maximum handgrip strength](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-27.2#review/53/men) | Men | Supported in part | No direction found | No |
| [Maximum handgrip strength](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-27.2#review/53/women) | Women | Supported in part | No direction found | No |
| [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-27.2#review/131/men) | Men | No direction found | Opposed | Yes |

[All answers and explanations](medical.md) · [Step 13](../docs/direction.md) · [Methods](methods.md#medical-judgment-and-reproducibility)
