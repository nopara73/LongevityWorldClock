# What does a biological age of 45 mean?

In our example, a man has a waist of 90 cm and a thigh circumference of 55 cm. His waist-to-thigh ratio is 1.636. We look up the contributions of both his waist and that ratio. After adding the other terms his score is **0.341161**.

[Follow all seven readings in the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#years/men) · [Follow all nine in the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#years/women)

We could look for an age with exactly that median score. But what if he scores below the median at every age?

Instead, imagine one room for each age from 18 to 79, all with the same number of people of his sex. In each room, count the fraction who score below him. If 40% do, that room adds 0.40 years. Start at 18, add all 62 fractions and then add a projection for ages 80 and up.

**18 + 28.56135 + 0.06623 = 46.6 years** · [See every addition](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#distribution/men)

A reading of 45 means the fractions add up to 27 years above the floor of 18. Someone can beat the median in every room and still have many people below them. The median age-20 reading is **32.5** years for men and **36.4** for women. This scale would be a poor way to guess someone’s birthday.

- **Missing readings.** Filling each gap with a single expected value can squeeze scores toward the middle. For the reference we instead drew 1,024 possible profiles per person from their age and available measurements. A complete record stays the same across all draws. The personal formula takes all the listed readings and never asks for age. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#recovery/women)
- **Beyond 79.** We projected the trend at 55–79 upward without a ceiling. The answer at high scores depends strongly on that assumption. Change it and see how much the result moves. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#projection/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#projection/women)

The scale describes a position in these reference groups. It cannot tell you how long you’ll live or what a treatment would change.

<details>
<summary>Look up a few scores and compare the two ways of estimating missing tests</summary>

| Score | Men · years | Women · years |
|---:|---:|---:|
| −0.22 | 24.4 | 21.2 |
| 0.00 | 33.3 | 31.5 |
| 0.35 | 46.9 | 49.6 |
| 0.85 | 62.3 | 71.9 |
| 1.00 | 66.3 | 78.1 |
| 1.20 | 71.5 | 86.5 |
| 1.50 | 79.1 | 98.8 |
| 2.00 | 92.0 | 119.1 |

The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

We also held the score fixed within each sex and changed how we built the reference. The left column gives the age when we filled each gap with one estimate. The next columns show what happened when we allowed 1,024 possible profiles instead. The intervals cover sampling uncertainty in the change.

| One estimate · years | Men · new | Change (95% CI) | Women · new | Change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 20.69 | +0.69 (+0.61 to +0.77) | 21.06 | +1.06 (+0.97 to +1.15) |
| 40 | 40.24 | +0.24 (+0.11 to +0.37) | 40.40 | +0.40 (+0.25 to +0.54) |
| 60 | 58.82 | −1.18 (−1.38 to −1.02) | 58.44 | −1.56 (−1.95 to −1.34) |
| 80 | 77.02 | −2.98 (−3.85 to −2.30) | 76.31 | −3.69 (−5.03 to −3.02) |
| 100 | 94.63 | −5.37 (−7.29 to −3.90) | 93.96 | −6.04 (−8.73 to −4.80) |
| 120 | 112.27 | −7.73 (−10.88 to −5.30) | 111.45 | −8.55 (−12.86 to −6.61) |

</details>

[Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
