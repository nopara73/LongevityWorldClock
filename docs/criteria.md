# Technical appendix · Screening decisions

> This page describes the [v2026-12-25.5 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-25.5). For the current screening through Step 13, see the [survival study](../research/README.md).

[Return to the 21 steps](../README.md#steps-to-reproduce) · [Run the study](reproduce.md)

## Reproduce the starting point

1. Check out a release. The [inventory](../evidence/inventory.jsonl) uses stable row identifiers. The [source index](../evidence/sources.jsonl) resolves `source` and `extra` to 2,801 source references. The 4,266 individual names include later names traced back to their screening decisions. Another 97 rows describe catalogues and their common exclusions or exceptions. The [comparison](../provenance/README.md#comparing-catalogues) explains the difference.
2. Follow the mapping from `raw` to `entry` and `metric` in [quantification](../evidence/quantification.jsonl). One source entry can generate several measurements. An alias can lead to the same metric as another entry. A `backfill` link points to an existing proposal or to the measurements a recommendation concerns. A link never earns a second pass.
3. Run `python -m lwc.catalogue` in a working copy or use the [isolated replay](reproduce.md). The script checks keys, foreign references and coverage, then recomputes every set through dedicated reviews. It does not need a login, a language model or the live spreadsheet.

The [grouped archive](../evidence/grouped.jsonl) preserves 5,911 older labels and 4,764 distinct measurement identifiers across 66 families. It records each label’s first exclusion and keeps the remaining decisions for each distinct measurement through that step. A batch is a way to count shared protocols once, without asserting that every catalogue member was tested. Grouped entries are searchable separately from the individual list.

The first 8,900 records were extracted from a workbook snapshot last modified on 19 December 2026 UTC. The exported XLSX had SHA-256 `a0f127f38c8da55e8b3f3ac232cedd8852355e48106f05f5a722c46150a86105`. A fresh Google export can have different container metadata. The [study lock](../results/lock.json) covers the normalized files that actually enter the study.

## What is reproducible

The archive preserves candidate generation as data. The original search was iterative, with human and AI suggestions, public survey dictionaries, recommendations, commercial tests and follow-up additions. It had no registered search string. Replaying those judgments cannot prove completeness. Sources have their own terms of use. The MIT license applies to the project code.

To extend the inventory, add stable IDs and source references, resolve the new entries at every applicable step and run `python -m lwc.backfill --write` before [rerunning the affected steps](reproduce.md). Check the [inventory notes](../provenance/README.md) for later names and full candidate additions. Keep the old release intact.

The [decision ledger](../evidence/decisions.jsonl) records one choice for every measurement that reached each of Steps 3–10, ending with its first failure. The [reasons](../evidence/rationales.jsonl), access routes and supporting records resolve those choices. An absent decision stops reproduction. Only survivors advance. [Versioned decision archive](screen-history.md).

| Step | Kept | Removed at this step |
|---|---:|---:|
| 1. Inventory · individual entries | 4,266 | — |
| 2. Objective, distinct numerical measurements | 2,351 | See splits and mergers below |
| 3. Age-free calculation | 2,273 | 78 |
| 4. Personal history | 2,239 | 34 |
| 5. Progression | 2,202 | 37 |
| 6. Volition | 1,924 | 278 |
| 7. Can change in adults | 1,614 | 310 |
| 8. Practical access | 459 | 1,155 |
| 9. Recommended adult use | 358 | 101 |
| 10. Dedicated review or meta-analysis | 253 | 105 |

## Measurement identity

Of 3,255 proposed definitions, 756 names and procedures point to other definitions. We excluded 123 ratings at definition and excluded a further 12 ratings and 13 procedure records. This leaves 2,351 distinct measurements. The [mapping](methods.md) accounts for 216 alternative procedures under 150 shared identities. It is included in the alias total.

We count one target when the method changes without materially changing the quantity. A matrix, a sampling condition or an instruction that changes the interpretation can define a different target. The [paired comparisons](methods.md) show whether two methods agree where people had both readings. A method can supply observations only on a compatible scale and under the specified protocol. The same rule covers reversible changes of scale. [HOMA-IR and QUICKI](https://pmc.ncbi.nlm.nih.gov/articles/PMC6019831/) use the same fasting product. We used HOMA-IR. A spline depends on spacing, so a different scale can change its fit even when the ranking of the raw readings is identical. We had seen some of those differences during development. Treat this choice and the resulting evidence as exploratory.

## Eligibility

- [Step 3](age-dependency.md) excludes measurements that must take chronological age as an input. The research can still use age to form peer groups and calibrate a reference.
- [Step 4](personal-history.md) excludes histories of past events and exposures, including any composite that needs them. Present findings can reflect the past.
- [Step 5](progression.md) excludes change measured against a person’s own earlier condition. A rate estimated from present measurements can qualify. Repeated measurements can establish a typical level, variability or a response to a defined challenge.
- [Step 6](behavior.md) excludes readings people can improve by choice alone, including voluntary pace, technique, intake or dose. We assume honest testing. A best effort can measure capacity even when the person chooses how to pace it. We kept involuntary exposures. A reading of the environment alone does not measure a person. [Protocol decisions](behavior-review.md)
- [Step 7](modifiability.md) asks if an ordinary adult can deliberately change the underlying trait more readily than lipoprotein(a). Slowing its decline, waiting and compensating with an aid are insufficient. For a composite we judge the result, even when an ingredient is fixed.
- [Step 8](access.md) compares the full route to obtaining the number in most countries with routine bloodwork. A plausible route near the boundary can pass. If we could establish only technical feasibility, we excluded it. [Routes and uncertainties](routes.md)
- [Step 9](recognition.md) requires an affirmative recommended use in adults in one of [100 specified documents](../evidence/documents.jsonl). A proxy must have a documented basis for assessing the recommended capacity or state in that setting. It can capture additional features. The [record](../evidence/recognition.jsonl) explains the setting and the connection. We fixed the source list before applying this rule. We knew many candidates and prior findings when choosing sources. The list was neither comprehensive nor selected blind. Research on a proxy can establish validity but cannot supply a missing recommendation.
- [Step 10](reviews.md) requires a systematic review or meta-analysis dedicated to the specific measurement. A pooled analysis devoted to it within a broader review qualifies. A review may cover several methods if it evaluates our variant. An outcome reported incidentally is insufficient. [Citations and exclusions](../evidence/reviews.jsonl)
- [Step 11](surveys.md) requires an actual reading with examination age, sex, vital status and follow-up time for the same person. We checked linkage separately by sex across the [enrolled data](cohorts.md). We imposed no minimum age span, number of deaths or reference at young ages. We found linked readings for 169 of 253 measurements in at least one sex. Some have no informative development pairs. [Search record](data-search.md)

## Compare mortality within peer groups

Use only the development partition for individual survival tests. We held out NHANES 2015–18 and reserved about 30% of the remaining participants using a fixed split by person. We tested each measurement only where observed. We included all eligible adult ages, whether or not the measurement changed consistently with age.

For participant $i$ let $T_i$ be follow-up, $D_i$ indicate death and $r_i$ be the risk ranking. A comparable pair belongs to the same sex, examination wave of the same study and completed year of age at measurement. Both must be under observation when the first person dies. A shorter observation ending in censoring or a tie in follow-up gives no order. We used all observed follow-up. In studies that stopped at discharge, a living discharge ends observation. Let $E_i$ denote time from measurement to entry into observation, zero for immediate entry. We require both people to have entered before the death. For immediate entry we allow an event in the first recorded time unit, including a recorded zero.

```math
\begin{aligned}
R_k(t)&=\mathbf{1}\{E_k=0 \ \text{or}\ E_k<t\}\\
\mathcal{P}&=\{(i,j)\ \text{matched}:D_i=1,\ T_i<T_j,\ R_i(T_i)R_j(T_i)=1\}\\
C&=\frac{\sum_{\mathcal{P}}w_iw_j\bigl[1(r_i>r_j)+\tfrac12 1(r_i=r_j)\bigr]}
         {\sum_{\mathcal{P}}w_iw_j}.
\end{aligned}
```

A value of 0.60 means the score got 60% of the weighted comparable pairs right, counting a tie as half. The calculation is sensitive to censoring and the mix of ages and survey periods. It gives no absolute risk. Age matching reduces confounding by age, with residual variation within a year. It does not control for existing disease, socioeconomic factors or treatment.

The one-measurement screen uses the applicable examination, fasting, phase or specialized [subsample weight](../lwc/measure.py). The joint analysis uses examination weights. Each weight is divided by its survey mean among participants in the comparison. This defines a study-specific weighted pair distribution. Product weights approximate pair sampling, without joint inclusion probabilities. Do not read these values as national population estimates.

## Uncertainty and decisions

For each pair, subtract C from its credit and multiply the difference by the pair’s share of the total weight. Add that quantity to the influence of **both** people. Sum these influences by primary sampling unit within survey and stratum. Center unit totals within strata, multiplying squared deviations by $m/(m-1)$ for $m$ units. Include frame units with zero contributions where available. For a single unit use its squared total about zero. Degrees of freedom are limited by both the design and the number of units contributing earlier deaths. This is a first-order, design-aware approximation. The effective number of independent observations is much smaller than the number of pairs.

## Allowing for direction and shape

A measurement can be informative even if a very low and a very high reading carry similar risks. We let the score $f$ increase, decrease, flatten out or turn once. The two sides of a turn need not be symmetric. We use the [shape-constrained spline principle](https://pubmed.ncbi.nlm.nih.gov/24975523/) with a loss for survival pairs.

**Fit.** On each training sample, rescale to the interval between the weighted 0.5th and 99.5th percentiles. If those coincide, use the observed range. Use a cubic B-spline with up to seven unique interior knots at evenly spaced probabilities between those endpoints. Hold the function constant outside the interval. Fix the leftmost coefficient at zero since only differences matter.

Write $b$ for the coefficients of the derivative in the quadratic spline basis and $\Delta b$ for their first differences. With $a_{ij}$ equal to pair weights normalized to sum to one, minimize

```math
\sum_{(i,j)\in\mathcal P}a_{ij}\left[1-f(x_i)+f(x_j)\right]^2
+\lambda\lVert\Delta b\rVert^2+10^{-9}\lVert b\rVert^2.
```

For each smoothing setting, allow at most one sign change in $b$ after dropping zeros. Nonnegative B-spline basis functions and their variation-diminishing property then allow at most one turn in $f$. If the unconstrained minimum obeys the signs, keep it. Otherwise solve nonnegative least squares for every permitted sign pattern and keep the minimum. Locate any turn from the derivative, using the midpoint for a flat turning region. A flat tail beyond the fitted interval reflects our decision to stop extrapolating.

**Test on other participants.** Each of five participant folds takes a turn as the test set. On the other four folds, choose $\lambda$ from 0.00001, 0.0003, 0.01, 0.3 and 10 by leaving one of those four out at a time. Minimize weighted squared pair error, then refit on four. Recompute knots and weight normalization in each fit. Test only pairs whose two members belong to the same left-out fold. Omit folds that cannot train, tune or test. Pool the resulting comparisons with the measurement’s development weights. A 95% interval for C uses the logit scale and a Student reference. It conditions on the fitted predictions and ignores some variation from fitting on overlapping samples. **We don’t use this interval to decide significance.**

**Allow for learning the shape.** A score can look good by chance when we can choose which values count as unfavorable. For inference we refit using all development observations, choosing smoothness by five-fold cross-validation. We test whether the mean score difference between the earlier death and the surviving peer is positive. This tests a weighted *margin*. C counts wins and ties regardless of margin. We require evidence from both.

Let $h$ be the pair-weighted mean difference in cubic basis values and $V$ its design covariance, using the two-person influence calculation above. For coefficients $c$, the difference is $c^\top h$ and its estimated variance is $c^\top Vc$. Simultaneously over the estimable space, the squared standardized difference cannot exceed $h^\top V^+h$ by Cauchy–Schwarz. This includes both directions, every allowed turn and every smoothing choice on these knots. We use the [adjusted Wald reference](https://www.stata.com/support/errata/i/stata11/svy_tab2.pdf#page=11) for the **whole space** to judge the selected difference.

```math
F_\text{selected}=\frac{\nu-d+1}{\nu d}
\frac{\max(0,c^\top h)^2}{c^\top Vc},\qquad
p=\Pr\!\left(F_{d,\nu-d+1}\ge F_\text{selected}\right).
```

Here $d$ is the rank of pairwise basis differences and $\nu$ is the survey degrees of freedom, capped at one less than the number of sampling units with earlier deaths. We require positive denominator degrees of freedom, positive variance and an estimated covariance spanning the same rank. This is a large-sample approximation conditional on the measured design and knot locations. It can sacrifice power by allowing more directions than the fitted model can use. Sparse data, informative loss to follow-up or a few influential sampling units can still distort inference.

**Count hypotheses.** At fixed sex relative fat mass is 64 (men) or 76 (women) minus 20 divided by the waist-to-height ratio. Body fat percentage and abdominal proportions have different meanings. Here the tape formula gives us the very same individuals, values up to a change of scale and weights. We checked that identity, fit once on the ratio and expressed the same spline on both axes. The medical assessment still concerns each target. In contrast, the Friedewald estimate of VLDL cholesterol omits fasting triglycerides of 400 mg/dL and above. It has a different target and population. We corrected for both tests and kept the measured triglyceride concentration in preference to its proxy if both reached panel selection.

**Test the collection.** Apply [Benjamini–Hochberg](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) separately to all 168 tests in men and 166 in women. An unestimable test receives P = 1 in the adjustment and is displayed as unavailable. Step 12 requires adjusted P at most 0.05 and C above 0.50 on the left-out pairs. 31 sex-specific tests lacked an estimable P. Dependence among tests and prior use of the data limit formal error-control claims.

The [individual results](eligibility.md) show 79 predictive measurements in men and 76 in women, with 61 in common. See the [fitted curves](../results/mortality.json), [pair calculation](../lwc/rank.py) and [implementation](../lwc/turn.py).

## A check with known answers

We ran the whole single-measurement procedure on artificial samples where we knew the relation between the measurement and mortality. Each sample had 3,200 people in 160 sampling units across two waves. Age, sampling unit and survey wave influenced the readings. Age and a separate sampling-unit effect influenced survival. In the first two scenarios the measurement added no mortality signal. In the others we added a strong effect with the stated shape and independent censoring. Each row tests one measurement at a time, before correction across biomarkers.

| Simulated effect | Detected / simulated | Fraction (95% interval) | Mean C |
|---|---:|---:|---:|
| None · continuous | 0 / 300 | 0.0% (0.0%–1.2%) | 0.498 |
| None · binary | 12 / 300 | 4.0% (2.1%–6.9%) | 0.501 |
| Rising | 40 / 40 | 100.0% (91.2%–100.0%) | 0.673 |
| U shape | 40 / 40 | 100.0% (91.2%–100.0%) | 0.717 |
| Peak | 40 / 40 | 100.0% (91.2%–100.0%) | 0.636 |
| J shape | 40 / 40 | 100.0% (91.2%–100.0%) | 0.763 |
| Decline to a plateau | 40 / 40 | 100.0% (91.2%–100.0%) | 0.647 |

Detection requires C above chance and a shape-adjusted P at most 0.05. The intervals describe simulation uncertainty in that fraction. A detection can occur even if the fit misplaces the bend. These are checks on specific artificial populations. They cannot establish an error rate for real biomarkers. [Design and all outcomes](../results/turn-checks.json) · [Simulation](../lwc/turn_checks.py)

### Which shapes did we recover?

The columns describe the fitted curve in every simulation, including the ones that failed the test. Rising and falling curves can include flat stretches. A dip means the curve turned upward, regardless of how small the upturn was.

| Actual effect | Rising | Falling | Dip | Peak | Flat |
|---|---:|---:|---:|---:|---:|
| None · continuous | 109 | 94 | 44 | 53 | 0 |
| None · binary | 144 | 156 | 0 | 0 | 0 |
| Rising | 34 | 0 | 4 | 2 | 0 |
| U shape | 0 | 0 | 40 | 0 | 0 |
| Peak | 0 | 0 | 0 | 40 | 0 |
| J shape | 0 | 0 | 40 | 0 | 0 |
| Decline to a plateau | 0 | 16 | 24 | 0 | 0 |

In the last row, mortality risk fell and then stayed constant. We detected the association each time, but the curve turned up in 24 of 40 simulations. The fit alone can suggest a turning point even when there is none. We checked each side separately in the real data.

## Medical interpretation

Step 13 compares the full development curve with a [separately documented medical expectation](../evidence/medicine.jsonl). Unclear expectations fail. For a curve without a turn we require the expected adverse direction. If only a healthy range is defensible, a one-sided penalty must be flat through the median on the opposite side.

For a turn, the fitted curve identifies the direction we check on each side. We use the original values to assess how much evidence supports it. Choose the largest lower and upper subsets bounded by one of the seven interior quantiles and contained on their respective sides. Compare the **raw** values within each subset in the direction suggested by the curve. Use two-sided logit intervals with a Bonferroni correction for all 14 possible subsets. A side has support only if its lower limit exceeds 0.50. Sparse or missing comparisons leave the side unresolved.

- If both sides are clear, keep a trough only when both extremes could be adverse. A peak that favors both extremes fails.
- If one side is clear, its direction must stand on its own medically, extend to at least the median on the fitted curve and agree with the difference between the two ends. We flag the other side as uncertain. The [check on uncertain tails](sensitivity.md#uncertain-tails) shows what happens if we drop all such cases.
- If neither is clear, exclude the measurement. We never retry a different shape to rescue it.

This checks the interpretation of a single measurement. [Joint fitting](analysis-plan.md) can change its contribution in the presence of other tests. Neither analysis identifies a treatment effect or a safe clinical target. The team knew results from these populations, so this investigation remains exploratory.

[Decisions and medical sources](eligibility.md#medical-evidence) · [Model development](analysis-plan.md) · [Reproduce the results](reproduce.md)
