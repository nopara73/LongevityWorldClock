# How to read the curves

The [atlas](https://nopara73.github.io/LongevityWorldClock/curves/) compares the score in [v2026-12-29.1](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-29.1) with the proposed score. Each line starts from its own best measured score as zero. Hover or touch to compare the lines at the same reading. A dashed line is an extrapolation. Changing the view cannot affect selection.

The vertical axis is a score expressed in months. It combines predicted months lost within a fixed follow-up window with uncertainty. A difference of one point does **not** mean that an intervention adds a month of life. Windows and scales differ by biomarker and sex.

## Which changes affect the study population?

The [source list](sources.md) covers the same 99 accessible works and sections as the published study, with the measurement profiles of Longevity Tools added to its scope and one British Heart Foundation article added. We treat each site's own proposed ranges as a single source. Papers quoted within a profile do not receive separate votes. Some authors present tentative ranges. Our choice to treat them as directional advice can have a large effect.

At Step 9 we matched each added use against the actual protocol. The fasting insulin profile cannot qualify an arbitrary insulin draw. Free thyroid hormones differ from total hormone levels. Advice about the total cholesterol to HDL ratio does not establish advice about the LDL to HDL ratio. A proposed range for a specific measurement supports its assessment, whereas a description of how a diagnostic index works alone is insufficient.

The [new entries](sources.md#new-measurements) join the inventory before the first filter. They have independent identities and ordered decisions. For example, halving the logarithm of a glucose–triglyceride product instead of halving the product inside the logarithm preserves ranking. Multiplying each version by a varying BMI can reverse that ranking. These two BMI indices therefore need separate evidence. We found a [meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC13287027/) for the version already screened. A failed search for a dedicated review is limited by the terminology and material available to us.

## What changes at Step 12?

The linked people and [monthly association tests](../methods.md) stay the same. The score never determined the selected month or the permutation test. We verified the exact input identities, original both-sex test families, duration-adjusted p-values and within-sex Benjamini–Hochberg decisions. We fit the new score at each estimable winning month, including tests that failed. The old and proposed curves are descriptive fits to development records. The new analysis has no fresh holdout.

A follow-up of 58 months gives someone who died after 40 months a loss of 18 months. Anyone known alive at 58 has zero loss. We model loss as a smooth function of age plus a function of the reading. We average the age term over the same participants at each reading. This puts the horizontal axis in laboratory units without requiring someone's age to use the resulting curve.

We use the [assay-specific code rules](../resolution.py) before fitting. In particular a lab code for CRP below a detection limit does not tell us an exact concentration. The same recorded code can be a genuine reading in a different laboratory. We exclude the flagged codes only from the quantitative fit. This preserves the association test on the recorded results. A plotted value of 0.001 mg/L is extrapolated.

### Why a curve bends or flattens

A straight line can give its best score to a single extreme reading. We model the local slope as a Matérn 3/2 Gaussian process and integrate it to obtain the curve. Restricted maximum likelihood estimates the length scale and the signal-to-noise ratio, including limiting models with constant slope, white-noise slope or zero signal. The fit can borrow information between nearby readings. A long gap leaves more room for the slope to vary. There is no minimum count of neighbors.

We project the mean onto a single valley or a monotone curve, using its conditional covariance and searching possible turns on the measurement grid. We use the covariance before this constraint to avoid treating a forced plateau as new evidence. For uncertainty we remove the independent observation-noise contribution and insert the design-based covariance of the fitted values using centered sampling-unit contributions within strata. This calculation is conditional on the fitted parameters and duration. It omits uncertainty about the choice of duration, smoothness and constraints.

For fitted loss L and the lowest fitted loss m over measured readings, the score before the last shape constraint is

$$
S(x)=\sqrt{[L(x)-m]^2+\mathrm{Var}[\widehat L(x)-\overline{\widehat L}]}.
$$

The reference for the variance is the fitted sample mean. A common vertical shift cancels out. We do not treat the fitted best location as a precisely measured reference. This is a penalty for uncertainty about a contrast, not a confidence interval for the minimum. The final least-squares projection allows one minimum, including a flat interval. We project extensions separately, after fixing every measured score. Relative fat mass uses the same fitted relationship as waist-to-height ratio transformed separately for each sex.

For a [capacity test](protocol.py), the instructions define which end represents better performance. The plateau begins at the first best reading in performance order under the bounded root-mean-square pilot score. We hold the mean and the uncertainty constant beyond it, recompute the population contrast using the capped readings and enforce monotonicity toward that plateau. Maximum grip, forced volume and peak flow use the high end. Reaction time and the time for five chair rises use the low end. A ratio such as FEV₁/FVC can rise because the denominator fell, so it remains a state measurement.

Two men's clotting fits each had 25 observations. The variance estimate reached a numerical boundary. We show no fitted direction for them. Prothrombin time met the association criterion, had no direction to veto and lacked a repeatability test. Neither case enters the pool.

## Comparing scores with recommendations

Step 13 uses the entire list of improving intervals on measured readings after adjustment. It ignores ties, extrapolation and the significance of individual slopes in the old fit. Outside a desired range the recommendation points toward it. Inside it the source supplies no direction. One opposing interval excludes the sex-specific curve. Silence and agreement both pass. We imposed no tolerance for small conflicts.

Recommendations apply to the matching quantity and setting only. Estimated VLDL in this protocol is fasting triglycerides divided by five, so the same interval scales by five. We convert the units for urea nitrogen, vitamin D, creatinine, cholesterol, folate and C-peptide before comparison. The atlas plots glucose in mmol/L. The recorded comparison uses mg/dL, with 18.01559 mg/dL per mmol/L.

We froze the [requests](cases.json) and [settings](frozen.json) before two independent readings by GPT-6.3 Astra at low effort, without tools. Each request contained one biomarker and separate output fields for its eligible sexes. The model compared the supplied passages. It could neither consult other sources nor see the earlier decisions. [First judgments](readings-1.json) determine eligibility. [Repeat judgments](readings-2.json) quantify disagreement. Repeating a comparison cannot detect an omitted passage or establish the medical validity of a target.

## Repeatability

Step 14 compares a person's prior reading with the population median as predictors of the next reading. It uses the [same paired observations and one-sided test against zero improvement](../../studies/variation/step-14.md). We recomputed both multiple-testing corrections for the changed membership, once across the union of candidate biomarkers and again across ingredient-only tests. A combination needs its own passing test and a pass for every input. Sex-specific eligibility from Step 13 is preserved. [Every retest and its result](decisions.md#step-14-input-checks) is available.

[Technical reproduction](reproduce.md)
