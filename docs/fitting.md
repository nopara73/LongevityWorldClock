# How the calculation works

## Calibration

For a measured reading x, interpolate the [Step 13 score grid](../research/selection/curves.jsonl) linearly. Keep the endpoint value beyond its outermost grid point. Subtract the lowest fitted score within measured support and multiply by 365.25 divided by the selected follow-up in months. We keep the uncertainty penalty and every capacity plateau. Call the resulting number f.

For each biomarker, use only development pairs where both people have a measured result or a value calculated from measured ingredients. Apply the same rule inside every training fold. People with other missing tests still qualify. We require overlapping follow-up. The shorter interval must end in death before the other interval ends. Set D equal to f for the earlier death minus f for the other person. We fit each nonnegative multiplier w separately by minimizing the weighted average of log(1 + exp(−wD)). There is no intercept.

Each participant starts with equal weight. Within a study wave the pair weight is twice the modeled probability of the reverse order given age alone. The age model uses a continuous age spline estimated from development records. We use all usable follow-up here. The earlier duration search determined the shape, not which deaths could teach us its multiplier.

## Shared information

In development, remove age and wave trends from the available scores. Compute each correlation r on people with both readings. Estimate only those with zero joint observations from the other correlations. Each curve’s discount d is one divided by the sum of its squared correlations, including its correlation with itself. Before adjusting for repeatability, its coefficient is w × d divided by the sum of the discounts. Multiply that coefficient by the original annualized score. The analysis adjusts for age while learning these constants. Personal scoring uses the constants alone.

## Repeatability

For each curve and sex, score each visit separately. Let V be the variance of those scores over both visits together, dividing by the number of readings. Let D be the mean squared difference between visits. For the individual benchmark, multiply the coefficient by R = 1 − D/(2V), divided by the panel’s mean R. We use only measured pairs in development, removing the validation fold when fitting a training fold.

A negative estimate gets zero weight so the curve cannot reverse. When V is zero or comparable sex-specific pairs are unavailable we substitute the median estimable R in that sex. The grip file with men did not identify sex by row. We used this fallback for both male grip terms. The women’s estimate uses 32 participants. We can check the short grip interval only. [Retest coverage](../research/selection/decisions.md#step-12-retests)

### Two safeguards

We first fit a benchmark to the calibrated, overlap-discounted terms. COBYLA starts at the individual factors and minimizes the mean squared change in mortality score divided by twice its pooled variance. It must match or exceed the individual model’s age-adjusted development C-index.

We start the years search from those benchmark weights. At each trial we score each visit from the same available tests, taking no information from the other visit’s values. We rebuild the [age map](years.md) using US survey participants in development and the reference-only 18–19-year-olds. We exclude both test groups. For each visit we convert all 2,048 possible scores to years and average them.

Write A and B for the resulting ages on the two visits. Minimize **√mean((A − B)²)**. The population SD of **(A + B) / 2** across people must reach the benchmark’s SD. The C-index on the original development mortality pairs must reach the benchmark’s achieved C-index. Neither constraint applies to the held-out results.

| Development | Visit pairs | Reference people | RMS years | Between-person SD | C-index |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | 404 | 20,395 | 8.1452 → 7.5888 | 27.4923 → 27.5069 | 0.65098027 → 0.65098273 |
| Women | 470 | 22,139 | 9.2592 → 8.9750 | 30.9290 → 30.9420 | 0.65015889 → 0.65016267 |

Both searches allow zero weights, forbid negative weights and normalize the factors to mean one. The SLSQP search uses approximate derivatives to propose weights. We check the fitted solution after removing numerical residue at zero, using the full empirical age lookup and exact concordance. The men’s search reached its evaluation budget. Both solutions are local and a better feasible fit may exist.

We multiply each original coefficient by its final factor once, keeping the denominator and all reconstruction inputs. After fixing the weights we apply the full reference protocol, including the test surveys. This can change the ages and their spread. The results above refer to the development map.

[Score benchmark](../lwc/stability.py) · [Optimization in years](../lwc/year_stability.py) · [Repeat visits](../lwc/visit_scores.py) · [Reproduction details](../studies/scoring/reproduce.md)

## Partial records

The [shared model](../studies/reconstruction/clock.py) ranks each underlying measurement within its procedure, accounts for age and fits a Gaussian mixture. Development cross-validation selected three components for men and five for women. We use the same fit for all stages. No survival outcomes determine which profiles to generate.

Where local readings exist, we combine their distribution with compatible development data. Study waves serve as lab proxies. A participant’s own sampling unit or family cannot supply their local comparison. The standalone calculator has no local sample. It uses the [development reference procedures](../studies/scoring/README.md#score-a-partial-record). Differences between labs can bias the estimates.

For personal estimates take 16 equally spaced probability midpoints in the conditional distribution over component and age given the submitted readings. At each midpoint generate 128 joint profiles. Where a joint development sample supplies a usable pattern, reorder missing inputs together by adjusted empirical ranks. With no available pattern retain the mixture ordering. Recalculate combinations in each profile. The calculator stores anonymous rank permutations for supported panel gaps and falls back to the mixture for other combinations.

Keep only complete, compatible profiles. For example, the weaker hand’s best grip cannot exceed the stronger hand’s. Give each remaining profile equal mass. If none qualify, report no score. Average the scores and calculate their standard deviation. Report the 2.5th and 97.5th percentiles for mortality scores. [Hidden-panel results](../studies/scoring/uncertainty.md)

## Conversion to years

Use NHANES III and continuous waves through 2018 at ages 18–79. Condition on each participant’s examination age and readings. Divide each participant’s weight equally across their valid profiles. The same reference applies to all submissions of that sex. Convert each personal profile separately and report the mean age and the 5th and 95th percentiles.

Sum the 62 fractions strictly below the score and add 18. From age 80, advance each distribution from ages 70–79 at the fitted median-score slope from ages 55–79. Integrate the projected fraction below the score and average the ten projections. The calculator interpolates the resulting scale at 0.0005 score intervals. Its upper continuation is linear.

[Equations and numerical evidence](../studies/scoring/README.md) · [Reproduce the calculation](../studies/scoring/reproduce.md)
