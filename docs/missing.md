# Estimate missing measurements and check the estimates

Nobody in the women’s development sample had both a [waist measurement](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#test/20) and an [erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#test/135) (ESR). We can’t simply look up whether a larger waist tends to go with a higher ESR.

We do have **4,007 women with ESR and serum albumin** and **17,820 with waist and serum albumin**. Albumin and other shared tests give us an indirect estimate.

A correlation measures how closely two readings move together, from −1 for perfectly opposite movement to +1 for perfectly parallel movement. We measured correlations wherever possible. From the overlaps we estimated a correlation of 0.18 between ESR and waist on the scale used for modeling. That estimate depends on relationships carrying across surveys. Two different answers can fit the observed data equally well.

We hid known correlations, first individually and then in whole groups to mimic a survey that skipped several tests. An error of 0.07 means we might have estimated 0.33 where we could directly observe 0.40.

| Group | Unknown correlations | Mean error, separate | Mean error, blocks | Blocks, assume zero |
|---|---:|---:|---:|---:|
| Men | 10 | 0.033 | 0.060 | 0.189 |
| Women | 38 | 0.035 | 0.062 | 0.201 |

All errors are absolute differences. The harder check was hiding groups. It still can’t tell us the error on relationships no one observed.

For a missing reading we used the person’s other tests to estimate a range of plausible values. We averaged the points those values would add to the score.

We also hid a known reading and tried to recover it from the other measurements. For [BMI](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#test/27) in 12,033 men, the correlation between estimated and measured values was 0.89. On the same pairs the measured reading gave C = 0.561 and the estimate gave 0.548. An estimate can carry information from other tests that the measurement itself lacks. That’s why we report results with complete inputs separately. The calculator requires every reading.

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#gaps/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#gaps/women)

[Next → Group biomarkers that carry similar information](groups.md)
