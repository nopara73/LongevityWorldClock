# How often did the two judgments agree?

We sent 112 descriptions to GPT-6.3 Astra twice. Each call started with an empty history. The first run determined eligibility. We kept the second for this comparison alone. Both returned all 203 sex-specific answers. None was missing.

We asked about the direction of change. Only **Yes** passed. Both **No** and **Controversial** excluded an association. A switch between those two answers leaves the decision unchanged.

| Group | Same verdict | Same pass or exclude decision |
|---|---:|---:|
| Overall | 185/203 (91.1%) | 194/203 (95.6%) |
| Men | 92/101 (91.1%) | 97/101 (96.0%) |
| Women | 93/102 (91.2%) | 97/102 (95.1%) |

## How the answers were distributed

The model answered Yes in 104/203 (51.2%) cases on the first run and 97/203 (47.8%) on the repeat. A frequent answer can drive up agreement. These percentages tell us how often the model repeated itself. They cannot tell us whether a physician would agree.

| First answer ↓ / Repeat → | No | Yes | Controversial | Total |
|---|---:|---:|---:|---:|
| No | 27 | 0 | 5 | 32 |
| Yes | 0 | 96 | 8 | 104 |
| Controversial | 4 | 1 | 62 | 67 |
| Total | 31 | 97 | 75 | 203 |

## Every disagreement

The answer changed in 18 cases. In 9 the repeat would have changed eligibility. Open a name to compare the explanations and the curve.

| Biomarker | Sex | First | Repeat | Would selection change? |
|---|---|---|---|---|
| [Diastolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/8/women) | Women | Yes | Controversial | Yes |
| [Mean corpuscular volume](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/103/men) | Men | Yes | Controversial | Yes |
| [Mean corpuscular volume](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/103/women) | Women | Yes | Controversial | Yes |
| [Mean corpuscular hemoglobin concentration](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/105/men) | Men | No | Controversial | No |
| [Mean corpuscular hemoglobin concentration](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/105/women) | Women | No | Controversial | No |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/109/men) | Men | Controversial | No | No |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/109/women) | Women | Controversial | No | No |
| [Total serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/115/women) | Women | Controversial | Yes | Yes |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/124/men) | Men | Yes | Controversial | Yes |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/124/women) | Women | Yes | Controversial | Yes |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/126/men) | Men | Yes | Controversial | Yes |
| [Subscapular Skinfold](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/438/men) | Men | Yes | Controversial | Yes |
| [Subscapular Skinfold](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/438/women) | Women | Yes | Controversial | Yes |
| [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/690/men) | Men | No | Controversial | No |
| [Absolute Lymphocyte Count](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/972/men) | Men | No | Controversial | No |
| [Absolute Lymphocyte Count](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/972/women) | Women | No | Controversial | No |
| [Albumin-adjusted serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/7235/men) | Men | Controversial | No | No |
| [Albumin-adjusted serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/7235/women) | Women | Controversial | No | No |

[All answers and explanations](medical.md) · [Step 13](../docs/direction.md) · [Methods](methods.md#medical-judgment-and-reproducibility)
