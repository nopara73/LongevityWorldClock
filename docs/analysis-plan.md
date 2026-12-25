# Study design

> This page describes the [v2026-12-25.5 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-25.5). For the current screening through Step 13, see the [survival study](../research/README.md).

We estimated how often a set of measurements ranks two peers in the order they die. All results concern all-cause mortality. We then mapped the ranking score to a [reference in years](years.md).

The analysis is exploratory. We had already examined performance in both US evaluation samples when we made some of these choices. Prior knowledge also influenced our choice of candidate measurements and sources of advice. We fixed the equations before calculating the comparisons reported here. An independent study would need to collect all the required tests and evaluate the frozen equations on new participants.

## Data boundary

* Keep an identifier for every candidate and document any change to a measurement or protocol. Archive earlier decisions with their rationale.
* Keep the two recorded sex strata independent. Use every acquired sample with compatible measurements, observed vital status and time from examination to death or last observation at ages 20–79. Use age in completed years at examination where available and survey age otherwise. Check support for every finalist, including tests unique to one study, before any panel search. Disclose missing overlap and never invent a joint observation.
* Reserve the two US surveys from 2015–18 for a later-period check. In the other linked samples reserve about 30% by a fixed hash of sample and participant ID. Use the rest for screening, selection and fitting. Keep each participant in the same partition across all files. Never infer a death or follow-up from another participant. The [study ledger](cohorts.md) describes source-specific definitions, design approximations and omissions.
* The survey estimates describe weighted comparisons in the contributing studies. They do not estimate US population death rates. Use an assay's applicable subsample weight for a one-test comparison. Use exam weights in the common population for the multivariate model. Normalize weights within wave. Match on wave and completed age, using the product of the two normalized weights. Weight normalization and matching leave residual variation within each one-year interval. Preserve all observed follow-up. Count the earlier death only when observed before the other person's event or censoring time. Give tied predictions half credit. Exclude tied times.
* Use the same adult study window throughout. Do not impose a peak, an aging phase or any other age-dependent eligibility rule on individual measurements. Chronological age must never be supplied to the deployed formula, directly or through a derived predictor.

## Screening

Start with the [inventory](inventory.md) and keep the first exclusion and its reason. Add each later discovery to the inventory before applying the same sequence.

1. Inventory candidate names and retain their sources.
2. Define the objective quantities. Combine methods that measure the same thing, documenting which protocols can be used. Keep distinct capacities and contexts apart.
3. Remove quantities requiring chronological age.
4. Exclude [personal history](personal-history.md), including composites that need it. Past events may affect a measurement without entering its definition.
5. Exclude [progression](progression.md) measured against the same person’s earlier condition. A rate estimated from present measurements can qualify even if the model learned from changes in a study population. Repeated readings can establish a typical level, variability or the response to a defined challenge.
6. Exclude results a person can improve by choice alone under honest testing. Keep involuntary exposure and best effort, including tests that allow pacing toward a fixed objective.
7. Compare deliberate changes in adults with the difficulty of changing lipoprotein(a). Compensation alone does not qualify.
8. Judge whether an ordinary person in most countries can get the exact reading as readily as routine bloodwork.
9. Require affirmative adult use in the [specified sources](recognition.md). An established proxy may qualify when it measures the recommended capacity or state in the relevant context. A recommendation for separate ingredients does not by itself qualify a ratio.
10. Require a [dedicated systematic review or meta-analysis](reviews.md) of the quantity.
11. Check whether a measurement has usable records with age, sex, time observed and mortality status. Include patient studies. Treat discharge alive as censoring when the study stops there. Record methods, participation and coverage separately by sex. No minimum age span, death count, sample size or curve criterion applies at entry.
12. Fit a cubic curve with at most one change of direction. For each held-out development fold, learn the shape and tune the smoothing using the other participants. Require concordance above 0.50 on those predictions. Separately test the mean score difference between a participant who died and a peer still alive then, allowing for the whole space of possible spline coefficients in a [survey-adjusted test](criteria.md#allowing-for-direction-and-shape). Apply Benjamini–Hochberg at 5% across all available measurements within each sex. Untestable measurements count as one for the adjustment and retain a separate explanation.
13. Compare the association with [independently sourced medical expectations](criteria.md#medical-interpretation). Check which parts of a fitted turn have evidence behind them. Record disagreements, uncertainty and the assumptions behind each decision. This test cannot establish an ideal value or the effect of a treatment.

## Developing the score

Use the same adult study population at every measurement budget within sex. Collapse redundant representations before reconstructing correlations. Record which tests share participants and which lack a connection to the other measurements. Report the number of distinct readings, including every ingredient of a derived term. Refit separately without the patient samples and without support from the twelve additional recommendation documents to assess sensitivity.

Fit the correlation model, scaling, knots, groups, estimates of missing measurements, component weights, sparse selection and survival coefficients in training participants. When estimating missing tests for mortality comparisons, use neither age nor outcomes as predictors. We use age when learning the correlation structure for factor analysis and when constructing the population reference for conversion to years. Scores must be computable from the specified measurements and sex alone.

Fit smooth, regularized additive mortality functions. Allow diminishing returns and sign changes in the measured range. Test a linear comparator using the same inputs. Check the tails and the effect of estimating missing measurements. The calculator flags readings outside the training range. The [fitted curve](fitting.md#estimate-a-separate-mortality-curve-per-term) has a bounded extension there. Its behavior in a thinly observed tail remains uncertain.

Use cross-validation inside the development partition to guide model choice, conditional on the discovery screen. Choose a small panel targeting at least 95% of the estimated improvement in concordance from 0.50 to the full model. Report the complete search path and distinguish heuristic search from a proven minimum. The target is a design choice. The tuning estimates are optimistic because the discovery screen uses the development partition.

Keep the internal and later-period evaluation participants out of the screening fits, panel search, tuning and final coefficient estimation. On common held-out people, compare the small formula with the full model and the linear control, including paired uncertainty. Separately report how many people have every chosen input and what can be verified using actual measurements alone. A formula that has never been observed jointly may be published as a research proposal with the gap explicit. Only a person supplying all inputs can be scored by the public implementation.
