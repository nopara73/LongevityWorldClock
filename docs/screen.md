# Require predictive value for mortality

Even if we replaced every biomarker with random numbers, some would appear to be excellent predictors of mortality simply because of how many we tested.

Before building a clock out of these apparent relationships, we need to establish which ones we have good reason to believe are real.

This step therefore favors strong evidence over strong predictions. A weak predictor can pass if sufficiently studied. A powerful predictor can fail if insufficiently studied.

### How we test each biomarker

1. **Pool the data** from all studies.
2. **Adjust for chronological age** continuously.
3. **Fit a spline** to estimate how survival time varies with the reading. Mortality risk can rise at either end or both, as in a J-shaped or U-shaped curve.
4. **Find the most informative follow-up duration.**
5. **Test whether the relationship could have arisen by chance.** Shuffle the biomarker readings, repeat the entire search thousands of times and see how often randomness produces an equally convincing relationship.
6. **Correct for testing multiple biomarkers.**

### Pool the data

Take [grip strength](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/53/men). We combined readings from 4,678 men in the United States, Costa Rica and Belgium. We’ll follow those men through the calculation. We did the same analysis separately for women.

Each dot represents one man. The orange dots show when 652 men died. The others show when we last knew each man was alive.

![Grip and months of follow-up, separating deaths from last contact](../research/figures/grip-records.png)

We used each man’s best valid grip, measured in kilograms of force (kgf). For privacy, the dots are scattered around rounded group averages. We used the original readings for the calculations.

Some studies followed people for much longer than others. To compare the men fairly, we counted how many months each one lived **out of the same number of months**.

We tried every whole month the records could support. For grip in men, **58 months** gave the strongest evidence. We’ll use that example first, then show how we chose it.

| What we know about a man | Months lived out of 58 |
|---|---:|
| He died after 24 months. | 24 |
| He died after 70 months. | 58 |
| He was still alive after 70 months. | 58 |
| We lost contact after 24 months. | Unknown. Leave him out. |
| His study ended 36 months after his test. | Leave him out even if he died in month 24. |

The last rule keeps short studies from contributing only deaths. It leaves out 13 known deaths in this example.

We left out 106 men whose grip tests preceded entry into follow-up, 37 whose studies ended too soon and 51 with unknown outcomes. That left **4,484 men**. Of the 250 deaths by month 58, 11 were recorded in month 58 itself. Those men get the full 58 months.

### Adjust for chronological age

A grip of 45 kgf is below average at 40 and above average at 70. The number of months a man can expect to live out of the next 58 also depends on his age.

We estimated both averages by fitting a smooth curve through the individual observations.

![Average grip and months lived by age, with ages 40 and 70 marked](../research/figures/grip-age.png)

Imagine two men who both squeezed 45 kgf and lived 56 months. Subtract the average for each man’s age.

| Age | Grip compared with average | Months compared with average |
|---:|---:|---:|
| 40 | 45 − 49.96 = **−4.96 kgf** | 56 − 57.74 = **−1.74** |
| 70 | 45 − 36.21 = **+8.79 kgf** | 56 − 55.14 = **+0.86** |

The 40-year-old was weaker than average and lived fewer months than average. The 70-year-old was stronger than average and lived more months than average.

We did this for all 4,484 men. To see the pattern, sort them by how strong they were for their age and split the list into fifths.

![Average extra months lived in five groups ordered by relative grip strength](../research/figures/grip-fifths.png)

The weakest fifth lived **1.54 months less** than expected. The strongest fifth lived **0.69 months more**. The last two groups look almost identical.

### Fit a spline

A straight line adds 0.89 months for every extra 10 kgf. That seems like a poor description of what happens at the strong end.

A spline joins short stretches of a curve smoothly. We gave it room to bend at each of the 4,120 distinct age-adjusted grip readings. To decide how much to smooth it, we checked which setting best predicted months lived in groups we had set aside.

We allowed survival to rise, fall, level off or reach one peak. We ruled out a dip followed by a recovery. That restriction keeps a chance wiggle from turning into a second apparent advantage. It could also hide a real pattern. We used all 4,484 observations for the final fit.

![Months relative to average grip, fitted line and smooth curve with an uncertainty band](../research/figures/grip-curve.png)

| Grip relative to average (kgf) | Difference in months lived | Approximate 95% interval |
|---:|---:|---:|
| −20 | −3.39 | −6.38 to −0.53 |
| −10 | −1.66 | −2.66 to −0.70 |
| 0 | 0 | Reference |
| +10 | +0.42 | −0.26 to +1.09 |
| +20 | +0.12 | −0.90 to +1.15 |

Each row compares a grip with the average for that age. The shaded band shows uncertainty along the curve at the chosen follow-up and smoothing setting. It cannot pinpoint an ideal grip strength.

Going from 10 kgf below average to average was associated with **1.66 more months**. From 10 to 20 kgf above average, the difference was −0.29 months (−1.38 to +0.79). That small downturn gives us little reason to believe stronger grip is harmful.

**How much did grip explain?** Age alone explained 3.48% of the variation in months lived. Age and grip together explained 5.17%. We call that fraction *R²*.

Of the variation left after accounting for age, the grip curve explained **1.75%**. That’s the *partial R²*. The straight line explained 1.19%.

<details>
<summary>Check the arithmetic</summary>

Subtract the fitted months from each man’s actual months. Square each difference so positive and negative errors don’t cancel. Add up the squares.

| Calculation | Sum of squared errors (months²) |
|---|---:|
| Same average for everyone | 221,242.69 |
| Age alone | 213,545.41 |
| Age and grip | 209,805.58 |

The grip curve removed 3,739.83 of the 213,545.41 left after accounting for age. Dividing those numbers gives 1.751%.

</details>

### Find the most informative follow-up duration.

At 186 months only **26 men** were still eligible. A curve can fit a handful of observations remarkably well by chance.

We chose the duration with the strongest evidence of an association. Our [test statistic](../research/methods.md#testing-the-curve) measures how far the curve departs from a flat line relative to the uncertainty. It accounts for people sampled together.

We started again at each month with the men still eligible. We adjusted for age and tested for a broad trend or a single peak in survival. The [test](../research/methods.md#testing-the-curve) uses a straight line and one bend. We fitted the more flexible curve above only after choosing the month. It has no say in which month wins.

![Test statistic and number of men at every follow-up duration](../research/figures/grip-months.png)

| Month | Men | Deaths by then | Partial R² of the two-term fit | Test statistic |
|---:|---:|---:|---:|---:|
| 56 | 4,484 | 230 | 1.51% | 42.56 |
| 57 | 4,484 | 239 | 1.53% | 42.85 |
| 58 | 4,484 | 250 | 1.54% | 43.26 |
| 59 | 2,818 | 182 | 1.86% | 35.91 |
| 81 | 2,816 | 289 | 1.96% | 41.69 |
| 82 | 1,249 | 182 | 2.80% | 19.47 |
| 186 | 26 | 12 | 27.20% | 1.27 |

Month 58 won by a narrow margin over month 57. One US survey wave dropped out after month 58, taking 1,666 men with it. Another dropped out after month 81. The jumps reflect who we could still include.

[See all 186 months](../research/grip.md)

### Test whether the relationship could have arisen by chance.

We gave chance the same 186 opportunities to find a convincing curve.

Each man kept his age and survival record. We shuffled how strong he was **relative to other men his age**. This kept the usual relationship between age and grip.

Surveys often recruit whole groups of people from the same neighborhood. We kept their readings together. A group of five could trade with any other group of five, even in a different study. A group without a partner stayed put.

Of the 4,572 men eligible for at least one month, 3,458 had readings we could move. On average 28.9% of all readings crossed survey waves or studies per shuffle. Just 0.83% moved between [different study programs](../research/exchanges.md). That limits how well this test can assess differences between populations.

We used the same shuffled readings at every month. We repeated the age adjustment and the same restricted test at each duration, then kept the largest statistic.

![Strongest result in each shuffled dataset compared with the observed result](../research/figures/grip-null.png)

**1 of 2,499 shuffles** reached or exceeded 43.26. Counting the observed result as well gives a p-value of (1 + 1) ÷ 2,500 = **0.00080**.

[How the shuffle works](../research/methods.md#shuffling-the-readings) · [How often the test found a signal in simulated data](../research/checks.md)

### Correct for testing multiple biomarkers.

We had 161 biomarkers in men but only 160 tests. Within each sex, you can calculate relative fat mass from waist-to-height ratio and vice versa. We tested that information once. We counted tests with insufficient data as p = 1 for this correction.

Even if none of the biomarkers mattered, we’d expect a few small p-values by chance. We used the Benjamini–Hochberg correction separately in men and women. We aimed to keep false positives to 5% of the discoveries on average.

We sorted the p-values from smallest to largest. Grip tied with 3 other tests at 0.00080, taking places 75–78. The last result to qualify was number 105. Its p-value of 0.0276 was at or below 0.05 × 105 ÷ 160 = 0.03281. Everything up to that point passed. The 105 qualifying tests account for 106 biomarkers because the shared test passed.

**Grip passed in both sexes.** The adjusted p-value (*q*) was 0.0016 in men and 0.0072 in women.

One of the closest misses was [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/690/women) in women. After searching the follow-up durations, *p* was 0.0344. After accounting for the other biomarkers, *q* was 0.0513. The uncertainty from the finite number of shuffles spans 0.05.

These associations come from the people we used to fit the curves. They can reflect differences between study populations and incomplete follow-up. They tell us neither how well we can predict survival in new people nor how much longer someone would live if they trained their grip.

[Results for every biomarker](../research/decisions.md) · [Study dates and follow-up](../research/follow-up.md)

#### Scoring uncertain estimates

We calculated a separate score for every biomarker with enough data for a fit, whether or not it passed. The fitted curve can predict more than 58 months of life in 58 months. At age 40, for example, it predicts 58.53 months for a man with a grip of 60 kgf.

We instead score **months lost**. The possible values run from zero to 58. We allow for uncertainty in the fitted average and give more weight to large losses by squaring them before averaging. Taking the square root puts the score back in months.

For a grip of 45 kgf at age 40, the estimated loss was 0.47 months with a standard error of 0.20. The score was **0.51**. Lower scores are better. We allow the score to fall and rise once, so a small change in precision can’t create a second dip.

![Fitted loss with one standard error on either side, and the bounded single-minimum score](../research/figures/grip-score.png)

The lowest score was near 53.1 kgf. The data leave considerable uncertainty about differences between strong men. We use the survival comparisons themselves for the statistical test and the check against medical recommendations.

[See the scores, limits of the assays and examples for both sexes](../research/rms.md) · [How we calculate the score](../research/methods.md#scoring-uncertain-estimates)

### Calculated LDL cholesterol

All three estimates passed in both sexes. The direction was surprising. People with higher calculated LDL tended to live longer. [Step 13](direction.md) checks findings like this against medical recommendations.

| LDL estimate · adjusted p-value | Men | Women |
|---|---:|---:|
| [LDL · Friedewald](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/93) | Pass · 0.0375 | Pass · 0.0213 |
| [LDL · Martin–Hopkins](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1229) | Pass · 0.0233 | Pass · 0.0239 |
| [LDL · Sampson](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1230) | Pass · 0.0421 | Pass · 0.0451 |

### Painful losses

**Directly measured LDL and [ApoB](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/98)** fell out in both sexes. For ApoB the adjusted p-values were 0.3345 and 0.6814 in men and women respectively.

We had direct LDL readings for 1,034 people and enough information to calculate Friedewald LDL for 18,741. This difference in coverage matters. Passing a test of association with all-cause mortality doesn’t establish which assay is better for assessing cardiovascular risk.

The tables show *q*. Each result above 0.05 fell short after both corrections. “Insufficient” means we couldn’t run the test.

| Blood lipids | Men | Women |
|---|---:|---:|
| [LDL · direct assay](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1224) | 0.2960 | 0.4772 |
| [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/98) | 0.3345 | 0.6814 |
| [Fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/97) | 0.6316 | 0.0942 |
| [Triglycerides without a required fast](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1235) | 0.3161 | Pass · 0.0094 |
| [Triglycerides divided by HDL](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7080) | 0.8476 | 0.0626 |

**Heart rate variability.** We had five-minute ECG recordings from people with chronic heart failure. The six measures describe different aspects of the time between heartbeats.

| Measure of heart rate variability | Men | Women |
|---|---:|---:|
| [SDNN](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/13) | Pass · 0.0291 | 0.5659 |
| [RMSSD](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6462) | Pass · 0.0291 | 1.0000 |
| [pNN50](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6463) | 0.0834 | 0.6617 |
| [High-frequency power](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6465) | 0.1211 | 0.1762 |
| [Low-frequency power](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6466) | 0.1163 | Pass · 0.0366 |
| [Low-to-high frequency ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7113) | 0.9059 | 0.3863 |

**The six-minute walk** illustrates how little follow-up we had for some physical and cognitive tests. The selected durations left 24 men with 5 deaths and 11 women with 1 death.

| Other measurements | Men | Women |
|---|---:|---:|
| [ALT](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/119) | 0.2987 | 0.0661 |
| [AST](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/120) | 0.1083 | 0.6112 |
| [Total testosterone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/138) | 0.5958 | 0.6888 |
| [Calculated free testosterone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6888) | 0.2581 | 0.8844 |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/139) | 0.5389 | 0.8172 |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136) | 0.3092 | Pass · 0.0183 |
| [Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1454) | Insufficient | Pass · 0.0399 |
| [Five rapid chair rises](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/911) | 0.1048 | Pass · 0.0335 |
| [Six-minute walk distance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6472) | 0.1390 | 0.7834 |
| [Reaction time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/165) | Pass · 0.0038 | 0.3858 |
| [Variation in reaction time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7479) | 0.0682 | 0.0550 |
| [Mini-Mental State Examination](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/884) | 0.8246 | 0.1875 |
| [Animal naming](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/866) | 0.1002 | 0.0532 |
| [Delayed word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/867) | 0.1163 | 0.2714 |
| [Immediate word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/868) | 0.2570 | 0.1452 |

**Evidence in one sex only.** A difference in how much evidence we have for men and women doesn’t establish a difference in the underlying biology.

| Other results that differed by sex | Men | Women |
|---|---:|---:|
| [Absolute basophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/967) | Pass · 0.0072 | 0.6888 |
| [AST-to-platelet ratio index (APRI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6610) | Pass · 0.0179 | 0.4324 |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7074) | Pass · 0.0229 | 0.2407 |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/951) | 0.4864 | Pass · 0.0068 |
| [Fasting plasma glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/85) | 0.2132 | Pass · 0.00099 |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1275) | Pass · 0.0023 | 1.0000 |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6603) | 0.1123 | Pass · 0.0160 |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1099) | 0.0938 | Pass · 0.0180 |
| [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1064) | Pass · 0.0307 | 0.7482 |
| [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/690) | Pass · 0.00086 | 0.0513 |
| [Suprailiac skinfold](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/447) | Pass · 0.00086 | 0.5707 |
| [Visceral adiposity index (VAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6640) | 0.9293 | Pass · 0.0072 |
| [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/131) | Pass · 0.0330 | 0.7250 |
| [VLDL cholesterol estimated from fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/2719) | 0.6316 | Pass · 0.0366 |

**Too little information to run the test.** We had only 5 people with [cortisol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1096) measurements. For [fast walking speed](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6860), follow-up began after the walk for 194 of 195 people. Including them from the day of the walk would credit them with time they had to survive to enter follow-up.

[All results, including tests we couldn’t estimate](../research/decisions.md)

We could estimate a test for 151 of 161 biomarkers in men and 153 of 159 in women. The rest had insufficient data for this test.

We started with 161 biomarkers with linked readings. We kept [106 in men](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#step-12/kept?sex=men) and [106 in women](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#step-12/kept?sex=women). 95 passed in both.

**[117 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#step-12/kept) remain.**

[Next → Exclude conflicts with recommendations](direction.md)
