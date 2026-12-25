# Require predictive value for mortality

Given two people, can this biomarker help predict who dies first?

A biomarker could do that simply by telling us who’s older. So we control for age.

But why not control for smoking as well?

Because we want our biomarkers to capture the effects of smoking.

Don’t we want them to capture the effects of aging as well?

We control for how old you are chronologically. If that also controls for how old you are biologically, we might as well wrap up this entire research project.

Even if we replaced every biomarker with random numbers, some would appear to be excellent predictors of mortality simply because of how many we tested.

Before building a clock out of these apparent relationships, we need to establish which ones we have good reason to believe are real.

This step therefore favors strong evidence over strong predictions. A weak predictor can pass if sufficiently studied. A powerful predictor can fail if insufficiently studied.

### How we test each biomarker

1. **Pool the data** from all studies.
2. **Adjust for chronological age** continuously.
3. **Fit a spline** to discover the relationship between the biomarker and survival time, allowing U-shaped and J-shaped relationships.
4. **Find the most informative follow-up duration.**
5. **Test whether the relationship could have arisen by chance.** Shuffle the biomarker readings, repeat the entire analysis thousands of times and see how often randomness produces an equally convincing relationship.
6. **Correct for testing multiple biomarkers.**

### Pool the data

Take [grip strength](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#test/53/men). We combined readings from 4,678 men in the United States, Costa Rica and Belgium. We’ll follow those men through the calculation. We did the same analysis separately for women.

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

A spline is a smooth curve. We allowed it to flatten or change direction once. We used all 4,484 individual readings, keeping age in the calculation. The five groups above only help us see the pattern.

![Months relative to average grip, fitted line and smooth curve with an uncertainty band](../research/figures/grip-curve.png)

| Grip relative to average (kgf) | Difference in months lived | Approximate 95% interval |
|---:|---:|---:|
| −20 | −3.33 | −6.83 to +0.16 |
| −10 | −1.37 | −2.68 to −0.06 |
| 0 | 0 | Reference |
| +10 | +0.46 | −0.15 to +1.07 |
| +20 | +0.31 | −1.52 to +2.14 |

We compared each grip strength with the average grip for that age. The shaded band allows for looking along the curve and trying different follow-up durations.

Going from 10 kgf below average to average was associated with **1.37 more months**. From 10 to 20 kgf above average, the difference was −0.15 months (−1.48 to +1.18). That small downturn gives us little reason to believe stronger grip is harmful.

**How much did grip explain?** Age alone explained 3.48% of the variation in months lived. Age and grip together explained 4.97%. We call that fraction *R²*.

Of the variation left after accounting for age, the grip curve explained **1.54%**. That’s the *partial R²*. The straight line explained 1.19%.

<details>
<summary>Check the arithmetic</summary>

Subtract the fitted months from each man’s actual months. Square each difference so positive and negative errors don’t cancel. Add up the squares.

| Calculation | Sum of squared errors (months²) |
|---|---:|
| Same average for everyone | 221,242.69 |
| Age alone | 213,545.41 |
| Age and grip | 210,252.29 |

The grip curve removed 3,293.12 of the 213,545.41 left after accounting for age. Dividing those numbers gives 1.542%.

</details>

### Find the most informative follow-up duration.

At 186 months, grip explained 27.2% of the variation left after age. Only **26 men** were still eligible. A curve can fit a handful of observations remarkably well by chance.

We chose the duration with the strongest evidence of an association. Our [test statistic](../research/methods.md#testing-the-curve) measures how far the curve departs from a flat line relative to the uncertainty. It accounts for people sampled together.

At each month we started again with the eligible men, fitted both age curves and fitted the grip curve.

![Test statistic and number of men at every follow-up duration](../research/figures/grip-months.png)

| Month | Men | Deaths by then | Partial R² | Test statistic |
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

We repeated the entire search for each shuffle. We used the same shuffled readings at every month, refitted every curve and kept the largest test statistic.

![Strongest result in each shuffled dataset compared with the observed result](../research/figures/grip-null.png)

**2 of 2,499 shuffles** reached or exceeded 43.26. Counting the observed result as well gives a p-value of (2 + 1) ÷ 2,500 = **0.0012**.

[How the shuffle works](../research/methods.md#shuffling-the-readings) · [How often the test found a signal in simulated data](../research/checks.md)

### Correct for testing multiple biomarkers.

We had 169 biomarkers in men but only 168 tests. Within each sex, you can calculate relative fat mass from waist-to-height ratio and vice versa. We tested that information once. We counted tests with insufficient data as p = 1 for this correction.

Even if none of the biomarkers mattered, we’d expect a few small p-values by chance. We used the Benjamini–Hochberg correction separately in men and women. We aimed to keep false positives to 5% of the discoveries on average.

We sorted the p-values from smallest to largest. Grip tied with one other test at 0.0012, taking places 79–80. The last result to qualify was number 100. Its p-value of 0.0272 was at or below 0.05 × 100 ÷ 168 = 0.02976. Everything up to that point passed. The 100 qualifying tests account for 101 biomarkers because the shared test passed.

**Grip passed in both sexes.** The adjusted p-value (*q*) was 0.0025 in men and 0.0089 in women. [Sleep regularity](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#test/75) also passed in both sexes (*q* = 0.0133 in men and 0.0118 in women).

These associations come from the people we used to fit the curves. They can reflect differences between study populations and incomplete follow-up. They tell us neither how well we can predict survival in new people nor how much longer someone would live if they trained their grip.

[Results for every biomarker](../research/decisions.md) · [Study dates and follow-up](../research/follow-up.md)

### Painful losses

- [Five rapid chair rises](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#test/911). The adjusted p-values were 0.2181 in men and 0.0609 in women.
- [Heart rate variability (RMSSD)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#test/6462). The adjusted p-values were 0.0626 in men and 1.0000 in women.
- [Cortisol](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#test/1096). We had only 5 people across both sexes. We couldn’t estimate a curve in either.

We could estimate a test for 159 of 169 biomarkers in men and 161 of 167 in women. The rest had insufficient data for this test.

We started with 169 biomarkers with linked readings. We kept [101 in men](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#step-12/kept?sex=men) and [102 in women](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#step-12/kept?sex=women). 91 passed in both.

**[112 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#step-12/kept) remain.**

[Next → Require a medically defensible direction of improvement](direction.md)
