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

Call these Step 20 factors b. [Step 15](finalists.md) explains which biomarkers received zero weight. After fixing the weights we apply the full reference protocol, including the test surveys. This can change the ages and their spread. The results above refer to the development map.

## Distributing influence

Take the terms with positive b. For each, collect every development contribution from a recorded measurement or a calculation using measured ingredients. Include participants without mortality linkage. Sort these calibrated, overlap-discounted contributions u from smallest to largest. With n readings and indices starting at zero, their mean absolute gap across distinct people is **G = 2 Σᵢ (2i − n + 1) uᵢ / [n(n − 1)]**. Each value enters positively for every smaller partner and negatively for every larger one. Ties add nothing.

Use the same within-wave mortality comparisons and continuous age adjustment as in Step 20. Let D be the vector of pre-repeatability contributions for the earlier death minus the other participant’s vector, including the expected contributions of missing readings. Normalize the pair weights to sum to one. Compute **L = E[D]** and the uncentered second moment **M = E[DDᵀ]**. The size of each difference matters as well as its sign.

Start at **b₀ = b / √(bᵀMb)**. Minimize **Σⱼ (Gⱼ wⱼ)²** with nonnegative weights under the following conditions.

- **wᵀMw = 1** fixes the root mean square gap between mortality scores. Otherwise shrinking every weight would trivially reduce influence.
- **Lᵀw ≥ Lᵀb₀** preserves the mean signed gap on that scale. A few larger gaps can offset more mistakes. We report the C-index separately.
- Rebuild the same development age map for each trial, using the original mean-one normalization. Keep **RMS change in years no larger** than at Step 20.
- Keep the **between-person SD of two-visit mean ages at least as large**. A clock that clustered everyone more tightly could otherwise look more repeatable.

| Development | Step | Sum of squared gaps | Signed gap | RMS years | Between-person SD | C-index |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | 20 | 0.121320 | 0.349158 | 7.588782 | 27.506904 | 0.650983 |
| Men | 21 | 0.106332 | 0.349158 | 7.588777 | 27.506905 | 0.650076 |
| Women | 20 | 0.096211 | 0.360966 | 8.975040 | 30.942037 | 0.650163 |
| Women | 21 | 0.078894 | 0.360966 | 8.975037 | 30.942038 | 0.649170 |

The two searches use development records. We fit the individual weights and upstream calibrations within training folds for their checks. The two whole-score searches use the full development sample. We examined the test results while choosing this approach. Neither search guarantees a global optimum.

Step 21 uses a sequence of local SLSQP fits. Approximate year derivatives guide the search. Every accepted change must pass the empirical age checks. We clear numerical residue at zero and verify the constraints again. We restore the Step 20 zeros and scale the final factors to mean one across the full Step 14 panel. Multiply each original coefficient by the **Step 21 factor alone**. The two influence columns below use each solution’s own RMS score gap as one unit.

| Panel | Biomarker | Measured | G | Step 20 factor | Step 21 factor | Influence before | Influence after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | Systolic blood pressure (resting mean) | 24,914 | 0.00284164 | 0.746582 | 0.984313 | 0.0212748 | 0.0282117 |
| Men | Diastolic blood pressure (resting mean) | 24,840 | 0.00221488 | 1.33245 | 1.52939 | 0.0295951 | 0.034166 |
| Men | Resting heart rate | 21,453 | 0.00571476 | 1.23711 | 1.10698 | 0.0708967 | 0.0638062 |
| Men | Hip circumference | 6,869 | 0.00441977 | 3.54665 | 2.67852 | 0.157195 | 0.119405 |
| Men | Forced expiratory volume in one second (FEV₁, best baseline value) | 8,908 | 0.00341138 | 4.4997 | 3.87664 | 0.153934 | 0.133387 |
| Men | Peak expiratory flow before bronchodilator | 9,169 | 0.00253482 | 3.10995 | 3.29212 | 0.0790533 | 0.0841684 |
| Men | Hemoglobin A1c | 19,278 | 0.00285201 | 1.90074 | 2.59462 | 0.0543616 | 0.0746366 |
| Men | HDL cholesterol | 22,571 | 0.00347374 | 0.235893 | 0.54878 | 0.00821735 | 0.0192275 |
| Men | Red blood cell count | 22,464 | 0.00180249 | 2.24331 | 2.62558 | 0.0405492 | 0.0477337 |
| Men | Red cell distribution width (RDW-CV) | 15,580 | 0.00454136 | 2.9041 | 2.65167 | 0.132257 | 0.12146 |
| Men | Platelet count | 15,631 | 0.00323436 | 0.56189 | 0.708443 | 0.0182247 | 0.0231111 |
| Men | Serum creatinine | 23,768 | 0.0017974 | 2.84246 | 2.44748 | 0.051234 | 0.0443701 |
| Men | Blood urea nitrogen | 18,267 | 0.00243736 | 0.856047 | 0.473395 | 0.0209236 | 0.0116378 |
| Men | Serum sodium | 18,531 | 0.00242863 | 0.275693 | 0.410275 | 0.00671441 | 0.01005 |
| Men | Serum potassium | 18,377 | 0.0021262 | 0.330833 | 0.349855 | 0.00705398 | 0.00750274 |
| Men | Serum total CO₂ (bicarbonate estimate) | 16,990 | 0.000608653 | 0.193621 | 0.0835079 | 0.0011818 | 0.000512655 |
| Men | Total serum calcium | 18,971 | 0.0013818 | 0.0913931 | 0.0756425 | 0.00126642 | 0.00105424 |
| Men | Spot urine albumin-to-creatinine ratio | 17,544 | 0.00400218 | 1.87843 | 1.63082 | 0.0753897 | 0.065831 |
| Men | Alkaline phosphatase | 17,002 | 0.00329697 | 1.84649 | 1.53139 | 0.0610494 | 0.0509246 |
| Men | Total bilirubin | 16,994 | 0.00332737 | 0.383861 | 0.352241 | 0.0128084 | 0.0118214 |
| Men | Serum albumin | 24,289 | 0.00202007 | 0.866378 | 1.11619 | 0.0175507 | 0.0227421 |
| Men | Total serum protein | 20,379 | 0.00310642 | 0.762496 | 0.721739 | 0.023753 | 0.0226135 |
| Men | Ferritin | 8,690 | 0.00148861 | 1.85906 | 2.58453 | 0.0277521 | 0.0388052 |
| Men | Total iron-binding capacity | 13,833 | 0.00184079 | 1.20829 | 1.05634 | 0.0223046 | 0.0196126 |
| Men | Vitamin B12 | 11,569 | 0.00167621 | 0.479335 | 1.09984e-05 | 0.00805726 | 1.85945e-07 |
| Men | Serum folate | 17,752 | 0.0051114 | 0.983969 | 0.495018 | 0.0504361 | 0.0255204 |
| Men | Simple visual reaction time | 1,601 | 0.0064574 | 0.459544 | 0.406142 | 0.029758 | 0.0264523 |
| Men | Triceps skinfold thickness | 23,000 | 0.00297531 | 2.02384 | 2.77662 | 0.0603848 | 0.0833252 |
| Men | Serum C-peptide | 3,932 | 0.00451994 | 1.68246 | 1.61145 | 0.0762601 | 0.0734644 |
| Men | Serum phosphorus | 18,936 | 0.00393635 | 0.727412 | 0.429787 | 0.028714 | 0.0170638 |
| Men | Serum uric acid | 19,554 | 0.00418058 | 0.438219 | 0.684143 | 0.0183716 | 0.0288477 |
| Men | Random blood glucose | 17,546 | 0.00315558 | 2.24274 | 2.04444 | 0.0709705 | 0.06507 |
| Men | Total blood homocysteine | 7,560 | 0.00405845 | 0.922184 | 1.13277 | 0.0375316 | 0.0463693 |
| Men | Lymphocyte percentage | 16,279 | 0.00258819 | 0.941034 | 1.00415 | 0.0244243 | 0.0262134 |
| Men | C-reactive protein (CRP) | 11,470 | 0.00528058 | 0.291323 | 0.606187 | 0.0154268 | 0.0322861 |
| Men | Spot urine albumin concentration | 17,550 | 0.00358221 | 1.09452 | 1.37882 | 0.0393183 | 0.0498178 |
| Women | Diastolic blood pressure (resting mean) | 27,627 | 0.00296821 | 1.55826 | 1.5276 | 0.051173 | 0.0506778 |
| Women | Hip circumference | 8,344 | 0.00204529 | 0.748823 | 1.69328 | 0.0169449 | 0.0387074 |
| Women | Mid-upper arm circumference | 31,247 | 0.0015732 | 2.23881 | 2.33764 | 0.038968 | 0.041103 |
| Women | Mid-thigh circumference | 11,530 | 0.00103205 | 0.863534 | 1.23823 | 0.00986023 | 0.0142829 |
| Women | Maximum handgrip strength | 5,791 | 0.00540751 | 0.802622 | 0.574993 | 0.0480192 | 0.0347514 |
| Women | Forced expiratory volume in one second (FEV₁, best baseline value) | 9,622 | 0.00224423 | 4.35427 | 3.99235 | 0.108116 | 0.10014 |
| Women | Peak expiratory flow before bronchodilator | 10,003 | 0.00204373 | 0.966482 | 1.03948 | 0.0218536 | 0.0237439 |
| Women | Fasting glucose | 10,005 | 0.00190756 | 1.76115 | 2.0673 | 0.037169 | 0.0440753 |
| Women | Hemoglobin A1c | 21,656 | 0.00213967 | 5.89096 | 4.69114 | 0.139457 | 0.112186 |
| Women | HDL cholesterol | 25,017 | 0.00394359 | 0.807127 | 0.719719 | 0.035216 | 0.0317225 |
| Women | Hemoglobin | 27,652 | 0.00163768 | 0.85254 | 1.26542 | 0.0154472 | 0.023162 |
| Women | Hematocrit | 25,444 | 0.00143334 | 1.40442 | 1.44013 | 0.0222717 | 0.0230709 |
| Women | Red blood cell count | 25,893 | 0.00159946 | 0.685399 | 0.447433 | 0.012129 | 0.0079986 |
| Women | Red cell distribution width (RDW-CV) | 17,213 | 0.00377511 | 2.24347 | 1.9501 | 0.0937036 | 0.0822809 |
| Women | Platelet count | 17,254 | 0.0015259 | 0.600808 | 0.715153 | 0.010143 | 0.0121965 |
| Women | White blood cell count | 27,037 | 0.00412389 | 1.56643 | 1.13277 | 0.0714699 | 0.052211 |
| Women | Serum creatinine | 26,315 | 0.00168469 | 2.18328 | 1.85651 | 0.0406945 | 0.0349566 |
| Women | Blood urea nitrogen | 20,239 | 0.00153516 | 1.8321 | 1.37018 | 0.0311176 | 0.0235095 |
| Women | Serum sodium | 20,028 | 0.0044974 | 0.218559 | 0.118676 | 0.0108752 | 0.00596537 |
| Women | Serum chloride | 18,591 | 0.00172642 | 0.455371 | 0.412433 | 0.00869795 | 0.00795813 |
| Women | Serum total CO₂ (bicarbonate estimate) | 18,569 | 0.00384342 | 0.176231 | 0.240213 | 0.00749388 | 0.0103187 |
| Women | Spot urine albumin-to-creatinine ratio | 19,247 | 0.00344305 | 0.429816 | 0.470461 | 0.0163732 | 0.0181042 |
| Women | Alanine aminotransferase | 18,756 | 0.00221094 | 0.53279 | 0.385412 | 0.0130328 | 0.00952388 |
| Women | Alkaline phosphatase | 18,585 | 0.00387104 | 0.69928 | 0.834979 | 0.0299492 | 0.0361256 |
| Women | Serum albumin | 27,548 | 0.00437848 | 0.626185 | 0.705328 | 0.0303342 | 0.0345166 |
| Women | Total serum protein | 23,292 | 0.00347958 | 0.869994 | 0.590168 | 0.0334926 | 0.0229517 |
| Women | Gamma-glutamyl transferase | 16,336 | 0.0044417 | 1.79788 | 1.6376 | 0.0883521 | 0.0812959 |
| Women | Serum iron | 26,417 | 0.00259503 | 0.0331441 | 0.269233 | 0.0009516 | 0.00780877 |
| Women | Transferrin saturation | 18,841 | 0.00234303 | 0.923871 | 0.603646 | 0.0239495 | 0.0158079 |
| Women | Total 25-hydroxyvitamin D | 17,042 | 0.00572759 | 1.04397 | 0.904394 | 0.0661553 | 0.0578951 |
| Women | Serum folate | 19,419 | 0.00450209 | 1.98778 | 1.09002 | 0.0990122 | 0.0548481 |
| Women | Triceps skinfold thickness | 26,298 | 0.00218965 | 3.3965 | 3.58992 | 0.0822835 | 0.0878563 |
| Women | Serum uric acid | 21,677 | 0.00266169 | 0.313015 | 0.76758 | 0.00921785 | 0.0228346 |
| Women | Fasting insulin | 8,380 | 0.0028067 | 0.438606 | 0.997899 | 0.01362 | 0.0313036 |
| Women | Random blood glucose | 19,224 | 0.0022062 | 0.837806 | 1.29231 | 0.0204501 | 0.0318657 |
| Women | Total blood homocysteine | 8,801 | 0.00305033 | 0.910743 | 1.13949 | 0.0307361 | 0.0388479 |
| Women | Absolute lymphocyte count | 17,950 | 0.00241972 | 0.882243 | 0.857036 | 0.0236189 | 0.023178 |
| Women | Lymphocyte percentage | 17,917 | 0.00309877 | 0.0686812 | 0.143493 | 0.00235469 | 0.00496972 |
| Women | C-reactive protein (CRP) | 13,636 | 0.00367009 | 0.560002 | 0.569612 | 0.0227391 | 0.0233651 |
| Women | Serum triglycerides without a fasting requirement | 17,827 | 0.00357966 | 0.428172 | 0.484455 | 0.0169577 | 0.0193824 |
| Women | Spot urine albumin concentration | 19,279 | 0.00346 | 0.876442 | 0.965259 | 0.033551 | 0.0373278 |
| Women | Mid-arm muscle circumference (skinfold-corrected) | 26,272 | 0.0025935 | 0.792475 | 1.2658 | 0.0227394 | 0.0366913 |
| Women | Body adiposity index (BAI) | 7,831 | 0.00182632 | 0.339968 | 0.605157 | 0.00686946 | 0.0123526 |

These averages measure how much a single term typically differs between people. They put no limit on extreme readings. One measurement can also affect several terms.

[Score benchmark](../lwc/stability.py) · [Years fit](../lwc/year_stability.py) · [Distribution of influence](../lwc/spread.py) · [Repeat visits](../lwc/visit_scores.py) · [Reproduction details](../studies/scoring/reproduce.md)

## Partial records

We need estimates for all the candidates while choosing the weights. Once Step 21 fixes them, we [fit reconstruction again](../lwc/deployment.py) using only readings required by the final equations. For example, grip cannot affect a man’s partial score. In women we still need total iron-binding capacity to calculate transferrin saturation. We keep the weights fixed and use this restricted fit for the age reference, personal estimates and every test.

The [shared model](../studies/reconstruction/clock.py) ranks each underlying measurement within its procedure, accounts for age and fits a Gaussian mixture. Development cross-validation selected three components for men and five for women. No survival outcomes determine which profiles to generate.

Where local readings exist, we combine their distribution with compatible development data. Study waves serve as lab proxies. A participant’s own sampling unit or family cannot supply their local comparison. The standalone calculator has no local sample. It uses the [development reference procedures](../studies/scoring/README.md#score-a-partial-record). Differences between labs can bias the estimates.

For personal estimates take 16 equally spaced probability midpoints in the conditional distribution over component and age given the submitted readings. At each midpoint generate 128 joint profiles. Where a joint development sample supplies a usable pattern, reorder missing inputs together by adjusted empirical ranks. With no available pattern retain the mixture ordering. Recalculate combinations in each profile. The calculator stores anonymous rank permutations for supported panel gaps and falls back to the mixture for other combinations.

Keep only complete, compatible profiles. For example, the weaker hand’s best grip cannot exceed the stronger hand’s. Give each remaining profile equal mass. If none qualify, report no score. Average the scores and calculate their standard deviation. Report the 2.5th and 97.5th percentiles for mortality scores. [Hidden-panel results](../studies/scoring/uncertainty.md)

## Conversion to years

Use NHANES III and continuous waves through 2018 at ages 18–79. Condition on each participant’s examination age and readings. Divide each participant’s weight equally across their valid profiles. The same reference applies to all submissions of that sex. Convert each personal profile separately and report the mean age and the 5th and 95th percentiles.

Sum the 62 fractions strictly below the score and add 18. From age 80, advance each distribution from ages 70–79 at the fitted median-score slope from ages 55–79. Integrate the projected fraction below the score and average the ten projections. The calculator interpolates the resulting scale at 0.0005 score intervals. Its upper continuation is linear.

[Equations and numerical evidence](../studies/scoring/README.md) · [Reproduce the calculation](../studies/scoring/reproduce.md)
