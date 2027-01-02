# What changed when we restored hidden measurements?

We hid half the available groups of readings in each eligible 2015–18 US survey record. We kept shared ingredients together. Each comparison uses the same people before and after restoring the readings. Nobody had a complete panel, even after the reveal.

The local version borrows from other sampling units’ visible readings. The second version uses the development reference procedures without a local comparison sample. The calculator has to work under that second condition. Neither check establishes performance for a new assay.

## Hidden contributions to the mortality score

We can calculate the contribution of each hidden result directly. Coverage counts how often the middle 95% of the model’s possible contributions contained that value. The error is the mean absolute difference in mortality score units for the sum of the hidden terms.

| Available data | Panel | Usable / attempted | Hidden terms | Error | Coverage |
|---|---|---:|---:|---:|---:|
| Local sample | Men | 4,796 / 4,796 | 73,544 | 0.01781 | 94.9% |
| No local sample | Men | 4,796 / 4,796 | 73,544 | 0.01795 | 95.5% |
| Local sample | Women | 5,161 / 5,161 | 93,410 | 0.01590 | 93.9% |
| No local sample | Women | 5,161 / 5,161 | 93,410 | 0.01603 | 94.0% |

## Reference years

The clock converts each possible score to years and averages those ages. We also tried converting the mean score just once. Both columns measure absolute error against the richer record’s mean age. The last columns give the coverage and average width of the clock’s central 90% range. A wide range can cover most results while leaving a large error for one person.

| Available data | Panel | Average ages | Convert once | Coverage | Width in years |
|---|---|---:|---:|---:|---:|
| Local sample | Men | 9.86 | 10.11 | 97.0% | 51.4 |
| No local sample | Men | 10.25 | 10.42 | 97.1% | 54.2 |
| Local sample | Women | 11.79 | 11.91 | 94.7% | 54.8 |
| No local sample | Women | 11.90 | 12.00 | 94.5% | 56.6 |

## Where bias remains

A positive change means the estimate rose after we restored readings. Groups are defined by each version’s initial estimate. Their membership can differ. A small overall shift can hide substantial errors at the extremes. Results over 79 rely on extrapolation.

| Available data | Panel | All | Lowest tenth | 35 to under 45 | Highest tenth |
|---|---|---:|---:|---:|---:|
| Local sample | Men | -0.68 | -0.40 | -1.52 | +2.82 |
| No local sample | Men | +1.19 | +2.65 | +0.62 | +4.68 |
| Local sample | Women | -0.66 | -0.45 | -1.02 | +2.29 |
| No local sample | Women | +0.70 | +0.54 | +0.55 | +4.23 |

A profile needs a valid value for every term. If no compatible profile exists before or after the reveal, we count the attempt and omit the comparison. [All results](masking.json) · [Methods](README.md#score-a-partial-record) · [Mortality validation](../../docs/performance.md)
