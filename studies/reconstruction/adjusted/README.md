# How much of the database could we reconstruct?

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

## Reproduce

Use the [private study inputs](../README.md#reproduce-the-checks) with one BLAS thread. Keep all participant files private. Use separate directories for the [original build](../transfer/README.md#reproduce-the-database-and-checks), the adjusted database and the diagnostic. The database stores the pairing decision, number of missing inputs and usable donor count per participant in `pairing.parquet`.

```powershell
python -m studies.reconstruction.database $store $extras $out
python -m studies.reconstruction.transfer_report $out $report
python -m studies.reconstruction.pairing_audit $original $out $report
python -m studies.reconstruction.age_bias $out $original $private $report
```

The [panel checks](../transfer_check.py) use the [same error measures](../transfer/README.md#reading-the-results) as the original experiment. The [age diagnostic](../age_bias.py) reads the frozen equations. It never fits a clock or reads individual mortality outcomes.
