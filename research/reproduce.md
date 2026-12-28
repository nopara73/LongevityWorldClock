# Reproduce the survival study

These instructions end at Step 13. [Start with the worked example](../docs/screen.md) to follow the calculation without software.

## Verify the published results without individual data

Use the screening tag and full Git history, including the clock tag recorded in [release.json](release.json). From the repository root, use Python 3.12 in a fresh environment.

```sh
python -m pip install --require-hashes -r requirements/test.txt
python -m research.verify
python -m research.publish --check
```

The checks reconcile all eligible biomarker and sex combinations, every monthly statistic, the two multiplicity families, the medical decisions, the worked example and the clock lock. The [release record](release.json) identifies the version and the source revision used to generate the paper and reader. The downloadable assets are covered by that release’s SHA256SUMS.

## Source library

The [source register](sources.md) distinguishes the main work, partial material, excerpts and unavailable works. The [manifest](source-access.json) pins the URL, date, byte length, SHA-256, retrieval route and indexed text hash of every archived file. Permanent IDs come from the [acquisition register](../evidence/documents.jsonl). Only the [active texts](accessible.py) enter the two recommendation checks. An unavailable section contributes no evidence. The date and hash identify the retrieved edition of an undated web page. The [new inventory entries](discoveries.jsonl) and [decisions for Steps 9–11](decisions-9-11.jsonl) are generated from this edition’s register. The full clock uses the retained list from this screening release. The original acquisition records remain available for provenance. The [permitted copies](open/README.md) carry their own licenses. Keep other full texts outside Git.

```sh
python -m research.archive --fetch
python -m research.archive --check
python -m research.archive --find "ovulation" --doc 71
```

Use `--doc` to limit any command to one source. The downloader saves publicly accessible files and checks their identities. A changed file, unavailable page or different text extraction will leave a gap. A browser capture requires the visible text from the registered article, including expanded lists. Use the permitted publisher export for licensed access. The library stores each file by source number and the first 18 characters of its hash. Record any lawful manual capture with `research.archive.stash`, preserving its URL, capture date and route. Do not replace a missing work with its landing page.

Search returns the file identifier, page or starting second where available, character offset and surrounding text. For PDFs we used pdftotext or pypdf. For the two recordings we decoded mono audio at 16 kHz with ffmpeg and transcribed it locally with faster-whisper base.en, CPU int8, English, beam size one and no previous-text conditioning. Timestamps locate the sound. Check names and ambiguous abbreviations against the recording. Transcripts can introduce errors.

[Step 9 decisions](recommendations.md) include passage locations. The [screening register](guidelines.py) applies the documented assessments to each individual definition and checks continuity into the [linked records](../results/availability.json). The medical comparison uses [directional extracts](passages.py). Check changed sources manually before making a new manifest. Replaying the saved conclusions cannot reveal omissions in a source search.

## Recreate the analysis

Use an isolated copy. The commands below write aggregate results. Keep individual records private. Follow the [source access instructions](../docs/reproduce.md#rebuild-from-the-public-sources) through the download and verification of the originals. Stop before the full clock runner.

If you have no verified Step 11 tables with the examination ages from this source revision, prepare them from the original files in that copy. These commands end with the availability check.

```sh
python -m lwc.waveform
python -m lwc.measure
python -m lwc.age
git diff --exit-code -- evidence results
```

The [measurement loader](../lwc/measure.py) retains age at the examination in months or fractions of a year when available. Completed years still determine eligibility and the existing development split. The [screening loader](cohort.py) uses only development records, including the correct date for each test with a later time origin.

Compile the [refitting routine](refit.c) with a C11 compiler. Use a single numerical thread per process. On Linux, for example,

```sh
mkdir -p .artifacts
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
export LWC_REFIT="$PWD/.artifacts/refit.so"
cc -std=c11 -O3 -ffp-contract=off -fPIC -shared research/refit.c -o "$LWC_REFIT" -lm
```

On Windows with Zig on the path, use PowerShell instead.

```powershell
New-Item -ItemType Directory -Force .artifacts
$env:OPENBLAS_NUM_THREADS="1"
$env:MKL_NUM_THREADS="1"
$env:OMP_NUM_THREADS="1"
$env:LWC_REFIT="$PWD/.artifacts/refit.dll"
zig cc -std=c11 -O3 -ffp-contract=off -shared research/refit.c -o "$env:LWC_REFIT"
```

For an update, point `LWC_DATA` at the verified preparation and use a new private directory. Omit `--previous` on the first run. Keep the directory and its `dependencies.json` together.

```sh
python -m research.update .artifacts/pooled --previous .artifacts/previous
```

The [update runner](update.py) checks each biomarker and sex against the people, observations, design, protocol, method and settings used in that calculation. It verifies output checksums before copying anything. A different follow-up record can change the duration search while leaving the readings at the winning month unchanged. In that case the smooth can carry over. The uncertainty calculation has a separate check for assay limits.

Complete the [Step 13 comparison](#reproduce-the-step-13-judgments) before assembling changed results. Run the commands below from `research.results` onward. The assembly corrects for the full family of tests in each sex, even if a single p-value changed. The calibration checks already ran, so omit the two commands with `--case`.

For a full independent reproduction, use a new directory and start from the top of this block. Resume the individual low-level commands in place only when nothing affecting their inputs has changed. Each biomarker and sex has its own fixed random stream.

```sh
python -m pytest -q tests/test_duration.py
python -m research.run .artifacts/pooled
python -m research.estimate .artifacts/pooled
python -m research.rms .artifacts/pooled
python -m research.rms_fit .artifacts/pooled
python -m research.results .artifacts/pooled --out research/results
python -m research.example .artifacts/pooled research/results/grip.json
python -m research.audit .artifacts/pooled --out research/results/audit.json
python -m research.calibrate .artifacts/pooled --case synthetic
python -m research.calibrate .artifacts/pooled --case grip_design
python -m research.calibrate .artifacts/pooled --out research/results/calibration.json
python -m research.verify
git diff --stat -- research/results
```

The optional `--early` flag on `research.estimate` lets the observed fits run while the shuffles finish. Each fit is checked against the complete search before use. It cannot change the month or the p-value. An unchanged reproduction replays the published Step 13 readings.

The [constrained solver](smoothing.py) keeps curvature and slope as separate variables to handle closely spaced knots. If the predictor–corrector steps do not converge in 70 iterations it takes shorter, centered Newton steps on the same problem with the same tolerance. A fit that still fails stops the run. We do not discard extreme readings or replace a failed fit with a straight line.

[Monthly results](results/months.jsonl) retain the two-term regression diagnostics for the search. In the [decisions](results/screening.json), `model.screen` holds the same diagnostics at the selected duration. The reported `winning.partial` and `winning.r2` use the constrained smoothing spline. The [grip illustration](results/grip.json) stores only grouped summaries. The [arithmetic check](results/audit.json) uses a separate interpolation basis. The [null checks](results/calibration.json) use synthetic measurements.

### Read the fitted association

For a fitted example, subtract the expected reading at the reference age using `research.implications.expected`. Work in the units of the measurement. Use `research.curves.predictions` on `model.smooth` to obtain the difference in months lived and its approximate interval. The default reference is zero deviation. For a comparison of two readings, supply the second deviation as the reference. Differences between age-relative readings apply at the same age. Limit absolute examples to the [illustrated range](methods.md#translating-the-curve-into-readings).

For example, compare grips of 50 and 40 kgf in men aged 60 using the published aggregates.

```python
from lwc.files import read_json
from research.curves import predictions
from research.implications import expected
from research.results import DATA

tests = read_json(DATA / "screening.json")["tests"]
r = next(v for v in tests if (v["metric"], v["sex"]) == (53, 1))
model = r["model"]
average = expected(model, 60)
gap, low, high = predictions(model["smooth"], 50 - average, reference=40 - average)
print(r["winning"]["month"], gap, low, high)
```

The first number is the follow-up duration. A positive gap means more time lived at 50 kgf. Compare the two readings directly because both use the same fitted curve. Subtracting the limits of two separate bands would discard their covariance. The best fitted value can occur at an endpoint without evidence that it outperforms adjacent readings.

The vectors `x`, `y` and `slope` encode a cubic Hermite approximation in the original measurement units and months. The grid contains aggregate positions, including zero and any interior peak. The individual knots remain private. The columns of `factor` encode the covariance of pilot estimates on `nodes`. Subtract the interpolated rows before taking their Euclidean norm to obtain the standard error of a difference. The [methods](methods.md#reading-the-two-sides) describe the limits of these comparisons.

Investigate any differences. Compiler, BLAS and platform changes can affect final digits. Compare participant counts, supported months, winning month, statistics, exceedance counts and both decisions before attributing a difference to rounding. A changed verdict needs investigation even when the final counts agree.

### Recreate the loss score

For each fitted association, `research.rms` saves the local reference interval. Then `research.rms_fit` recovers the joint age coefficients and the sampling error of the full mean from the private records. The release contains only aggregate quantities. To inspect grip at age 40 using the example above, run

```python
from research.rms import curve, mean_se

c = curve(model, age=40)
print(c.x[0], c.x[-1], c.minimum())
print(mean_se(model, 45, age=40), c.at(45))
```

Use the original measurement units. Relative fat mass shares the waist-to-height fit and uses its ratio scale. A reference age is for research illustrations only. Evaluating outside the returned range raises an error. A graph zoom must crop the existing curve without refitting it.

The [full-mean influence](rms_fit.py) includes all age terms. Write $Q$ for the orthonormal age design, $A$ for its smoothed columns, $h$ for the transformed age row and $v$ for the smoother weights at a deviation from the age trend. The joint weights are $J=v+(Q-A)(I-Q^T A)^{-1}(h^T-Q^T v)$. We check the fitted pilot mean against $J^T y$. We multiply weights by the unrestricted residuals in months and use the stratum-centered sampling-unit totals. A QR decomposition stores coordinates in the span of the age influences and the norm of the perpendicular part. This preserves the full norm at any age without disclosing participant or cluster contributions.

We use 257 evenly spaced locations plus the uncertainty nodes of the survival fit, merging numerical duplicates. We interpolate the standard errors with a shape-preserving cubic. The [bounded calculation](bounded.py) integrates relative to the largest density on the feasible interval. It works even when the probability of landing inside it is too small to compute directly. The 2,049-point grid for the [final score](rms.py) includes both ends. We minimize the sum of squared differences with unit weight per point, break ties at the earliest split, and check the interpolated derivative at both ends and any interior extremum of every piece. The [tests](../tests/test_rms.py) compare the result with direct fits at every split.

## Reproduce the Step 13 judgments

The [source register and search limits](sources.md) and [passage extracts](passages.py) supply the comparison. The passages are curated. Replaying both sets of answers reproduces the comparison of those extracts, without repeating the document search. Review the actual ranges, population, protocol and directional recommendations before freezing new inputs. Every conflict must identify a supporting passage in the register.

The [frozen plan](review-plan.json) identifies the prompt, settings and fingerprint of every request before judging. The [primary](judgments.jsonl) and [repeat](repeat.jsonl) registers each contain one record per qualifying biomarker. Each includes the eligible sexes, exact joint input and separate answers and explanations. Only **opposite** in the primary register excludes an association. **Aligned** and **silent** remain distinct. The repeat measures agreement only. The age references, fit identifiers and aggregate bounds stay separate from the request. The [request specification](review.py) restricts the response to eligible sexes, disables tools and sends no conversation history. The model was GPT-6.3 Astra with low reasoning. The API returned the same identifier without a dated snapshot. A model name alone cannot guarantee identical future answers.

The normal commands above reconstruct each prompt and replay the recorded answers. They require no API credentials. The [medical checks](medical.py) detect changed curves, altered prompts, duplicate response receipts, missing judgments and extra cases. Each receipt is a hash of a response identifier. It checks distinctness within the register and does not authenticate the service.

Only to run a **new batch** of judgments, freeze the [model choice](../docs/research-rules.md) before the first request, make a new empty directory, and prepare aggregate cases from the Step 12 checkpoints. The separate `ask` command uses an authorized OpenAI API key in `OPENAI_API_KEY` and incurs charges. Keep its output separate from a released register.

```sh
python -m research.review prepare .artifacts/pooled .artifacts/new-review/cases
python -m research.review freeze .artifacts/new-review/cases --plan .artifacts/new-review/plan.json
python -m research.review ask .artifacts/new-review/cases .artifacts/new-review/answers --plan .artifacts/new-review/plan.json --run primary
python -m research.review ask .artifacts/new-review/cases .artifacts/new-review/answers --plan .artifacts/new-review/plan.json --run repeat
python -m research.review collect .artifacts/pooled .artifacts/new-review/answers/primary .artifacts/new-review/judgments.jsonl
python -m research.review collect .artifacts/pooled .artifacts/new-review/answers/repeat .artifacts/new-review/repeat.jsonl
```

For an update that leaves some comparisons intact, run `python -m research.review replay .artifacts/new-review/cases .artifacts/new-review/answers --plan .artifacts/new-review/plan.json` after freezing and before either call to `ask`. The current registers must still hold the previous released readings. This copies both readings together only when the fitted association, numerical comparisons, passages and request are identical. A changed comparison receives two new readings. The [edition comparison](changes.md) identifies them.

Each biomarker uses a stateless request per pass. The repeat reads only the frozen cases and checks that the primary files exist. It cannot see their contents. Resuming a pass skips its completed entries. A pending record signals an interrupted call. Investigate before resuming. Never request another verdict to resolve disagreement. The checks require complete, identical inputs and distinct response receipts across both runs.

For an unfinished Step 12, `prepare --settled-only` can preview descriptions when the same sexes pass whether all outstanding p-values are zero or one. Prepare the complete set and freeze every request before judging.

## Generate a preview

With verified study outputs, `python -m research.publish --preview` writes a preview under `output/screening`. Only a deliberate research revision uses `python -m research.publish --pin` to bind verified aggregates to the clock tag. GitHub Actions [publishes the screening](../docs/publication.md#publishing-just-the-mortality-study) separately. [Compare the two screens](changes.md).
