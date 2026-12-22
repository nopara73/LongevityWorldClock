# Technical appendix · Screening decisions

[Return to the 20 steps](../README.md#steps-to-reproduce) · [Run the study](reproduce.md)

## Reproduce the starting point

1. Check out a release. The [inventory](../evidence/inventory.jsonl) uses workbook row numbers through 8906 and assigns new IDs above that range. The [source index](../evidence/sources.jsonl) resolves `source` and `extra` to 2,619 source references. The 9,691 individual names include later names traced back to their screening decisions. Another 42 rows describe catalogues and their common exclusions or exceptions. The [comparison](../provenance/README.md#comparing-catalogues) explains the difference.
2. Follow the mapping from `raw` to `entry` and `metric` in [quantification](../evidence/quantification.jsonl). One source entry can generate several measurements. An alias can lead to the same metric as another entry. A `backfill` link points to an existing proposal or to the measurements a recommendation concerns. A link never earns a second pass.
3. Run `python -m lwc.catalogue` in a working copy or use the [isolated replay](reproduce.md). The script checks keys, foreign references and coverage, then recomputes every set through dedicated reviews. It does not need a login, a language model or the live spreadsheet.

The first 8,900 records were extracted from a workbook snapshot last modified on 19 December 2026 UTC. The exported XLSX had SHA-256 `a0f127f38c8da55e8b3f3ac232cedd8852355e48106f05f5a722c46150a86105`. A fresh Google export can have different container metadata. The [study lock](../results/lock.json) covers the normalized files that actually enter the study.

## What is reproducible

The archive preserves candidate generation as data. The original search was iterative, with human and AI suggestions, public survey dictionaries, recommendations, commercial tests and follow-up additions. It had no registered search string. Replaying those judgments cannot prove completeness. Sources have their own terms of use. The MIT license applies to the project code.

To extend the inventory, add stable IDs and source references, resolve the new entries at every applicable step and run `python -m lwc.backfill --write` before a fresh reproduction. Check the [inventory notes](../provenance/README.md) for later names and full candidate additions. Keep the old release intact.

The [decision ledger](../evidence/decisions.jsonl) records one choice for every measurement that reached each of Steps 3–8, ending with its first failure. The [reasons](../evidence/rationales.jsonl), access routes and earlier workpapers resolve those choices. An absent decision stops reproduction. An old match for a measurement excluded earlier in this sequence cannot advance it. [Compare editions](screen-history.md).

| Step | Kept | Removed at this step |
|---|---:|---:|
| 1. Inventory · individual entries | 9,691 | — |
| 2. Objective, distinct numerical measurements | 6,971 | See splits and mergers below |
| 3. Age-free calculation | 6,873 | 98 |
| 4. State or capacity | 6,718 | 155 |
| 5. Can change in adults | 6,304 | 414 |
| 6. Practical access | 471 | 5,833 |
| 7. Guideline or recommendation match | 404 | 67 |
| 8. Dedicated review or meta-analysis | 280 | 124 |

## Measurement identity

The [quantitative list](../evidence/quantification.jsonl) now has 7,785 entries from 7,724 inventory rows. Of these entries, 688 are aliases and 101 require personal ratings. A [further review](../evidence/adjudication.jsonl) removed 12 instruments that depend on judgment, including ratings inside composite scores, and 13 measures of procedure timing or data quality.

The [recovered audit](../provenance/README.md) preserves the original 1,307 omissions. We restored one of them, the sum of both hand maxima, and added 121 distinct candidates in the [inventory review](inventory.md). Another 9 later candidates received their own decisions. The remaining 1,306 original entries have no quantitative mapping. The 661 later names with links to existing decisions are separate from those omissions.

Measurements calculated from the same observations that must always agree after unit conversion share one identity. Separate blood pressure readings and their average need not agree. They can enter the inventory separately. A later [joint modelling step](model.md) removes redundant representations. Self-rating one's health and timing a standardized test have different evidential status even if both yield numbers. A numerical recall of an event or duration can still be inaccurate.

## No birthday

The [original age exclusions](../evidence/age_exclusions.jsonl) and new decisions remove equations, norms and test targets that require age. Raw measurements and independently specified age-free alternatives remain eligible. Sex is used to define separate models. Measured height is allowed as an ingredient.

## State or behavior

We removed reports of actions, intake and adherence, and readings of the external environment. A measure taken from the person, such as serum cotinine, can remain even if it reveals a past exposure. The [earlier list](../evidence/behavior_exclusions.jsonl) includes exclusions we overturned. The [review](behavior-review.md) gives the decisions and subsequent results. The [history](../provenance/behavior-history.json) pins the previous membership by measurement.

Timing an assigned course at usual pace assesses everyday function. We kept it separate from maximal performance and from the speed a person happens to choose on an ordinary trip. Wrist-estimated sleep timing consistency records an observed state. A bedtime plan records intended behavior.

The judgments in these filters are historical research inputs with the listed corrections. The release does not claim a new systematic review or independent double coding.

## Can the result change?

Use [previously documented judgments](../evidence/actionability.jsonl) and the expanded decision ledger to exclude traits that are practically fixed in adults. Height can enter a modifiable ratio. This is a feasibility judgment about changing the reading. Changing the reading need not change survival.

## Follow the number back to the person

Start with the number the formula would ask for. Could someone obtain it at home, in a common gym or at the effort of routine outpatient care or bloodwork? A value that can be calculated from available readings qualifies. Booking the visit, buying a similar device or receiving a related result is insufficient.

For each of the 6,304 entries that reached this step we recorded a [route](../evidence/routes.jsonl) or an exclusion. **471** passed. The [older decisions](../evidence/access.jsonl) cover a different set because the [previous screen](access-changes.md) checked for recognition first.

| Measurement | Decision and reason |
|---|---|
| Mean gum attachment loss | Exclude. The [survey protocol](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/OHXPER_H.htm) uses site-level readings and a defined set of teeth. A routine dental exam does not reliably return the required mean or the raw chart to calculate it. A tooth count is still eligible. |
| Sleep regularity index | Exclude. It needs matched sleep and wake states exactly 24 hours apart under a specific sampling rule. Nightly sleep duration or a proprietary regularity score cannot recreate the index. |
| Visual acuity | An initial chart reading qualifies. A result after the [survey’s conditional refraction procedure](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/VIX_E.htm) needs the exact procedure and fails. |
| Spirometry | A [personal spirometer](https://spirometry.com/en/products/spirobank-smart/) can report specific baseline volumes and flows. A peak-flow meter alone cannot produce them. Individual research trials and specialist procedures require separate review. |
| Grip and leg press | A dynamometer or common gym machine can give the specified reading. The two-hand grip sum needs a maximum on each hand. Leg press lacked suitable linked records later. |
| C-peptide, anti-Müllerian hormone and 24-hour urine volume | A routine lab menu or a graduated container can give the result. Survey coverage and direction are separate questions. |
| Cystatin C | Included by explicit design. An age-adjusted kidney filtration estimate cannot stand in for the concentration. |
| Blood cadmium | We counted the [standalone whole-blood order](https://caladx.com/tests/cadmium-blood) and the [metals panel](https://requestatest.com/heavy-metal-blood-test). Both have a route through a standard outpatient draw. This is a separate order with an additional cost. |
| Direct VO₂max, DXA compartments and high-sensitivity cardiac troponin T | Excluded by the project’s access standard. We screened field, tape and other laboratory alternatives individually. |

This is a judgment about obtaining a reading. Availability and cost vary by country. A common device may disagree with the survey instrument. We have no validation of the clock across home devices.

## Recognition

The [85 sources](../evidence/documents.jsonl) include formal guidelines, recommendations and selected public longevity protocols. They do not have equal authority. The [matching record](../evidence/recognition.jsonl) links each documented match to a construct, including historical matches for measures that now exit before this step. The decision ledger selects the applicable matches. We retained documented precedents and investigated new cases. Some cited material was inaccessible during the recheck. A proxy can qualify even if the document gives only the target construct. This is a relevance filter. It does not imply endorsement of the proxy or agreement on an optimal value.

## Does a review focus on the metric?

Keep measurements with an identified dedicated systematic review, meta-analysis or a dedicated pooled analysis within a larger review. A paper can examine multiple methods for measuring one construct if it evaluates the variant under consideration. A trial review using the value as an incidental readout is insufficient. The [review ledger](../evidence/reviews.jsonl) records citations and exclusions. We reused existing appraisals and checked additional measurements that passed recognition. It establishes precedent for studying the measurement, without requiring mortality as the outcome.

## Require both kinds of data

Of 280 measurements, 186 had quantitative observations in the study files. **177** had a usable age profile and mortality linkage for at least one sex. The two requirements can be met in different sources. [See the studies and the decisions for each](cohorts.md).

1. [Fetch and verify](../lwc/files.py) all inputs in the [source manifest](../evidence/files.json). Check byte counts and SHA-256 before parsing. Original files contain public-use individual records. Do not commit those files.
2. Read the [fixed-width files and XPT tables](../lwc/source.py), [earlier tapes](../lwc/second.py), [Stata files and spreadsheets](../lwc/cohorts.py). Within each survey match on participant number or use outcomes on the same examination row. Assert unique keys and matching denominators, check age and sex across historical examination files and use the separate early-survey layout in [legacy.py](../lwc/legacy.py). Preserve the survey identifier in every key.
3. [Derive measurements](../lwc/measure.py), remove missing-value codes and invalid attempts, and pair each observation with a positive survey weight. The [coverage file](../results/coverage.json) contains checks for each survey. [Wrist data](../lwc/sleep.py) use separate quality flags.
4. [Split by participant](../lwc/splits.py) before fitting age profiles. Reserve the 2015–18 surveys in full. For earlier surveys use the first 64 bits of SHA-256 on `lwc:boundary1:<wave>-<ID>`. A remainder below 3 modulo 10 assigns the person to the internal holdout. Keep all records from one person together. A separate salt defines development folds.

The main sources are [NHANES III](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/default.aspx) and [continuous NHANES](https://www.cdc.gov/nchs/nhanes/index.html) through 2018. Use the [2019 public mortality release](https://www.cdc.gov/nchs/data/datalinkage/public-use-linked-mortality-files-data-dictionary.pdf), eligible records and follow-up in months from examination. [NCHS](https://www.cdc.gov/nchs/data/datalinkage/public-use-linked-mortality-file-description.pdf) protects confidentiality by substituting some follow-up times. Vital status is unchanged. The outcome here is death from any cause.

The [first US follow-up](https://wwwn.cdc.gov/nchs/nhanes/nhefs/) uses the 1992 vital file and its own examination and ascertainment dates. [NHANES II](https://ftp.cdc.gov/pub/health_statistics/nchs/datasets/NH2MS/) supplies follow-up through 1992, starting at age 30. We also linked the two [CRELES cohorts](https://doi.org/10.7910/DVN/7AUOAO) to their register and used individual all-cause follow-up in [Nomura](https://doi.org/10.1371/journal.pone.0292287) and [Hidaka](https://doi.org/10.1371/journal.pone.0265637). All six contributed to the joint model. The 2021–23 US sample adds hormone measurements and [automated arm-cuff readings](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/BPXO_L.htm) for the age curves. The two measurements use their respective survey weights. That wave has no linked mortality in this analysis. The [first Costa Rican cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC4912461/), the [retirement cohort](https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Methods_RC_w2.pdf#page=8) and [Nomura](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0292287) supply automated cuff measurements with follow-up. Their readings also contribute to the broader blood pressure variables. Comparing these results does not isolate the effect of the device. The [search ledger](../evidence/linkage.jsonl), [external age bands](../evidence/external.json) and [availability table](../results/availability.json) distinguish lack of support in this release from proof that a measurement is unavailable.

## Inspect age profiles

Fit [weighted median curves](../lwc/age.py) by sex using development observations. Normalize the weights for each test within sample and sex to mean one so national population totals do not overwhelm smaller studies. A natural cubic spline uses evenly spaced ages and approximately one interval per 12 years, with at least three intervals. Adjust for survey intercepts and predict at the observed weight mix. Selected positive skewed measurements use a logarithm. Transform the fitted median back to the original units.

Trim endpoints with fewer than four observations at that age. Require at least 12 years of span, an early profile starting before 30 and data through at least 45, unless a separate young reference is recorded. These are pragmatic support checks. No common peak age is imposed.

Inspect the [curves and five-year summaries](../results/profiles.json) for a sustained rise or fall after any development or plateau. For earlier cohorts compare the same waves with and without people not known to survive 15 years after the exam. This survivor comparison can itself induce selection. It cannot prove why a curve turns. An unresolved substantial reversal, a flat or floor-limited median or no consistent trend fails.

The [visual ledger](../evidence/phases.jsonl) uses `+` for rising and `-` for falling. A range after a colon selects the reviewed extremum window. The default is the first ten observed years. An asterisk specifies a confirmed upper measurement age. Codes `r`, `n`, `f` and `x` mean reversal, inconsistent trend, flat and unavailable. [Phase resolution](../lwc/phases.py) finds the fitted extremum, records the containing five-year bracket and uses its start as the first eligible measurement age. An early boundary extremum may predate observation. These descriptive ages are uncertain and do not establish individual trajectories.

## Sensitivity of the new profiles

Extra surveys shifted some five-year brackets. These are descriptive references. An apparent shift of a decade in the fitted low point of QT can leave the decision unchanged.

| Measurement | Sex | Former bracket | New bracket | Outcome |
|---|---|---:|---:|---|
| QT interval | Men | 25–29 | 35–39 | Uncertain direction |
| Brachial systolic blood pressure 2 (in millimeters of mercury) | Women | 25–29 | 20–24 | Pass |
| QT interval | Women | 35–39 | 25–29 | Uncertain direction |

For the second systolic reading in women, eligibility widened from 23,648 participants and 4,794 deaths in [v2026-12-22.6](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-22.6) to 25,565 participants and 4,831 deaths. C went from 0.54167 to 0.54162. We use the visit average in the equation.

We also checked unusual readings in two ECG fields and two calculated measures. The main profiles used the recorded values after protocol checks. In a separate sensitivity analysis we removed observations below the 0.1st or above the 99.9th percentile in each development sex stratum. We used unweighted percentiles for this exclusion and refitted the weighted median at each age. The table reports the largest absolute change over the ages covered by both fits.

| Measurement | Sex | Removed / measured | Largest shift in fitted median |
|---|---|---:|---:|
| P axis | Men | 16 / 7,451 | 0.327 degrees |
| PQ interval | Men | 16 / 7,471 | 0.0637 ms |
| Anion Gap | Men | 33 / 16,947 | 0.00125 mEq/L |
| HOMA1-β beta-cell function estimate | Men | 16 / 7,521 | 0.478 % of reference beta-cell function |
| P axis | Women | 18 / 8,373 | 5.34e-04 degrees |
| PQ interval | Women | 17 / 8,418 | 0.697 ms |
| Anion Gap | Women | 38 / 18,529 | 0.0222 mEq/L |
| HOMA1-β beta-cell function estimate | Women | 18 / 8,382 | 0.155 % of reference beta-cell function |

This is a check on the influence of extreme records. It cannot verify the accuracy of an individual measurement. [Calculation](../lwc/supplement.py) · [Results](../results/supplement.json)

## Check direction separately

Compare the observed direction with [prior judgments](../evidence/directions.jsonl) and [recorded updates](../evidence/direction_updates.jsonl). A higher-is-favorable measurement should fall after its peak, a lower-is-favorable one should rise after its trough. Uncertain and incompatible cases fail. The sexes never have to agree. The [decision table](../results/phases.json) records level, bracket and any end of eligibility at measurement. An end of record coverage never truncates follow-up.

## Compare mortality within peer groups

Compare two participants from the **same sex, survey wave and completed year of baseline age**. The pair is informative if one dies before the other dies or is last known alive. If both follow-up times are equal or the shorter follow-up ends with censoring, skip that pair. Keep the full observed follow-up even if the person later passes a reversal age.

[See all 120 individual tests and the disposition of all 280 candidates](eligibility.md)

## What is estimated

For participant $i$ let $T_i$ be months from examination, $D_i$ indicate death and $r_i$ be the risk-oriented measurement. For a marker that usually declines with age, use its negative. For a marker that usually rises, use its original value. The [phase ledger](../results/phases.json) fixes the direction and baseline age window.

```math
\begin{aligned}
\mathcal{P}&=\{(i,j):D_i=1,\ T_i<T_j,\ \text{matched at entry}\}\\
C&=\frac{\sum_{\mathcal{P}}w_iw_j\bigl[1(r_i>r_j)+\tfrac12 1(r_i=r_j)\bigr]}
         {\sum_{\mathcal{P}}w_iw_j}.
\end{aligned}
```

A value of 0.60 means the score got 60% of the weighted comparable pairs right, counting a tie as half. The calculation is sensitive to censoring and the mix of ages and survey periods. It gives no absolute risk. Age matching reduces confounding by age, with residual variation within a year. It does not control for existing disease, socioeconomic factors or treatment.

The one-measurement screen uses the applicable examination, fasting, phase or specialized [subsample weight](../lwc/measure.py). The joint analysis uses examination weights. Each weight is divided by its survey mean among participants in the comparison. This defines a study-specific weighted pair distribution. Product weights approximate pair sampling, without joint inclusion probabilities. Do not read these values as national population estimates.

## Uncertainty and decisions

Each pair's weighted credit minus the weighted mean credit, divided by total pair weight, contributes to **both** people. Sum these influences by primary sampling unit within survey and stratum. Center unit totals within strata, multiplying squared deviations by $m/(m-1)$ for $m$ units. Include frame units with zero contributions where available. For a single unit use its squared total about zero. Degrees of freedom are limited by both the design and the number of units contributing earlier deaths. This is a first-order, design-aware approximation. The effective number of independent observations is much smaller than the number of pairs.

Calculate pointwise 95% intervals and two-sided tests against 0.50 on the logit scale using a Student reference. Use [Benjamini–Hochberg](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) separately for 56 tests in men and 64 in women. A test with no usable standard error receives $p=1$ for adjustment. A marker passes when adjusted $p\leq 0.05$ **and** $C>0.50$ in its specified direction. There is no 0.60 threshold and no post hoc sign flip. Correlated hypotheses, previous exploration and subjective screening limit formal error-control claims.

The [results](../results/screening.json) include 46 passes in men and 56 in women, with 44 in common. [Analysis code](../lwc/screen.py) · [Pair calculation](../lwc/rank.py)

## Could this screen miss a curved association?

Yes. In a separate [post-lock check](../lwc/supplement.py) we fitted one curve at a time on the development participants for **all 120** sex-specific tests. The same age windows, input weights and survey designs apply. We fixed the isolated-curve penalty at 0.01 and curvature multiplier at 1. We scored each curve and the directional rank in the internal holdout using the same measured participants. We adjusted tests of curved concordance and paired improvement as separate families within sex.

Of the [18 exclusions across both sexes](../results/supplement.json), 4 had above-chance curved rankings in the internal test after adjustment. The second comparison asks whether learning a curve improved on the prespecified ranking.

| Sex | Excluded measurement | Original C | Curve C | Adjusted p vs chance | Adjusted p vs original |
|---|---|---:|---:|---:|---:|
| Men | Prostate-specific antigen | 0.471 | 0.567 | 0.03834 | 0.97972 |
| Men | Blood mercury | 0.424 | 0.576 | 0.00467 | 0.10430 |
| Men | Triglyceride–glucose index (TyG) | 0.550 | 0.590 | 0.03224 | 0.97972 |
| Women | Combined handgrip strength | 0.639 | 0.609 | 0.02854 | 0.83276 |

The largest difference was for blood mercury in men. Simply reversing the expected direction gave almost the same result as fitting a curve. None of the improvements cleared the correction for multiple tests. We kept the original screening decisions.
