# What does a biological age of 45 mean?

In our example a man has 9 mg/L of albumin and 120 mg/dL of creatinine in the same urine sample. That gives 100 × 9 ÷ 120 = **7.5 mg/g**. We look up the contribution of that ratio. After adding the other five terms his score is **0.224927**.

[Follow all seven readings in the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.3#years/men) · [Follow all twelve in the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.3#years/women)

We could look for an age with exactly that median score. But what if he scores below the median at every age?

Instead, imagine one room for each age from 18 to 79, all with the same number of people of his sex. In each room, count the fraction who score below him. If 40% do, that room adds 0.40 years. Start at 18, add all 62 fractions and then add a projection for ages 80 and up.

**18 + 29.82728 + 0.15783 = 48.0 years** · [See every addition](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.3#distribution/men)

A reading of 45 means the fractions add up to 27 years above the floor of 18. Someone can beat the median in every room and still have many people below them. The median age-20 reading is **33.4** years for men and **35.7** for women. This scale would be a poor way to guess someone’s birthday.

- **Who’s in each room?** We chose a single reference population, the US health surveys from 1988 to 2018. Comparing each score against the same mix of survey programs keeps the meaning of a year from changing with the mix of countries at each age.
- **Missing readings.** A single estimate can squeeze scores toward the middle. We drew 1,024 possible profiles per person using age and available measurements. Every woman in the reference needed an estimate for ESR. We could check the remaining terms together, leaving extra uncertainty about the women’s scale. Your own calculation requires all readings and never asks for age. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.3#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.3#recovery/women)
- **Beyond 79.** We projected the trend at 55–79 upward without a ceiling. The answer at high scores depends strongly on that assumption. Change it and see how much the result moves. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.3#projection/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.3#projection/women)

We checked the conversion on all 128,687 internal and later test pairs. Before display rounding, every pair kept its original ranking. The scale describes a position in these reference groups. It cannot tell you how long you’ll live or what a treatment would change.

<details>
<summary>Look up a few scores and compare the two ways of estimating missing tests</summary>

| Score | Men · years | Women · years |
|---:|---:|---:|
| −0.22 | 21.9 | 18.2 |
| 0.00 | 35.1 | 25.7 |
| 0.35 | 54.1 | 48.7 |
| 0.85 | 74.3 | 75.3 |
| 1.00 | 79.9 | 82.7 |
| 1.20 | 87.4 | 92.4 |
| 1.50 | 98.6 | 106.9 |
| 2.00 | 117.8 | 131.1 |

The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

We also held the score fixed within each sex and changed how we built the reference. The left column gives the age when we filled each gap with one estimate. The next columns show what happened when we allowed 1,024 possible profiles instead. The intervals cover sampling uncertainty in the change.

| One estimate · years | Men · new | Change (95% CI) | Women · new | Change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 21.26 | +1.26 (+1.16 to +1.37) | 21.45 | +1.45 (+1.33 to +1.56) |
| 40 | 40.49 | +0.49 (+0.33 to +0.65) | 39.96 | −0.04 (−0.22 to +0.15) |
| 60 | 58.42 | −1.58 (−1.81 to −1.40) | 57.80 | −2.20 (−2.54 to −1.85) |
| 80 | 76.30 | −3.70 (−4.57 to −3.12) | 75.05 | −4.95 (−5.92 to −4.00) |
| 100 | 93.57 | −6.43 (−8.32 to −5.23) | 92.03 | −7.97 (−9.81 to −6.08) |
| 120 | 110.79 | −9.21 (−12.23 to −7.26) | 108.60 | −11.40 (−14.18 to −8.47) |

</details>

[Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
