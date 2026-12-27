# Convert the mortality score to years

The [woman in our example](women.md#how-the-curves-add-up) has a score of **−0.0877**. How old does that make her?

The same score can occur at many ages. A particularly low score may fall below the median at every age.

We count what fraction of women at each age had a lower score than hers. The higher her score, the more years those fractions add.

### How she gets 20.9 years

Start at 18. Compare her with women aged 18, then 19, then 20, all the way through 79. Each age group can add up to one year.

Among 20-year-olds, **11.5%** scored lower than she did. That adds **0.115 years**. We do the same calculation at every age.

| | Years |
|---|---:|
| Starting age | 18 |
| [Add up the fractions for ages 18–79](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#distribution/women) | +2.920 |
| Add the projected contribution from ages 80 and up | +0.002 |
| **Clock reading** | **20.9** |

We compare men with other men in the same way. **You never enter your own age.**

[Follow the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#years/men) · [Follow the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#years/women)

### Why a typical 20-year-old can score much older

Plenty of people over 20 have lower scores than a typical 20-year-old. Each of those older age groups still adds something.

At age 20, the median clock reading was **42.5 years for men** and **36.7 for women**.

The number tells you where your score falls among people of different ages. It can’t tell you how long you’ll live or how many years a treatment might buy you.

### How well could we recover the age scale?

In the US reference sample at ages 18–79, **6,844 men** and **3,833 women** had every reading for their equation. We took the measurements we could observe together, hid some readings and tried to recover the distribution of scores at each age. Drawing possible profiles using age and other measurements beat a single estimate in **32 of 32 trials for men and 23 of 32 trials for women**. This checks the distribution for the measurements we could test. It cannot validate anyone’s biological age.

[Men’s results](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#recovery/men) · [Women’s results](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#recovery/women)

### Where the number can mislead

- **Ages 18–19.** An estimated 6.5% of men and 5.3% of women scored above 80. A reading above 80 does not imply the same mortality risk as an 80-year-old.
- **Pregnancy.** Among women aged 20–44, the median was 57.3 during pregnancy and 39.3 outside pregnancy. This comparison uses estimated measurements. **The clock is unsuitable during pregnancy.** [See which terms made the difference](interpretation.md#pregnancy).
- **High scores.** From 80 onward, we extend the trend we observed at ages 55–79. There’s no ceiling. At very high scores the result depends heavily on that projection. Try changing it for [men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#projection/men) or [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#projection/women).

<details>
<summary>Whose scores did we compare her with?</summary>

We used US health surveys from 1988 to 2018 so the mix of countries wouldn’t change with age. We gave each age equal weight. The pregnancy check used the 1999–2018 surveys.

Filling in each missing reading with a single estimate would bunch scores toward the middle. Instead, we generated 1,024 possible profiles for each participant using their age and recorded measurements. We kept the measurements we knew. Calculations that shared an ingredient used the same value for it.

We estimated 14.5% of the men's contributions and 19.0% of the women's. Drawing more profiles cannot verify the relationships between tests that no survey collected together.

We used age to build the reference groups. Once we fixed the scale, we needed only the person’s sex and complete measurements to calculate their result.

We checked 7,812,511 pairs across both test samples. Converting to years never reversed their order. One pair tied when we compared scores to 12 decimal places but differed at that precision in years. Rounding the ages to one decimal created 9,197 ties.

Check the estimates · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#recovery/women)

</details>

<details>
<summary>Look up a score on either scale</summary>

| Score | Men · years | Women · years |
|---:|---:|---:|
| −0.22 | 18.1 | 18.5 |
| 0.00 | 21.3 | 23.9 |
| 0.35 | 41.2 | 43.3 |
| 0.85 | 75.3 | 75.5 |
| 1.00 | 85.0 | 85.4 |
| 1.20 | 98.0 | 98.6 |
| 1.50 | 117.9 | 118.5 |
| 2.00 | 151.6 | 152.0 |

The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

</details>

<details>
<summary>How sensitive are the ages to the way we estimate missing readings?</summary>



We kept each score fixed and changed how we estimated missing readings in the reference population. The first column gives the result with one estimate per person. The other columns show what happened when we used 1,024 possible profiles instead. The intervals describe sampling uncertainty in the change.

| One estimate · years | Men · profiles | Change (95% CI) | Women · profiles | Change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 20.51 | +0.51 (+0.44 to +0.59) | 20.42 | +0.42 (+0.35 to +0.50) |
| 40 | 40.36 | +0.36 (+0.16 to +0.49) | 39.52 | −0.48 (−0.70 to −0.31) |
| 60 | 58.39 | −1.61 (−2.32 to −1.29) | 57.21 | −2.79 (−3.59 to −2.38) |
| 80 | 76.48 | −3.52 (−5.59 to −2.65) | 75.13 | −4.87 (−7.04 to −3.79) |
| 100 | 94.26 | −5.74 (−9.69 to −4.10) | 92.88 | −7.12 (−11.08 to −5.24) |
| 120 | 111.83 | −8.17 (−14.19 to −5.66) | 110.55 | −9.45 (−15.36 to −6.56) |

</details>

[Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
