# Decisions made while developing the model

These notes distinguish changes prompted by development data from the holdout evaluation. They are dated by Git history. The research is exploratory.

## Uncertainty in estimated measurements

A pilot on the men's development sample selected sleep regularity as the best single approximation to the full fitted score. Most participants never wore the monitor. In the absence of a measurement, a prediction of the sleep test from blood, breathing and body composition can be a proxy for the entire panel. A score trained on the imputed mean alone can make an unreliable test look unusually attractive. We therefore include a penalty for the conditional uncertainty of unobserved values before cross-validation. We will also fit the unpenalized-for-missingness variant as a sensitivity check. The calculation is in [the model specification](model.md).

## Common measurements

We will fit a second version on a dataset with every selected input observed. Its candidate set is fixed by the survey design. Use mean systolic pressure, waist, waist-to-height, HbA1c, RDW, urinary albumin-to-creatinine ratio, serum albumin, serum glucose, ABSI, conicity and weight-adjusted waist, conditional on passing the sex-specific discovery screen. All are available in every development survey. This restricted family cannot establish the performance of the unrestricted panel. Its own target refers to its own full model.

## Design limits

The primary analysis uses each survey's common examination population and all 33 or 35 eligible predictors of its sex to estimate absent tests. An individual completing the public equation uses no estimates and no auxiliary measurements. Report the reconstructed comparison, the directly observed overlap and the restricted family separately. Pre-2015 tuning uses five deterministic participant folds. Choose regularization by the full-model pair-weighted validation C-index and use the first raw input budget attaining the 95% target. Freeze all coefficients and choices before the audit and later surveys are evaluated. The holdouts must not select a better-looking panel.

## Reference years after the mortality audit

The first release fixed the equations and their evaluations at ages 20–79. We later chose an [equal weight for every year from 18 onward](years.md) after examining how scores vary with age. A nearly flat median at young ages makes direct inversion unstable. Giving each age its own vote uses the distribution of scores at that age. The decision to continue the trend beyond 79 came before checking participants in their 80s. The fitting window, shift model and age floor are design choices. Record the reference separately and leave the original scores, splits, coefficients and results intact. Reusing participants for this descriptive reference cannot independently validate the scale.

## Correction for incomplete reference profiles

The [first reference](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-21.1) used one expected score per survey respondent. That can understate variation between people. We first tried joint draws conditioned on measured tests. After inspecting those results, we added survey age to the reference reconstruction and checked the projected upper end. This was an exploratory choice made after seeing holdout results. We kept the original mortality analysis plan and all of its estimates intact.

We chose the age-informed reference for both sexes because it recovered more of the measured distribution in the full female panel and two male subsets. The high end of the male 11-term subset favored draws without age in one test. No man had the complete panel. These checks support the [change of reference](years.md) but cannot confirm accuracy for a new cohort. Use the same release for comparisons over time.
