# Longevity World Clock

## Match the work to the request

Start with the question or requested change. Read only the relevant source and guidance. Reuse passing checks and existing work while their inputs and scope still match. Expand the work when a dependency, failure or material uncertainty warrants it.

- **Discussion.** Answer directly. Look up facts as needed. A question or suggestion alone doesn't start an investigation, edit or rerun.
- **Writing.** Apply the [writing guidelines](paper/EDITORIAL.md#writing-for-the-reader) to the changed passage. Check it in context and verify affected claims and links. Edit generated material at its source. For the README, edit [paper/text.py](paper/text.py) and check the affected output against the [README contract](paper/EDITORIAL.md#readme-contract). Preserve approved copy, including the abstract and clock comparison, unless explicitly asked to change it.
- **Layout.** Inspect pages affected by layout or reflow using the [editorial checks](paper/EDITORIAL.md). Reserve whole-paper review for whole-paper changes or a requested review.
- **Code.** Run focused tests for changed behavior and affected callers. Add regression coverage for bugs. Skip local full builds and suites already covered by Actions unless needed to resolve a specific risk.
- **Research.** Follow the [research rules](docs/research-rules.md) for inventory, screening, analysis and scoring. [Rerun only affected steps](docs/reproduce.md#rerun-a-changed-step). Trace changed inputs and methods through dependent results and claims. Leave unaffected studies alone.

Across the pipeline, reuse verified calculations when the data, identities, methods and settings they consume are unchanged. Check whole testing families and every ingredient. A new file hash, date, label or release alone calls for updated provenance and presentation. Recompute unverifiable or affected work and stop propagation when downstream inputs match. Keep the integrity and release checks.

In Step 2, separate estimates that use different information or can rank people differently. Keep equivalent expressions together. Apply the [identity rule](docs/research-rules.md#step-2-identities) to every group.

Before pooling a new database, site or survey wave, check every biomarker and underlying input against the original records and protocols. Verify units, specimens, timing, instruments, calibration, detection limits and missing-value codes. Compare distributions by sex and age, accounting for who was tested. Investigate shifts before attributing them to measurement changes. Preserve raw values and sources, document each compatibility decision and test any conversion. Apply validated corrections only once and within their supported range. Keep readings separate where comparability remains unresolved.

Use the [verified selection](research/selection/README.md) and its score functions together. Require comparable retests of every biomarker and underlying input at Step 12. Pool for availability. Check 1–16 versus 17–48 days separately as a diagnostic. Recompute both sex-specific mortality testing families at Step 13. Only Step 14 survivors can enter the clock. Verify the exact sets through training, scoring and publication. Never bypass a filter or substitute counts for identity checks. Reconcile every term, exclusion and equivalent quantity. Keep a searchable copy of each recommendation source with scope, access gaps, passages and checksums. Redistribute only permitted material. Preserve the [screening supplement](research/reproduce.md) and its archived Pages links with the full release.

Step 15 reports the positive factors from [Step 20](docs/stability.md). Use all Step 14 curves and the individual benchmark. Use the optimized score as the starting point only. Apply the [years objective](lwc/year_stability.py) on the entire panel and minimize RMS change in reported years between independent visits. Preserve the score benchmark’s development C-index and between-person SD of two-visit mean ages. Rebuild the development reference for every trial in both Steps 20 and 21, converting each possible score before averaging. Never prefilter or repeat that fit on its survivors.

At [Step 21](docs/influence.md) distribute influence across the Step 20 positive terms. Use only development data for both fits. Use all measured development contributions for each term’s average absolute gap. Keep the same age-adjusted mortality pairs, expected missing contributions and independent visit profiles. Preserve Step 20’s achieved standardized signed mortality gap, RMS repeat-visit change in biological years and between-person SD in years. Report the actual C-index separately. Recheck feasibility after clearing numerical zeros. Replace the Step 20 factors on the calibrated, overlap-discounted contributions. Distinguish new zero weights from Step 15 losses. Freeze the weights before constructing the full references or testing. After selection, use only the union of the underlying readings of positive-weight terms for each sex. Keep shared ingredients even when their own term has zero weight. Refit reconstruction on this panel alone, preserving the selected coefficients. Apply this boundary before checking eligibility, missingness or values and throughout reconstruction, reference building, testing, uncertainty and the calculator. Verify that excluded readings have no effect and cannot produce a score on their own.

Estimate individual agreement for the benchmark from independent measured development visits within each sex and training fold. Record substitutions and zero weights. Never gate eligibility on the size or significance of the estimate. [Calibrate each curve and discount overlap](studies/scoring/README.md) once per sex in development. Fit each multiplier only on pairs where both people have that measurement or all its ingredients, including inside training folds. For partial records keep the same weights and average the missing contributions over plausible readings. Report their joint spread without empirical rescaling. Use every surviving curve for complete and partial records. Do not search for a shorter panel. Compare alternatives on identical people and pairs and disclose any differences in eligible inputs.

For [Step 19](studies/reconstruction/overlap.md), use participants with both biomarkers measured. Preserve every measured score correlation. Estimate only pairs with no joint observations through shared predictors. Recompute coverage by sex within each training split.

Use [one fitted reconstruction model per sex](docs/research-rules.md#unified-database) for the research database, personal scores, uncertainty, validation and age references. Method 2 uses three mixture components for men and five for women, selected by development cross-validation. Use compatible local measurement distributions where available and the development fallback otherwise. Draw each underlying measurement once per possible profile and calculate all combinations from those same inputs.

Condition on examination age for research. For personal scoring integrate over age given the readings, without asking for age or substituting a point estimate. Convert each possible score to years before averaging. Give each participant equal total weight across profiles, including in training, evaluation and the age reference. Keep clusters and strata for uncertainty. Test hidden inputs, pairs and whole studies. Report missing-data bias and coverage. Preserve the released methods for replay.

## Painful losses

Review the entire list of eliminated biomarkers and highlight those whose exclusion a knowledgeable reader would find most surprising, disappointing or consequential. Explain why each failed. Do not impose an arbitrary limit on the number of examples.

## Step 14 reviewer

Run new reviews through `codex exec` with the user's ChatGPT login. Reuse unchanged pairs of readings. Stop if subscription access is unavailable. Never use a paid API without the user's explicit permission for that specific use. A configured key or approval to run a review does not grant that permission.

Use the same [101 accessible sources](research/selection/README.md#sources) in Steps 9 and 14. Omit unavailable sections. Review the actual uncertainty-adjusted scores over measured values, after applying the plateau on the better side of every capacity test. Apply [rule G](docs/research-rules.md#screening) separately by sex. Direct opposing advice suffices. A preference needs corroboration on the same movement. Treat flat segments as neutral and record unstable fits separately. Distinguish support, an uncorroborated preference and silence. A model's opinion cannot supply a contradiction.

Check every combination and every ingredient separately. Hold the other readings at each participant’s measured values. One strict improvement within measured ranges that violates rule G for the ingredient or rewards lost capacity excludes the combination for that sex. Respect formula constraints and plateaus.

Freeze the comparisons, passages, model and settings before two independent, tool-free readings. Use the lightest general-purpose model in the newest available generation that can perform the task at its lowest reasoning setting. Use the first reading for selection and report all differences on repeat. Replay the recorded evidence and responses. Never silently switch models.

## Publication

Keep person-level data, local paths and credentials out of Git. Use synthetic examples. Never transmit or store a visitor's measurements.

In the usual checkout, commit only intended changes with a short message, push directly to `master` and verify the remote commit. Preserve concurrent work. The [release workflow](.github/workflows/paper.yml) handles full checks, UTC versioning, GitHub contributor attribution, generation and byte-for-byte Pages verification. Leave generated release files and the byline to Actions. Verify the run before reporting [publication](docs/publication.md).
