# Estimate missing measurements and check the estimates

Some studies measured [waist circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/20). Another measured how fast red blood cells settle in a tube, a blood test called the [erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/135) (ESR).

**No woman in the training data had both.**

Another blood test, serum albumin, gave us a way to connect the two.

| Measurements recorded together | Women |
|---|---:|
| Waist and ESR | 0 |
| Waist and albumin | 17,820 |
| ESR and albumin | 4,007 |

We used albumin and other shared measurements to estimate how the missing tests might vary together. For each person, we worked out a range of plausible readings and averaged the points they’d add to the score.

### How close did we get?

We tried to predict who died first in pairs drawn from 12,033 men. First we used their recorded [BMI](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/27). Then we hid those readings, estimated them from other tests and tried again on the same pairs.

| What we used | Predictions correct |
|---|---:|
| Actual measurement | 56.1% |
| Estimate from other tests | 54.8% |

We can check an estimate against a reading we deliberately hid. We can’t do that for waist and ESR. No one measured them together in these women.

<details>
<summary>How well could we recover relationships between tests?</summary>

A correlation near +1 means two measurements tend to rise together. Near −1 they move in opposite directions. Zero means there’s no straight-line relationship.

For waist and ESR we estimated a correlation of 0.18 on the scale used for fitting. Other values could fit the available data too. The estimate assumes that relationships carry across studies.

We hid correlations we could measure, first one at a time, then in groups to mimic studies that skipped a whole set of tests. The table shows average absolute errors. Estimating 0.33 for a known correlation of 0.40 gives an error of 0.07.

| | Unknown correlations | Hide one at a time | Hide a group | Hide a group and assume zero |
|---|---:|---:|---:|---:|
| Men | 10 | 0.033 | 0.060 | 0.189 |
| Women | 38 | 0.035 | 0.062 | 0.201 |

In the individual test above, the correlation between the measured and estimated readings was 0.89. Other tests can supply clues about mortality that the original reading lacks. We report results for [people with every reading measured](performance.md) separately.

[How we estimated missing relationships](fitting.md#fit-two-correlation-matrices-on-each-training-sample)

</details>

We used estimates for research. **The calculator requires every reading.**

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#gaps/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#gaps/women)

[Next → Group biomarkers that carry similar information](groups.md)
