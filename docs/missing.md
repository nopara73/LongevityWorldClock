# Estimate missing measurements and check the estimates

No survey collected the entire list. Restricting the analysis to complete records would leave us with nobody. We used overlaps between surveys to investigate how tests might perform together.

None of the women with [a blood sedimentation test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/135) in our training data also had [their one-second exhaled volume](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/81) measured. But 4,007 of those women had serum albumin measured. Other surveys measured both albumin and lung function. The common measurements let us estimate how the missing tests might vary together.

A correlation measures how closely two readings move together, from −1 for perfectly opposite movement to +1 for perfectly parallel movement. We measured it wherever people supplied both readings. We estimated the missing correlations from shared tests, using only the training group. We used neither age nor survival outcomes to fill gaps when predicting mortality.

We hid known correlations, first individually and then in whole groups to mimic a survey that skipped several tests. An error of 0.07 means we might have estimated 0.33 where we could directly observe 0.40.

| Group | Unknown correlations | Mean error, separate | Mean error, blocks | Blocks, assume zero |
|---|---:|---:|---:|---:|
| Men | 70 | 0.043 | 0.074 | 0.261 |
| Women | 101 | 0.041 | 0.088 | 0.260 |

All errors are absolute differences. The harder check was hiding groups. It still can’t tell us the error on relationships no one observed.

For a missing reading we used the person’s other tests to estimate a range of plausible values. We averaged the points those values would add to the score.

**An estimate can predict death better than the measurement it replaces.** We hid systolic pressure in 10,170 men in the internal test. Our estimate correlated only 0.31 with actual pressure. Yet it ranked mortality better on those pairs (C = 0.592 estimated, 0.543 measured). The estimate carried information from other tests. That’s why we show results for complete records separately. The calculator requires every input.

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#gaps/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#gaps/women)

[Next → Group biomarkers that carry similar information](groups.md)
