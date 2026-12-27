# Convert the mortality score to years

The [woman in our example](women.md#how-the-curves-add-up) has a score of **−0.2353**. How old does that make her?

The same score can occur at many ages. A particularly low score may fall below the median at every age.

We count what fraction of women at each age had a lower score than hers. The higher her score, the more years those fractions add.

### How she gets 18.9 years

Start at 18. Compare her with women aged 18, then 19, then 20, all the way through 79. Each age group can add up to one year.

Among 20-year-olds, **1.7%** scored lower than she did. That adds **0.017 years**. We do the same calculation at every age.

| | Years |
|---|---:|
| Starting age | 18 |
| [Add up the fractions for ages 18–79](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#distribution/women) | +0.904 |
| Add the projected contribution from ages 80 and up | +0.000 |
| **Clock reading** | **18.9** |

We compare men with other men in the same way. **You never enter your own age.**

[Follow the men’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#years/men) · [Follow the women’s example](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#years/women)

### Why a typical 20-year-old can score much older

Plenty of people over 20 have lower scores than a typical 20-year-old. Each of those older age groups still adds something.

At age 20, the median clock reading was **43.3 years for men** and **44.0 for women**.

The number tells you where your score falls among people of different ages. It can’t tell you how long you’ll live or how many years a treatment might buy you.

### How well could we recover the age scale?

In the US reference sample at ages 18–79, **1,463 men** and **0 women** had every reading for their equation. We took the measurements we could observe together, hid some readings and tried to recover the distribution of scores at each age. Drawing possible profiles using age and other measurements beat a single estimate in **29 of 32 trials for men and 10 of 32 trials for women**. This checks the distribution for the measurements we could test. It cannot validate anyone’s biological age.

[Men’s results](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#recovery/men) · [Women’s results](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#recovery/women)

### Where the number can mislead

- **Ages 18–19.** An estimated 5.3% of men and 12.9% of women scored above 80. A reading above 80 does not imply the same mortality risk as an 80-year-old.
- **Pregnancy.** Among women aged 20–44, the median was 77.4 during pregnancy and 45.7 outside pregnancy. This comparison uses estimated measurements. **The clock is unsuitable during pregnancy.** [See which terms made the difference](interpretation.md#pregnancy).
- **High scores.** From 80 onward, we extend the trend we observed at ages 55–79. There’s no ceiling. At very high scores the result depends heavily on that projection. Try changing it for [men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#projection/men) or [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#projection/women).

<details>
<summary>Whose scores did we compare her with?</summary>

We used US health surveys from 1988 to 2018 so the mix of countries wouldn’t change with age. We gave each age equal weight. The pregnancy check used the 1999–2018 surveys.

Filling in each missing reading with a single estimate would bunch scores toward the middle. Instead, we generated 1,024 possible profiles for each participant using their age and recorded measurements. We kept the measurements we knew. Calculations that shared an ingredient used the same value for it.

We estimated 15.6% of the men's contributions and 12.8% of the women's. Drawing more profiles cannot verify the relationships between tests that no survey collected together.

We used age to build the reference groups. Once we fixed the scale, we needed only the person’s sex and complete measurements to calculate their result.

We checked 7,877,897 pairs across both test samples. Before rounding for display, converting to years preserved the order of every pair.

Check the estimates · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#recovery/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#recovery/women)

</details>

<details>
<summary>Look up a score on either scale</summary>

| Score | Men · years | Women · years |
|---:|---:|---:|
| −0.22 | 18.2 | 19.1 |
| 0.00 | 24.6 | 23.7 |
| 0.35 | 50.7 | 40.5 |
| 0.85 | 85.8 | 70.0 |
| 1.00 | 96.0 | 78.6 |
| 1.20 | 109.7 | 89.8 |
| 1.50 | 130.6 | 106.2 |
| 2.00 | 165.7 | 133.1 |

The two equations use different score scales. Equal scores in the table do not imply equal risk across sexes.

</details>

<details>
<summary>How sensitive are the ages to the way we estimate missing readings?</summary>



We kept each score fixed and changed how we estimated missing readings in the reference population. The first column gives the result with one estimate per person. The other columns show what happened when we used 1,024 possible profiles instead. The intervals describe sampling uncertainty in the change.

| One estimate · years | Men · profiles | Change (95% CI) | Women · profiles | Change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 20.58 | +0.58 (+0.51 to +0.65) | 20.48 | +0.48 (+0.40 to +0.55) |
| 40 | 40.65 | +0.65 (+0.50 to +0.81) | 39.97 | −0.03 (−0.23 to +0.14) |
| 60 | 59.23 | −0.77 (−1.15 to −0.38) | 58.49 | −1.51 (−2.11 to −1.15) |
| 80 | 77.81 | −2.19 (−3.24 to −1.14) | 77.18 | −2.82 (−4.23 to −1.93) |
| 100 | 95.99 | −4.01 (−6.04 to −1.98) | 95.84 | −4.16 (−6.66 to −2.61) |
| 120 | 114.07 | −5.93 (−8.98 to −2.75) | 114.37 | −5.63 (−9.45 to −3.28) |

</details>

[Age-scale mathematics](scale.md) · [Technical appendix](reproduce.md) · [Return to the equations](../README.md)
