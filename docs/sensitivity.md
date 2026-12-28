# How much can age alone predict?

> This page describes the [v2026-12-28.1 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-28.1). For the current screening through Step 13, see the [survival study](../research/README.md).

A useful check on our adjustment is to enter age itself as a prediction. Before adjustment, the older person often dies first. After adjustment, predictions based on age alone should score close to 0.50. We also tried two nonlinear functions of age, squared distance from 45 and the sine of age divided by five.

| Sex | Sample | Age alone, unadjusted | Age, adjusted | Squared distance, adjusted | Sine, adjusted |
|---|---:|---:|---:|---:|---:|
| Men | Internal | 0.791 | 0.488  (0.470, 0.507) | 0.484  (0.462, 0.506) | 0.492  (0.469, 0.515) |
| Men | Later | 0.761 | 0.449  (0.367, 0.534) | 0.531  (0.474, 0.587) | 0.423  (0.355, 0.493) |
| Women | Internal | 0.808 | 0.485  (0.467, 0.503) | 0.504  (0.476, 0.531) | 0.504  (0.483, 0.526) |
| Women | Later | 0.799 | 0.494  (0.410, 0.577) | 0.462  (0.354, 0.573) | 0.492  (0.384, 0.602) |

Values are weighted C-indices. Parentheses give 95% confidence intervals. A departure from 0.50 signals that some age information may still affect the ranking. A result close to 0.50 overall can hide differences between studies.

## Comparing people of exactly the same recorded age

We kept each prediction fixed and counted only pairs of people the same age in completed years. That changes who can be compared. The intervals reflect shared participants and sampling units. A larger pair count alone does not establish a gain in precision.

| Sex | Sample | Same-age pairs | Same-age C | All eligible pairs | Continuously adjusted C |
|---|---:|---:|---:|---:|---:|
| Men | Internal | 63,601 | 0.657  (0.633, 0.680) | 3,575,298 | 0.654  (0.630, 0.677) |
| Men | Later | 5,421 | 0.698  (0.567, 0.803) | 343,474 | 0.658  (0.529, 0.767) |
| Women | Internal | 61,540 | 0.637  (0.613, 0.660) | 3,770,959 | 0.634  (0.607, 0.660) |
| Women | Later | 2,820 | 0.793  (0.679, 0.874) | 188,166 | 0.776  (0.633, 0.875) |

[Age adjustment and training](fitting.md) · [Results for each wave](../results/age-checks.json)

## How much the training population matters

We kept the selected terms and smoothing settings, then refitted coefficients and estimated correlations using only US records or leaving out clinical cohorts. The internal test compares the same people within a row. We also hid auxiliary measurements that were unavailable to the restricted fit.

| Sex | Restricted training | People | Published C | Same information C | Restricted C | Same information minus restricted (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Men | US only | 13,443 | 0.654  (0.630, 0.677) | 0.654  (0.630, 0.677) | 0.654  (0.631, 0.678) | −0.0006  (−0.0016, +0.0004) |
| Men | Without clinical cohorts | 13,443 | 0.654  (0.630, 0.677) | 0.654  (0.630, 0.677) | 0.654  (0.631, 0.678) | −0.0006  (−0.0014, +0.0002) |
| Women | US only | 15,010 | 0.634  (0.607, 0.660) | 0.634  (0.607, 0.660) | 0.634  (0.607, 0.660) | −0.0001  (−0.0008, +0.0005) |
| Women | Without clinical cohorts | 15,010 | 0.634  (0.607, 0.660) | 0.634  (0.607, 0.660) | 0.634  (0.606, 0.660) | +0.0001  (−0.0001, +0.0003) |

These comparisons cannot tell us what a separate search would have selected from each population. Missing readings were estimated. People recruited through hospitals can differ from those recruited through community surveys.

[Study populations and follow-up](cohorts.md) · [Return to validation](performance.md)
