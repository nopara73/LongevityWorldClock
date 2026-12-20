# Survey linkage and the three age screens

## 8 · Require both kinds of data

Of 270 measurements, 167 had quantitative observations in the study files. **161** had a usable age profile and mortality linkage for at least one sex. The two requirements can be met in different sources.

1. [Fetch and verify](../lwc/files.py) the 276 public inputs from the [source manifest](../evidence/files.json). Check byte counts and SHA-256 before parsing. Original files contain public-use individual records. Do not commit those files.
2. [Read the fixed-width files and XPT tables](../lwc/source.py). Within each survey match on participant number. Assert unique keys and matching denominators, check age and sex across historical examination files and use the separate early-survey layout in [legacy.py](../lwc/legacy.py). Preserve the survey identifier in every key.
3. [Derive measurements](../lwc/measure.py), remove missing-value codes and invalid attempts, and pair each observation with a positive survey weight. The [coverage file](../results/coverage.json) contains checks for each survey. [Wrist data](../lwc/sleep.py) use separate quality flags.
4. [Split by participant](../lwc/splits.py) before fitting age profiles. Reserve the 2015–18 surveys in full. For earlier surveys use the first 64 bits of SHA-256 on `lwc:boundary1:<wave>-<ID>`. A remainder below 3 modulo 10 assigns the person to the internal holdout. Keep all records from one person together. A separate salt defines development folds.

The main sources are [NHANES III](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/default.aspx) and [continuous NHANES](https://www.cdc.gov/nchs/nhanes/index.html) through 2018. Use the [2019 public mortality release](https://www.cdc.gov/nchs/data/datalinkage/public-use-linked-mortality-files-data-dictionary.pdf), eligible records and follow-up in months from examination. [NCHS](https://www.cdc.gov/nchs/data/datalinkage/public-use-linked-mortality-file-description.pdf) protects confidentiality by substituting some follow-up times. Vital status is unchanged. The outcome here is death from any cause.

The [first follow-up study](https://wwwn.cdc.gov/Nchs/Nhanes/Nhefs/Default.aspx) uses the 1992 vital file and its own baseline and ascertainment dates. NHANES II contributes ECG reference measurements only. These earlier series can inform the single-marker screen. The multivariate analysis starts with NHANES III. See the [search ledger](../evidence/linkage.jsonl), [external reference bands](../evidence/external.json) and [availability table](../results/availability.json) for previous sources, reasons for missing coverage and current status. No available file means no support in this release. It does not establish the absence of data elsewhere.

## 9 · Inspect age profiles

Fit [weighted median curves](../lwc/age.py) by sex using development observations. A natural cubic spline uses evenly spaced ages and approximately one interval per 12 years, with at least three intervals. Adjust for survey intercepts and predict at the observed weight mix. Selected positive skewed measurements use a logarithm. The fitted median is transformed back to the original units.

Trim endpoints with fewer than four observations at that age. Require at least 12 years of span, an early profile starting before 30 and data through at least 45, unless a separate young reference is recorded. These are pragmatic support checks. No common peak age is imposed.

Inspect the [curves and five-year summaries](../results/profiles.json) for a sustained rise or fall after any development or plateau. For earlier cohorts compare the same waves with and without people not known to survive 15 years after the exam. This survivor comparison can itself induce selection. It cannot prove why a curve turns. An unresolved substantial reversal, a flat or floor-limited median or no consistent trend fails.

The [visual ledger](../evidence/phases.jsonl) uses `+` for rising and `-` for falling. A range after a colon selects the reviewed extremum window. The default is the first ten observed years. An asterisk specifies a confirmed upper measurement age. Codes `r`, `n`, `f` and `x` mean reversal, inconsistent trend, flat and unavailable. [Phase resolution](../lwc/phases.py) finds the fitted extremum, records the containing five-year bracket and uses its start as the first eligible measurement age. An early boundary extremum may predate observation. These descriptive ages are uncertain and do not establish individual trajectories.

## 10 · Check direction separately

Compare the observed direction with [prior judgments](../evidence/directions.jsonl) and [recorded updates](../evidence/direction_updates.jsonl). A higher-is-favorable measurement should fall after its peak, a lower-is-favorable one should rise after its trough. Uncertain and incompatible cases fail. The sexes never have to agree. The [decision table](../results/phases.json) records level, bracket and any end of eligibility at measurement. An end of record coverage never truncates follow-up.

[Next, test survival rankings](screen.md)
