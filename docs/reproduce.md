# Reproduce the study

## Run the equations

Use Python 3.12 from the repository root. These two synthetic examples use the standard library only. The primary equations return both a unitless mortality score and [experimental reference years](years.md). They require every listed measurement and reject extra inputs, including age.

```sh
python -m lwc.score --sex men --input examples/men.json
python -m lwc.score --sex women --input examples/women.json
```

Inspect the [men’s](men.md) or [women’s](women.md) curves, [protocols](measurements.md) and [results at each measurement budget](performance.md). The optional `--family common` accepts `examples/common-men.json` or `examples/common-women.json` and returns a rank only. Formula versions are pinned by the release tag.

The JSON result includes `extrapolated`. Each entry identifies the term, its actual value and the two training endpoints. An empty array means every term was inside its individual training range. It cannot establish that anyone had that combination of values. The scalar Python functions `score` and `biological_age` issue a warning when the array would be nonempty.

## Rebuild from the public sources

Allow several GB of free space, a 64-bit Python environment and access to the [276 source files](../evidence/files.json). The default two processes trade speed for memory. Use `--workers 1` on a smaller machine. Python 3.12.13 on Windows x64 was used for the original fit. Install the pinned dependencies inside a fresh virtual environment.

```sh
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `. .venv/bin/activate` on macOS or Linux. Then run

```sh
python -m pip install --require-hashes -r requirements/study.txt
python -m lwc.reproduce
```

The command in [reproduce.py](../lwc/reproduce.py) checks the source hashes, starts a new study directory under `data/runs/`, and rebuilds the analysis without the published matrices, fitted curves or intermediate caches. Downloads can be reused with `--offline`. Set `LWC_DATA` to a private absolute path outside a synchronized folder to change storage. No record-level data is distributed here. Follow the data owners’ [public-use terms](https://www.cdc.gov/nchs/data_access/restrictions.htm). Never try to identify respondents.

The runner sets each numerical thread pool to one and executes the following modules in order inside the isolated copy.

| Command after `python -m` | Product |
|---|---|
| `lwc.files` | SHA-256 and byte count for each source |
| `lwc.catalogue` | Inventory and seven selection rounds |
| `lwc.measure` | Participant, measurement and weight tables |
| `lwc.age` | Development-only weighted median profiles |
| `lwc.phases` | Recorded visual assessments and age windows |
| `lwc.screen` | Matched survival ranks, uncertainty and multiplicity |
| `lwc.train` | Correlation model, group penalties, search and fitted equations |
| `lwc.controls` | Same-panel linear controls |
| `lwc.curvature` | Five-fold comparison of smoothing settings for each primary term, then a joint refit |
| `lwc.lock --freeze` | Hash boundary for evidence and fitted results |
| `lwc.audit` | Paired comparisons including measured outer bands, in internal and later periods |
| `lwc.supplement` | Independent pair enumeration and supplementary checks |
| `lwc.grip` | Post-lock protocol comparison on identical measured people |
| `lwc.reference` | Joint profiles for each survey age, the two conversions, paired resampling, masking checks and a separate reference lock |
| `lwc.known_shapes` | Separate experiments on synthetic data with known curves, without any survey records |

Standalone modules write into the checkout that runs them. Use the isolated runner for reproduction. The [recorded decisions](analysis-plan.md) and [design changes](model-decisions.md) belong to the training process. The runner replays the judgments in the evidence files. It cannot recreate the original human search or turn an existing survey into a new validation cohort.

## Inspect the comparison

The run directory contains `comparison.json` with an entry per output. Integer counts, decisions, order and identifiers must agree exactly. By default floating-point values are compared to absolute or relative tolerance 0.0000001. The hash manifest must match the files in its own directory. `--exact` also requires byte equality for the entire set including the manifest. Different numerical libraries can change nonlinear fits. Investigate discrepancies before replacing published files.

[Internal men](../results/audit-men.json) and [women](../results/audit-women.json) each contain an `audit` and a `later` section. `all` evaluates one common population with missing tests estimated. `measured` uses only fully observed terms. `in_support` also enforces training limits. `common` evaluates the restricted complete-case family on everyone with that entire family measured. `common_small` requires just its selected inputs in range. These have different denominators.

In the primary comparisons `small` is the revised equation, `shared` the previous equation and `full` the full candidate panel, `plain` the linear control in original units, `linear` the control after selected log transforms. Deltas are the selected score minus the named comparison on identical pairs. Pointwise confidence intervals condition on the fitted model. A missing interval indicates insufficient variance information. Retention uses Fieller intervals and may have no bounded interval when the full-model gain is uncertain.

The [per-term audit](curves.md) gives the settings and measured comparisons for every term. In each audit file, `extremes` compares the revised, original and single-term substitution scores in the same pairs. The substitution, `one`, replaces only that one original contribution. The budget rows and `path-primary` retain the original search, where `small` refers to the original fit at that budget. Use `formula-primary` for the revised calculator.

## Verify the publication

Use Node.js 22 or later for the offline calculator tests. Check out the release tag for the final command or use `python -m paper.build --preview` for local edits.

```sh
python -m pip install --require-hashes -r requirements/test.txt
python -m pytest
ruff check lwc paper tests
python -m paper.build
```

The [publication guide](publication.md) explains how the version, byline, PDF, equations and curve explorer are produced. Each table in [men's](../results/years-men.json) and [women's](../results/years-women.json) reference years is bound to its own equation in the [reference lock](../results/years-lock.json).

## Audit the change in years

The [reference analysis](../results/reference.json) rebuilds the original conversion from the survey scores in the same run. It needs no earlier release files. For each sex inspect these entries.

* `release_change` compares the previous and revised scores for the same people, each on its own age-informed reference. The earlier version is identified by `previous_release`.
* `point_reference.readings` holds the revised score fixed and compares one expected score per reference participant with repeated age-informed draws. The paired intervals describe that change alone. The entry at 18 uses the upper boundary of the flat section.
* `annual` distinguishes the median of the simulated reference profiles in score units from the median of participants’ fixed study scores expressed in years. Only the first sets the slope.
* `recovery` compares hidden-test results with measured references. Only the women's panel is complete. The two men's entries list which terms were omitted. Each method uses the same people and masks.
* `checks` contains the original age-matched pairs, including the two survey groups outside the mortality fitting window. Compare full-precision ordering with the unitless score.

The [numerical checks](../tests/test_reference_correction.py) include a literal expansion of weighted samples, an independent small bootstrap and paired checks. The [curve tests](../tests/test_curvature.py) check the old equations and age tables against fingerprints of the previous release. See [reference years](years.md) for the interpretation and limits of each comparison.
