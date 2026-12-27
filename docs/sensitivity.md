# How much can age alone predict?

A useful check on our adjustment is to enter age itself as a prediction. Before adjustment, the older person often dies first. After adjustment, predictions based on age alone should score close to 0.50. We also tried two nonlinear functions of age, squared distance from 45 and the sine of age divided by five.

| Sex | Sample | Age alone, unadjusted | Age, adjusted | Squared distance, adjusted | Sine, adjusted |
|---|---:|---:|---:|---:|---:|
| Men | Internal | 0.790 | 0.488  (0.469, 0.507) | 0.484  (0.462, 0.506) | 0.492  (0.469, 0.515) |
| Men | Later | 0.760 | 0.446  (0.365, 0.530) | 0.527  (0.470, 0.584) | 0.420  (0.353, 0.490) |
| Women | Internal | 0.808 | 0.484  (0.466, 0.502) | 0.503  (0.475, 0.531) | 0.505  (0.483, 0.526) |
| Women | Later | 0.798 | 0.487  (0.402, 0.573) | 0.456  (0.348, 0.569) | 0.489  (0.378, 0.601) |

Values are weighted C-indices. Parentheses give 95% confidence intervals. A departure from 0.50 signals that some age information may still affect the ranking. A result close to 0.50 overall can hide differences between studies.

## Comparing people of exactly the same recorded age

We kept each prediction fixed and counted only pairs of people the same age in completed years. That changes who can be compared. The intervals reflect shared participants and sampling units. A larger pair count alone does not establish a gain in precision.

| Sex | Sample | Same-age pairs | Same-age C | All eligible pairs | Continuously adjusted C |
|---|---:|---:|---:|---:|---:|
| Men | Internal | 63,162 | 0.619  (0.598, 0.640) | 3,549,193 | 0.617  (0.597, 0.638) |
| Men | Later | 5,264 | 0.673  (0.551, 0.776) | 334,436 | 0.667  (0.545, 0.771) |
| Women | Internal | 61,099 | 0.606  (0.585, 0.627) | 3,744,899 | 0.600  (0.576, 0.624) |
| Women | Later | 2,754 | 0.743  (0.672, 0.803) | 183,983 | 0.745  (0.651, 0.820) |

[Age adjustment and training](fitting.md) · [Results for each wave](../results/age-checks.json)

## How much the training population matters

We kept the selected terms and smoothing settings, then refitted coefficients and estimated correlations using only US records or leaving out clinical cohorts. The internal test compares the same people within a row. We also hid auxiliary measurements that were unavailable to the restricted fit.

| Sex | Restricted training | People | Published C | Same information C | Restricted C | Same information minus restricted (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Men | US only | 13,247 | 0.617  (0.597, 0.638) | 0.617  (0.597, 0.638) | 0.617  (0.597, 0.637) | −0.0001  (−0.0009, +0.0008) |
| Men | Without clinical cohorts | 13,247 | 0.617  (0.597, 0.638) | 0.617  (0.597, 0.638) | 0.617  (0.597, 0.637) | −0.0001  (−0.0008, +0.0007) |
| Women | US only | 14,804 | 0.600  (0.576, 0.624) | 0.600  (0.576, 0.624) | 0.600  (0.576, 0.624) | −0.0001  (−0.0008, +0.0006) |
| Women | Without clinical cohorts | 14,804 | 0.600  (0.576, 0.624) | 0.600  (0.576, 0.624) | 0.600  (0.576, 0.624) | 0.0000  (−0.0002, +0.0001) |

These comparisons cannot tell us what a separate search would have selected from each population. Missing readings were estimated. People recruited through hospitals can differ from those recruited through community surveys.

[Study populations and follow-up](cohorts.md) · [Return to validation](performance.md)
