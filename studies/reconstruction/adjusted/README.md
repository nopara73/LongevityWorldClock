# How much could adjusted pairing reconstruct?

This experiment used the [frozen panels](../baseline/) including estimated VLDL. See [current coverage](../../scoring/README.md#coverage) for the profiles used to construct the clocks.

Of **122,460 people**, 120,676 had at least one complete profile informed by their readings. For 1,531 people we could use only age and sex for some estimates. For 253 people we couldn't fill every field.

| Database check | Men | Women |
| --- | ---: | ---: |
| Participants | 58,136 | 64,324 |
| At least one complete profile | 58,130 | 64,077 |
| At least one complete profile informed by readings | 57,461 | 63,215 |
| All 128 profiles complete and informed by readings | 57,461 | 47,762 |
| Estimates based on age and sex alone | 669 | 862 |
| No complete profile | 6 | 247 |

Six men had a recorded maximum grip below every available value for the other hand. The women's gaps were all in estimated VLDL cholesterol. For 224 women the measured triglyceride level was outside the formula's range. For 23 more none of the estimates qualified. Another 16,315 had some possibilities where the formula applied and some where it didn't.

[Coverage by study](people.csv) · [All 6,071,052 measurement and ingredient entries, summarized by source](../transfer/grid.csv) · [Missing values and procedures](../transfer/README.md#what-the-database-contains)

## How often could we use adjusted pairing?

Suppose someone is missing grip strength and C-peptide. We can estimate both from their other readings. But no one in the development data had both measured, so we can't borrow the relationship between them from actual pairs. We keep the [original joint estimates](../transfer/README.md#how-a-missing-reading-gets-an-estimate) for that person.

| Method | Men | Women |
| --- | ---: | ---: |
| Adjusted empirical pairing | 5,541 | 9,577 |
| Original joint estimates | 52,595 | 54,157 |
| Only one missing input | 0 | 590 |

We needed people of the same sex with **all missing inputs measured together**. In 101,684 of the 106,752 fallback cases, at least one pair had never been measured together. All 13 such pairs involved grip. The other 5,068 had individual pairs available but lacked a joint sample spanning the entire gap.

The [experiment with several panels](../simultaneous/README.md) required donors only for deliberately hidden inputs. Here someone missing those inputs could also be missing several other panels. The earlier 36% fallback rate counted cross-panel comparisons. The 87.2% here counts people.

We read both databases back. Every original reading, protocol and status survived. Every person's 128 possible values for each underlying reading were identical after sorting. Pairing changed the order for 15,117 people. For one person it left the order unchanged. It changed the distribution of at least one calculated biomarker for 9,246 people. The [coverage grid](../transfer/grid.csv) was identical.

[Pairing checks](checks.csv) · [Missing pairs](gaps.csv) · [Use by study partition](support.csv)

## Hidden panels

We left one entire study out of training, hid one panel throughout that study and reconstructed all missing readings together. A hidden panel included every input and related calculation. We grouped all ten Continuous NHANES waves as one study. We repeated this for every panel with measured results.

| Results across 157 study and panel tests | Men | Women |
| --- | ---: | ---: |
| Recorded biomarker results hidden | 1,289,742 | 1,533,104 |
| Estimates informed by other readings | 1,284,132 | 1,529,392 |
| Only age and sex available as predictors | 3,268 | 3,712 |
| No estimate | 2,342 | 0 |
| Average reduction in absolute error against the training median | 5.4% | 3.5% |
| Actual readings in the central 90% range | 83.6% | 81.8% |
| Average distribution gap, percentage points | 16.4 | 17.0 |
| Average absolute error in correlations | 0.061 | 0.068 |

Spirometry estimates cut errors by 22% for men and 26% for women. When we hid grip in Continuous NHANES, the mean error fell from 10.34 to 6.54 kgf for men and from 6.96 to 4.85 kgf for women.

Other predictions were unreliable. For women in Continuous NHANES, fasting glucose and HbA1c had a correlation of 0.85. We recovered only 0.42. For C-reactive protein, our estimates missed by 7.90 mg/L on average, compared with 4.32 mg/L for the training median. Our 90% range covered just 37% of those readings. Removing NHANES III left no training observations for men's reaction time.

The [original test](../transfer/README.md) averaged correlation errors of 0.066 and 0.070. It filled only the deliberately hidden panel. The new test also fills natural gaps, so the difference includes both changes. The [controlled comparison](../simultaneous/README.md) isolates pairing.

[Summary](summary.csv) · [Study and panel](panels.csv) · [Pairing in each test](routes.csv) · [Measurements](measurements.csv) · [Correlations](correlations.csv)

## Bias in years

No one had every clock input measured. We tested how much **additional** missing information changes estimated age. Each participant serves as their own comparison. An age with more measurements can still be wrong.

**Small average changes hid large individual shifts.** We compared 4,796 men and 5,146 women. A negative shift means a younger estimate. The absolute change counts shifts in either direction.

| Where we hid panels | Mean shift, men | Mean shift, women | Mean absolute change, men | Mean absolute change, women |
| --- | ---: | ---: | ---: | ---: |
| Personal records | −0.85 | +0.25 | 10.64 | 11.87 |
| Reference population | −0.77 | −0.81 | 0.79 | 0.81 |
| Both | −1.63 | −0.56 | 10.50 | 11.71 |

**How much did pairing itself matter?** Switching the reference from the original profiles to adjusted pairing with the same information moved estimates by just 0.007 years for men and 0.031 years for women on average in absolute terms. The much larger shifts above come from hiding additional measurements.

When we hid personal measurements, the lowest tenth of starting estimates rose by about 12.6 years in both sexes. The highest tenth fell by 23.9 years in men and 25.6 in women. Selecting people by their initial score makes some movement toward the middle likely. Grouping people by their actual age shows a similar pattern. Among people in their twenties, the mean shifts were +2.3 and +1.6 years. In their seventies they were −7.7 and −4.2.

![Change in biological age by age at examination when half of the available personal panels are hidden](age-shifts.png)

The [projection beyond 79](../../../docs/years.md) amplifies some differences. For starting estimates of 80 or more, absolute changes averaged 19.4 and 19.7 years. Even below 80 they averaged 8.6 and 9.6 years.

### How we separated the two effects

1. **Personal measurements.** In the later US survey waves, we hid half of each person's available panels, rounding down and requiring at least two panels. We scored each possible profile with the published equations, converted each score with the published age lookup and averaged the ages. We compared the result with the same procedure using all available measurements.
2. **Reference population.** We hid panels in a separate group of participants aged 18–79 who were outside reconstruction training. We kept each person's examination age and compared the same people before and after masking. At each score we measured the change in the fraction below it at every age and summed those differences in years. We kept the published slope for the projection beyond 79. This measures how much the reference alone could move a fixed score.
3. **Both.** We evaluated that reference shift at the scores from the less complete personal records. We added it to each profile's frozen age before averaging. No new equation or lookup was deployed.

We used the same development model per sex throughout. The personal calculation received the readings and their protocols alone. We weighted the development ages by the likelihood of those readings, then used 16 equal-probability slices of that distribution with 128 profiles per slice. We paired readings within each age. We averaged over applicable profiles and gave each participant equal weight. If either comparison had no valid profile we excluded it from both sides. A person with fewer than two panels contributed unchanged to the reference check.

Every later-wave participant lacked a complete donor pattern. We therefore repeated the personal test on 1,535 men and 2,660 women from the internal audit group who qualified for adjusted pairing before masking. The average absolute changes were 9.8 and 10.6 years. After masking, only 741 men and 1,207 women still qualified for pairing. This second comparison uses the published age lookup alone.

We could hide panels for 9,957 of 10,014 later participants. Fifteen women lacked a usable comparison. For the reference analysis we could compare 17,232 men and 18,869 women, of whom 14,673 and 16,520 respectively had panels hidden. These participants were held out of reconstruction training. Some were involved in developing or evaluating the published clocks.

The central 90% age ranges averaged 48.5 years wide for men and 50.5 for women. They included the estimate from the more complete record for 94.6% and 91.6% respectively. Those estimates still share data and reconstruction assumptions. This check cannot establish coverage of a fully observed age.

The [table](years.csv) also shows what happens if we convert the average score once (`convert_mean`) or use the released calculator's own missing-data method (`published`). In each comparison we used the same method on both sides. As a numerical check we split the 16 possible ages into two alternating groups of eight. Their estimates differed by about a year on average after masking. Small shifts for a particular person should be interpreted cautiously.

[Changes by age and scenario](years.csv) · [Participants, range widths and coverage](samples.csv) · [Reference changes at fixed scores](reference.csv)

## What happens when we reveal more measurements?

If the clock says 40 with half the panels hidden, will the same people still average 40 when we reveal the rest? We grouped the same 9,942 people by their **estimate with fewer readings**. We kept the age reference fixed.

For 79 men and 79 women the partial estimate rounded to 40. Restoring the readings brought the averages to 39.1 and 37.8. Both groups were small enough that the 95% intervals for the mean change included zero. Wider bands show the pattern more precisely.

| Partial estimate in years | Men | Mean change in years (95% CI) | Women | Mean change in years (95% CI) |
| --- | ---: | ---: | ---: | ---: |
| Under 35 | 234 | −1.0 (−2.5 to +0.5) | 398 | −2.8 (−3.7 to −1.8) |
| 35 to under 45 | 857 | −2.6 (−3.5 to −1.8) | 892 | −2.9 (−4.1 to −1.7) |
| 45 to under 55 | 1,198 | −1.4 (−2.3 to −0.6) | 1,020 | −2.1 (−3.3 to −0.9) |
| 55 to under 65 | 975 | +0.2 (−0.7 to +1.0) | 933 | −1.0 (−2.2 to +0.1) |
| 65 to under 75 | 627 | +2.0 (+1.0 to +3.0) | 689 | +0.1 (−1.2 to +1.3) |
| 75 to under 85 | 413 | +3.9 (+2.2 to +5.6) | 459 | +0.7 (−0.8 to +2.3) |
| 85 or more | 492 | +10.7 (+8.3 to +13.1) | 755 | +6.8 (+4.8 to +8.7) |

**The partial estimates were too close to the middle on average.** Among the lowest tenth by partial estimate, revealing more readings lowered the average by 2.0 years for men and 3.0 for women. The 12.6 years above measures what happens when we select the lowest tenth *after* seeing the extra readings. These are different groups.

The clock projects ages from 80 onward. A few large changes can move the average substantially. For women starting at 85 or above, the median change was just +0.7 years. The pattern persisted when we considered only partial estimates below 80. Across that range, a ten-year difference in partial estimates corresponded on average to 11.2 years for men and 10.9 for women after revealing the readings.

In the separate audit group with adjusted pairing, the 35 to under 45 band shifted by −3.1 years in men and −1.9 in women. No participant had every input measured, so the size of the gap to a fully measured result remains unknown.

The [results](reveal.csv) include the slope from regressing the more complete estimate on the partial estimate. A slope of one would preserve differences on average. The [calculation](../reveal.py) gives each person equal weight. Pointwise 95% intervals use paired changes and account for the two sampling units in each of 30 NHANES strata across both waves. They hold the reconstruction, masks and equations fixed. The audit group and sample tenths are descriptive only.

## What if the model supplies the missing readings?

Suppose a partial record gives you an estimated age of 40. We can fill in the missing panels with one set of readings the model considers plausible and ask for your age again. Some sets will make you younger and others older. If the model is internally consistent, the answers should average back to 40.

We tried this on the same 9,942 people. We revealed exactly the readings we had hidden, first using simulated values and then using the real results. We left all other gaps in place. Each time we estimated the remaining measurements again, without supplying the person's age.

![Mean changes after simulated and real readings by partial age estimate for men and women](consistency.png)

The bars show pointwise 95% intervals for each mean change. Groups include their lower boundary and exclude their upper boundary.

**Simulated readings barely moved the group averages.** For partial estimates from 35 to under 45, the model predicted a change of +0.10 years in men and +0.03 in women. The real changes were −2.64 and −2.92 years. The difference between real and simulated changes was −2.75 years in men (95% CI −3.57 to −1.92) and −2.95 in women (−4.14 to −1.76).

Across all partial estimates below 80, a ten-year gap stayed about ten years with simulated readings. Real readings widened it to 11.2 years for men and 10.9 for women. The reconstruction is close to internally consistent on this check. It still misses how actual readings vary with the partial estimate. This comparison cannot tell us which measurements explain the difference.

The main group used the original joint estimates throughout. We repeated the experiment on 4,195 people who qualified for adjusted pairing with their more complete records. In the 35 to under 45 group, simulated readings changed the mean by +0.04 years in men and −0.08 in women. Real readings changed it by −3.07 and −1.95 years.

### How we checked the averages

We replayed the original profiles and verified their scores. For each person we sampled four independent sets of 16 profiles across the applicable possibilities. Readings from a single profile stayed together. Each simulated submission carried equal weight. The sampling was for this experiment alone.

For each submission we recomputed the distribution of possible ages from the submitted readings. We sampled one of its 16 equally likely age groups and averaged the ages of its usable profiles. If a random profile among the group's 128 possibilities was unusable, we evaluated all 2,048 possibilities instead. This gives groups with fewer usable profiles proportionally less influence when sampling. The expected answer equals the full calculation.

The [results](consistency.csv) give the standard error from simulation separately. To check for individual shifts that cancel out across people, we multiplied each person's shifts from different repeats and averaged those products. This estimates the mean squared shift without counting simulation noise as a systematic change. Its square root was 0.29 years for men and 0.45 for women in the main group. We left it blank for groups where simulation noise made the estimate negative. The [code](../consistency.py) uses the same age reference throughout.

### Why do real readings move the estimate farther?

The visible tests tell us more about the hidden tests than the reconstruction picks up. Among people with the lowest partial age estimates, most hidden readings scored better than predicted. Among those with the highest estimates, almost all scored worse. [See which measurements explain the gap](gaps.md).

### Can we predict the missing readings more accurately?

We compared [four ways to reconstruct the same records](four-way.md). We chose the most promising alternative using the later survey waves and checked it in a separate group of 4,195 people.

## Reproduce

Use the [private study inputs](../README.md#reproduce-the-checks) with one BLAS thread. Keep all participant files private. Use separate directories for the [original build](../transfer/README.md#reproduce-the-database-and-checks), the adjusted database and the diagnostic. The database stores the pairing decision, number of missing inputs and usable donor count per participant in `pairing.parquet`.

```powershell
python -m studies.reconstruction.database $store $extras $out
python -m studies.reconstruction.transfer_report $out $report
python -m studies.reconstruction.pairing_audit $original $out $report
python -m studies.reconstruction.age_bias $out $original $private $report
python -m studies.reconstruction.reveal $out $private $report
python -m studies.reconstruction.consistency $out $private $report
python -m studies.reconstruction.gaps $out $private $report
```

The [panel checks](../transfer_check.py) use the [same error measures](../transfer/README.md#reading-the-results) as the original experiment. The [age diagnostic](../age_bias.py) reads the frozen equations. It never fits a clock or reads individual mortality outcomes.
