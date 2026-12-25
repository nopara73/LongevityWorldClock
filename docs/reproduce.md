# Reproduce the study

> This page describes the [v2026-12-25.5 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-25.5). For the current screening through Step 13, see the [survival study](../research/README.md).

## Run the equations

Use Python 3.12 from the repository root. These two synthetic examples use the standard library only. The primary equations return both a unitless mortality score and [experimental reference years](years.md). They require every listed measurement and reject extra inputs, including age.

```sh
python -m lwc.score --sex men --input examples/men.json
python -m lwc.score --sex women --input examples/women.json
```

Inspect the [men’s](men.md) or [women’s](women.md) curves, [protocols](measurements.md) and [results at each measurement budget](panel.md). The optional `--family common` accepts `examples/common-men.json` or `examples/common-women.json` and returns a rank only. Formula versions are pinned by the release tag.

For a measured sedimentation rate of zero, the logarithm is undefined. We use the curve’s limit as the reading approaches zero from above and flag it as an extrapolation. A lab report with only an upper bound gives no exact reading to score.

The JSON result includes `extrapolated`. Each entry identifies the term, its actual value and the two training endpoints. An empty array means every term was inside its individual training range. It cannot establish that anyone had that combination of values. The scalar Python functions `score` and `biological_age` issue a warning when the array would be nonempty.

## Rerun a changed step

Start from a verified release and preserve its files. For an early filter change, run `python -m lwc.catalogue` in a working copy. It checks the full decision sequence without opening participant records. Compare the actual survivor IDs at each step, including the final list in [screen.json](../results/screen.json).

Before reusing any analysis, verify that it receives the same measurements, protocols, source records, assignments to study groups and folds, settings and numerical methods. Check the sensitivity analyses separately. If anything differs or cannot be verified, rerun the affected analysis and follow its outputs forward. Only then update the [study and reference locks](../lwc/lock.py) and dependent checksums. Record the comparison and rebuild the publication even when the fitted equations stay the same.

## Rebuild from the public sources

Allow free space for two full copies of the raw files plus temporary tables, a 64-bit Python environment and access to the [source files](../evidence/files.json). The original environment used Python 3.12.13 on Windows x64. Use `--workers 1` on a smaller machine. Install the pinned dependencies in a fresh virtual environment.

```sh
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `. .venv/bin/activate` on macOS or Linux. Before starting the download, sign in to [Dryad](https://datadryad.org/dataset/doi%3A10.5061/dryad.63vc5), download the original Parkinson’s study workbook (`data+set.xlsx`) and copy it unchanged to `data/raw/Dryad-33873.xlsx`. Use the raw folder under `LWC_DATA` instead if you set it. Changing the filename is fine. Saving the workbook in a spreadsheet program will change its fingerprint. Then run

```sh
python -m pip install --require-hashes -r requirements/study.txt
python -m lwc.files --creles-guestbook
python -m lwc.reproduce --offline --exact
```

[Harvard Dataverse](https://doi.org/10.7910/DVN/7AUOAO) requires a guestbook response for CRELES. The first command after installation prompts for your own details, asks before sending them and saves only study files. Alternatively download the three original ZIP archives from Dataverse and place them in `data/raw/` as `CRELES-11002816.zip`, `CRELES-11002819.zip` and `CRELES-11002822.zip`. Run `python -m lwc.files` to fetch remaining files. The guestbook is skipped for archives already in place. Follow [NCHS terms](https://www.cdc.gov/nchs/data_access/restrictions.htm) and each study's conditions. Never try to identify participants.

The [runner](../lwc/reproduce.py) checks the source hashes, starts a new study directory in `data/runs/` (override with `LWC_RUNS`) and rebuilds the analysis without the published matrices, fitted curves or intermediate caches. Set `LWC_DATA` to a private absolute path before **both** commands to store data separately. The example requires byte identity in the original environment. Drop `--exact` to inspect numerical tolerance on another platform. No participant records are distributed here.

The runner sets each numerical thread pool to one and executes the following modules in order inside the isolated copy.

| Command after `python -m` | Product |
|---|---|
| `lwc.files` | SHA-256 and byte count for each source |
| `lwc.catalogue` | Steps 1–10, including [grouped labels](../evidence/grouped.jsonl), [measurement methods](../evidence/methods.jsonl) and [access routes](access.md) |
| `lwc.waveform` | Process MUSIC resting ECGs and check beat detection against INCART annotations |
| `lwc.measure` | Participant, measurement, protocol agreement and weight tables |
| `lwc.age` | Availability of each linked measurement in each sex and partition |
| `lwc.screen` | Cross-fitted single-turn splines, peer rankings, adaptive tests and multiplicity |
| `lwc.medical` | Compare those results with separately recorded expectations |
| `lwc.train` | Correlation model, group penalties, search and fitted equations |
| `lwc.controls` | Same-panel linear controls |
| `lwc.curvature` | Five-fold comparison of smoothing settings for each primary term, then a joint refit |
| `lwc.lock --freeze` | Hash boundary for evidence and fitted results |
| `lwc.audit` | Paired comparisons including measured outer bands, in internal and later periods |
| `lwc.participation` | Trace every finalist and sample, recheck protocol choices and check the effect of restricting the source population |
| `lwc.robustness` | Checks on clinical samples and sensitivity to data sources |
| `lwc.supplement` | Independent pair enumeration and supplementary checks |
| `lwc.grip` | Post-lock protocol comparison on identical measured people |
| `lwc.reference` | Joint profiles for each survey age, the two conversions, paired resampling, masking checks and a separate reference lock |
| `lwc.interpretation` | After locking the scale, describe high scores at 18–19 and compare the readings at ages 20–44 by pregnancy status |
| `lwc.known_shapes` | Recover known shapes in synthetic data using the joint model |
| `lwc.turn_checks` | Check the single-measurement screen in simulations with and without a signal |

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
* `recovery` compares hidden-test results with measured references. We used [jointly observed subsets](years.md) chosen by the pattern of measurements in the development sample. All terms were observed in some men. The check in women omits sedimentation rate and cannot establish recovery of the complete equation. Each method uses the same people and masks.
* `all_pairs` verifies the score and its conversion in years on every internal and later test pair across all contributing studies. `changed` counts altered pair rankings at calculation precision. `display_changed` repeats the count after rounding years to one decimal place.
* `checks` contains age-matched pairs within the US reference waves, including 18–19 and 80–89 outside the mortality fitting window. Compare the full-precision ordering to the unitless score within those pairs. The international training population and this reference population differ.

The [numerical checks](../tests/test_reference_correction.py) include a literal expansion of weighted samples, an independent small bootstrap and paired checks. The [curve tests](../tests/test_curvature.py) check the common-smoothing equations and age tables against their frozen fingerprints. See [reference years](years.md) for the interpretation and limits of each comparison.

## Reproduce changes between editions

[Archived decisions](model-decisions.md) · [Step counts and paired comparisons by edition](screen-history.md)

Run the current edition normally. In this same checkout, with the same raw files, run each of the following separately. Both refit the study from scratch. The clinical comparison removes patient studies. The source comparison sets aside recorded recommendations from documents 86–100 but keeps the two updated editions. Neither is a candidate for publication as the primary model.

```sh
python -m lwc.reproduce --offline --candidate --without-clinical
python -m lwc.reproduce --offline --candidate --without-additions
```

For the historical comparisons, reproduce [v2026-12-22.12](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-22.12), [v2026-12-24.1](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-24.1) and [v2026-12-24.2](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-24.2) using each edition’s code and files. The first used an age trend. The second used 97 sources and the mortality spline. The third used 100 sources and the volition rule before personal history and progression were separated. Keep the output directories. In the current checkout set `LWC_DATA` to the primary reproduction’s `data` subdirectory. Supply the run directories in the following commands. Limit the numerical thread pools to one for repeatability.

```sh
python -m lwc.compare_access /path/to/v2026-12-22.12-run --output output/baseline.json
python -m lwc.compare_access /path/to/v2026-12-24.1-run --output output/guidelines97.json
python -m lwc.compare_access /path/to/v2026-12-24.2-run --output output/previous.json
python -m lwc.compare_access /path/to/without-clinical --output output/clinical.json
python -m lwc.compare_access /path/to/without-additions --output output/sources.json
```

Compare each output to the corresponding `paired` record under `baseline`, `guidelines97`, `previous`, `community` or `documents` in [the edition comparison](../provenance/edition-comparison.json). The intermediate access experiment predates later changes and was never a public release. Its frozen results show the sequence of changes. It is not required for these comparisons.

The [100-document development run](../provenance/source-check.json) records the intermediate screen before the change to volition. It includes the IDs added at each step, the two fitted equations’ fingerprints and the fingerprints of their year scales. New ways to measure body composition and additional data on repeated measurements were part of that run, so differences from the 97-document release cannot all be attributed to the recommendations.

The comparison checks each shared person's study design, age, outcomes and partition, recovers each fit's original results and then uses only shared participants and pairs. A separate check requires every measurement for both equations. Only aggregates and fictional profiles are published.
