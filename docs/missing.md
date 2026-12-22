# Estimate missing measurements and check the estimates

None of the women with [a blood sedimentation test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/135) in our training data had a lung function reading. But 4,007 of those women had serum albumin measured. Other surveys measured both albumin and lung function. The common measurements let us estimate how the missing tests might vary together.

A correlation measures how closely two readings move together, from −1 for perfectly opposite movement to +1 for perfectly parallel movement. We measured it wherever people supplied both readings. We estimated the missing correlations from shared tests, using only the training group. We used neither age nor survival outcomes to fill gaps when predicting mortality.

We hid known correlations, first individually and then in whole groups to mimic a survey that skipped several tests. An error of 0.07 means we might have estimated 0.33 where we could directly observe 0.40.

| Group | Unknown correlations | Mean error, separate | Mean error, blocks | Blocks, assume zero |
|---|---:|---:|---:|---:|
| Men | 77 | 0.040 | 0.065 | 0.226 |
| Women | 103 | 0.035 | 0.067 | 0.233 |

All errors are absolute differences. The harder check was hiding groups. It still can’t tell us the error on relationships no one observed.

For a missing reading we used the person’s other tests to estimate a range of plausible values. We averaged the points those values would add to the score.

**An estimate can predict death better than the measurement it replaces.** We hid systolic pressure in 10,170 men in the internal test. Our estimate correlated only 0.33 with actual pressure. Yet it ranked mortality better on those pairs (C = 0.591 estimated, 0.543 measured). The estimate carried information from other tests. That’s why we show results for complete records separately. The calculator requires every input.

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#gaps/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#gaps/women)

[Next → Group biomarkers that carry similar information](groups.md)
