# Reproduce the study

## Run the equations

Use Python 3.12 with the [analysis dependencies](#rebuild-from-the-public-sources). These examples reproduce the profiles in the calculator and the paper.

```sh
python -m lwc.score --sex men --input studies/scoring/example-men.json
python -m lwc.score --sex women --input studies/scoring/example-women.json
```

Omit any readings you don’t have. At least one biomarker must be calculable. Enter the units from the [measurement list](measurements.md). Age is never an input. The result includes the score, its uncertainty due to missing readings, the number of observed terms, the [conversion to years](years.md) and each contribution in [men’s](men.md) or [women’s](women.md) equation order.

## Rerun a changed step

For wording and display changes, regenerate the affected material with the verified results. For a research change, start at the first calculation that reads the changed input. Stop when downstream inputs, methods and settings match again.

1. [Recreate the screening](../research/selection/reproduce.md) through Step 14. Check each sex separately and include every ingredient. The [decision record](../research/selection/results.json) defines which curves enter the fit.
2. Follow the [scoring instructions](../studies/scoring/reproduce.md) to reproduce calibration, the overlap discount, missing contributions, repeatability and influence factors, reference distributions and both evaluations. Step 15 lists the [positive weights](../studies/scoring/finalists.json) from Step 20. Optimize repeatability in reported years on all Step 14 curves. Fit [Step 21](influence.md) on the positive terms. Verify the signed mortality gap, RMS change in years and spread of ages between people. Apply the final factors to the original contributions. Freeze the result before applying the full age reference. Check the saved comparison whenever a curve, coefficient or evaluation sample changes.
3. Run `python -m paper.combined_lock` to check the panel identities, curve inputs, numerical methods and published results. The [release workflow](publication.md) also checks the underlying study records and exercises the calculator against Python.

## Underlying data and comparison model

The following commands reproduce the data preparation and the historical model used in the [16-way comparison](../studies/reconstruction/baseline/comparison.json). The current equations use the [combined score](../studies/scoring/reproduce.md#refit-from-the-study-records) after data preparation. To evaluate the earlier equations use `--family primary` with `examples/men.json` or `examples/women.json`.

## Rebuild from the public sources

Allow free space for two full copies of the raw files plus temporary tables, a 64-bit Python environment and access to the [source files](../evidence/files.json). The original environment used Python 3.12.13 on Windows x64. Use `--workers 1` on a smaller machine. Install the pinned dependencies in a fresh virtual environment.

```sh
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `. .venv/bin/activate` on macOS or Linux. Before starting the download, sign in to [Dryad](https://datadryad.org/dataset/doi%3A10.5061/dryad.63vc5), download the original Parkinson’s study workbook (`data+set.xlsx`) and copy it unchanged to `data/raw/Dryad-33873.xlsx`. Use the raw folder under `LWC_DATA` instead if you set it. Changing the filename is fine. Saving the workbook in a spreadsheet program will change its fingerprint. Then run

```sh
python -m pip install --require-hashes -r requirements/study.txt
python -m lwc.files --creles-guestbook
python -m research.verify
python -m lwc.reproduce --offline
```

[Harvard Dataverse](https://doi.org/10.7910/DVN/7AUOAO) requires a guestbook response for CRELES. The first command after installation prompts for your own details, asks before sending them and saves only study files. Alternatively download the three original ZIP archives from Dataverse and place them in `data/raw/` as `CRELES-11002816.zip`, `CRELES-11002819.zip` and `CRELES-11002822.zip`. Run `python -m lwc.files` to fetch remaining files. The guestbook is skipped for archives already in place. Follow [NCHS terms](https://www.cdc.gov/nchs/data_access/restrictions.htm) and each study's conditions. Never try to identify participants.

The [runner](../lwc/reproduce.py) checks the source hashes, starts a new study directory in `data/runs/` (override with `LWC_RUNS`) and rebuilds the analysis without the published matrices, fitted curves or intermediate caches. Set `LWC_DATA` to a private absolute path before **both** commands to store data separately. Add `--exact` to require byte identity in the original environment. The default comparison also reports numerical differences on other platforms. No participant records are distributed here.

We used the accelerated paired loss with one numerical thread per process. To compile it in PowerShell with Zig, run the following commands before the clock runner. Keep the resulting library outside the release. On Linux, set `LWC_RISK_LIBRARY` to an absolute .so path and compile with `cc -O3 -ffp-contract=off -fPIC -shared lwc/risk_loss.c -lm -o "$LWC_RISK_LIBRARY"`. With no library configured the code evaluates the same loss with NumPy. Floating point differences can affect near ties.

```powershell
$env:LWC_RISK_LIBRARY="$env:TEMP/lwc-risk.dll"
zig cc -std=c11 -O3 -ffp-contract=off -shared lwc/risk_loss.c -o "$env:LWC_RISK_LIBRARY"
```

The runner sets each numerical thread pool to one and executes the following modules in order inside the isolated copy.

| Command after `python -m` | Product |
|---|---|
| `lwc.files` | SHA-256 and byte count for each source |
| `lwc.catalogue` | Base catalogue before the source audit, including [grouped labels](../evidence/grouped.jsonl), [measurement methods](../evidence/methods.jsonl) and [access routes](access.md) |
| `lwc.waveform` | Process MUSIC resting ECGs and check beat detection against INCART annotations |
| `lwc.measure` | Participant, measurement, protocol agreement and weight tables |
| `lwc.age` | Availability of each linked measurement in each sex and partition |
| `lwc.eligibility` | Intersect Step 13 for each sex with the verified Step 14 results for each term and input, check overlap and resolve equivalent scales |
| `lwc.train` | Correlation model, group penalties, search and fitted equations |
| `lwc.controls` | Same-panel linear controls |
| `lwc.curvature` | Five-fold comparison of smoothing settings for each primary term, then a joint refit |
| `lwc.lock --freeze` | Hash boundary for evidence and fitted results |
| `lwc.audit` | Paired comparisons including measured outer bands, in internal and later periods |
| `lwc.participation` | Trace every finalist and sample, recheck protocol choices and check the effect of restricting the source population |
| `lwc.reference` | Joint profiles for each survey age, the two conversions, paired resampling, masking checks and a separate reference lock |
| `lwc.interpretation` | After locking the scale, describe high scores at 18–19 and compare the readings at ages 20–44 by pregnancy status |
| `lwc.age_checks` | Check continuous age adjustment with age-only scores and compare the same frozen clock under exact matching |

Standalone modules write into the checkout that runs them. Use the isolated runner for reproduction. The [study design](analysis-plan.md) describes the analysis choices. The runner replays the judgments in the evidence files. It cannot recreate the original human search or turn an existing survey into a new validation cohort.

## Inspect the comparison

The run directory contains `comparison.json` with an entry per output. Integer counts, decisions, order and identifiers must agree exactly. By default floating-point values are compared to absolute or relative tolerance 0.0000001. The hash manifest must match the files in its own directory. `--exact` also requires byte equality for the entire set including the manifest. Different numerical libraries can change nonlinear fits. Investigate discrepancies before replacing published files.

[Internal men](../results/audit-men.json) and [women](../results/audit-women.json) each contain an `audit` and a `later` section. `all` evaluates one common population with missing tests estimated. `measured` uses only fully observed terms. `in_support` also enforces training limits. `common` evaluates the restricted complete-case family on everyone with that entire family measured. `common_small` requires just its selected inputs in range. These have different denominators.

In the primary comparisons `small` is the selected equation after tuning each term, `shared` the fit with common smoothing across terms of the same selected panel and `full` the full candidate panel, `plain` the linear control in original units, `linear` the control after selected log transforms. Deltas are the selected score minus the named comparison on identical pairs. Pointwise confidence intervals condition on the fitted model. A missing interval indicates insufficient variance information. Retention uses Fieller intervals and may have no bounded interval when the full-model gain is uncertain.

The [participation results](../results/participation.json) also compare the final equation with a refit using the US training participants alone. In `refit_us.tests`, `us` estimates missing values and fits coefficients in the US development samples. `all` uses the published model. `same` uses the published model with any extra auxiliary tests hidden at evaluation. The US-only fit also sets aside unsupported auxiliaries when removing other cohorts disconnects the overlap network. All three retain the selected terms and smoothing settings. The comparisons hold out the same records. They cannot isolate the influence of the other countries on panel selection. [Inspect these estimates](cohorts.md).

The [per-term audit](curves.md) gives the settings and measured comparisons for every term. In each audit file, `extremes` compares the final, common-smoothing and single-term substitution scores in the same pairs. The substitution, `one`, replaces one contribution in the common-smoothing fit. In the budget rows and `path-primary`, `small` refers to the shared-smoothing fit at that budget. The calculator uses `formula-primary`.

## Verify the publication

Use Node.js 22 or later for the offline calculator tests. Check out the release tag for the final command or use `python -m paper.build --preview` for local edits.

```sh
python -m pip install --require-hashes -r requirements/test.txt
python -m pytest
ruff check lwc paper tests
python -m paper.build
```

The [publication guide](publication.md) explains how the version, byline, PDF, equations and curve explorer are produced. Each table in [men's](../results/years-men.json) and [women's](../results/years-women.json) reference years is bound to its own equation in the [reference lock](../results/years-lock.json).

## Check the conversion to years

The [reference analysis](../results/reference.json) includes two ways of reconstructing missing tests, as well as one expected score per participant. For each sex inspect these entries.

* `smoothing_change` contrasts the final per-term fit with the common smoothing fit on the same panel. Each has its own reference in years.
* `point_reference.readings` holds the score fixed and compares one expected score per reference participant with repeated age-informed draws. The paired intervals describe that change alone. The entry at 18 uses the upper boundary of the flat section.
* `forced_index_tails` counts reference examinations by affected index. For these people a measured ingredient makes the index fall beyond its training range for every feasible draw. We keep the measured ingredient and evaluate the same bounded curve as in the calculator. The count refers to people, not the number of simulated profiles.
* `annual` distinguishes the median of the simulated reference profiles in score units from the median of participants’ fixed study scores expressed in years. Only the first sets the slope.
* `recovery` compares hidden-test results with measured references. We used [jointly observed subsets](years.md) chosen by the pattern of measurements in the development sample. Read `omitted` to see which terms could not be checked. Performance on a subset cannot establish recovery of the complete equation. Each method uses the same people and masks.
* `all_pairs` verifies the score and its conversion in years on every internal and later test pair across all contributing studies. `changed` counts altered pair rankings at calculation precision. `display_changed` repeats the count after rounding years to one decimal place.
* `checks` compares people within the US reference waves using continuous age adjustment, including 18–19 and 80–89 outside the mortality fitting window. Compare the full-precision ordering to the unitless score within those pairs. The international training population and this reference population differ.

The [numerical checks](../tests/test_reference_correction.py) include a literal expansion of weighted samples, an independent small bootstrap and paired checks. The [curve tests](../tests/test_curvature.py) check the common-smoothing equations and age tables against their frozen fingerprints. See [reference years](years.md) for the interpretation and limits of each comparison.

## Compare editions

Use the code and data manifest from each [release tag](https://github.com/nopara73/LongevityWorldClock/releases). The [screening supplement](../research/release.json) fixes the decisions used here. Only compare fitted scores directly on the same people with the same risk sets, weighting and missing-data rules. Historical comparisons have their own procedures in the corresponding tags.

The [measurement scale comparison](../provenance/scale-comparison.json) starts from [v2026-12-28.2](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-28.2). The earlier [single-turn comparison](../provenance/rms-comparison.json) has its own [instructions](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-28.2/docs/reproduce.md#compare-editions). For the current comparison we require identical readings, medians, prediction errors and unadjusted tests for every repeatability test in common. The family of tests can change. Run the command in the current checkout with the previous tagged release and its verified measurement tables.

```sh
python -m lwc.compare_readings /path/to/v2026-12-28.2 /path/to/previous/data/intermediate output/scale-comparison.json
```

The comparison verifies both equation and age locks, recovers each score on its original test population and checks that it reproduces the published concordance. It then restricts both fits to the same test participants and uses the newer development age weights for both. The age examples take their inputs from the same fictional profiles.

The [shape comparison](../provenance/shape-comparison.json) traces the change in the Step 12 test from [v2026-12-27.9](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-27.9). See the [instructions for that comparison](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-28.1/docs/reproduce.md#compare-editions).

The [Step 14 comparison](../provenance/repeatability-comparison.json) isolates the change from requiring a reduction greater than half to requiring any reduction in mean absolute error. See the [instructions for that edition](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.9/docs/reproduce.md#compare-editions).

The [earlier comparison](../provenance/reliability-comparison.json) covers the introduction of Step 14 as a condition of fitting. Use its [original instructions and code](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.8/docs/reproduce.md#compare-editions) for that pair of releases.

The [Step 8 comparison](../provenance/readout-comparison.json) compares [v2026-12-27.6](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-27.6) with [v2026-12-27.5](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-27.5). The [decision archive](../provenance/access-screen.json) identifies every removed reading. After reproducing the two editions, run this command in the v2026-12-27.6 checkout. Supply the previous checkout and its private intermediate directory. The command writes only aggregate results.

```sh
python -m lwc.compare_readings /path/to/v2026-12-27.5 /path/to/previous/data/intermediate output/readout-comparison.json
```

Compare the output with the published file. Both editions tested the combinations themselves. The [historical rule](../studies/variation/step-14.md#combined-biomarkers) also tested their inputs. Step 12 now requires comparable retests for both.

The [sleep revision](../provenance/sleep-comparison.json) compares the clock in [v2026-12-26.2](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-26.2) with the refit after [screening-v2026-12-26.3](https://github.com/nopara73/LongevityWorldClock/releases/tag/screening-v2026-12-26.3). The file identifies both fits by the SHA-256 digest of their development lock. The [original decisions and enrollment](../provenance/sleep-screen.json) preserve the earlier exclusions and sample counts.

We checked every retained value, sampling weight, follow-up record and fold assignment. In the historical access comparison, the complete-case comparison family kept the same inputs and development fits. We repeated the primary and sensitivity searches, estimated missing values again, refit the curves and rebuilt both age scales. For each sex and test period, first reproduce each model’s published C-index with its own weights. Then intersect the participants, apply the revised development age weights to both sets of scores and compute the paired difference with [the survey design](../lwc/rank.py). Repeat on people with all selected terms observed in both models. A sample with no comparable pair has no estimated difference.
