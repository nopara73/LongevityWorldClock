# Decisions made while developing the model

The earlier sections below preserve the choices that led to the [first panels](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.11). In that analysis the full models had 33 terms for men and 35 for women. The [inventory and access revision](#inventory-and-access-revision) changed the candidates and the panels. Both versions reuse the same survey splits. We compare them on their shared participants. Revisiting these data makes the new comparisons exploratory.

## Uncertainty in estimated measurements

A pilot on the men's development sample selected sleep regularity as the best single approximation to the full fitted score. Most participants never wore the monitor. In the absence of a measurement, a prediction of the sleep test from blood, breathing and body composition can be a proxy for the entire panel. A score trained on the imputed mean alone can make an unreliable test look unusually attractive. We therefore include a penalty for the conditional uncertainty of unobserved values before cross-validation. We will also fit the unpenalized-for-missingness variant as a sensitivity check. The calculation is in [the model specification](fitting.md).

## Common measurements

We will fit a second version on a dataset with every selected input observed. Its candidate set is fixed by the survey design. Use mean systolic pressure, waist, waist-to-height, HbA1c, RDW, urinary albumin-to-creatinine ratio, serum albumin, serum glucose, ABSI, conicity and weight-adjusted waist, conditional on passing the sex-specific discovery screen. All are available in every development survey. This restricted family cannot establish the performance of the unrestricted panel. Its own target refers to its own full model.

## Design limits

The earlier primary analysis used each survey's common examination population and all 33 or 35 eligible predictors of its sex to estimate absent tests. An individual completing the public equation uses no estimates and no auxiliary measurements. Report the reconstructed comparison, the directly observed overlap and the restricted family separately. Pre-2015 tuning uses five deterministic participant folds. Choose regularization by the full-model pair-weighted validation C-index and use the first raw input budget attaining the 95% target. Freeze all coefficients and choices before the audit and later surveys are evaluated. The holdouts must not select a better-looking panel.

## Reference years after the mortality audit

The first release fixed the equations and their evaluations at ages 20–79. We later chose an [equal weight for every year from 18 onward](years.md) after examining how scores vary with age. A nearly flat median at young ages makes direct inversion unstable. Giving each age its own vote uses the distribution of scores at that age. The decision to continue the trend beyond 79 came before checking participants in their 80s. The fitting window, shift model and age floor are design choices. Record the reference separately and leave the original scores, splits, coefficients and results intact. Reusing participants for this descriptive reference cannot independently validate the scale.

## Correction for incomplete reference profiles

The [first reference](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-21.1) used one expected score per survey respondent. That can understate variation between people. We first tried joint draws conditioned on measured tests. After inspecting those results, we added survey age to the reference reconstruction and checked the projected upper end. This was an exploratory choice made after seeing holdout results. We kept the original mortality analysis plan and all of its estimates intact.

We chose the age-informed reference for both sexes because it recovered more of the measured distribution in the full female panel and two male subsets. The high end of the male 11-term subset favored draws without age in one test. No man had the complete panel. These checks support the [change of reference](years.md) but cannot confirm accuracy for a new cohort. Use the same release for comparisons over time.

## Revisiting the 23 fitted curves

All 23 primary terms in [v2026-12-21.2](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.2) were monotone with a flat end. The original search allowed curves to turn, but one smoothing setting governed an entire sex-specific candidate panel. In a post-release inspection we tried relaxing the common penalty. At one hundredth of its original strength, nine male and five female terms turned. We also looked at the holdout results and at blood pressure and grip extremes. This inspection motivated a method change. It gave us no new validation cohort.

We replaced the single setting on the selected input lists with [per-term validation](model.md). We fixed the selection procedure before testing the revised formulas against the previous release. The old formulas, budget search and reference scales are reproducible alongside the revised results. The age scale uses exactly the same method with newly fitted scores. The comparison with the old equations reuses known survey data and should be read as exploratory.

The [curve checks](curves.md) include synthetic examples with known risk functions. These tests came after fitting. They measure what the procedure can recover under stated assumptions. They cannot validate any particular change of direction in human data.

## Measurements beyond the training sample

In [v2026-12-21.7](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.7) the public scorers stopped at each term’s smallest and largest training values. The research analysis already evaluated the fitted bounded tails beyond those limits. A synthetic example with a 50 cm waist and 90 cm thigh exposed the discrepancy. Both waist and waist divided by thigh fell below the female training ranges.

The calculator now shows a result with an extrapolation flag for each affected term. A dashed line shows the extension. It uses the actual input, including in every ratio. Earlier versions had no result to compare for such a profile. The coefficients, age conversion, original in-range counts and study outcomes are unchanged. Bounds on measurement scales still apply. A gross unit check also rejects lengths over ten metres. None of these checks establishes clinical plausibility or accuracy outside the sample.

## Inventory and access revision

The old rule treated access to a procedure as access to the reported number. Both earlier panels required an average of gum attachment measurements across specified tooth sites. A routine checkup rarely supplies it. We applied the revised [access rule](access.md) to the full candidate list and [recorded the changes](access-changes.md).

In [v2026-12-21.12](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.12) the inventory revision left 39 joint terms in men and 40 in women. Seven and nine readings were selected. Both equations could be checked with fully measured inputs. [The comparison at that release](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-21.12/provenance/access-comparison.json) predates the international analysis.

## Removing the nine-survey restriction

A test could previously pass the mortality screen and still be excluded merely because it was missing from NHANES III and 1999–2014. That happened to erythrocyte sedimentation rate. The previous equation search had a narrower scope than the investigation.

We made sample eligibility depend on the participant’s actual measurements and survival follow-up. NHANES I and II, both CRELES samples, Nomura and Hidaka now contribute training records. The [source audit](cohorts.md) traces which supplied each test, including those the previous search could never see. We reran the age profiles, direction decisions, sex-specific mortality screens, panel search, curve fits and conversion. The US reference series and the later US check kept their respective roles.

The international revision selected seven readings for men and twelve for women. Sedimentation rate entered the women’s equation. That makes the most important limitation worse. No woman had every measurement. A full measurement validation is still needed. The previous versions remain available, including the [nine-input women's equation](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-21.12/docs/women.md). The [paired comparison](reproduce.md#compare-the-two-releases) reuses known test records and evaluates the entire revision.

### Why the total stayed at 56

Compare [the previous screen](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-21.12/docs/screen.md) with [the international revision](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-22.1/docs/screen.md). Each column counts measurements. A test that passes in both groups contributes once to “Either”.

| Check | Men | Women | Either |
|---|---:|---:|---:|
| Data | 158 → 161 | 157 → 160 | 158 → 161 |
| Age trend | 100 → 101 | 103 → 109 | 123 → 125 |
| Direction | 52 → 52 | 56 → 61 | 61 → 63 |
| Survival | 45 → 44 | 51 → 54 | 56 → 56 |

We gained three measurements with linked data. Five fast chair rises passed the mortality screen in women. Directly measured LDL lacked a consistent trend and DHEA-S lacked a clear direction. The two calculated LDL measures have separate records.

Three more tests passed in women for the first time. Best grip, CRP and presenting visual acuity had already passed in men. The 17-item laboratory frailty index (FI-Lab) left both lists. The net change across sexes was one addition and one loss.

### Same people, different curve

The original surveys used weights representing different population sizes. Some added studies assign each person a weight of one. Combining those weights directly would let one person in a national survey count as much as thousands in another study. For each test and sex we divided weights by their mean within each sample before fitting [age curves](trajectories.md). Within a sample, people kept their relative weights.

We checked the effect of that change with the same 7,935 men and 8,480 women who had FI-Lab measurements in both versions. The table shows the fitted median fraction of the 17 results outside their specified ranges at ages 20 and 79.

| FI-Lab | Previous weighting, age 20 → 79 | Within-sample weighting, age 20 → 79 |
|---|---:|---:|
| Men | 0.125 → 0.184 | 0.150 → 0.150 |
| Women | 0.128 → 0.187 | 0.152 → 0.152 |

The observed age bands still shift between two and three abnormal results. The fitted median, which allows each survey its own starting level, is now flat. [FI-Lab](https://nopara73.github.io/LongevityWorldClock/research/#test/6615) therefore failed the age trend check despite its earlier association with mortality. In women the same weighting change moved the [visual acuity](https://nopara73.github.io/LongevityWorldClock/research/#test/1770/women) curve the other way. With the same 7,596 women, the fitted endpoints changed from 0.096 and 0.106 to 0.0005 and 0.101 logMAR. Decisions on measurements with only a few common values can be sensitive to this choice.

## Reordering the screen

We moved recognition behind the practical checks. A measurement can now fail access before we look for recommendations. We also reran the data search on the additional qualifying measurements. [Before and after, including every new candidate that reached the data search](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-22.11/docs/screen-history.md).

The [earlier snapshots](../provenance/screen-history.json) keep the former filter order, list entering the data search and sex-specific finalists. The reanalysis uses previously seen evaluation samples.

## Exposure and behavior in v2026-12-22.11

In [v2026-12-22.11](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-22.11/docs/behavior-review.md), blood lead and cadmium passed the mortality screen for both sexes. That edition accepted an exposure if it was measured in a person. The women’s equation used cadmium.

## Dose, physical change and access

We now distinguish dose from effect. Lead and cadmium concentrations stop at Step 4. A timed walk on a fixed course qualifies as a performance test. An estimate from a watch observing daily activity does not. [Step 4 review](behavior-review.md)

We used lipoprotein(a) as the threshold for deliberate change. Compensation alone does not qualify. For access, we priced each result or all its ingredients against a single visit for a blood count, comprehensive metabolic panel and lipids. No test had a guaranteed pass. [Step 6 purchases](costs.md)

We grouped bulk catalogue entries with shared decisions. We kept the individual records and exceptions, including separate definitions for seated and Doppler pressure measurements. The [comparison with the previous equations](screen-history.md#the-equations-on-the-same-people) uses the same participants for both editions. The held-out records had already contributed to earlier evaluations.

[Download the nine-survey study browser](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.12/Longevity-World-Clock-Study.html) · [Current age curves](https://nopara73.github.io/LongevityWorldClock/research/#step-10) · [Studies and protocol differences](cohorts.md)
