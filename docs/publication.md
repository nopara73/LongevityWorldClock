# Publishing the research preprint

The [workflow](../.github/workflows/paper.yml) tests contributions on pull requests and on pushes to `master`. It publishes on `master` after a successful push or a manual **Paper and equations** run. A pull request can only run the checks. A newer source commit supersedes a queued one. Release jobs are serialized.

## Publishing the screening study

The [screening decisions](../research/selection/README.md) cover Steps 1–14. Actions verifies the [individual results](../research/selection/results.json) and checks every term and ingredient in the two clocks. The interactive guide at `research/` and `curves/` follows each biomarker through the [positive-weight selection](../studies/scoring/finalists.json) at Step 15 and links to Steps 16–23.

The [mortality supplement](../research/release.json) preserves the earlier association analyses. The deployment retains each archived supplement at `screening/<tag>/`. Use the interactive guide for current selection decisions.

## What a release identifies

* The version is `vYYYY-MM-DD.N` in UTC. The first release on 20 December 2026 reserves 1 and 2 and starts at 3. On every other date numbering starts at 1. The [versioner](../paper/metadata.py) takes the next integer after all matching tags, releases and the previous publication record. It never overwrites a tag.
* The author list comes from GitHub's default-branch contributors and attributed commit authors through the source revision. The latter covers recent contributions while GitHub's list is cached. It includes unique user logins and skips bots and anonymous commits. GitHub attribution records software contributions. It cannot establish agreement with the conclusions, medical responsibility or authorship under a particular journal policy.
* The publication commit contains the version, date, source commit and authors in `paper/release.json`. The byline, PDF metadata and `CITATION.cff` use the same list. The paper links to the tagged files and gives the pre-publication source commit. The `README.md` and the numerical supplements in `docs/` come from the fitted parameter files.
* The [calculator](https://nopara73.github.io/LongevityWorldClock/) and [study browser](https://nopara73.github.io/LongevityWorldClock/research/) follow the latest release. Each release includes a vector PDF, three standalone HTML files and `SHA256SUMS`. Download the calculator, study and mortality evidence HTML files to follow that edition offline. The calculator starts with the choice of a formula. Readers can enter their own measurements or load a fictional example. Calculations run in the browser without sending or storing measurements.
* Publication checks the [fixed curves, panel, coefficients, reference distributions and comparison](../studies/scoring/lock.json). The comparison model retains the [study lock](../results/lock.json) and the separate [reference lock](../results/years-lock.json). The latter binds both tables in years and the reference analysis to the original equations. The [calculation records](../provenance/analysis-inputs.json) verify the methods, candidate identities and output checksums. The release job uses the frozen results, refreshes the versioned links and writes only changed chapters. It never estimates a new clock.

## Checking a change

For a local edit, check the affected text, behavior or layout. Use the [editorial checks](../paper/EDITORIAL.md) for the relevant passages. A preview is useful when you need to see rendering. Actions runs Ruff, the full test suite and a preview before publication.

For changes to evidence or methods, follow the [research rules](research-rules.md) and [rerun affected analyses](reproduce.md#rerun-a-changed-step). Review numerical differences and update dependent claims and tests. Changing a coefficient cannot safely rewrite a scientific conclusion.

## GitHub Pages

Use **GitHub Actions** as the Pages source. The deployment job downloads the three published HTML files and checks their SHA-256 digests against the paper job’s record. It publishes the calculator as `index.html`, the study as `research/index.html` and the evidence as `screening/index.html`, then checks the public pages byte for byte. Both the README and the paper link directly to the live site. The calculator links back to its own version of the paper and formulas.

If only deployment fails, rerun the failed job. It checks the latest release first so retrying an older run cannot replace a newer calculator. The PDF and the downloadable HTML remain available during a Pages outage.

## Rebuild a tagged release

Use Python 3.12 in a clean checkout of the release tag. To generate the paper, calculator and study browser from the frozen aggregates, run

```sh
python -m pip install --require-hashes -r requirements/test.txt
python -m paper.build
```

This checks the generated source files for drift, verifies the fitted-parameter lock, embeds fonts from Matplotlib and writes all four artifacts and their checksums to `output/pdf/`. The builder checks headings, source links, author metadata and a rendered image of every page. No survey records, network access or GitHub token are needed after dependency installation. Compare the files in one release to its own checksum list. Platform differences in PDF libraries can affect bytes.

For an unpublished preview use `python -m paper.build --preview`. It writes only to `output/preview/` and cannot allocate a public version. Before the first release, the preview has an unsigned byline. Later previews use the last publication identity for layout, so use the release assets for citation. The [test suite](../tests/test_publication.py) uses Node.js 22 or later and Python to compare the JavaScript calculator with the independent Python scorer. It also rebuilds both examples from the rounded numbers extracted directly from the PDF.

## If publication fails

The build lists every generated repository page and asset in `output/generated.txt`. The workflow uses this list to stage the publication and checks for unexpected changes. The job tags the generated commit, publishes the files, downloads them again and checks their hashes before pushing the normal fast-forward update to `master`. The repository token prevents a release commit from triggering another release. Concurrent branch changes stop the final push. A failed run can leave a reserved tag or a release without an updated default branch. Inspect the run and the latest commit, fix the cause and run the workflow on current `master`. Leave existing tags in place and let the next run allocate a new sequence number.
