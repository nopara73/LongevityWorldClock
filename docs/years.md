# Convert the mortality score to years

A mortality score tells us which person the equation ranks higher. It has no natural unit. We chose to express it in years by comparing a person with people of the same sex at each age.

In our example a man has 9 mg/L of albumin and 120 mg/dL of creatinine in the same urine sample. That gives 100 × 9 ÷ 120 = **7.5 mg/g**. We look up the contribution of that ratio. After adding the other 4 terms his score is **0.281128**.

[Follow the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#years/men) · [Follow the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#years/women)

We could look for an age with exactly that median score. But what if he scores below the median at every age?

Instead, imagine one room for each age from 18 to 79, all with the same number of people of his sex. In each room, count the fraction who score below him. If 40% do, that room adds 0.40 years. Start at 18, add all 62 fractions and then add a projection for ages 80 and up.

**18 + 33.59230 + 0.23156 = 51.8 years** · [See every addition](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#distribution/men)

A reading of 45 means the fractions add up to 27 years above the floor of 18. Someone can beat the median in every room and still have many people below them. The median clock reading at age 20 is **33.8** years for men and **35.7** for women. This scale would be a poor way to guess someone’s birthday.

- **Who’s in each room?** We chose a single reference population, the US health surveys from 1988 to 2018. Comparing each score against the same mix of survey programs keeps the meaning of a year from changing with the mix of countries at each age.
- **Missing readings.** A single estimate can squeeze scores toward the middle. We drew 1,024 possible profiles per person using age and available measurements. Every woman in the reference needed an estimate for sedimentation rate. Our check using jointly observed readings could cover only the other 12 tests. That leaves extra uncertainty about the women’s scale. Your own calculation requires all readings and never asks for age. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#recovery/women)
- **Beyond 79.** We projected the trend at 55–79 upward without a ceiling. The answer at high scores depends strongly on that assumption. Change it and see how much the result moves. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#projection/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#projection/women)

We checked the conversion on all 128,635 internal and later test pairs. Before display rounding, every pair kept its original ranking. The scale describes a position in these reference groups. It cannot tell you how long you’ll live or what a treatment would change.

<details>
<summary>Look up a few scores and compare the two ways of estimating missing tests</summary>

| Score | Men · years | Women · years |
|---:|---:|---:|
| −0.22 | 22.6 | 19.4 |
| 0.00 | 36.1 | 29.1 |
| 0.35 | 55.1 | 51.8 |
| 0.85 | 74.8 | 79.1 |
| 1.00 | 80.1 | 86.8 |
| 1.20 | 87.4 | 97.1 |
| 1.50 | 98.3 | 112.1 |
| 2.00 | 117.1 | 137.5 |

The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

We also held the score fixed within each sex and changed how we built the reference. The left column gives the age when we filled each gap with one estimate. The next columns show what happened when we allowed 1,024 possible profiles instead. The intervals cover sampling uncertainty in the change.

| One estimate · years | Men · new | Change (95% CI) | Women · new | Change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 21.47 | +1.47 (+1.37 to +1.58) | 21.11 | +1.11 (+1.00 to +1.22) |
| 40 | 40.54 | +0.54 (+0.39 to +0.70) | 40.45 | +0.45 (+0.27 to +0.62) |
| 60 | 58.45 | −1.55 (−1.82 to −1.35) | 57.93 | −2.07 (−2.49 to −1.76) |
| 80 | 76.08 | −3.92 (−5.04 to −3.22) | 74.90 | −5.10 (−6.41 to −4.27) |
| 100 | 93.11 | −6.89 (−9.24 to −5.44) | 91.44 | −8.56 (−11.10 to −7.01) |
| 120 | 110.13 | −9.87 (−13.72 to −7.52) | 107.61 | −12.39 (−16.49 to −9.98) |

</details>

[Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
