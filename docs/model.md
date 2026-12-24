# Count the readings behind each biomarker

Several finalists can give the same ranking, or reuse the same tape reading. We had to decide which results deserve separate places in the equation and how many readings a person would need to supply.

A person with an 80 cm waist and a 50 cm thigh has a [waist-to-thigh ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7048) of 1.60. Another person with a 90 cm waist and a 60 cm thigh has a ratio of 1.50. The larger waist goes with the smaller ratio. Both waist circumference and the ratio passed our mortality and medical checks. The two terms together need two tape readings.

Now consider a woman 160 cm tall with an 80 cm waist. Her [waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/31) is 0.50. The [relative fat mass](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6636) formula estimates her body fat at 76 − 20 / 0.50 = 36%. Once we know the ratio and sex we know the estimate exactly. We counted the two targets separately, tested their shared signal once and gave the ratio one place in the model.

A **term** is the contribution of one biomarker to the equation. Several terms can reuse one reading. Others, such as the [urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/118), need two readings for a single term. We counted every distinct input once.

| Group | Passed individually | Terms in the full model | Distinct readings required |
|---|---:|---:|---:|
| Men | 45 | 44 | 35 |
| Women | 43 | 42 | 36 |

Requiring complete data for either full panel would leave us with nobody to test.

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#joint/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#joint/women)

## Readings represented by another measurement

- [Relative fat mass](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6636) (both sexes) — Within each sex this gives the same ranking as waist divided by height.

[Next → Estimate missing measurements and check the estimates](missing.md)
