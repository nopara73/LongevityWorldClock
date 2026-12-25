# How often did the two judgments agree?

We sent 111 sets of curves and source extracts to GPT-6.3 Astra twice. Each call started with an empty history. The first run determined eligibility. We kept the second for this comparison alone. Both returned all 201 sex-specific answers. None was missing.

An opposing recommendation excluded an association. A switch between support and silence leaves the decision unchanged.

| Group | Same verdict | Same pass or exclude decision |
|---|---:|---:|
| Overall | 201/201 (100.0%) | 201/201 (100.0%) |
| Men | 101/101 (100.0%) | 101/101 (100.0%) |
| Women | 100/100 (100.0%) | 100/100 (100.0%) |

## How the answers were distributed

The model identified an opposing recommendation in 12/201 (6.0%) cases on the first run and 12/201 (6.0%) on the repeat. A frequent answer can drive up agreement. These percentages tell us how often the model repeated itself. They cannot tell us whether a physician would agree.

| First answer ↓ / Repeat → | Opposed | Supported in part | No direction found | Total |
|---|---:|---:|---:|---:|
| Opposed | 12 | 0 | 0 | 12 |
| Supported in part | 0 | 8 | 0 | 8 |
| No direction found | 0 | 0 | 181 | 181 |
| Total | 12 | 8 | 181 | 201 |

## Every disagreement

Every answer matched.

[All answers and explanations](medical.md) · [Step 13](../docs/direction.md) · [Methods](methods.md#medical-judgment-and-reproducibility)
