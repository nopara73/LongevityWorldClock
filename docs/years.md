# Convert the mortality score to years

The [woman in our example](women.md#how-the-curves-add-up) has a score of **−0.3890**. How old does that make her?

We can’t just look for the age where her score is typical. She scores below the median at **every age** in our reference population.

Instead, we count what fraction of women at each age had a lower score than hers. The higher her score, the more years those fractions add.

### How she gets 21.6 years

Start at 18. Compare her with women aged 18, then 19, then 20, all the way through 79. Each age group can add up to one year.

Among 20-year-olds, **11.5%** scored lower than she did. That adds **0.115 years**. We do the same calculation at every age.

| | Years |
|---|---:|
| Starting age | 18 |
| [Add up the fractions for ages 18–79](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#distribution/women) | +3.626 |
| Add the projected contribution from ages 80 and up | +0.005 |
| **Clock reading** | **21.6** |

We compare men with other men in the same way. **You never enter your own age.**

[Follow the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#years/men) · [Follow the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#years/women)

### Why a typical 20-year-old can score much older

Plenty of people over 20 have lower scores than a typical 20-year-old. Each of those older age groups still adds something.

At age 20, the median clock reading was **36.6 years for men** and **39.6 for women**.

The number tells you where your score falls among people of different ages. It can’t tell you how long you’ll live or how many years a treatment might buy you.

### Where the number can mislead

- **Ages 18–19.** We couldn’t establish that the clock predicted mortality better than chance here. An estimated 1.4% of men and 9.7% of women scored above 80. That doesn’t mean they faced the same risk as 80-year-olds.
- **Pregnancy.** Among women aged 20–44, the median was 78.6 years during pregnancy and 41.4 for those known not to be pregnant. Every comparison involved estimated readings. **The clock is unsuitable during pregnancy.** [See which terms made the difference](interpretation.md#pregnancy).
- **High scores.** From 80 onward, we extend the trend we observed at ages 55–79. There’s no ceiling. At very high scores the result depends heavily on that projection. Try changing it for [men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#projection/men) or [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#projection/women).

<details>
<summary>Whose scores did we compare her with?</summary>

We used US health surveys from 1988 to 2018 so the mix of countries wouldn’t change with age. We gave each age equal weight. The pregnancy check used the 1999–2018 surveys.

Filling in each missing reading with a single estimate would bunch scores toward the middle. Instead, we generated 1,024 possible profiles for each participant using their age and recorded measurements. We kept the measurements we knew. Calculations that shared an ingredient used the same value for it.

We had to estimate sedimentation rate for every woman in this reference population. Generating more profiles can’t tell us whether the relationships we learned from an earlier survey still held decades later.

We used age to build the reference groups. Once we fixed the scale, we needed only the person’s sex and complete measurements to calculate their result.

We checked 132,124 pairs across both test samples. Before rounding for display, converting to years preserved the order of every pair.

Check the estimates · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#recovery/women)

</details>

<details>
<summary>Look up a score on either scale</summary>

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

</details>

<details>
<summary>How sensitive are the ages to the way we estimate missing readings?</summary>

In a few cases, no value we could draw for a missing reading would keep a calculated index inside its training range. We kept the measured inputs and used the same [curve beyond the training range](scale.md) as the calculator. The affected indices and counts were A Body Shape Index (ABSI) · men (1) and Geriatric Nutritional Risk Index · women (2).

We kept each score fixed and changed how we estimated missing readings in the reference population. The first column gives the result with one estimate per person. The other columns show what happened when we used 1,024 possible profiles instead. The intervals describe sampling uncertainty in the change.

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
