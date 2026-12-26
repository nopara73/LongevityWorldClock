# Count the readings behind each biomarker

We fitted the published equations from the sex-specific lists at [Step 13](direction.md). The [repeatability test](repeatability.md) evaluates those candidates separately.

A woman with an 80 cm waist and a height of 160 cm has a waist-to-height ratio of **0.50**. From the same two numbers we can estimate her relative fat mass at **76 − 20 ÷ 0.50 = 36%**.

Those two indices always put women in the same order. We gave them one place in the model, using waist-to-height ratio. Waist circumference itself can still tell us something different.

The reverse happens too. A single urine albumin-to-creatinine ratio requires two laboratory readings.

**We count the numbers you have to supply.** If several calculations use your height, it counts once.

| Sex | Passed Step 13 | Distinct terms | Readings needed | People with all readings in training |
|---|---:|---:|---:|---:|
| Men | 91 | 91 | 72 | 0 |
| Women | 94 | 92 | 71 | 0 |

Nobody supplied every reading in the full set. If we required complete records, we couldn’t even start comparing panels.

### Why two qualifying measurements in women have no term of their own

[Relative fat mass](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.7#test/6636/women) gives the same ranking as waist-to-height ratio. We counted the ratio once.

[Transferrin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.7#test/1454/women) passed the individual test in just 8 women. All had blood drawn for this test after the day of hospital admission. We could follow each woman from her blood draw, but we couldn’t combine that later result with her measurements on admission.

[Follow each measurement into the model](eligibility.md) · [Units and protocols](measurements.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.7#joint/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.7#joint/women)

[Next → Estimate missing measurements and check the estimates](missing.md)
