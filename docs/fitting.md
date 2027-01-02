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

### The whole score

Use the Step 14 panel and each participant’s available tests common to both visits. Score each visit separately. Write V for the population covariance matrix of the pre-repeatability contributions pooled across both visits and N for half the mean outer product of the paired changes. For any weight vector b, the squared RMS change divided by twice the pooled variance is **(bᵀNb)/(bᵀVb)**. The movement below is the square root of twice that ratio.

COBYLA starts at the individual weights and minimizes this ratio, subject to nonnegative factors and a development C-index at least as high as the individual weighting achieves. We verify the ranking on all eligible development pairs. Step 15 reports the positive factors in the resulting vector b. The lower bound on the C-index applies here only.

| Development | Visit pairs | Movement in SD | C-index |
| --- | ---: | ---: | ---: |
| Men | 404 | 0.34774 → 0.28142 | 0.65093966 → 0.65098027 |
| Women | 470 | 0.37340 → 0.29440 | 0.65015131 → 0.65015889 |

## Distributing influence

Take the terms with positive b. For each, collect every development contribution from a recorded measurement or a calculation using measured ingredients. Include participants without mortality linkage. Sort these calibrated, overlap-discounted contributions u from smallest to largest. With n readings and indices starting at zero, their mean absolute gap across distinct people is **G = 2 Σᵢ (2i − n + 1) uᵢ / [n(n − 1)]**. Each value enters positively for every smaller partner and negatively for every larger one. Ties add nothing.

Use the same within-wave mortality comparisons and continuous age adjustment as in Step 20. Let D be the vector of pre-repeatability contributions for the earlier death minus the other participant’s vector, including the expected contributions of missing readings. Normalize the pair weights to sum to one. Compute **L = E[D]** and the uncentered second moment **M = E[DDᵀ]**. This time the size of each difference matters as well as its sign.

Start at **b₀ = b / √(bᵀMb)**. Minimize **Σⱼ (Gⱼ wⱼ)²** with nonnegative weights and three constraints.

- **wᵀMw = 1** fixes the root mean square gap between mortality scores. Otherwise shrinking every weight would trivially reduce influence.
- **Lᵀw ≥ Lᵀb₀** preserves the mean signed gap on that scale. A few larger gaps can offset more mistakes. We report the C-index separately.
- **wᵀ[N − (bᵀNb / bᵀVb)V]w ≤ 0** keeps standardized repeat-visit movement at or below its Step 20 value.

| Development | Step | Sum of squared gaps | Signed gap | Movement in SD | C-index |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | 20 | 0.084978 | 0.344839 | 0.281423 | 0.650980 |
| Men | 21 | 0.071184 | 0.344839 | 0.281423 | 0.649491 |
| Women | 20 | 0.086055 | 0.360247 | 0.294396 | 0.650159 |
| Women | 21 | 0.065066 | 0.360247 | 0.294396 | 0.648881 |

The two searches use development records. We fit the individual weights and upstream calibrations within training folds for their checks. The two whole-score searches use the full development sample. We examined the test results while choosing this approach. Neither search guarantees a global optimum.

Step 21 uses SLSQP with analytic derivatives in coordinates xⱼ = √Mⱼⱼ wⱼ. We clear numerical residue at zero and verify the constraints again. We restore the Step 20 zeros and scale the final factors to mean one across the full Step 14 panel. Multiply each original coefficient by the **Step 21 factor alone**. The two influence columns below use each solution’s own RMS score gap as one unit.

| Panel | Biomarker | Measured | G | Step 20 factor | Step 21 factor | Influence before | Influence after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | Systolic blood pressure (resting mean) | 24,914 | 0.002842 | 0.718087 | 0.978865 | 0.020886 | 0.028994 |
| Men | Diastolic blood pressure (resting mean) | 24,840 | 0.002215 | 0.758424 | 1.553955 | 0.017194 | 0.035876 |
| Men | Resting heart rate | 21,453 | 0.005715 | 0.950317 | 0.838391 | 0.055588 | 0.049941 |
| Men | Hip circumference | 6,869 | 0.004420 | 2.251124 | 1.466903 | 0.101838 | 0.067580 |
| Men | Mid-upper arm circumference | 26,723 | 0.001715 | 0.278470 | 1.266626 | 0.004887 | 0.022637 |
| Men | Mid-thigh circumference | 10,318 | 0.001825 | 1.462102 | 2.006964 | 0.027312 | 0.038179 |
| Men | Maximum handgrip strength | 5,105 | 0.003352 | 0.535005 | 0.304884 | 0.018355 | 0.010652 |
| Men | Forced expiratory volume in one second (FEV₁, best baseline value) | 8,908 | 0.003411 | 1.884378 | 2.237068 | 0.065798 | 0.079547 |
| Men | Forced vital capacity (best baseline value) | 8,772 | 0.003113 | 1.531049 | 1.526754 | 0.048790 | 0.049546 |
| Men | Peak expiratory flow before bronchodilator | 9,169 | 0.002535 | 2.124550 | 2.460049 | 0.055122 | 0.064999 |
| Men | Hemoglobin A1c | 19,278 | 0.002852 | 1.768963 | 2.192681 | 0.051639 | 0.065184 |
| Men | HDL cholesterol | 22,571 | 0.003474 | 0.336509 | 0.400104 | 0.011965 | 0.014487 |
| Men | Hemoglobin | 25,046 | 0.001506 | 0.810590 | 1.028290 | 0.012493 | 0.016140 |
| Men | Hematocrit | 21,813 | 0.001302 | 0.562837 | 0.000000 | 0.007502 | 0.000000 |
| Men | Red blood cell count | 22,464 | 0.001802 | 1.449140 | 2.242280 | 0.026736 | 0.042129 |
| Men | Red cell distribution width (RDW-CV) | 15,580 | 0.004541 | 2.238420 | 1.879651 | 0.104049 | 0.088977 |
| Men | Platelet count | 15,631 | 0.003234 | 0.745085 | 0.818063 | 0.024666 | 0.027580 |
| Men | Serum creatinine | 23,768 | 0.001797 | 2.338996 | 2.592989 | 0.043031 | 0.048580 |
| Men | Blood urea nitrogen | 18,267 | 0.002437 | 1.301837 | 0.803752 | 0.032478 | 0.020420 |
| Men | Serum potassium | 18,377 | 0.002126 | 0.347074 | 0.476827 | 0.007553 | 0.010568 |
| Men | Serum chloride | 17,009 | 0.001700 | 0.465619 | 0.521391 | 0.008104 | 0.009241 |
| Men | Serum total CO₂ (bicarbonate estimate) | 16,990 | 0.000609 | 0.301642 | 0.000000 | 0.001879 | 0.000000 |
| Men | Spot urine albumin-to-creatinine ratio | 17,544 | 0.004002 | 2.005883 | 1.537321 | 0.082170 | 0.064132 |
| Men | Alkaline phosphatase | 17,002 | 0.003297 | 1.546703 | 1.323018 | 0.052196 | 0.045467 |
| Men | Total bilirubin | 16,994 | 0.003327 | 0.237221 | 0.332283 | 0.008079 | 0.011525 |
| Men | Serum albumin | 24,289 | 0.002020 | 0.811865 | 1.288860 | 0.016787 | 0.027139 |
| Men | Total serum protein | 20,379 | 0.003106 | 1.060998 | 0.827474 | 0.033736 | 0.026794 |
| Men | Ferritin | 8,690 | 0.001489 | 1.481337 | 2.457732 | 0.022571 | 0.038136 |
| Men | Total iron-binding capacity | 13,833 | 0.001841 | 0.770500 | 0.832404 | 0.014517 | 0.015972 |
| Men | Vitamin B12 | 11,569 | 0.001676 | 0.985189 | 0.000000 | 0.016903 | 0.000000 |
| Men | Serum folate | 17,752 | 0.005111 | 1.130722 | 0.383821 | 0.059157 | 0.020450 |
| Men | Simple visual reaction time | 1,601 | 0.006457 | 0.642740 | 0.314456 | 0.042482 | 0.021166 |
| Men | Triceps skinfold thickness | 23,000 | 0.002975 | 1.705118 | 1.639151 | 0.051928 | 0.050836 |
| Men | Serum C-peptide | 3,932 | 0.004520 | 1.822618 | 1.162023 | 0.084322 | 0.054747 |
| Men | Serum phosphorus | 18,936 | 0.003936 | 0.419480 | 0.321175 | 0.016901 | 0.013178 |
| Men | Serum uric acid | 19,554 | 0.004181 | 0.416648 | 0.641285 | 0.017829 | 0.027945 |
| Men | Random blood glucose | 17,546 | 0.003156 | 1.963675 | 1.819557 | 0.063425 | 0.059850 |
| Men | Total blood homocysteine | 7,560 | 0.004058 | 1.369869 | 1.008135 | 0.056905 | 0.042648 |
| Men | Absolute lymphocyte count | 16,324 | 0.001649 | 0.158233 | 0.059464 | 0.002670 | 0.001022 |
| Men | Lymphocyte percentage | 16,279 | 0.002588 | 0.872078 | 0.988469 | 0.023103 | 0.026667 |
| Men | C-reactive protein (CRP) | 11,470 | 0.005281 | 0.388837 | 0.608076 | 0.021017 | 0.033470 |
| Men | Spot urine albumin concentration | 17,550 | 0.003582 | 2.003964 | 1.722823 | 0.073477 | 0.064329 |
| Men | Mid-arm muscle circumference (skinfold-corrected) | 22,916 | 0.002200 | 0.673001 | 0.684286 | 0.015157 | 0.015694 |
| Men | Combined handgrip strength (sum of both hand maxima) | 3,623 | 0.003432 | 0.373103 | 0.451701 | 0.013105 | 0.016157 |
| Women | Diastolic blood pressure (resting mean) | 27,627 | 0.002968 | 1.328328 | 1.505367 | 0.044040 | 0.050505 |
| Women | Hip circumference | 8,344 | 0.002045 | 1.157715 | 1.389034 | 0.026448 | 0.032112 |
| Women | Mid-upper arm circumference | 31,247 | 0.001573 | 1.988392 | 2.258443 | 0.034940 | 0.040160 |
| Women | Mid-thigh circumference | 11,530 | 0.001032 | 1.108450 | 1.687635 | 0.012778 | 0.019687 |
| Women | Maximum handgrip strength | 5,791 | 0.005408 | 0.967374 | 0.295858 | 0.058430 | 0.018083 |
| Women | Forced expiratory volume in one second (FEV₁, best baseline value) | 9,622 | 0.002244 | 3.123287 | 2.626291 | 0.078293 | 0.066620 |
| Women | Forced vital capacity (best baseline value) | 9,509 | 0.002471 | 0.948046 | 1.561909 | 0.026165 | 0.043622 |
| Women | Peak expiratory flow before bronchodilator | 10,003 | 0.002044 | 0.909022 | 1.051278 | 0.020751 | 0.024285 |
| Women | Fasting glucose | 10,005 | 0.001908 | 2.021045 | 1.890409 | 0.043062 | 0.040760 |
| Women | Hemoglobin A1c | 21,656 | 0.002140 | 4.667229 | 3.935524 | 0.111545 | 0.095180 |
| Women | HDL cholesterol | 25,017 | 0.003944 | 0.794490 | 0.722365 | 0.034996 | 0.032199 |
| Women | Hemoglobin | 27,652 | 0.001638 | 0.799140 | 1.456724 | 0.014618 | 0.026965 |
| Women | Hematocrit | 25,444 | 0.001433 | 1.523833 | 1.428709 | 0.024397 | 0.023147 |
| Women | Red blood cell count | 25,893 | 0.001599 | 0.355453 | 0.590033 | 0.006350 | 0.010667 |
| Women | Red cell distribution width (RDW-CV) | 17,213 | 0.003775 | 2.279353 | 1.594013 | 0.096113 | 0.068017 |
| Women | Platelet count | 17,254 | 0.001526 | 0.592384 | 0.825625 | 0.010097 | 0.014240 |
| Women | White blood cell count | 27,037 | 0.004124 | 1.679090 | 1.045667 | 0.077343 | 0.048741 |
| Women | Serum creatinine | 26,315 | 0.001685 | 2.168471 | 1.688409 | 0.040805 | 0.032151 |
| Women | Blood urea nitrogen | 20,239 | 0.001535 | 2.248665 | 1.473440 | 0.038558 | 0.025567 |
| Women | Serum chloride | 18,591 | 0.001726 | 0.340953 | 0.497421 | 0.006575 | 0.009707 |
| Women | Serum total CO₂ (bicarbonate estimate) | 18,569 | 0.003843 | 0.033426 | 0.275528 | 0.001435 | 0.011970 |
| Women | Spot urine albumin-to-creatinine ratio | 19,247 | 0.003443 | 0.571598 | 0.664160 | 0.021982 | 0.025847 |
| Women | Alanine aminotransferase | 18,756 | 0.002211 | 0.563439 | 0.368177 | 0.013914 | 0.009201 |
| Women | Alkaline phosphatase | 18,585 | 0.003871 | 0.801750 | 0.852322 | 0.034666 | 0.037293 |
| Women | Total bilirubin | 18,579 | 0.002111 | 0.085433 | 0.311258 | 0.002015 | 0.007428 |
| Women | Serum albumin | 27,548 | 0.004378 | 0.744732 | 0.753192 | 0.036422 | 0.037276 |
| Women | Total serum protein | 23,292 | 0.003480 | 0.804668 | 0.524493 | 0.031274 | 0.020628 |
| Women | Gamma-glutamyl transferase | 16,336 | 0.004442 | 1.866044 | 1.563247 | 0.092579 | 0.078483 |
| Women | Serum iron | 26,417 | 0.002595 | 0.561090 | 0.298179 | 0.016264 | 0.008746 |
| Women | Total iron-binding capacity | 18,935 | 0.000948 | 0.367873 | 0.563829 | 0.003893 | 0.006038 |
| Women | Transferrin saturation | 18,841 | 0.002343 | 0.330138 | 0.607162 | 0.008640 | 0.016080 |
| Women | Total 25-hydroxyvitamin D | 17,042 | 0.005728 | 1.128570 | 0.777838 | 0.072201 | 0.050357 |
| Women | Serum folate | 19,419 | 0.004502 | 1.809184 | 0.765161 | 0.090979 | 0.038937 |
| Women | Triceps skinfold thickness | 26,298 | 0.002190 | 2.467970 | 3.146388 | 0.060361 | 0.077872 |
| Women | Serum C-peptide | 4,496 | 0.002097 | 0.007615 | 0.583381 | 0.000178 | 0.013826 |
| Women | Serum uric acid | 21,677 | 0.002662 | 0.467457 | 0.856664 | 0.013898 | 0.025773 |
| Women | Fasting insulin | 8,380 | 0.002807 | 0.566050 | 0.717352 | 0.017746 | 0.022758 |
| Women | Random blood glucose | 19,224 | 0.002206 | 1.130458 | 1.605589 | 0.027858 | 0.040038 |
| Women | Total blood homocysteine | 8,801 | 0.003050 | 0.983922 | 1.129919 | 0.033524 | 0.038957 |
| Women | Absolute lymphocyte count | 17,950 | 0.002420 | 0.820389 | 0.996316 | 0.022173 | 0.027249 |
| Women | C-reactive protein (CRP) | 13,636 | 0.003670 | 0.514923 | 0.599435 | 0.021109 | 0.024867 |
| Women | Serum triglycerides without a fasting requirement | 17,827 | 0.003580 | 0.490250 | 0.521319 | 0.019602 | 0.021093 |
| Women | Spot urine albumin concentration | 19,279 | 0.003460 | 0.851387 | 0.997584 | 0.032904 | 0.039014 |
| Women | Mid-arm muscle circumference (skinfold-corrected) | 26,272 | 0.002594 | 0.202888 | 1.178907 | 0.005877 | 0.034559 |
| Women | Body adiposity index (BAI) | 7,831 | 0.001826 | 1.828022 | 0.818447 | 0.037291 | 0.016895 |

These averages measure how much a single term typically differs between people. They put no limit on extreme readings. One measurement can also affect several terms.

[Score repeatability](../lwc/stability.py) · [Distribution of influence](../lwc/spread.py) · [Repeat visits](../lwc/visit_scores.py) · [Reproduction details](../studies/scoring/reproduce.md)

## Partial records

The [shared model](../studies/reconstruction/clock.py) ranks each underlying measurement within its procedure, accounts for age and fits a Gaussian mixture. Development cross-validation selected three components for men and five for women. We use the same fit for all stages. No survival outcomes determine which profiles to generate.

Where local readings exist, we combine their distribution with compatible development data. Study waves serve as lab proxies. A participant’s own sampling unit or family cannot supply their local comparison. The standalone calculator has no local sample. It uses the [development reference procedures](../studies/scoring/README.md#score-a-partial-record). Differences between labs can bias the estimates.

For personal estimates take 16 equally spaced probability midpoints in the conditional distribution over component and age given the submitted readings. At each midpoint generate 128 joint profiles. Where a joint development sample supplies a usable pattern, reorder missing inputs together by adjusted empirical ranks. With no available pattern retain the mixture ordering. Recalculate combinations in each profile. The calculator stores anonymous rank permutations for supported panel gaps and falls back to the mixture for other combinations.

Keep only complete, compatible profiles. For example, the weaker hand’s best grip cannot exceed the stronger hand’s. Give each remaining profile equal mass. If none qualify, report no score. Average the scores and calculate their standard deviation. Report the 2.5th and 97.5th percentiles for mortality scores. [Hidden-panel results](../studies/scoring/uncertainty.md)

## Conversion to years

Use NHANES III and continuous waves through 2018 at ages 18–79. Condition on each participant’s examination age and readings. Divide each participant’s weight equally across their valid profiles. The same reference applies to all submissions of that sex. Convert each personal profile separately and report the mean age and the 5th and 95th percentiles.

Sum the 62 fractions strictly below the score and add 18. From age 80, advance each distribution from ages 70–79 at the fitted median-score slope from ages 55–79. Integrate the projected fraction below the score and average the ten projections. The calculator interpolates the resulting scale at 0.0005 score intervals. Its upper continuation is linear.

[Equations and numerical evidence](../studies/scoring/README.md) · [Reproduce the calculation](../studies/scoring/reproduce.md)
