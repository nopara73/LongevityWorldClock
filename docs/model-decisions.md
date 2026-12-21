# Decisions made while developing the model

The earlier sections below preserve the choices that led to the [first panels](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.11). In that analysis the full models had 33 terms for men and 35 for women. The [inventory and access revision](#inventory-and-access-revision) changed the candidates and the panels. Both versions reuse the same survey splits. We compare them on their shared participants. Revisiting these data makes the new comparisons exploratory.

## Uncertainty in estimated measurements

A pilot on the men's development sample selected sleep regularity as the best single approximation to the full fitted score. Most participants never wore the monitor. In the absence of a measurement, a prediction of the sleep test from blood, breathing and body composition can be a proxy for the entire panel. A score trained on the imputed mean alone can make an unreliable test look unusually attractive. We therefore include a penalty for the conditional uncertainty of unobserved values before cross-validation. We will also fit the unpenalized-for-missingness variant as a sensitivity check. The calculation is in [the model specification](model.md).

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

We also expanded the [inventory](inventory.md), checked repeated and derived measurements, and reran the study. The joint candidate sets rose to 39 terms for men and 40 for women. The selected panels require seven and nine readings. Both can now be tested on participants with every input measured. The revised equations scored lower in all four [paired comparisons](performance.md) against the earlier equations with missing values estimated. Each interval included zero.

Several choices changed together, including screening and the sets of auxiliary tests used for estimation. These comparisons cannot tell us the effect of the dental test alone. See the [version comparison](reproduce.md#compare-the-two-releases) to repeat them.
