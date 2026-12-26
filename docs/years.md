# Convert the mortality score to years

The [woman in our example](women.md#how-the-curves-add-up) has a score of **−0.0653**. How old does that make her?

The same score can occur at many ages. A particularly low score may fall below the median at every age.

We count what fraction of women at each age had a lower score than hers. The higher her score, the more years those fractions add.

### How she gets 18.3 years

Start at 18. Compare her with women aged 18, then 19, then 20, all the way through 79. Each age group can add up to one year.

Among 20-year-olds, **0.6%** scored lower than she did. That adds **0.006 years**. We do the same calculation at every age.

| | Years |
|---|---:|
| Starting age | 18 |
| [Add up the fractions for ages 18–79](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#distribution/women) | +0.346 |
| Add the projected contribution from ages 80 and up | +0.000 |
| **Clock reading** | **18.3** |

We compare men with other men in the same way. **You never enter your own age.**

[Follow the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#years/men) · [Follow the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#years/women)

### Why a typical 20-year-old can score much older

Plenty of people over 20 have lower scores than a typical 20-year-old. Each of those older age groups still adds something.

At age 20, the median clock reading was **42.7 years for men** and **45.3 for women**.

The number tells you where your score falls among people of different ages. It can’t tell you how long you’ll live or how many years a treatment might buy you.

### How well could we recover the age scale?

Nobody had every measurement. We hid some readings in the largest subsets we could check, then tried to recover the distribution of scores at each age. Drawing possible profiles using age and other measurements beat a single estimate in **32 of 32 trials for men and 0 of 32 trials for women**. This checks the distribution for those subsets. It cannot validate anyone’s biological age.

[Men’s results](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#recovery/men) · [Women’s results](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#recovery/women)

### Where the number can mislead

- **Ages 18–19.** An estimated 6.1% of men and 11.6% of women scored above 80. A reading above 80 does not imply the same mortality risk as an 80-year-old.
- **Pregnancy.** Among women aged 20–44, the median was 75.0 during pregnancy and 43.8 outside pregnancy. This comparison uses estimated measurements. **The clock is unsuitable during pregnancy.** [See which terms made the difference](interpretation.md#pregnancy).
- **High scores.** From 80 onward, we extend the trend we observed at ages 55–79. There’s no ceiling. At very high scores the result depends heavily on that projection. Try changing it for [men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#projection/men) or [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#projection/women).

<details>
<summary>Whose scores did we compare her with?</summary>

We used US health surveys from 1988 to 2018 so the mix of countries wouldn’t change with age. We gave each age equal weight. The pregnancy check used the 1999–2018 surveys.

Filling in each missing reading with a single estimate would bunch scores toward the middle. Instead, we generated 1,024 possible profiles for each participant using their age and recorded measurements. We kept the measurements we knew. Calculations that shared an ingredient used the same value for it.

We estimated 20.6% of the men's contributions and 16.8% of the women's. Drawing more profiles cannot verify the relationships between tests that no survey collected together.

We used age to build the reference groups. Once we fixed the scale, we needed only the person’s sex and complete measurements to calculate their result.

We checked 7,877,942 pairs across both test samples. Before rounding for display, converting to years preserved the order of every pair.

Check the estimates · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#recovery/women)

</details>

<details>
<summary>Look up a score on either scale</summary>

| Score | Men · years | Women · years |
|---:|---:|---:|
| −0.22 | 19.0 | 18.0 |
| 0.00 | 24.7 | 19.0 |
| 0.35 | 44.9 | 35.1 |
| 0.85 | 76.0 | 71.6 |
| 1.00 | 84.9 | 81.8 |
| 1.20 | 96.7 | 95.0 |
| 1.50 | 114.5 | 114.6 |
| 2.00 | 144.8 | 146.7 |

The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

</details>

<details>
<summary>How sensitive are the ages to the way we estimate missing readings?</summary>



We kept each score fixed and changed how we estimated missing readings in the reference population. The first column gives the result with one estimate per person. The other columns show what happened when we used 1,024 possible profiles instead. The intervals describe sampling uncertainty in the change.

| One estimate · years | Men · profiles | Change (95% CI) | Women · profiles | Change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 20.44 | +0.44 (+0.36 to +0.53) | 20.51 | +0.51 (+0.41 to +0.61) |
| 40 | 40.28 | +0.28 (+0.10 to +0.44) | 39.57 | −0.43 (−0.64 to −0.24) |
| 60 | 59.68 | −0.32 (−0.78 to −0.08) | 57.78 | −2.22 (−2.85 to −1.88) |
| 80 | 79.57 | −0.43 (−1.84 to +0.24) | 76.32 | −3.68 (−5.29 to −2.88) |
| 100 | 99.47 | −0.53 (−3.24 to +0.72) | 94.75 | −5.25 (−8.00 to −3.87) |
| 120 | 119.42 | −0.58 (−4.86 to +1.41) | 112.99 | −7.01 (−11.18 to −4.90) |

</details>

[Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
