# Reproduce the study

> This page describes the [v2026-12-28.2 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-28.2). For the current screening through Step 13, see the [survival study](../research/README.md).

[Reproduce the screening](../research/reproduce.md) through Step 13. Reproduce the [Step 14 tests](../studies/variation/README.md) whenever the eligible measurements, inputs, repeat visits or methods change. The clock runner verifies both decision sets, applies the repeatability results to each sex and fits the equations and reference scales in a private directory.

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

Compare IDs, methods and sources in the [active decision ledger](../research/decisions-9-11.jsonl), the [screen](../research/results/screening.json), the [repeatability decisions](../studies/variation/step14.jsonl) and the [panel inputs](../results/eligibility.json). The files `results/screen.json`, `results/availability.json` and `results/screening.json` predate the source audit. They supply the base inventory and enrollment counts. Their exclusions and earlier tests do not select the panels.

For a wording, figure or release change, rebuild the affected presentation from verified results. When research inputs change, start at the first calculation that reads the change. A new release identifier, timestamp or upstream file checksum alone never schedules a refit.

| Change | What to check or run |
|---|---|
| Inventory, protocols or data | Replay the decisions. Use `python -m lwc.reproduce --offline --prepare` to verify the raw sources and isolate the Step 11 summaries. Compare the five files listed in `prepared.json` with the published ones before adopting changes. |
| People, measurements, methods or follow-up | [Update Step 12](../research/reproduce.md#recreate-the-analysis) from the private checkpoints. Reapply both multiplicity corrections and check the frozen medical comparisons. |
| New screening release | [Update Step 14](../studies/variation/README.md#update-a-screening-release). Reuse the paired tests when the effective readings and protocols match. Even when the pooled set stays the same, check each sex separately before fitting. |
| Clock data, formula or analytical method | Run `python -m lwc.reproduce --candidate --offline` with the same numerical environment. This also refreshes the locks after upstream metadata changes. |

The [stage records](../provenance/analysis-inputs.json) pair the calculation inputs with checksums of verified outputs. To continue from a reviewed preparation, point `LWC_DATA` at its private `data` directory and append `--prepared PATH` to the candidate command, where PATH is the directory containing `prepared.json`. Carry forward only reviewed summaries. A missing or unverifiable cache requires the corresponding originals.

The candidate folder contains `changed-inputs.json` for provenance, `calculations.json` for reuse and `comparison.json` for output differences. Inspect them before promoting results, examples and stage records together. Check both locks and any paired release comparison. If the comparison inputs have changed, run the [paired comparison](#compare-editions) with `provenance/rms-comparison.json` as its destination in the candidate copy. This binds the new comparison to both locks. `python -m lwc.update` verifies the complete release without opening participant records.

The runner checks identities, ingredients, measurements, training membership, folds and numerical settings separately for each sex and panel. A changed budget rule can use stored fold predictions. A change confined to held-out observations leaves development untouched. The reference scale and the checks of survival rankings have separate inputs. Reuse is conservative within a calculation. A change to a shared numerical helper can invalidate multiple fits.

Run `python -m lwc.update` to verify the public records without fitting. The preview and release repeat those checks and verify the screening results. Publication regenerates the versioned pages, paper and calculator, then checks the deployed files. For an independent reproduction use the commands below. To ignore caches while building a changed candidate, add `--fresh`.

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

The [single-turn clock comparison](../provenance/rms-comparison.json) starts from [v2026-12-28.1](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-28.1). The Step 12 tests stayed fixed. We replayed Step 13 on the quantifiable range and verified that the same biomarkers and ingredients passed repeatability. The uncertainty score applies to the separate biomarker curves. The two clocks were trained from scratch with one minimum allowed per term. Where a repeatability test appears in both editions we require identical readings, medians, prediction errors and unadjusted tests. The family of tests can change. The `overall` comparison also goes back to the equations before either curve change. Both comparisons use the same verified measurement tables. Run the command in the current checkout with the two tagged releases available.

```sh
python -m lwc.compare_readings /path/to/v2026-12-28.1 /path/to/previous/data/intermediate output/rms-comparison.json --original /path/to/v2026-12-27.9
```

The comparison verifies both equation and age locks, recovers each score on its original test population and checks that it reproduces the published concordance. It then restricts both fits to the same test participants and uses the newer development age weights for both. The age examples take their inputs from the same fictional profiles.

The [shape comparison](../provenance/shape-comparison.json) traces the change in the Step 12 test from [v2026-12-27.9](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-27.9). See the [instructions for that comparison](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-28.1/docs/reproduce.md#compare-editions).

The [Step 14 comparison](../provenance/repeatability-comparison.json) isolates the change from requiring a reduction greater than half to requiring any reduction in mean absolute error. See the [instructions for that edition](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.9/docs/reproduce.md#compare-editions).

The [earlier comparison](../provenance/reliability-comparison.json) covers the introduction of Step 14 as a condition of fitting. Use its [original instructions and code](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.8/docs/reproduce.md#compare-editions) for that pair of releases.

The [Step 8 comparison](../provenance/readout-comparison.json) compares [v2026-12-27.6](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-27.6) with [v2026-12-27.5](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-27.5). The [decision archive](../provenance/access-screen.json) identifies every removed reading. After reproducing the two editions, run this command in the v2026-12-27.6 checkout. Supply the previous checkout and its private intermediate directory. The command writes only aggregate results.

```sh
python -m lwc.compare_readings /path/to/v2026-12-27.5 /path/to/previous/data/intermediate output/readout-comparison.json
```

Compare the output with the published file. Both editions tested the combinations themselves. The [current rule](../studies/variation/step-14.md#combined-biomarkers) also tests their inputs. Through v2026-12-27.7 neither check restricted fitting. Both now apply before the first panel search.

The [sleep revision](../provenance/sleep-comparison.json) compares the clock in [v2026-12-26.2](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-26.2) with the refit after [screening-v2026-12-26.3](https://github.com/nopara73/LongevityWorldClock/releases/tag/screening-v2026-12-26.3). The file identifies both fits by the SHA-256 digest of their development lock. The [original decisions and enrollment](../provenance/sleep-screen.json) preserve the earlier exclusions and sample counts.

We checked every retained value, sampling weight, follow-up record and fold assignment. In the historical access comparison, the complete-case comparison family kept the same inputs and development fits. We repeated the primary and sensitivity searches, estimated missing values again, refit the curves and rebuilt both age scales. For each sex and test period, first reproduce each model’s published C-index with its own weights. Then intersect the participants, apply the revised development age weights to both sets of scores and compute the paired difference with [the survey design](../lwc/rank.py). Repeat on people with all selected terms observed in both models. A sample with no comparable pair has no estimated difference.
