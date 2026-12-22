# Count the readings behind each biomarker

Several finalists can give the same ranking, or reuse the same tape reading. We had to decide which results deserve separate places in the equation and how many readings a person would need to supply.

A person with an 80 cm waist and a 50 cm thigh has a [waist-to-thigh ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7048) of 1.60. Another person with a 90 cm waist and a 60 cm thigh has a ratio of 1.50. The larger waist goes with the smaller ratio. We let both waist and the ratio compete. Using both costs two tape readings.

Other differences disappear when we rank people. In women, [triglycerides divided by HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7080) and [the logarithm of that ratio after a unit conversion](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7081) gave the same ordering (C = 0.553809). We used one. We also preferred an average of repeated pressure measurements over individual attempts.

A **term** is the contribution of one biomarker to the equation. Several terms can reuse one reading. Others, such as the [urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/118), need two readings for a single term. We counted every distinct input once.

| Group | Passed individually | Terms in the full model | Distinct readings required |
|---|---:|---:|---:|
| Men | 41 | 36 | 32 |
| Women | 52 | 42 | 33 |

No one in the study supplied every reading in either full panel. Requiring complete data at this point would leave us with nobody to test.

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#joint/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#joint/women)

## Readings represented by another measurement

- [First systolic pressure reading](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/528) (both sexes) — The visit average represents the cuff readings in the model.
- [Plasma glucose regardless of fasting](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/953) (both sexes) — We kept the fasting result from the same draw when the fast was verified.
- [Relative fat mass](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6636) (both sexes) — Within each sex, it ranks people in the same order as waist divided by height.
- [Body roundness index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6637) (both sexes) — It gives the same ordering as waist divided by height too.
- [QUICKI insulin sensitivity index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6645/women) (women) — It reverses the ordering of HOMA-IR. We kept HOMA-IR.
- [Atherogenic index of plasma](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7081/women) (women) — We kept the triglyceride-to-HDL ratio. Taking its logarithm leaves the ranking intact.

[Next → Estimate missing measurements and check the estimates](missing.md)
