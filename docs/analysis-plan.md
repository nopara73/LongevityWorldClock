# Study design

We tested which readings were associated with survival after accounting for age. We then fitted a score to rank the order of deaths and converted that score to [reference years](years.md).

The analysis is exploratory. We had already examined performance in both US evaluation samples when we made some of these choices. Prior knowledge also influenced our choice of candidate measurements and sources of advice. We used the comparisons to choose how to combine the curves. An independent study would need to collect all the required tests and evaluate the frozen equations on new participants.

## Data boundary

* Keep an identifier for every candidate and document any change to a measurement or protocol. Archive earlier decisions with their rationale.
* Keep the two recorded sex strata independent. Use every acquired sample with compatible measurements, observed vital status and time from examination to death or last observation at ages 20–79. Use examination age at the available precision and survey age otherwise. Check support for every finalist, including tests unique to one study, before any panel search. Disclose missing overlap and never invent a joint observation.
* Reserve the two US surveys from 2015–18 for a later-period check. In the other linked samples reserve about 30% by a fixed hash of sample and participant ID. Use the rest for screening, selection and fitting. Keep each participant in the same partition across all files. Never infer a death or follow-up from another participant. The [study ledger](cohorts.md) describes source-specific definitions, design approximations and omissions.
* Pool individual records for the single-biomarker tests with a common follow-up window at each duration. Use no survey weights for these associations. Preserve sampling dependencies in the null test.
* In joint development and evaluation, form pairs within study waves with full usable follow-up. Count a death only when the other participant was still under observation. Give tied predictions half credit. Multiply both people's examination weights, normalized within wave, and [adjust continuously for age](fitting.md#calibration).
* Use the same adult study window throughout. Do not impose a peak, an aging phase or any other age-dependent eligibility rule on individual measurements. Chronological age must never be supplied to the deployed formula, directly or through a derived predictor.

## Screening

Start with the [inventory](inventory.md) and keep the first exclusion and its reason. Add each later discovery to the inventory before applying the same sequence.

1. Inventory candidate names and retain their sources.
2. Define the objective quantities. Combine methods that measure the same thing, documenting which protocols can be used. Keep distinct capacities, contexts and [estimating equations](estimates.md) apart when they would give meaningfully different results.
3. Remove quantities requiring chronological age.
4. Exclude [personal history](personal-history.md), including composites that need it. Past events may affect a measurement without entering its definition.
5. Exclude [progression](progression.md) measured against the same person’s earlier condition. A rate estimated from present measurements can qualify even if the model learned from changes in a study population. Repeated readings can establish a typical level, variability or the response to a defined challenge.
6. Exclude results a person can improve by choice alone under honest testing. Keep involuntary exposure and best effort, including tests that allow pacing toward a fixed objective.
7. Compare deliberate changes in adults with the difficulty of changing lipoprotein(a). Compensation alone does not qualify.
8. Judge whether an ordinary person in most countries can get the exact reading as readily as routine bloodwork.
9. Require affirmative adult use in the [specified sources](recognition.md). An established proxy may qualify when it measures the recommended capacity or state in the relevant context. A recommendation for separate ingredients does not by itself qualify a ratio.
10. Require a [dedicated systematic review or meta-analysis](reviews.md) of the quantity.
11. Check whether a measurement has usable records with age, sex, time observed and mortality status. Include patient studies. Treat discharge alive as censoring when the study stops there. Record methods, participation and coverage separately by sex. No minimum age span, death count, sample size or curve criterion applies at entry.
12. At each supported month, estimate the effects of age and the measured value together. Allow survival to rise, fall or peak once as the reading increases. Repeat the full search in each [permutation](../research/methods.md). Apply Benjamini–Hochberg at 5% within each sex. At the selected month, fit a smoothing spline with the same shape restriction. Average the fitted loss over the same ages at every reading. The [score](../research/rms.md) accounts for uncertainty, including possible changes of slope beyond the data, and has at most one minimum. Report minima only within the quantified range. Use the [uncertainty-adjusted curve](../research/selection/methods.md), with a plateau on the stronger side of capacity tests.
13. Check each curve and its ingredients against [the recommendations from Step 9](direction.md). Keep separate decisions by sex.
14. Require [repeatability](repeatability.md) of every term and every input. Test the union of the two lists on pooled repeat visits and remove failures from each list. An input tested only as an ingredient cannot enter the model on its own.

## Developing the score

Keep every eligible curve and count each required reading once. [Compare combinations](model.md) on the same test participants, including a simple average and a model allowed to refit every curve. Identify the different-panel comparison separately.

Learn how to estimate missing contributions, calibrate each curve and discount shared information in development participants. Use one set of coefficients for all combinations of available readings. Check uncertainty by hiding observed measurements.

Relearn the [reading order](panel.md) and combination in five development folds. Report the first budget that retains 95% of the full gain over chance and show all the alternatives. This comparison describes partial records. Both equations still use the full list. The screening decisions and individual curves use the entire development set, so these estimates may be optimistic.

Report [performance and coverage](performance.md) in the internal and later US test samples. Keep both samples out of fitting and report paired comparisons with uncertainty. Disclose which contributions are estimated. For the [reference distributions](years.md) only, use survey ages without mortality outcomes. An individual's score and conversion must work without their age.
