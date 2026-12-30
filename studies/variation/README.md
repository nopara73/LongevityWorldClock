# How well does your first reading predict your next one?

> **Published clock · v2026-12-29.1**. This page documents the fitted clocks. The [current screening](../../research/selection/README.md) retains [75 biomarkers at Step 13](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/kept) and [53 at Step 14](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept).

**[Step 14 · Eliminate unreliable measurements](step-14.md)**

We test whether a measurement carries reproducible information about the individual. For each person we predict the same follow-up result twice, once with their first reading and once with the population median. We pool both sexes and test whether the first reading reduces mean absolute error, correcting for multiple tests.

**86 of 111 qualify.** Every [required reading](decisions-14.md#required-readings) must also pass. For 2 biomarkers the improvement was uncertain, for 2 the median did better and for 21 we lacked comparable pairs.

[All 111 decisions](decisions-14.md) · [Retained IDs](retained-14.json) · [Grip strength](step-14.md#grip-strength) · [Breakdown of exclusions](step-14.md#breakdown-of-exclusions) · [Timing check](step-14.md#does-the-interval-matter)

We applied these results to the [Step 13 lists](../../research/decisions.md). Only biomarkers that passed this test along with every input were eligible for [panel selection](../../docs/model.md).

## Reproduce Step 14

With Python 3.12 and the [test requirements](../../requirements/test.txt) installed, run these commands from the repository root. The [frozen evidence](step14.jsonl) contains aggregate statistics. Replay needs no participant records or network connection.

~~~sh
python -m studies.variation.step14
python -m pytest -q tests/test_step14.py
~~~

Open `output/variation/step-14.html` offline. Select a biomarker for both errors, its reference population, the paired test and the separate interval checks. The timing view keeps the pooled decision visible.

| File under `output/variation` | Contents |
|---|---|
| `step-14.csv` | All results, first-visit medians, errors, test statistics and sensitivity analyses |
| `step-14-inputs.csv` | Additional input-only checks. The main file lists required and failed input IDs for each combination. |
| `step-14-grip.csv` | Study-specific medians, interquartile ranges and errors before pooling |
| `retained-14.json` | Retained measurement IDs and the Step 13 input digest |
| `step-14.zip` | Offline reader, tables, method and retained IDs |

The reduction and probabilities are fractions. The mean margin and its sample standard deviation use the error units. The grip reference and scale vary by study, so their raw values appear in the grip table. The interval fields use elapsed days. For grip they are bounds from the study protocols. Missing tests have blank probabilities. The `other_reference` check changes only the NHANES median and leaves the grip tests in the correction.

Negative input IDs refer to [raw inventory entries](../../docs/inventory.md) whose specific protocol has no separate biomarker ID. For timed clearance, −10069 is the creatinine concentration in the complete timed specimen and −10071 is the collection duration. The former cannot borrow the spot urine result. The latter is a recorded interval used in the formula, never a separate mortality predictor.

### Update a screening release

Use `python -m studies.variation.step14 --update` when a new screening release leaves the repeat measurements unchanged. This refreshes the source link, checksums and reports. The [test records](repeat-inputs.json) identify the readings, ingredients, protocols and calculations that produced the snapshot.

If a reading or its source changed, provide the original files.

~~~sh
python -m studies.variation.step14 --update .artifacts/variation .artifacts/retests
~~~

The updater compares the paired observations and retests affected measurements. It corrects the complete candidate and input families again when their membership or tests change. A biomarker moving between the men's and women's lists can leave the pooled test unchanged. The [clock update](../../docs/reproduce.md#rerun-a-changed-step) checks those lists separately.

### Rebuild the prediction test

Reserve `--rebuild` for an independent reproduction from the originals.

Use the [source setup](#rebuild-from-the-source-files) for NHANES III. The two workbook downloads use the [same verified register](grip.py) as the original grip search. The rebuild replaces the Step 14 snapshot, methods, decisions and retained IDs only. Run the independent check against the original readings.

~~~sh
python -m studies.variation.files .artifacts/variation --download
python -m studies.variation.grip .artifacts/retests --matching --download
python -m studies.variation.step14 --rebuild .artifacts/variation .artifacts/retests
python -m studies.variation.check_step14 .artifacts/variation .artifacts/retests
~~~

The [independent calculation](check_step14.py) reads dates directly from fixed-width records. It uses a separate participant join, an independent extraction of hand maxima, direct error sums, the signed paired differences and a separate implementation of Benjamini–Hochberg. With the full prepared development tables, add `--cache` to cross-check the available first-visit columns. The check shares the survey field definitions with the main calculation.

## Earlier approaches

The [pooled rank comparison](keep.md) and the [first pass](first-pass.md) used the [Step 13 list from screening-v2026-12-26.3](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-26.3/research/retained-13.md). The counts below refer to that list. For a rebuild from participant records, use the [matching checkout](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-27.5/studies/variation).

### First pass and original six estimates

We compared short-term disagreement with stable differences between people. This was possible for 155 of the 185 sex-specific measurements in that analysis. Only men's bicarbonate met its proposed exclusion rule.

[First-pass decisions](first-pass-decisions.md) · [Repeatability method](protocol.md) · [All six estimates](table.md) · [How to reproduce the study](#reproduction)

## Why use repeat examinations?

We first asked how far a single result could move for three reasons. For each, we estimated the movement in a person's percentile among peers and the apparent difference in mortality hazard. We could calculate 711 of 1,110 entries. Only 46 of the 185 rows had all six estimates. Even complete rows can rely on small studies or different instruments.

| Source of movement | Rank estimates, men | Rank estimates, women | Hazard estimates, men | Hazard estimates, women |
|---|---:|---:|---:|---:|
| A favorable short-term change | 46 | 50 | 46 | 49 |
| Within-person biological variation | 52 | 54 | 51 | 50 |
| Instrument, assay or reading error | 78 | 81 | 77 | 77 |
| Actual change at a second examination | 77 | 78 | 77 | 78 |

The last row uses observations from two visits. The same participants can contribute to the reference distributions. These numbers count rows with estimates. Men had 91 eligible measurements and women had 94.

Three problems made the six estimates hard to use for exclusion.

- **The biggest tested shift depends on what someone tried.** A [waist measurement study](https://pubmed.ncbi.nlm.nih.gov/18283863/) reported a range of changes with voluntary abdominal contraction. We tested each endpoint in men with a Body Shape Index result and kept the original reading if the change was unfavorable. The average rank movement was 12.36 percentile points at 2 cm and 37.82 points at 8.1 cm. The average between actual exams was 9.79. A person's best option for fitted survival can differ from the one that moves their rank furthest.
- **A technical estimate can exceed the entire observed change.** This happened in 10 rows, including several red-cell indices. The instruments, protocols and populations differ. For a derived measurement, unknown error correlations add another problem. For men's AST-to-ALT ratio, varying the correlation between the biological fluctuations in the two enzymes changed the projected rank movement from 1.96 to 28.63 points. We observed 14.35 points between exams.
- **An apparent reward depends on the model.** For men's sodium, the model of months lived and the separate hazard model preferred opposite visits in 40.97% of all comparisons. The figure was 1.81% in women. A favorable result in either model cannot establish a benefit from changing the measurement.

That leaves a narrower question that the second exams can answer directly. How much does the same person's reading move compared with the spread between people? The proposed [repeatability test](protocol.md) never adds or weights the six estimates. A biomarker can be repeatable under a standard protocol and sensitive to a deliberate departure from it.

## Reading the six estimates

Each row of the [table](table.md) follows one sex and one measurement through the [Step 12 survival analysis](../../research/methods.md). Use that row's selected follow-up, development records, age curve and single-turn curve for time lived. Check the counts, deaths, residual knots and fitted coefficients before estimating changes. A shared calculation uses the same inputs throughout. In particular, relative fat mass uses the waist-to-height ratio scale.

**Percentile movement.** Subtract the fitted value for age and use the empirical midrank of each deviation within sex. Report the mean absolute difference in percentile points. For a modeled change, remove the person's own original result from the reference distribution. For repeat visits, use the common fitted reference at the first-exam age. Restrict that comparison to the fitted age range. This restriction removed no pairs in this snapshot.

A second calculation linearly interpolates between observed midranks within each completed year of age. It holds the outer midranks constant beyond the observed range and omits ages with fewer than two distinct results. Rounded measurements, narrow support and extreme tails can make the two approaches disagree. For men's urine albumin-to-creatinine ratio, the observed change was 5.50 points on residual ranks and 19.19 on ranks within year. The corresponding values in women were 8.73 and 20.81.

The [earlier proposal](first-pass.md) has its own reference group. It ranks both visits together among those who returned and then allows for age. This avoids dependence on the survival analysis, the chosen duration and the distribution in other cohorts. A rank movement in that analysis need not equal the repeat column in the six-estimate table.

**Apparent mortality hazard.** The published screen measures months lived. For a comparison on a hazard scale we fit a separate Cox model with the same age and measurement terms, a separate baseline hazard per wave, Breslow ties and censoring at the selected month. For both models hold age fixed and limit the measurement curve to the range of observed deviations. The CSV reports the proportion that required clipping. The procedure reuses the selection sample and follow-up. It cannot measure a causal effect, provide an individual risk forecast or validate an intervention.

For two unordered results with fitted log hazard difference $d$, report the gap as a percentage of the larger hazard, $100(1-e^{-|d|})$. For a deliberate choice, let $d$ mean the chosen result minus the original. Report the signed percentage reduction $100(1-e^d)$. Average individual percentages, counting a choice to keep the original as zero. A negative number means the choice improved fitted time lived and worsened fitted hazard on average.

We withheld hazard estimates where deaths did not exceed the number of fitted slopes. This practical safeguard affected prothrombin time in both sexes and urine specific gravity, transferrin and the international normalized ratio in women. It does not guarantee precision in the other rows. The small transferrin sample has only eight women. A projected shift can cross almost no observed ranks in such a sample.

### Short-term challenges

The [scenario register](challenges.py) gives the magnitude, study and calculation for each reported contrast. Test the original reading and each separate change. For each person keep the result with the greatest improvement in fitted months lived, keeping the original in a tie. Do not stack scenarios. Apply a change to the underlying ingredient of a derived quantity and use the same person's other readings. The file of scenarios also gives movement when everyone is exposed, irrespective of the direction.

The available contrasts include changes in position, timing, preparation and test technique. Some depart from protocol. Many are group averages transferred to a different population, sometimes without a time control. They describe a finite set of possibilities. They do not estimate a participant's maximum ability to manipulate a result. A zero can mean that the tested direction helped nobody. A missing entry means that we lacked a usable contrast.

### Biological variation and technical error

The [input register](evidence.py) gives the sources, populations, units and values used. The main laboratory sources are the NCHS reports on [chemistry](https://www.cdc.gov/nchs/data/nhsr/nhsr021.pdf) and [blood counts](https://www.cdc.gov/nchs/data/nhsr/nhsr054.pdf). Where available we used sex-specific estimates. Many technical estimates are shared across sexes. Some refer only to a reader, control material or instrument. Others come from comparable methods. A pooled or historical proxy may transfer poorly.

Use a reported standard deviation (SD) or coefficient of variation (CV) for one reading at a time. When several control levels or lots are available use their median CV and examine the extremes. Errors from two independent readings with SD $s$ differ with SD $\sqrt{2}s$. For a CV expressed as a fraction $v$, use log SD $\sqrt{\log(1+v^2)}$. Hold the observed result fixed as the arithmetic or geometric midpoint of two modeled readings. This symmetry is an approximation. An observed value can itself contain error.

Integrate over the absolute normal difference using 64 equal-probability midpoint intervals. Doubling the number from 32 changed the primary estimates by at most 0.052 percentile points and 0.020 percentage points of apparent hazard. These discrepancies reflect numerical integration alone.

For smooth derived measurements, [propagate component errors](components.py) by first-order derivatives. An asterisk identifies the zero-correlation scenario. It supplied 12 biological and 45 technical rank estimates. If the absolute contributions to the SD are $a_i$, the uncorrelated estimate is $\sqrt{\sum_i a_i^2}$. The smallest and largest SDs compatible with unknown correlations are $\max(0,2\max_i a_i-\sum_i a_i)$ and $\sum_i a_i$. The reader also shows the two endpoint scenarios. Those SD limits are neither confidence intervals nor bounds on every possible hazard or rank contrast. We left discrete scores without a suitable joint error model unfilled.

### Observed comparisons

The [NHANES III Second Exam](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx) supplies the same-protocol comparisons. We reconstructed the readings using the [paired data fields](pairs.py), kept the initial development split and followed the [Second Exam guidance](https://wwwn.cdc.gov/nchs/data/nhanes3/3a/LABSE-acc.pdf#page=11). The number of people with both readings ranged from 98 to 452. Collection timing, short-term biological change and technical error all contribute. The “choice of two” calculation uses the second result only when it improves fitted months lived.

We kept two other comparisons separate. [Grip trials](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm) compare the first valid attempt on each hand with the best valid attempts during one visit. For grip strength, the average change was 10.79 points in 3,020 men and 10.65 points in 3,067 women. [Urine collection](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ALB_CR_F.htm) compares spot and first-morning samples. The change in protocol prevents either comparison from establishing short-term repeatability under the proposed rule.

## Reproduction

For the reader and tables, no individual records or network access are needed after installing the project's [test requirements](../../requirements/test.txt). Use Python 3.12 in the repository root.

~~~sh
python -m studies.variation.keep
python -m studies.variation.report
python -m pytest -q tests/test_variation.py tests/test_first_pass.py tests/test_pooled.py
~~~

Open **output/variation/keep.html** for the earlier rank test. The menu compares return periods, adjustments and grip protocols. See the [pooled analysis](keep.md#reproduction) for its tables and source data. All three readers work offline.

The two earlier readers are **output/variation/first-pass.html** for the first pass and **output/variation/index.html** for the six estimates. Select a row for its evidence, assumptions, comparisons and gaps. The following files accompany those earlier analyses.

| File under output/variation | Contents |
|---|---|
| first-pass.csv | First-pass decisions, coverage, uncertainty, order changes, selection checks and sensitivity results |
| values.csv | The six estimates, alternatives, same-year ranks, retests and reasons for missing estimates |
| scenarios.csv | Individual challenge contrasts with source links |
| sources.csv | Evidence register keyed to the other files |
| variation.zip | Both earlier readers and the four tables |

In the first-pass CSV, agreement, limits, p and q are fractions. The stable and within columns are variances. Movement and rank shift are in percentile points. The order counts are comparisons of two people. “Same” is the percentage with equal readings across visits. The composition gap is the largest absolute difference in any race and ethnicity category's share between returning and eligible participants, in percentage points. In the six-estimate CSV, pp means percentile points. Hazard, clipping and disagreement are percentages. The analytical field covers instrument or technical error.

### Rebuild from the source files

Use an isolated copy at this study's source revision. Follow the [screening reproduction instructions](../../research/reproduce.md#recreate-the-analysis) through the verified Step 11 tables. Keep individual files outside Git. Use one numerical thread for each BLAS implementation. The [file register](files.py) checks nine public CDC files against their SHA-256 hashes. The first-pass calculation can run from the original NHANES III files alone once the Step 13 results are available. It drops follow-up and survey design fields before pairing. The independent check uses the separately prepared development tables.

~~~sh
python -m studies.variation.files .artifacts/variation --download
python -m studies.variation.first_pass .artifacts/variation .artifacts/variation/people.json
python -m studies.variation.check_first_pass .artifacts/variation .artifacts/variation/people.json .artifacts/variation/robustness.json
python -m studies.variation.analyze .artifacts/variation .artifacts/variation/run32.json --nodes 32
python -m studies.variation.analyze .artifacts/variation .artifacts/variation/run64.json --nodes 64
python -m studies.variation.report --freeze .artifacts/variation/run64.json --compare .artifacts/variation/run32.json --step .artifacts/variation/people.json --audit .artifacts/variation/robustness.json
~~~

The last command rewrites the aggregate snapshots and tables. Check every difference. The screening tag and input digest identify this edition. The source labels and [recorded numerical inputs](evidence.py) make the modeling choices inspectable. We collected usable examples for an exploratory comparison. The search was not systematic. The [challenge register](challenges.py) contains the additional source links.

The [independent agreement check](check_first_pass.py) uses a different rank implementation, natural spline basis and projection. It also checks both bicarbonate fields directly against their fixed-width source positions. An optional [independent hazard check](check_cox.py) uses statsmodels PHReg with a different parameterization and optimizer. With statsmodels installed, run it on the unrounded output.

~~~sh
python -m studies.variation.check_cox .artifacts/variation/run64.json
~~~

The [six-estimate snapshot](results.jsonl) and [first-pass snapshot](first-pass.jsonl) contain aggregate results only. Their first lines identify the input and numerical checks. These exploratory decisions are archived separately. Fitting uses the [Step 14 decisions](decisions-14.md) for both biomarkers and their inputs.
