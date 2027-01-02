# What changed when we restored hidden measurements?

We hid half the available groups of readings in each eligible 2015–18 US survey record. We kept shared ingredients together. Each comparison uses the same people before and after restoring the readings. Nobody had a complete panel, even after the reveal.

The local version borrows from other sampling units’ visible readings. The second version uses the development reference procedures without a local comparison sample. The calculator has to work under that second condition. Neither check establishes performance for a new assay.

## Hidden contributions to the mortality score

We can calculate the contribution of each hidden result directly. Coverage counts how often the middle 95% of the model’s possible contributions contained that value. The error is the mean absolute difference in mortality score units for the sum of the hidden terms.

| Available data | Panel | Usable / attempted | Hidden terms | Error | Coverage |
|---|---|---:|---:|---:|---:|
| Local sample | Men | 4,782 / 4,782 | 59,873 | 0.01827 | 95.2% |
| No local sample | Men | 4,782 / 4,782 | 59,873 | 0.01790 | 96.1% |
| Local sample | Women | 5,161 / 5,161 | 80,808 | 0.01650 | 93.8% |
| No local sample | Women | 5,161 / 5,161 | 80,808 | 0.01629 | 94.3% |

## Reference years

The clock converts each possible score to years and averages those ages. We also tried converting the mean score just once. Both columns measure absolute error against the richer record’s mean age. The last columns give the coverage and average width of the clock’s central 90% range. A wide range can cover most results while leaving a large error for one person.

| Available data | Panel | Average ages | Convert once | Coverage | Width in years |
|---|---|---:|---:|---:|---:|
| Local sample | Men | 9.64 | 9.98 | 97.4% | 54.7 |
| No local sample | Men | 9.81 | 10.01 | 97.1% | 56.2 |
| Local sample | Women | 12.12 | 12.23 | 94.3% | 55.9 |
| No local sample | Women | 12.07 | 12.13 | 95.1% | 57.8 |

## Where bias remains

A positive change means the estimate rose after we restored readings. Groups are defined by each version’s initial estimate. Their membership can differ. A small overall shift can hide substantial errors at the extremes. Results over 79 rely on extrapolation.

| Available data | Panel | All | Lowest tenth | 35 to under 45 | Highest tenth |
|---|---|---:|---:|---:|---:|
| Local sample | Men | -0.36 | +0.25 | -0.80 | +2.58 |
| No local sample | Men | +2.00 | +3.21 | +1.53 | +4.55 |
| Local sample | Women | -0.57 | -0.25 | -1.89 | +0.64 |
| No local sample | Women | +1.26 | +0.47 | +0.48 | +3.38 |

A profile needs a valid value for every term. If no compatible profile exists before or after the reveal, we count the attempt and omit the comparison. [All results](masking.json) · [Methods](README.md#score-a-partial-record) · [Mortality validation](../../docs/performance.md)
