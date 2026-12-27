# Keep measurements with short-term repeatability above 50%

**Earlier Step 14 · Rank agreement**

[Current Step 14](step-14.md)

[All 105 decisions](pooled-decisions.md) · [Reproduction](#reproduction) · [Earlier proposal](first-pass.md)

If the same people came back on a different day, how much of the difference in their rankings would persist?

**76 of the 105 Step 13 measurements qualify.** Nine more have repeat readings but fail to establish repeatability above 50% in both periods. Eighteen lack comparable pairs. The two grip measurements clear the earlier period and remain open for the later one. Neither counts toward the 76.

| Requirement | Measurements |
|---|---:|
| [13 · Medical direction](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-26.3/research/retained-13.md) | 105 |
| With comparable retests in at least one period | 87 |
| With comparable retests in both periods | 85 |
| [14 · Short-term repeatability](pooled-decisions.md) | 76 |

Pool everyone and decide once per measurement. Calculate agreement without adjusting for chronological age or sex. A measurement qualifies only if its repeatability exceeds 50% in **both** return periods with statistical support after correction for multiple tests. Missing evidence cannot qualify. No decision changes eligibility in an earlier step. This study is separate from the published screening, equations and paper.

## Why the return date matters

A repeat after two weeks can show how well a result holds up over two weeks. It tells us little about a repeat after 55 days. If most people return quickly, one pooled number can hide how little we know about later visits.

We used the [NHANES III Second Exam](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx) as the reference because it deliberately repeated many different measurements on the same schedule. We found **875** development participants with return dates. We fixed the periods from their dates alone, before comparing decisions under the split. Everybody with a valid pair contributes once.

| Return time | People | What the data cover |
|---|---:|---|
| Days 1–16 | 454 | The median wait by measurement was 11–13 days. |
| Days 17–48 | 421 | The median wait by measurement was 21–23 days. Only seven of the 875 returned on day 42 or later. |

The median of all return times was 16 days. One common boundary keeps the two samples close in size without finding a favorable split for each measurement. A day with more visits contributes more people. We estimate repeatability among the people in each period. We cannot identify repeatability on every individual day.

The duration defining “short term” is a design choice. Here we use the observed 1–48 day range. A 14-day pair contributes to the earlier period. A 55-day pair supplies evidence about a longer wait and cannot fill either period. A study reporting only a range can contribute if the entire range fits one period. We never assign everyone the midpoint. If the question changes to repeatability at 55 days, these NHANES data cannot answer it.

We apply the same calendar to every dataset. We first compute ranks and agreement within the study and period, pooling the sexes. A study with only early returns cannot establish later repeatability. We also keep protocols for a different measurement and retests during an active intervention separate. Where multiple studies match, we average their agreements in proportion to their numbers of people. This gives everyone equal weight and prevents differences in units or typical readings between studies from creating agreement.

## What changes

| Adjustment in the comparison | All return times together | Both periods required |
|---|---:|---:|
| Age and sex in a single fit | 77 | 73 |
| Age alone | 78 | 76 |
| Sex alone | 78 | 76 |
| Neither | 80 | **76** |

This table holds coverage fixed at the 85 NHANES measurements. The correction always includes all 104 quantities. Adding both early grip results to the fourth row would give 82 with return times mixed and 76 with both periods required.

Removing age from the earlier model while keeping its single sex term brings **potassium, resting heart rate and urine albumin-to-creatinine ratio** back. Removing the remaining sex term leaves the same 76. Comparing age alone with no adjustment also leaves those 76 unchanged. With return times mixed, removing age when there is no sex term adds **serum iron and spot urine albumin**. Holding the sex term fixed adds spot urine albumin only.

| Measurement | With age and sex, q | With sex alone, q | Earlier, no adjustment | Later, no adjustment | Proposed q |
|---|---:|---:|---:|---:|---:|
| Resting heart rate | 0.05066 | 0.04995 | 61.8% | 58.6% | 0.02279 |
| Potassium | 0.06246 | 0.02960 | 58.4% | 59.1% | 0.01940 |
| Urine albumin-to-creatinine ratio | 0.05465 | 0.00851 | 60.6% | 62.5% | 0.00594 |

The change in the estimate can be larger than the change in the decision suggests. With all dates together and no sex term, removing age increases repeatability for resting brachial pulse pressure from 70.7% to 80.6%. It qualifies either way.

Dropping the adjustments lets stable differences due to age and sex count toward repeatability. That answers the question about the pooled population. It can overstate how well a measurement distinguishes people of the same age and sex. We held the original development sample and entry conditions fixed. The age range used to assemble that sample has no role in the agreement formula.

### Painful losses

**Four measurements qualify only when we mix return times.** All four point estimates clear 50% in both periods. The uncertainty changes the decisions.

| Measurement | Mixed | Earlier | Later | q for both |
|---|---:|---:|---:|---:|
| Mean corpuscular hemoglobin concentration | 60.0% | 63.0% | 56.7% | 0.0567 |
| Serum iron | 55.2% | 57.8% | 52.0% | 0.4231 |
| Spot urine albumin concentration | 55.5% | 56.1% | 54.8% | 0.1769 |
| Transferrin saturation | 57.7% | 58.5% | 56.7% | 0.0790 |

For serum iron and spot urine albumin, the smaller sample sizes can explain the loss of statistical support. As a diagnostic, we substituted the all-visit estimate into each period while keeping its observed standard error and reapplied the full correction. Those two still missed. Mean corpuscular hemoglobin concentration and transferrin saturation would qualify under that substitution. Their period estimates also matter. None of these comparisons establishes a biological decline with time.

The remaining five have a point estimate at or below 50% in at least one period.

| Measurement | Earlier | Later |
|---|---:|---:|
| Bicarbonate | 36.8% | 36.7% |
| Sodium | 43.9% | 43.4% |
| Calcium | 47.7% | 44.7% |
| Albumin-adjusted serum calcium | 45.7% | 53.0% |
| Chloride | 60.0% | 46.7% |

The difference between the two urine measures is instructive. Spot albumin alone misses. Its ratio to urine creatinine qualifies in both periods. The [first-morning measurement](pooled-decisions.md#no-matched-data-18) lacks a matched repeat. These decisions concern a single reading used for ranking.

**Missing measurements account for more losses than completed tests.** We lack comparable electrocardiograms for QT, corrected QT, PQ, QRS duration and frontal QRS axis. The blood differential cannot supply the absolute neutrophil count, absolute monocyte count or monocyte percentage under the original protocol. The glucose challenge lacks its timing field. The repeat specimens do not give us comparable first-morning urine albumin, urine specific gravity, magnesium, erythrocyte sedimentation rate, transferrin, parathyroid hormone, prothrombin time or international normalized ratio. Calf circumference needs paired values at the right anatomical site. These are gaps in the evidence assembled here.

## How much depends on day 16?

We repeated the complete correction for every integer split in the middle half of return times.

| Last day in the earlier period | 12 | 13 | 14 | 15 | **16** | 17 | 18 | 19 | 20 | 21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Measurements kept | 75 | 74 | 78 | 77 | **76** | 75 | 75 | 76 | 77 | 71 |

**70 qualify at every split.** Eight change at least once. Six of those qualify at day 16 — blood urea nitrogen, potassium, resting heart rate, serum phosphorus, total protein and urine albumin-to-creatinine ratio. The other two are mean corpuscular hemoglobin concentration and transferrin saturation. Both would qualify at day 14. When we also stop follow-up at day 28, the day 14 split gives the original 76.

Moving from day 16 to day 17 changes just **resting heart rate**. Its q increases from 0.0228 to 0.0782. Only transferrin saturation qualifies at exactly one of the ten splits, day 14. We use the common median for the proposal and avoid choosing each measurement’s most favorable split.

No early-versus-late difference survived the correction. Ferritin came closest, falling from 97.4% to 94.4% (q = 0.0627). A separate trend check using the exact days also found no supported slope (smallest q = 0.157). With only 82 people returning after day 28, even a real decline at longer waits might be hard to detect. The two-period rule costs precision even if repeatability is constant.


## Grip strength remains open

We recovered repeat readings for **both hands in 53 adults**. At each visit take the best effort on either hand for grip strength. For combined grip strength, add the best effort on the right to the best effort on the left, following the [NHANES definition](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm). One participant contributes one pair to each analysis.

| Bilateral retests | People | Grip strength | Combined |
|---|---:|---:|---:|
| [Santos and colleagues](https://peerj.com/articles/17576/) · 3–7 days | 32 | 88.9% | 92.3% |
| [Nedović and colleagues](https://doi.org/10.1007/s11332-025-01587-4) · 10–14 days | 21 | 92.3% | 91.6% |
| **Earlier period** | **53** | **90.3%** | **92.0%** |
| 95% confidence interval | | 79.5–95.5% | 83.7–96.2% |
| One-sided p for the earlier period | | 0.0000108 | 0.00000110 |

The [Santos workbook](https://doi.org/10.7717/peerj.17576/supp-3) gives three readings per hand and visit for 32 women who had breast cancer. We reproduced all 128 recorded maxima. The article describes both three efforts and the best three of five. That ambiguity could affect comparability even though we can recover the maxima. [Kozinc's workbook](https://zenodo.org/records/15846498) gives three efforts per hand and visit for 21 healthy young adults. We retained its original units. Both workbooks are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We derived the maxima, sums and paired ranks from the recorded efforts. Neither source supplies exact return dates for each person.

**The missing evidence is a comparable bilateral retest between days 17 and 48.** The closest alternatives answer slightly different questions.

| Source | What we could calculate | Why it stays separate |
|---|---|---|
| [Kosovo](https://data.mendeley.com/datasets/ntsrj6hf87/1) | Dominant hand, 97.3% for 77 people at 7–16 days and 96.2% for 37 at 17–47 days. Four others returned at 93–97 days. | The dominant hand need not be the strongest. The other hand is missing. |
| [Four-week comparison group](https://data.mendeley.com/datasets/dnjvwtvhpp/1) | Both hands, 12 people. Grip 88.3%, combined 86.7%. | The group did neurobic exercises with sham stimulation. The file doesn't establish how each hand's maximum was selected. |
| [Usual activity group](https://doi.org/10.1371/journal.pone.0333171) | Both hands, 24 older women at 12 weeks. Grip 56.6%, combined 47.0%. | The interval exceeds 48 days. Age and height match in all 24 rows in workbook order, but the two sheets lack an explicit linking ID. |
| [Judo athletes](https://doi.org/10.6084/m9.figshare.35077213.v1) | First three efforts of six, 30 participants at one week. Grip 87.1%, combined 90.9%. | The sample includes adolescents. The protocol has seven-second rests between attempts. |

If we count the four-week exercise group as equivalent and rerun the correction, **both grip measures qualify**, with q = 0.0183 and 0.0376. That would bring the total to 78. We keep this choice visible as a sensitivity analysis. The difference from the 12-week results could reflect the participants, protocol or sampling uncertainty as well as elapsed time. A [four-week study with bilateral maxima](https://doi.org/10.1111/cpf.70102) is a promising lead. We could not verify the individual control pairs in its accessible materials.

## Calf circumference

The target is [maximum calf circumference](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/BMX_D.htm). A [one-week study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5652265/) reported intraclass correlations of 0.94–0.99 for measurements on 58 limbs in 29 men. A [second study](https://doi.org/10.1111/jir.70060) reported 0.94 (95% interval 0.89–0.97) for the larger calf in 36 adults. Those summary statistics cannot supply individual midranks and their uncertainty.

We also obtained [paired measurements for 32 people](https://osf.io/dsrfv/) at six weeks. Agreement was 87.7% on the left and 90.6% on the right. The [protocol](https://doi.org/10.1371/journal.pone.0208954) measures a fixed point 5 cm below the tibial tuberosity during treatment. A fixed point can miss the widest part of the calf. We report the calculation separately and leave the maximum-circumference test missing.

## Statistical method

**What survives to testing.** Take the union of the [verified Step 13 names](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-26.3/research/retained-13.md). Each eligible name receives a single decision. There are 104 distinct tests for 105 labels. We follow the [existing equivalence](../../research/results.py) and test waist-to-height ratio once for both that label and relative fat mass. Sex appears in the usual relative fat mass formula. Repeating the calculation on that scale gives 98.9% earlier and 98.7% later. Both estimates still clear 50% (each p < 0.0001). Some other derived measurements also use sex in their definition. We preserve the measurements and put no age or sex term in the proposed test.

**Pairs.** Use the [same collection and assay rules](pairs.py) and development participants as in the earlier study. Use only distinct visits, with both readings present and a valid elapsed time. Each NHANES III participant contributes to at most one of the two periods per measurement. The date field is `MXRRDAYS`, with `MXPRDAYS` as a fallback. The two fields agree for all 1,726 records where both report a valid interval. No fallback was needed for these returns. We use the unweighted returning sample. This sample can differ from adults who never returned. The test uses no mortality outcome, clock or model of age.

**Agreement.** Rank the two visits together within a dataset and return period on one common 0–100 scale. Assign tied values the average rank. Pooling both visits allows a systematic shift between them to reduce agreement. For calculations on the NHANES source fields we retain 12 significant digits, which merges the tiny arithmetic differences between equal results. We checked that all 298 adjacent pairs of values separated by at most four floating-point steps were joined, and no wider gap was joined. We add hand maxima at the precision of the workbooks.

For visit scores $A$ and $B$ use sample variances and sample covariance. Our measure is a [concordance coefficient](https://doi.org/10.2307/2532051) on pooled ranks.

$$
C = \frac{2\operatorname{cov}(A,B)}
{\operatorname{var}(A)+\operatorname{var}(B)+(\bar A-\bar B)^2}
= \frac{S}{S+W}.
$$

Here $S=\operatorname{cov}(A,B)$ and $W=[\operatorname{var}(B-A)+(\bar B-\bar A)^2]/2$. At 50% the stable component and the disagreement component are equal. A negative estimate is left as observed. Agreement can reflect who was tested, real short-term change, practice and measurement error. It cannot identify the contribution of each cause. Agreement of 90% doesn't mean that 90% of people repeated exactly.

**Uncertainty.** Delete one person with both visits and recompute the ranks each time. For $z=\operatorname{atanh}(C)$ use jackknife variance $(n-1)\sum_i(z_{-i}-\bar z_-)^2/n$. Test $C>0.50$ using the upper tail of a Student t distribution with $n-1$ degrees of freedom at $(z-\operatorname{atanh}(0.50))/\operatorname{SE}(z)$. The displayed 95% intervals are two-sided and unadjusted. They need not give the same answer as a one-sided test. Missing, degenerate and undefined tests cannot qualify.

For independent datasets in the same period, use $C=\sum_s(n_s/N)C_s$ with $N=\sum_s n_s$. Hold the observed study shares fixed. For each deletion replace that study's estimate, then transform the pooled result. Sum the study jackknife variances $V_s$ on the transformed scale and use $(\sum_s V_s)^2/\sum_s[V_s^2/(n_s-1)]$ degrees of freedom. This describes the observed mixture of participants. It makes no allowance for sampling new populations or laboratories.

**Decision.** The null is that at least one period has repeatability at or below 50%. Use $p=\max(p_\mathrm{early},p_\mathrm{late})$. If either null is true, both p-values can fall below a given level only when the p-value for that true null does. This [intersection–union test](https://doi.org/10.1186/s12874-024-02335-x) needs no independence assumption between the two tests. Apply Benjamini–Hochberg across all 104 quantities. Enter 1 for an unavailable comparison only to retain its position in the correction and display it as missing. Require $q\leq0.05$ and both estimates above 50%. Each alternative analysis recomputes its own correction. The t approximations assume independent people and may be inaccurate in small samples. The measurements are correlated and the proposed rule is exploratory.

**Timing checks.** The eligibility test asks whether agreement clears the threshold in each period. To ask whether the periods differ, compare the two transformed estimates using their independent standard errors and Welch degrees of freedom. As a second diagnostic, regress the centered jackknife contributions $C+(n-1)(\bar C_{-}-C_{-i})$ on exact days, using HC3 standard errors and a two-sided t test with $n-2$ degrees of freedom. This is a linear approximation. It may miss a curved trend and can produce values above one. We use neither this regression nor its projections for selection. People returned on different, nonrandom schedules. A timing association could reflect differences between those people.

**Other checks.** Running the same two-period test in the original units gives 70 qualifying names. Mean corpuscular hemoglobin concentration and spot urine albumin would enter. The AST-to-platelet ratio, C-reactive protein, fasting insulin, gamma-glutamyl transferase, HOMA-IR, urine albumin-to-creatinine ratio, visceral adiposity index and vitamin B12 would leave. Large values have more influence in the original units. The earlier age comparisons use the [previous spline](first_pass.py) on the same pooled visit ranks, with a single sex term where indicated.

## Reproduction

With the project dependencies installed, replay the [aggregate results](pooled.jsonl) from the repository root.

~~~sh
python -m studies.variation.keep
python -m pytest -q tests/test_pooled.py tests/test_first_pass.py tests/test_variation.py
~~~

The reader `output/variation/keep.html` opens offline. It shows the split, each decision, both estimates, the confidence intervals and the alternative analyses. `pooled.csv` contains all 105 rows. Estimates and probabilities are fractions. The NHANES day fields give observed return times. The grip bounds come from reported study ranges. `grip-studies.csv` includes the separate protocol checks. `proposed-14.zip` contains the reader, aggregate tables and notes.

To rebuild from the original public files, use one numerical thread and the [existing source setup](README.md#rebuild-from-the-source-files). The [CDC register](files.py) and [external workbook register](grip.py) verify files by SHA-256. The rebuild writes the aggregate snapshot and [decision table](pooled-decisions.md). An independent check reads the date fields at their original file positions and recomputes the p-values by reranking the full sample after every deletion. The optional last command extracts the 53 bilateral pairs locally. No participant-level files belong in the archive or repository.

~~~sh
python -m studies.variation.files .artifacts/variation --download
python -m studies.variation.grip .artifacts/retests --download
python -m studies.variation.keep --rebuild .artifacts/variation .artifacts/retests
python -m studies.variation.check_pooled .artifacts/variation .artifacts/retests
python -m studies.variation.grip .artifacts/retests --export output/variation/grip-pairs.csv
~~~
