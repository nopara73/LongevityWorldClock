# Replaying the screening

The [comparison release](baseline.json) identifies the historical scores. The [current panel](../../studies/scoring/README.md) uses the Step 14 sets and score functions together.

## Public replay

Use Python 3.12 and the repository's [test environment](../../requirements/test.txt). From the repository root on Linux run

```sh
python -m pip install --require-hashes -r requirements/test.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export LWC_GP="$PWD/output-gp.so"
cc -std=c11 -O3 -ffp-contract=off -fPIC -shared research/selection/gp.c -lm -o "$LWC_GP"
python -m research.selection.verify
```

Open `output/selection/index.html` in a browser. The file works offline. Checks include the fast solver against dense covariance calculations, the constrained fit against enumerating every split on small examples, the source register and screening identities, the Step 12 [retest and ingredient counts](retests.json), the Step 13 multiplicity calculations, the geometry of every stored score, each frozen request against both responses and the Step 14 ingredient checks. The public replay requires neither model access nor participant data.

The Step 13 register checksum rounds only the endpoints of the simulation error intervals to ten decimal places. The binomial solver can differ in its last digits across platforms. All calculations retain full precision, including the adjusted p-values and selection decisions.

## Step 2 identities

The [grouping decisions](identities.py) link each original name, proposal and measurement ID to the reading we screened. The [entry ledger](entry.json) records these links under `merges`. Follow the original names in the guide to see each formula. A restriction on a calculated value does not restrict the underlying measurement.

The [earlier release](https://github.com/nopara73/LongevityWorldClock/tree/v2027-01-01.5/research/selection) counted the FEV₁ quotient and uncorrected arm muscle area separately through Step 10. Neither entered the mortality tests. It also tested estimated VLDL cholesterol separately from fasting triglycerides. The estimate used only fasting readings below 400 mg/dL and qualified in women.

For the current screen, [reassemble the tests](collect.py) from the original searches. Keep the full fasting protocol. Recalculate the multiple-testing corrections by sex, including the simulation intervals. Recalculate the timing corrections for the [hazard ratios](hazards.py) on those same families. The complete curve archive and both sets of frozen readings remain available to reproduce the earlier decisions. Only active tests enter the current results, agreement counts and guide. Run `python -m research.selection.results` to rebuild the ledger from the [paired data register](retests.json). Run `python -m research.selection.retests` with the original retest files to recreate that register. The [whole-clock fit](../../studies/scoring/reproduce.md) supplies Step 15.

## Risk-weighted ApoB

The [source record](rwapob.json) lists the two published equations’ protocols, the alternative assumptions about Lp(a) mass, the related readings and the aliases. [Replay the early decisions](rwapob.py) with the same selection commands as for the other discoveries. The [inventory and decisions](entry.json) include the raw and measurement IDs, units, inputs, sources and both sex-specific availability checks. The public replay uses aggregate counts.

To repeat the private search, first verify the [original library](../reproduce.md) and [extensions](#evidence-files). The S-ApoB profile in source 78 contains the recommendation. Use its link only to identify the calculation. The separate private copy in `local/guidelines/extended-78/RW-ApoB.txt` starts with the calculator URL followed by numbered rendered lines 0–200, with LF endings. Save the [meta-analysis supplement](https://doi.org/10.1093/eurjpc/zwag547) unchanged as `local/zwag547_supplementary_data.docx`. The source record gives the checksums and access limits.

With the [study files](../../docs/reproduce.md#rebuild-from-the-public-sources) in place, run `python -m research.selection.rwapob_audit` from the repository root. Inspect the matched passages and laboratory fields. This search covers dictionaries and headings, including the first ten rows of each workbook sheet, so cryptic or unlabelled fields can escape it. For NHANES III the replay checks the full laboratory file by person and phase, removes missing codes and repeats the overlap check by sex after linking age at examination and mortality follow-up. Public repositories and access terms can change. See [the cohort search](sources.md#risk-weighted-apob) for the limits of this result.

## Reconstruct the hazard ratios

With the same development files and `LWC_DATA` as below, write a fresh aggregate file to an unused path.

```sh
python -m research.selection.hazards output/hazards.jsonl
```

Compare with [hazards.jsonl](hazards.jsonl) by metric and sex. Compare floating-point values with numerical tolerance across platforms. Each row records the window, counts, reference, spline coefficients and covariance of the two measurement coefficients, a shared fit identifier or the reason estimation failed. The early and late fits share the full-period spline basis. The public replay checks identities, windows, intervals, timing tests and their correction. It also checks the likelihood and uncertainty against explicit risk sets and independent perturbations of sampling-unit weights. No clock training is involved.

## Reconstruct the curves

Follow [the data procedure](../reproduce.md) to obtain the same development files. Set `LWC_DATA` to the data root. Reuse the accepted monthly association statistics in [screening.json](../results/screening.json). Obtain scores in a fresh directory.

```sh
python -m research.selection.score .artifacts/new-scores
```

The command builds the measured and extrapolated grid for each estimable association, with one calculation for waist-to-height ratio and relative fat mass. The latter is re-expressed in percent by `research.selection.collect`. The program uses no hand-selected exclusions to decide which scores to fit. The grid is denser in the middle and includes both measured endpoints. For the white-slope limit it uses unique values or a quantile grid. Floating-point duplicates in a grid are collapsed without dropping any observations.

Use `python -m research.selection.collect .artifacts/new-scores --all` in a disposable copy to reassemble the archive. This checks the frozen review inputs, which include exact hashes of the original aggregates. Numerical differences across optimizers, compilers and linear algebra libraries can change these hashes. Compare the full-precision grids, improvements and stability of the cut points before preparing any new review. Never carry a verdict to a changed prompt silently.

## Reconstruct the ingredient checks

Use the same development files, sex, chosen duration, assay rules and measured score grid as the corresponding curve. Run `python -m research.selection.sweep` with `LWC_DATA` set. The program checks sample sizes, bounds and each reconstructed combination against the original values. The table-based LDL estimate retains its original rounding. No individual records are written.

[The input lock](input-lock.json) binds the formula inputs and capacities to the original review and [additional passages](input-passages.json). The command `python -m research.selection.input_review` verifies the lock. Only a new, authorized interpretation needs `--live <empty-directory>`. Both replies are saved independently. The public replay checks each request against its receipts.

[Aggregate comparisons](sweeps.json) store the frequency of each pattern of improving intervals per input. Each interval records the direction in input units, the first and last open bands between sorted source limits and whether weight-maintenance guidance applies. Endpoints touching a boundary do not cross it. The same interval must support both parts of a corroborated conflict. [Replay](parts.py) preserves the order of the limits and never joins intervals from different profiles. The [synthetic examples](illustrations.json) are verified after selection and cannot change it.

## Evidence files

- [Archive](archive.json) records the scope, date, public links and SHA-256 digests of the additional source material. For source 78 each local text bundle has the listed article URLs followed by the numbered rendered lines. On sex-specific pages check the female selector separately. The [profile register](profiles.jsonl) covers 78. [Passages](passages.jsonl) include the illustrated classification for 102. For 101 save the linked HTML. For 102 save the one-page ACCINS1152 PDF as `beachbody.pdf`. The local `beachbody.search` includes both charts transcribed from the image layer as well as the searchable text. Compare the illustrated bins with the PDF itself. The source copies stay in the private archive. The public pages can change, so fetching them today may not reproduce the original bytes. Verify an existing archive with `research.selection.intake.check_archive(folder)`.
- [Inventory additions](discoveries.jsonl) record raw IDs, measurement IDs, ingredients, uses, exclusions and evidence. [Entry decisions](entry.json) supplement the [published Step 9–11 records](../decisions-9-11.jsonl). The internal decision keys in the catalogue start at zero for the inventory. Public step numbers start at one.
- [Aggregates](curves.jsonl) contain the measurement grid, fitted mean loss, uncertainty of the contrast, projected score, the measured slice with exclusive upper index, histogram, protocol direction and fit parameters. No participant rows are published.
- [Review inputs](cases.json) contain the improving intervals, measurement context and curve hashes. [Passages](passages.jsonl) records one batch per biomarker per line, including source locators, proposal types, boundaries, applicability, and, for the archive search, the file digest and normalized character offsets. The [instructions](instructions.txt), [comparison types](kinds.json) and request builder in [reviewer.py](reviewer.py) regenerate the exact tool-free requests in [the lock](frozen.json).
- The base comparison, additional limits, population context and corpus search precede the single-site chart. The first four batches reuse verified pairs of independent readings. Both readings of the chart use only source 102. Each answer is tied to its request digest and a distinct receipt. A proposed interpretation is accepted when the corresponding answer is yes. The batch and biomarker identify the request. Codes r1, r2 and so forth follow the order of distinct proposals across the listed groups. Repeated proposals share an answer. Free-text leads do not enter the decision algorithm.
- [Rule G](conflicts.py) checks overlap in the same direction. A boundary equal to an endpoint alone is insufficient. The [results](results.json) list each case’s decisive spans and zero-based references to the ordered proposals for that sex across batches. The [earlier screening snapshot](prior.json) holds the input sets used for the change tables and the checksum of its committed results.
- To replay from the stored curves run `python -m research.selection.results`, then `python -c "from research.selection import atlas,report; report.save(atlas.dataset())"` and the public verification above. No model calls are needed. Recompute both Step 13 testing families on every change of membership. Check the sex-specific Step 14 decisions against the new families.
- For authorized new readings, archive superseded locks, update the passages and verify the proposed requests first. Both `python -m research.selection.reviewer .artifacts/fresh-readings` and the ingredient review with `python -m research.selection.input_review --live .artifacts/fresh-inputs` use [Codex with your ChatGPT login](../reproduce.md#reproduce-the-step-13-judgments). They consume Codex usage and stop if ChatGPT access fails. Neither command accepts an API key.
- An empty folder sends every request twice. To reuse unchanged readings, store the exact pair as `1-<request digest>.json` and `2-<request digest>.json` in the corresponding folder. Never reuse a response to a different request or replace a disputed answer.
