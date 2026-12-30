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

Take [grip strength](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/53/men). We combined readings from 4,678 men in the United States, Costa Rica and Belgium. We’ll follow those men through the calculation. We did the same analysis separately for women.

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

Older men tend to have weaker grips. If we ignored age, grip could appear to predict survival simply because it tells us something about a man’s age.

We fitted two curves together. One describes how survival varies with age. The other describes how it varies with grip, measured in kgf. Every man’s reading goes on the same grip curve.

![Predicted months lived at grips of 30 and 45 kgf across ages](../research/figures/grip-age.png)

What does a difference of 15 kgf mean over those 58 months? The model predicts fewer months lived at age 70 than at age 40. The gap between the two grips stays the same.

| Age | Months lived at 30 kgf | Months lived at 45 kgf | Difference |
|---:|---:|---:|---:|
| 40 | 55.7 | 57.9 | +2.2 |
| 70 | 54.3 | 56.5 | +2.2 |

That common difference is an assumption of the model. We haven’t established that grip matters equally at every age.

To see the pattern in the data, we sorted the men by grip strength and split them into five equal groups. We removed the fitted age effect from each man’s time lived before comparing the averages.

![Age-adjusted months lived relative to the overall mean, by fifth of grip strength](../research/figures/grip-fifths.png)

The weakest fifth lived **1.87 months less** than the overall average after adjustment. The strongest fifth lived **0.68 months more**. The top three groups look similar.

### Fit a spline

A straight line adds 0.89 months for every extra 10 kgf. That seems like a poor description of what happens at the strong end.

A spline joins short stretches of a curve smoothly. We gave it room to bend at each of the 503 distinct grip readings. We chose how much to smooth it by five-fold cross-validation. We divided the sampling groups into five sets, fitted the curve on four and tested it on the fifth, taking turns until each set had been left out once.

We allowed survival to rise, fall, level off or reach one peak. We ruled out a dip followed by a recovery. That restriction keeps a chance wiggle from turning into a second apparent advantage. It could also hide a real pattern. We used all 4,484 observations for the final fit.

![Months relative to the median grip of 43 kgf, with a straight line and a fitted curve](../research/figures/grip-curve.png)

| Grip (kgf) | Difference in months lived | Approximate 95% interval |
|---:|---:|---:|
| 20 | −6.90 | −12.63 to −2.68 |
| 30 | −2.05 | −3.70 to −0.49 |
| 43 | 0 | Reference |
| 55 | +0.28 | −0.33 to +0.75 |
| 65 | −0.23 | −1.85 to +1.11 |

Each row compares a grip with the median of 43 kgf. The shaded band shows uncertainty along the curve at the chosen follow-up and smoothing setting. It cannot pinpoint an ideal grip strength.

Men with a grip of 43 kgf lived an estimated **2.05 months longer** than men with a grip of 30 kgf. Comparing 65 with 55 kgf, the difference was −0.51 months (−1.90 to +0.75). That small downturn gives us little reason to believe stronger grip is harmful.

**How much did grip explain?** Age alone explained 3.48% of the variation in months lived. Age and grip together explained 6.52%. We call that fraction *R²*.

Of the variation left after accounting for age, the grip curve explained **3.15%**. That’s the *partial R²*. The straight line explained 1.19%.

<details>
<summary>Check the arithmetic</summary>

Subtract the fitted months from each man’s actual months. Square each difference so positive and negative errors don’t cancel. Add up the squares.

| Calculation | Sum of squared errors (months²) |
|---|---:|
| Same average for everyone | 221,242.69 |
| Age alone | 213,545.41 |
| Age and grip | 206,826.56 |

The grip curve removed 6,718.85 of the 213,545.41 left after accounting for age. Dividing those numbers gives 3.146%.

</details>

### Find the most informative follow-up duration.

At 186 months only **26 men** were still eligible. A curve can fit a handful of observations remarkably well by chance.

We chose the duration with the strongest evidence of an association. Our [test statistic](../research/methods.md#testing-the-curve) measures how far the curve departs from a flat line relative to the uncertainty. It accounts for people sampled together.

We started again at each month with the men still eligible. We adjusted for age and tested for a broad trend or a single peak in survival. The [test](../research/methods.md#testing-the-curve) uses a straight line and one bend. We fitted the more flexible curve above only after choosing the month. It has no say in which month wins.

![Test statistic and number of men at every follow-up duration](../research/figures/grip-months.png)

| Month | Men | Deaths by then | Partial R² of the two-term fit | Test statistic |
|---:|---:|---:|---:|---:|
| 56 | 4,484 | 230 | 2.36% | 42.07 |
| 57 | 4,484 | 239 | 2.38% | 42.38 |
| 58 | 4,484 | 250 | 2.41% | 42.79 |
| 59 | 2,818 | 182 | 2.70% | 36.31 |
| 81 | 2,816 | 289 | 2.97% | 42.40 |
| 82 | 1,249 | 182 | 3.18% | 20.38 |
| 186 | 26 | 12 | 26.31% | 1.30 |

Months 58 and 81 gave nearly the same evidence. Month 58 had the larger statistic. One US survey wave dropped out after month 58, taking 1,666 men with it. Another dropped out after month 81. The jumps reflect who we could still include.

[See all 186 months](../research/grip.md)

### Test whether the relationship could have arisen by chance.

We gave chance the same 186 opportunities to find a convincing curve.

Each man kept his age and survival record. For the shuffle only, we calculated how far each grip was from the average for that age and scaled it by the spread at that age. We exchanged these differences in groups, then converted them back to kgf using each recipient’s age.

Surveys often recruit whole groups of people from the same neighborhood. We kept their readings together. A group of five could trade with any other group of five, even in a different study. A group without a partner stayed put.

Of the 4,572 men eligible for at least one month, 3,458 had readings we could move. On average 28.9% of all readings crossed survey waves or studies per shuffle. Just 0.83% moved between [different study programs](../research/exchanges.md). That limits how well this test can assess differences between populations.

We used the same shuffled readings at every month. We repeated the age adjustment and the same restricted test at each duration, then kept the largest statistic.

![Strongest result in each shuffled dataset compared with the observed result](../research/figures/grip-null.png)

**2 of 2,499 shuffles** reached or exceeded 42.79. Counting the observed result as well gives a p-value of (2 + 1) ÷ 2,500 = **0.0012**.

[How the shuffle works](../research/methods.md#shuffling-the-readings) · [How often the test found a signal in simulated data](../research/checks.md)

### Correct for testing multiple biomarkers.

We had 161 biomarkers in men but only 160 tests. Within each sex, you can calculate relative fat mass from waist-to-height ratio and vice versa. We tested that information once. We counted tests with insufficient data as p = 1 for this correction.

Even if none of the biomarkers mattered, we’d expect a few small p-values by chance. We used the Benjamini–Hochberg correction separately in men and women. We aimed to keep false positives to 5% of the discoveries on average.

We sorted the p-values from smallest to largest. Grip ranked 78. The last result to qualify was number 100. Its p-value of 0.0276 was at or below 0.05 × 100 ÷ 160 = 0.03125. Everything up to that point passed. The 100 qualifying tests account for 101 biomarkers because the shared test passed.

**Grip passed in both sexes.** The adjusted p-value (*q*) was 0.0025 in men and 0.0052 in women.

One of the closest misses was [Triglyceride-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7080/women) in women. After searching the follow-up durations, *p* was 0.0356. After accounting for the other biomarkers, *q* was 0.0531. The uncertainty from the finite number of shuffles spans 0.05.

These associations come from the people we used to fit the curves. They can reflect differences between study populations and incomplete follow-up. They tell us neither how well we can predict survival in new people nor how much longer someone would live if they trained their grip.

[Results for every biomarker](../research/decisions.md) · [Study dates and follow-up](../research/follow-up.md)

#### Hazard ratios

For another way to read the [grip results](https://nopara73.github.io/LongevityWorldClock/curves/#m53/hr), compare each reading with the median for that sex. The [interactive guide](https://nopara73.github.io/LongevityWorldClock/curves/#hazards) shows age-adjusted hazard ratios and 95% confidence intervals wherever we could estimate them. We fit these [separately](../research/selection/methods.md#hazard-ratios). They play no part in deciding which biomarkers pass.

#### Scoring uncertain estimates

The survival curve gives us an estimate and a measure of its uncertainty. Two grip readings could have the same estimated loss of time, but one might be based on much less information.

We score **months lost** out of 58. We average the predictions for each grip across the ages of the same 4,484 men. We then allow for uncertainty in that average, keeping possible losses between zero and 58. We square the losses to give more weight to large ones, take the average and then the square root.

For a grip of 45 kgf, the estimated loss was 0.76 months with a standard error of 0.12. The score was **0.77**. Lower scores are better. We allow the score to fall and rise once, so a small change in precision can’t create a second dip.

![Fitted loss with one standard error on either side, and the bounded single-minimum score](../research/figures/grip-score.png)

The lowest score was near 55.3 kgf. The data leave considerable uncertainty about differences between strong men. Only the association with survival enters the test and the comparison with recommendations.

Beyond the measured range, even the shape of the curve is uncertain. We allow more room for it to bend as we move farther from the last quantified reading. The [RDW and CRP examples](../research/rms.md#what-happens-beyond-the-last-measurement) show why a low score outside that range can be misleading. We report minima within the measured range.

[See the scores, limits of the assays and examples for both sexes](../research/rms.md) · [How we calculate the score](../research/methods.md#scoring-uncertain-estimates)

### Calculated LDL cholesterol

All three estimates passed in both sexes. In men, all three curves associated higher calculated LDL with longer survival. In women, only the Martin–Hopkins estimate showed that direction with statistical support. [Step 13](direction.md) checks these findings against recommendations.

| LDL estimate · adjusted p-value | Men | Women |
|---|---:|---:|
| [LDL · Friedewald](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/93) | Pass · 0.0376 | Pass · 0.0125 |
| [LDL · Martin–Hopkins](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1229) | Pass · 0.0218 | Pass · 0.0275 |
| [LDL · Sampson](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1230) | Pass · 0.0442 | Pass · 0.0252 |

### Painful losses

**Directly measured LDL and [ApoB](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/98)** fell out in both sexes. For ApoB the adjusted p-values were 0.3654 and 0.6354 in men and women respectively.

We had direct LDL readings for 1,034 people and enough information to calculate Friedewald LDL for 18,741. This difference in coverage matters. Passing a test of association with all-cause mortality doesn’t establish which assay is better for assessing cardiovascular risk.

The tables show *q*. Each result above 0.05 fell short after both corrections. “Insufficient” means we couldn’t run the test.

| Blood lipids | Men | Women |
|---|---:|---:|
| [LDL · direct assay](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1224) | 0.3057 | 0.4045 |
| [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/98) | 0.3654 | 0.6354 |
| [Fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/97) | 0.7282 | 0.0673 |
| [Triglycerides without a required fast](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1235) | 0.3093 | Pass · 0.0067 |
| [Triglycerides divided by HDL](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7080) | 0.8655 | 0.0531 |

**Heart rate variability.** We had five-minute ECG recordings from people with chronic heart failure. The six measures describe different aspects of the time between heartbeats.

| Measure of heart rate variability | Men | Women |
|---|---:|---:|
| [SDNN](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/13) | Pass · 0.0303 | 0.7552 |
| [RMSSD](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6462) | Pass · 0.0293 | 1.0000 |
| [pNN50](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6463) | 0.0857 | 0.7552 |
| [High-frequency power](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6465) | 0.1207 | 0.1107 |
| [Low-frequency power](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6466) | 0.1207 | Pass · 0.0488 |
| [Low-to-high frequency ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7113) | 0.9148 | 0.0911 |

**The six-minute walk** illustrates how little follow-up we had for some physical and cognitive tests. The selected durations left 24 men with 5 deaths and 12 women with 1 death.

| Other measurements | Men | Women |
|---|---:|---:|
| [ALT](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/119) | 0.1470 | 0.0632 |
| [AST](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/120) | 0.1086 | 0.5867 |
| [Total testosterone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/138) | 0.6022 | 0.7552 |
| [Calculated free testosterone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6888) | 0.5240 | 0.9396 |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/139) | 0.5666 | 0.8842 |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136) | 0.2932 | Pass · 0.0165 |
| [Sex hormone-binding globulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1104) | 0.1207 | 0.2636 |
| [Prostate-specific antigen](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/506) | 0.5611 | No data |
| [Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1454) | Insufficient | 0.1506 |
| [Five rapid chair rises](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/911) | 0.1182 | Pass · 0.0378 |
| [Six-minute walk distance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6472) | 0.1241 | 1.0000 |
| [Reaction time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/165) | Pass · 0.0040 | 0.4183 |
| [Variation in reaction time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7479) | 0.0769 | 0.0689 |
| [Mini-Mental State Examination](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/884) | 0.8410 | 0.2167 |
| [Animal naming](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/866) | 0.0798 | Pass · 0.0488 |
| [Delayed word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/867) | 0.1346 | 0.2632 |
| [Immediate word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/868) | 0.2305 | 0.1675 |

**Evidence in one sex only.** A difference in how much evidence we have for men and women doesn’t establish a difference in the underlying biology.

| Other results that differed by sex | Men | Women |
|---|---:|---:|
| [AST-to-platelet ratio index (APRI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6610) | Pass · 0.0206 | 0.4045 |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7074) | Pass · 0.0252 | 0.1853 |
| [Conicity index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6639) | 0.1691 | Pass · 0.0010 |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/951) | 0.4894 | Pass · 0.0067 |
| [Fasting plasma glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/85) | 0.1835 | Pass · 0.0010 |
| [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7077) | Pass · 0.0091 | 0.1100 |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1275) | Pass · 0.0024 | 1.0000 |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6603) | 0.1117 | Pass · 0.0156 |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1099) | 0.0930 | Pass · 0.0162 |
| [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1064) | Pass · 0.0260 | 0.7547 |
| [Serum magnesium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/133) | 0.5821 | Pass · 0.0145 |
| [Suprailiac skinfold](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/447) | Pass · 0.00088 | 0.5596 |
| [Timed urine creatinine clearance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6705) | 0.5666 | Pass · 0.0073 |
| [Visceral adiposity index (VAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6640) | 0.9452 | Pass · 0.0052 |
| [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/131) | Pass · 0.0340 | 0.7547 |
| [VLDL cholesterol estimated from fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/2719) | 0.7477 | Pass · 0.0226 |
| [Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/32) | 0.1533 | Pass · 0.0010 |

**[Magnesium in men](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/133/men)** looked persuasive at 226 months, with 2,557 men. We also tested later months, when a handful of people could produce a strong pattern by chance. At month 266, we knew the outcomes of only 12 men. Across all months, 1,245 of 2,499 shuffles matched or beat the strongest result in the real data.

**Too many identical readings.** We had 26,963 people with an [absolute basophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/967). Yet the three percentiles needed to fit the curve never gave us three distinct values in either sex. The same problem prevented us from testing [the CONUT nutrition score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7483) and [the distance from the back of the head to a wall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7205).

**Too little information to run the test.** We had only 5 people with [cortisol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1096) measurements. For [fast walking speed](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6860), follow-up began after the walk for 194 of 195 people. Including them from the day of the walk would credit them with time they had to survive to enter follow-up.

[All results, including tests we couldn’t estimate](../research/decisions.md)

We could estimate a test for 148 of 161 biomarkers in men and 150 of 159 in women. The rest had insufficient data for this test.

We started with 161 biomarkers with linked readings. We kept [101 in men](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#step-12/kept?sex=men) and [106 in women](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#step-12/kept?sex=women). 91 passed in both.

**[116 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#step-12/kept) remain.**

[Next → Exclude conflicts with recommendations](direction.md)
