# Convert the mortality score to years

The [woman in our example](women.md#how-the-curves-add-up) has a score of **−0.1326**. How old does that make her?

The same score can occur at many ages. A particularly low score may fall below the median at every age.

We count what fraction of women at each age had a lower score than hers. The higher her score, the more years those fractions add.

### How she gets 19.6 years

Start at 18. Compare her with women aged 18, then 19, then 20, all the way through 79. Each age group can add up to one year.

Among 20-year-olds, **3.3%** scored lower than she did. That adds **0.033 years**. We do the same calculation at every age.

| | Years |
|---|---:|
| Starting age | 18 |
| [Add up the fractions for ages 18–79](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#distribution/women) | +1.559 |
| Add the projected contribution from ages 80 and up | +0.001 |
| **Clock reading** | **19.6** |

We compare men with other men in the same way. **You never enter your own age.**

[Follow the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#years/men) · [Follow the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#years/women)

### Why a typical 20-year-old can score much older

Plenty of people over 20 have lower scores than a typical 20-year-old. Each of those older age groups still adds something.

At age 20, the median clock reading was **42.6 years for men** and **44.0 for women**.

The number tells you where your score falls among people of different ages. It can’t tell you how long you’ll live or how many years a treatment might buy you.

### How well could we recover the age scale?

In the US reference sample at ages 18–79, **6,805 men** and **6,955 women** had every reading for their equation.

We tested the reconstruction on the **1,901 men** and **2,011 women** in the internal test with complete panels at ages 20–79. We hid some readings, rebuilt the age scale and compared it with the scale from the measured values.

Using age and the other readings to draw several possible profiles beat a single estimate in **27 of 32 trials for men and 7 of 32 trials for women**. The average error went from 0.66 to 0.61 years for men and from 1.02 to 1.06 for women. This checks the reference scale. It cannot validate anyone’s biological age.

[Men’s results](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#recovery/men) · [Women’s results](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#recovery/women)

### Where the number can mislead

- **Ages 18–19.** An estimated 5.5% of men and 12.5% of women scored above 80. A reading above 80 does not imply the same mortality risk as an 80-year-old.
- **Pregnancy.** Among women aged 20–44, the median was 77.8 during pregnancy and 44.7 outside pregnancy. This comparison uses estimated measurements. **The clock is unsuitable during pregnancy.** [See which terms made the difference](interpretation.md#pregnancy).
- **High scores.** From 80 onward, we extend the trend we observed at ages 55–79. There’s no ceiling. At very high scores the result depends heavily on that projection. Try changing it for [men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#projection/men) or [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#projection/women).

<details>
<summary>Whose scores did we compare her with?</summary>

We used US health surveys from 1988 to 2018 so the mix of countries wouldn’t change with age. We included 32,868 men and 35,594 women aged 18–79 with at least one measured biomarker in their sex’s full panel. We gave each age equal weight. The pregnancy check used the 1999–2018 surveys.

Filling in each missing reading with a single estimate would bunch scores toward the middle. Instead, we generated 1,024 possible profiles for each participant using their age and recorded measurements. We kept the measurements we knew. Calculations that shared an ingredient used the same value for it.

We estimated 8.5% of the men's contributions and 10.2% of the women's. Drawing more profiles cannot verify the relationships between tests that no survey collected together.

We used age to build the reference groups. Once we fixed the scale, we needed only the person’s sex and complete measurements to calculate their result.

Converting scores to years never reversed the order of the 7,877,897 pairs in the two test samples. Rounding ages to one decimal created 11,701 ties.

Check the estimates · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.1#recovery/women)

</details>

<details>
<summary>Look up a score on either scale</summary>

| Score | Men · years | Women · years |
|---:|---:|---:|
| −0.22 | 18.1 | 18.6 |
| 0.00 | 24.0 | 22.4 |
| 0.35 | 51.1 | 38.7 |
| 0.85 | 88.4 | 68.9 |
| 1.00 | 99.2 | 77.6 |
| 1.20 | 113.8 | 89.0 |
| 1.50 | 136.0 | 105.7 |
| 2.00 | 173.2 | 133.3 |

The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

</details>

<details>
<summary>How sensitive are the ages to the way we estimate missing readings?</summary>



We kept each score fixed and changed how we estimated missing readings in the reference population. The first column gives the result with one estimate per person. The other columns show what happened when we used 1,024 possible profiles instead. The intervals describe sampling uncertainty in the change.

| One estimate · years | Men · profiles | Change (95% CI) | Women · profiles | Change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 20.28 | +0.28 (+0.22 to +0.34) | 20.36 | +0.36 (+0.30 to +0.42) |
| 40 | 40.17 | +0.17 (+0.04 to +0.32) | 39.89 | −0.11 (−0.27 to +0.05) |
| 60 | 58.92 | −1.08 (−1.45 to −0.67) | 58.61 | −1.39 (−1.96 to −1.00) |
| 80 | 77.56 | −2.44 (−3.43 to −1.32) | 77.31 | −2.69 (−4.12 to −1.72) |
| 100 | 95.89 | −4.11 (−5.95 to −1.96) | 96.20 | −3.80 (−6.34 to −2.06) |
| 120 | 113.94 | −6.06 (−8.90 to −2.66) | 114.88 | −5.12 (−8.97 to −2.43) |

</details>

[Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
