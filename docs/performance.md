# Test the equations on people held out of training

We set aside about 30% of the people before screening the biomarkers. We wanted to know how often the finished clock could predict who died first in pairs it had never trained on.

**We could test the calculator exactly as you’d use it in 2,418 men and no women.**

In those men we got the order right **70.6%** of the time.

### What we could check in women

The women’s equation needs both waist circumference and a blood test called erythrocyte sedimentation rate (ESR). As we saw in [Step 15](missing.md), the studies that recorded one didn’t record the other.

We found 2,199 women with everything except ESR. Using just the parts we could measure, we got **62.1%** right. Adding an estimate for ESR changed that by −0.1 percentage points on the same pairs.

We still don’t know what a measured ESR would have added.

### Including people with missing readings

We estimated missing values from other tests to include more people. The calculator requires you to supply every reading.

| | Readings | People | Deaths | Pairs | Correct predictions (95% interval) |
|---|---|---:|---:|---:|---:|
| Men | Every input measured | 2,418 | 453 | 3,978 | 70.6% (64.5%–76.1%) |
| Men | Estimates allowed | 13,449 | 3,612 | 63,619 | 64.4% (62.2%–66.5%) |
| Women | Every input measured | 0 | 0 | 0 | Unknown |
| Women | Estimates allowed | 14,013 | 2,701 | 60,264 | 61.2% (58.9%–63.5%) |

The two results for men cover different groups. Their scores can’t tell us how much accuracy we lose by estimating readings.

### Did the shorter equations keep 95% of the gain?

We compared the short and full equations on **the same pairs**, allowing estimates for both. We measured the gain over a coin toss, just as we did when [choosing the number of readings](panel.md).

| | Readings in the short equation | Gain retained | 95% interval |
|---|---:|---:|---:|
| Men | 14 | **94.5%** | 88.9%–100.0% |
| Women | 17 | **94.8%** | 88.7%–100.7% |

Both estimates fell just short of 95%. Both intervals include it. The intervals reflect how the results might vary with different test participants. Training the clock again on different people could change the equations too.

### A second test in later US surveys

We also tested the equations on people examined in 2015–18. We estimated missing readings here too. With fewer deaths, the results are less precise.

| | People | Deaths | Pairs | Correct predictions (95% interval) |
|---|---:|---:|---:|---:|
| Men | 4,798 | 162 | 5,421 | 70.6% (59.5%–79.7%) |
| Women | 5,158 | 81 | 2,820 | 74.3% (60.3%–84.7%) |

**We knew results from both test samples when making some study choices.** Independent confirmation requires new people who took all the tests.

<details>
<summary>How much did we have to estimate?</summary>

Across the first test sample, we estimated 39.4% of the men’s terms and 37.1% of the women’s. For 1,089 men and 18 women, we estimated every term from other measurements.

Here’s the closest we came to testing the complete equations directly. The last column shows the change in C-index when we added estimates for any remaining terms on the same pairs. A partial score can’t be converted to years.

| | Measured terms | Readings | People | Pairs | C-index with measured terms | Change (95% interval) |
|---|---:|---:|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#direct/men) | 17 of 17 | 14 | 2,418 | 3,978 | 0.706  (0.645, 0.761) | 0.000  (0.000, 0.000) |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#direct/women) | 19 of 20 | 16 | 2,199 | 4,030 | 0.621  (0.535, 0.699) | −0.001  (−0.005, +0.003) |

</details>

<details>
<summary>Could we test shorter equations without estimating anything?</summary>

Yes. We tried the sets that kept 90% of the gain in development, before tuning individual curves. We also built equations using only readings commonly recorded together. For those we required every reading to be within the training range.

Each row covers different people. The C-index is the fraction of pairs ranked correctly, with half credit for ties.

| | Selection | Readings | People | Deaths | Pairs | C-index (95% interval) |
|---|---|---:|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#direct/men) | 90% target | 8 | 3,346 | 851 | 14,442 | 0.680  (0.634, 0.723) |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#direct/women) | 90% target | 12 | 2,224 | 412 | 4,140 | 0.617  (0.528, 0.698) |
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#direct/men) | Common readings | 5 | 6,922 | 1,625 | 22,255 | 0.661  (0.614, 0.705) |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#direct/women) | Common readings | 7 | 6,997 | 1,207 | 17,486 | 0.614  (0.580, 0.646) |

</details>

<details>
<summary>How much did the choice of studies and recommendations matter?</summary>

A test that predicts mortality in a heart failure clinic might tell us little about someone in good health. We repeated the analysis without the patient cohorts. In a separate check, we left out recommendations from [sources 86–100](recognition.md#guidelines-and-recommendations) while keeping the inventory intact.

We compared each alternative with the published clock on identical pairs, allowing estimates. A positive difference in C-index favors the published clock.

| What we left out | Men | Difference (95% interval) | Women | Difference (95% interval) |
|---|---:|---:|---:|---:|
| Patient cohorts · first test | 12,480 | −0.0053  (−0.0123, +0.0016) | 13,580 | −0.0006  (−0.0018, +0.0007) |
| Sources 86–100 · first test | 13,449 | 0.0000  (0.0000, 0.0000) | 14,013 | +0.0007  (−0.0051, +0.0064) |
| Patient cohorts · later US surveys | 4,798 | −0.0111  (−0.0367, +0.0145) | 5,158 | +0.0008  (−0.0013, +0.0029) |
| Sources 86–100 · later US surveys | 4,798 | 0.0000  (0.0000, 0.0000) | 5,158 | −0.0197  (−0.0315, −0.0080) |

[Compare the input lists, deaths and pairs](sensitivity.md)

</details>

<details>
<summary>Explore the comparisons by sex</summary>

| Explore the results | Men | Women |
|---|---|---|
| Short equation, full equation and straight lines | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#results/men) | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#results/women) |
| Equations with every input measured | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#direct/men) | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#direct/women) |
| Remove early deaths or change assumptions | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#robust/men) | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#robust/women) |
| Leave out studies or recommendations | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#changes/men) | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#changes/women) |

</details>

[Results at ages 18–19 and during pregnancy](interpretation.md)

[Next → Convert the mortality score to years](years.md) · [Technical appendix](reproduce.md)
