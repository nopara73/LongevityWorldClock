# Convert the mortality score to years

A mortality score tells us which person the equation ranks higher. It has no natural unit. We chose to express it in years by comparing a person with people of the same sex at each age.

Take the [woman in the calculator example](women.md). Her systolic blood pressure of 118 mmHg contributes -0.001863. Adding all 20 terms gives **-0.388957**. The equation ranks the person with the higher score as more likely to die first.

[Follow the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#years/men) · [Follow the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#years/women)

If we looked for an age group where her score was typical, we’d find none. She scores below the median at **every** age in our reference population.

Imagine one room for each age from 18 to 79, all with the same number of women. In each room, count the fraction who score below her. In the room of 20-year-olds, 11.5% do. That room adds 0.115 years. Start at 18, add all 62 fractions and then add a projection for ages 80 and up.

**18 + 3.62613 + 0.00474 ≈ 21.6 years** · [See every addition](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#distribution/women)

Some older adults score lower than a typical 20-year-old. Those older groups contribute to the total too. The median clock reading at age 20 is **36.6** years for men and **39.6** for women.

At ages 18–19, an estimated 1.4% of men and 9.7% of women scored above 80 years, including people with estimated readings. At those ages we couldn’t establish better-than-chance mortality ranking. A high reading does not tell us that a teenager has the risk of an 80-year-old.

We also checked pregnancy separately in the 1999–2018 US surveys. At ages 20–44 the median reading was 78.6 years for pregnant women and 41.4 for other women with known status. Every comparison involved estimated tests. **The clock is unsuitable during pregnancy.** [See which terms account for the difference](interpretation.md#pregnancy).

- **Who’s in each room?** We chose a single reference population, the US health surveys from 1988 to 2018. That way, the mix of countries doesn’t change with age.
- **Missing readings.** A single estimate can squeeze scores toward the middle. We drew 1,024 possible profiles per person using age and available measurements. We used the same underlying measurements for related calculations, so waist divided by height agrees with the waist and height in the profile. Tests missing from an entire survey depend on what we can learn elsewhere. Simulating more profiles reduces numerical noise. It can’t recover a relationship the data never identified. The personal calculation requires all readings and never asks for age. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#recovery/women)
- **Beyond 79.** We projected the trend at 55–79 upward without a ceiling. The answer at high scores depends strongly on that assumption. Change it and see how much the result moves. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#projection/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.3#projection/women)

We checked the conversion on all 132,124 internal and later test pairs. Before display rounding, every pair kept its original ranking. The scale describes a position in these reference groups. It cannot tell you how long you’ll live or what a treatment would change.

<details>
<summary>Look up a few scores and compare the two ways of estimating missing tests</summary>

| Score | Men · years | Women · years |
|---:|---:|---:|
| −0.22 | 19.7 | 27.3 |
| 0.00 | 27.7 | 38.3 |
| 0.35 | 45.6 | 59.4 |
| 0.85 | 66.7 | 90.1 |
| 1.00 | 72.5 | 99.5 |
| 1.20 | 80.1 | 112.0 |
| 1.50 | 91.2 | 130.7 |
| 2.00 | 110.3 | 161.8 |

The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

In a few cases, no value we could draw for a missing reading would keep a calculated index inside its training range. We kept the measured inputs and used the same [curve beyond the training range](scale.md) as the calculator. The affected indices and counts were A Body Shape Index (ABSI) · men (1) and Geriatric Nutritional Risk Index · women (2).

We also held the score fixed within each sex and changed how we built the reference. The left column gives the age when we filled each gap with one estimate. The next columns show what happened when we allowed 1,024 possible profiles instead. The intervals cover sampling uncertainty in the change.

| One estimate · years | Men · profiles | Change (95% CI) | Women · profiles | Change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 20.31 | +0.31 (+0.26 to +0.36) | 20.54 | +0.54 (+0.45 to +0.62) |
| 40 | 40.07 | +0.07 (−0.05 to +0.18) | 40.49 | +0.49 (+0.29 to +0.63) |
| 60 | 58.85 | −1.15 (−1.36 to −0.96) | 59.08 | −0.92 (−1.66 to −0.66) |
| 80 | 77.39 | −2.61 (−3.30 to −2.05) | 77.35 | −2.65 (−4.74 to −1.97) |
| 100 | 95.47 | −4.53 (−6.03 to −3.29) | 95.63 | −4.37 (−8.21 to −3.15) |
| 120 | 113.61 | −6.39 (−8.75 to −4.37) | 113.66 | −6.34 (−12.20 to −4.54) |

</details>

[Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
