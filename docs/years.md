# Convert the mortality score to years

In our example a man has 9 mg/L of albumin and 120 mg/dL of creatinine in the same urine sample. That gives 100 × 9 ÷ 120 = **7.5 mg/g**. We look up the contribution of that ratio. After adding the other 10 terms his score is **0.173458**.

[Follow the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#years/men) · [Follow the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#years/women)

We could look for an age with exactly that median score. But what if he scores below the median at every age?

Instead, imagine one room for each age from 18 to 79, all with the same number of people of his sex. In each room, count the fraction who score below him. If 40% do, that room adds 0.40 years. Start at 18, add all 62 fractions and then add a projection for ages 80 and up.

**18 + 19.97187 + 0.00667 = 38.0 years** · [See every addition](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#distribution/men)

A reading of 45 means the fractions add up to 27 years above the floor of 18. Someone can beat the median in every room and still have many people below them. The median clock reading at age 20 is **37.0** years for men and **33.0** for women. This scale would be a poor way to guess someone’s birthday.

- **Who’s in each room?** We chose a single reference population, the US health surveys from 1988 to 2018. Comparing each score against the same mix of survey programs keeps the meaning of a year from changing with the mix of countries at each age.
- **Missing readings.** A single estimate can squeeze scores toward the middle. We drew 1,024 possible profiles per person using age and available measurements. Every woman in the reference needed an estimate for sedimentation rate. Our check using jointly observed readings also had to omit blood cadmium. That leaves extra uncertainty about the women’s scale. Your own calculation requires all readings and never asks for age. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#recovery/women)
- **Beyond 79.** We projected the trend at 55–79 upward without a ceiling. The answer at high scores depends strongly on that assumption. Change it and see how much the result moves. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#projection/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#projection/women)

We checked the conversion on all 128,688 internal and later test pairs. Before display rounding, every pair kept its original ranking. The scale describes a position in these reference groups. It cannot tell you how long you’ll live or what a treatment would change.

<details>
<summary>Look up a few scores and compare the two ways of estimating missing tests</summary>

| Score | Men · years | Women · years |
|---:|---:|---:|
| −0.22 | 18.0 | 19.0 |
| 0.00 | 24.0 | 27.3 |
| 0.35 | 50.5 | 47.4 |
| 0.85 | 75.7 | 73.8 |
| 1.00 | 82.6 | 81.4 |
| 1.20 | 91.9 | 91.7 |
| 1.50 | 106.1 | 107.0 |
| 2.00 | 130.1 | 132.6 |

The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

We also held the score fixed within each sex and changed how we built the reference. The left column gives the age when we filled each gap with one estimate. The next columns show what happened when we allowed 1,024 possible profiles instead. The intervals cover sampling uncertainty in the change.

| One estimate · years | Men · new | Change (95% CI) | Women · new | Change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 20.82 | +0.82 (+0.73 to +0.90) | 21.58 | +1.58 (+1.49 to +1.68) |
| 40 | 40.42 | +0.42 (+0.27 to +0.58) | 39.70 | −0.30 (−0.47 to −0.13) |
| 60 | 58.92 | −1.08 (−1.30 to −0.93) | 57.45 | −2.55 (−2.98 to −2.24) |
| 80 | 76.98 | −3.02 (−3.96 to −2.42) | 75.12 | −4.88 (−6.14 to −4.00) |
| 100 | 94.50 | −5.50 (−7.53 to −4.20) | 92.51 | −7.49 (−9.89 to −5.83) |
| 120 | 112.04 | −7.96 (−11.24 to −5.86) | 109.86 | −10.14 (−13.79 to −7.58) |

</details>

[Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
