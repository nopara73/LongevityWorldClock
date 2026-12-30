# How to read the curves

The [atlas](https://nopara73.github.io/LongevityWorldClock/curves/) compares the score in [v2026-12-29.1](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-29.1) with the proposed score. Each line starts from its own best measured score as zero. Hover or touch to compare the lines at the same reading. A dashed line is an extrapolation. Changing the view cannot affect selection.

The vertical axis is a score expressed in months. It combines predicted months lost within a fixed follow-up window with uncertainty. A difference of one point does **not** mean that an intervention adds a month of life. Windows and scales differ by biomarker and sex.

## Which changes affect the study population?

The [101 sources](sources.md) include the 99 accessible documents and sections used for the published clock. We extended Longevity Tools to its individual profiles and added the British Heart Foundation cholesterol guide and Beachbody’s caliper instructions. A profile and the papers it quotes count as one source. We chose the extra material after examining the curves.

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

Two men's clotting fits each had 25 observations. The variance estimate reached a numerical boundary. We show no fitted direction for them. Prothrombin time met the association criterion but stopped at Step 13 because no stable score could be assessed. The international normalized ratio failed Step 12. Neither case enters the pool.

## Comparing scores with recommendations

We ask whether a person could improve the score by doing something the sources advise against. Rule G has two ways to exclude a curve.

1. **Direct advice.** The score improves against a clinical goal, a prevention recommendation, an explicit warning or general advice about which way to move.
2. **A preference with corroboration.** A practitioner’s preference, a proposed range or a level described as healthy points against a change. On the same stretch of the curve, that change must also cross a risk, classification, clinical action or laboratory boundary in the adverse direction, or run against a benefit observed in an intervention study.

Two preferences do not qualify. A category in a points system carries no veto. One source can supply both a preference and a classification, so these signals need not be independent. Support for measuring something is enough at Step 9 but gives no direction here.

For example, [men’s white blood cell count](https://nopara73.github.io/LongevityWorldClock/curves/#m108) scores better going from 5.9 to 6.08 thousand cells/µL. Two preferences on the cited page end at 6. The deciding fact is the separate comparison with higher mortality in a band beginning at 6. The overlap is small. The rule screens for a conflict of direction and does not tell us whether a difference of this size matters in practice.

We compare men and women separately. Every strictly improving interval within the measured range counts. We leave plateaus and extrapolated values out. An interval with a desired range points inward only outside that range. A classification boundary must be crossed, not just approached. If a chart gives categories with sloping edges, we require the score to improve across both complete example bins. [The skinfold comparison](sources.md#reading-the-skinfold-chart) uses the two bins directly.

The recommendation must apply to the quantity and population described. In the specified fasting formula, estimated VLDL equals triglycerides divided by five. For glucose the source comparisons use mg/dL. The atlas shows mmol/L using 18.01559 mg/dL per mmol/L. We keep the original units of the passage when quoting its evidence.

Two independent readings by GPT-6.3 Astra at low effort, without tools, checked whether [the supplied passages](passages.jsonl) justified the proposed interpretations. Each request covered one measurement. The model saw the extracts and questions, with no fitted curve or previous answers. Code compared the accepted interpretations with the measured score intervals. We reused exact, verified pairs of readings from the source review and collected a new pair for Beachbody. The [first readings](readings-1.json) determine selection. The [repeat](readings-2.json) tests reproducibility of interpretation. It cannot detect a missing passage or validate the medicine.

We report an uncorroborated preference separately from agreement and silence. Where one preference conflicts and another agrees, we report the uncorroborated conflict. Silence means we found no applicable direction for this comparison in the available material. All three pass. A missing stable curve is recorded separately and cannot proceed.

## One input at a time

[Pulse pressure](https://nopara73.github.io/LongevityWorldClock/curves/#m7414) is the difference between two readings. At 135/80 it is 55 mmHg. At 135/85 it is 50. Both scores improve when the lower reading rises in this example. Looking only for advice about the difference would miss that incentive.

For every participant used to fit the curve, we kept all but one reading fixed. We varied that input from the smallest to the largest value in the same sample. We checked the direction of each strictly improving stretch of the score inside the measured range of the combination. We applied the same source rule to that ingredient. Any conflict, or any improvement from losing capacity, rules out the curve for that sex. A single such profile suffices.

We respected limits such as FEV₁ ≤ FVC, the order of the stronger and weaker hands, and the cap on weight in the nutritional indices. For the rounded Martin–Hopkins calculation we compared consecutive reported input levels using the published lookup table. We left plateaus and invalid results out. The VLDL estimate divides one triglyceride reading by five, so its check already covers that reading.

We applied the [WCRF guidance](sources.md) against weight gain to changes within BMI 18.5–24.9 and against waist gain at that BMI. We used no invented height or weight when the context was missing. These are general comparisons, with no way to identify everyone recovering from illness. Collection time and volume in a timed urine test have no daily intake target.

We reused both readings of a passage when the quantity, sex and protocol matched. For the remaining proposals, including the two liver enzymes, we froze [the input evidence](input-passages.json) and obtained [two](input-readings-1.json) [independent readings](input-readings-2.json) in the same way. Both led to the same ingredient decisions.

The [counts](decisions.md#one-input-at-a-time) describe profiles that allow a conflict somewhere along the input range. They do not measure how often people actually change in this way. Fixing the other inputs at observed values avoids inventing an entire profile, but some combinations may still be physiologically unlikely. The worked examples use synthetic values.

## Repeatability

Step 14 compares a person's prior reading with the population median as predictors of the next reading. It uses the [same paired observations and one-sided test against zero improvement](../../studies/variation/step-14.md). We recomputed both multiple-testing corrections for the changed membership, once across the union of candidate biomarkers and again across ingredient-only tests. A combination needs its own passing test and a pass for every input. Sex-specific eligibility from Step 13 is preserved. [Every retest and its result](decisions.md#step-14-input-checks) is available.

[Technical reproduction](reproduce.md)
