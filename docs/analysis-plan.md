# Design decisions

The planned output was a relative mortality ranking. A higher score predicts earlier death within a comparable pair. The meaning of a year was left open at the time of this plan. The subsequent [reference scale](years.md) was defined after the mortality audit.

This is an internal redevelopment on previously explored US surveys. These decisions were written during development, before fitting the new screening and prediction models. The historic workbook, individual biomarker hypotheses and some design choices were informed by earlier analyses of these surveys. This document is neither a prospective registration nor a claim of independent replication.

## Data boundary

* Use the fixed candidate dictionary and identification keys. Carry forward the recorded research judgements subject to documented corrections. Reassess access against home, gym, primary care and common laboratory routes. Publish the exclusions and the review evidence.
* Keep the two recorded sex strata independent. The main prediction sample comprises NHANES III and continuous NHANES adults aged 20–79 eligible for mortality linkage. Use examination age in completed years if reported, otherwise survey age. Early US cohorts and published age tables may support individual screens. Distinct cohorts with no overlapping measurements cannot train a joint score.
* Set aside 2015–2018 in full as a later-period check. Before 2015, reserve about 30% of people by a fixed hash of the wave and participant ID. Use the rest for screening, selection and estimation. Keep a person in just one partition across every source file. A test available only in the later surveys cannot enter the model. Never infer a death, date, age, sex or design weight.
* The survey estimates describe weighted comparisons in the contributing studies. They do not estimate US population death rates. Use an assay's applicable subsample weight for a one-test comparison. Use exam weights in the common population for the multivariate model. Normalize weights within wave. Match on wave and completed age, using the product of the two normalized weights. Weight normalization and matching leave residual variation within each one-year interval. Preserve all observed follow-up. Count the earlier death only when observed before the other person's event or censoring time. Give tied predictions half credit. Exclude tied times.
* Only the measurement age can be restricted by an aging phase. The age and sex match defines the comparison. Chronological age must never be supplied to the deployed formula, directly or through a derived predictor.

## Screening

1. Require an identifiable adult age profile and mortality linkage for the same measurement in at least one sex. A separate reference may support the age curve. Record any protocol changes. Do not use a review of mortality ordering to decide the direction.
2. Inspect sex-specific median curves with survey effects. Look for a sustained change, possibly following development or a plateau. A remaining material midlife reversal is disqualifying. Compare curves restricted to people observed alive at 15 years with curves from the same survey periods to investigate late turns. The survivor comparison is descriptive. Do not delete the early deaths from the mortality analysis.
3. Apply the evidence ledger of favorable directions. Ambiguous favorable directions and incompatible youthful extremes fail independently by sex. Record visual decisions before testing the new rank statistics.
4. Test each remaining marker as an oriented rank, with baseline age restricted to its aging phase. Use two-sided tests of concordance against 0.5, survey cluster uncertainty and Benjamini–Hochberg adjustment within sex at 5%. Require concordance above 0.5 in the prespecified direction. This deliberately retains the previous directional criterion. It can miss an exclusively U-shaped relationship. Model curvature separately and examine this limitation.
5. For joint prediction, let the model see the same adult population at every budget. Do not hide an input as a function of the person's age. Remove redundant representations and disconnected sources before estimating a joint correlation matrix. Report costs as distinct measured quantities, counting the ingredients of every derived term.

## Developing the score

Fit the correlation model, scaling, knots, groups, estimates of missing measurements, component weights, sparse selection and survival coefficients in training participants. Use no age or outcome at reconstruction time. Factor analysis uses age trends during learning. Scores must be computable from the specified measurements and sex alone.

Fit smooth, regularized additive mortality functions. Allow diminishing returns and sign changes in the measured range. Test a linear comparator using the same inputs. Check the tails and the effect of estimating missing measurements. Reject unsupported values in the public calculator. Do not manufacture U shapes for every blood test.

Use cross-validation inside the development partition to guide model choice, conditional on the discovery screen. Choose a small panel targeting at least 95% of the estimated improvement in concordance from 0.50 to the full model. Report the complete search path and distinguish heuristic search from a proven minimum. The target is a design choice. The tuning estimates are optimistic because the discovery screen uses the development partition.

Freeze each formula before using the internal and later-period evaluation outcomes. Do not revise the panel because of test results. On common held-out people, compare the small formula with the full model and the linear control, including paired uncertainty. Separately report how many people have every chosen input and what can be verified using actual measurements alone. A formula that has never been observed jointly may be published as a research proposal with the gap explicit. Only a person supplying all inputs can be scored by the public implementation.
