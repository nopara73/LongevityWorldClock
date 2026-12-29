# Replaying the pre-clock review

The study and both published clocks are pinned in [hold.json](hold.json). While it exists, pushes to master verify the proposed pool and publish its atlas with those exact release assets. No clock training, score-to-years conversion or retrospective changes to the paper run in this mode.

## Public replay

Use Python 3.12 and the repository's [test environment](../../requirements/test.txt). From the repository root on Linux run

```sh
python -m pip install --require-hashes -r requirements/test.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export LWC_GP="$PWD/output-gp.so"
cc -std=c11 -O3 -ffp-contract=off -fPIC -shared research/selection/gp.c -lm -o "$LWC_GP"
python -m research.selection.verify
```

Open `output/selection/index.html` in a browser. The file works offline. Checks include the fast solver against dense covariance calculations, the constrained fit against enumerating every split on small examples, the source register and screening identities, the Step 12 multiplicity calculations, the geometry of every stored score, each frozen request against both responses and both Step 14 correction families. The input tests use the per-protocol statistics in [the released paired observations summary](../../studies/variation/step14.jsonl). The public replay requires neither model access nor participant data.

## Reconstruct the curves

Follow [the data procedure](../reproduce.md) to obtain the same development files. Set `LWC_DATA` to the data root. Reuse the accepted monthly association statistics in [screening.json](../results/screening.json). Obtain scores in a fresh directory.

```sh
python -m research.selection.score .artifacts/new-scores
```

The command builds the measured and extrapolated grid for each estimable association, with one calculation for waist-to-height ratio and relative fat mass. The latter is re-expressed in percent by `research.selection.collect`. The program uses no hand-selected exclusions to decide which scores to fit. The grid is denser in the middle and includes both measured endpoints. For the white-slope limit it uses unique values or a quantile grid. Floating-point duplicates in a grid are collapsed without dropping any observations.

Use `python -m research.selection.collect .artifacts/new-scores --all` in a disposable copy to reassemble the archive. This checks the frozen review inputs, which include exact hashes of the original aggregates. Numerical differences across optimizers, compilers and linear algebra libraries can change these hashes. Compare the full-precision grids, improvements and stability of the cut points before preparing any new review. Never carry a verdict to a changed prompt silently.

## Evidence files

- [Archive](archive.json) records the scope, date, public links and SHA-256 digests of the additional source material. For source 78 each local text bundle has the listed article URLs followed by the numbered rendered lines. On sex-specific pages check the female selector separately. The [register](profiles.jsonl) contains the transcribed facts. For 101 save the linked HTML. The source copies stay in the private archive. The public pages can change, so fetching them today may not reproduce the original bytes. Verify an existing archive with `research.selection.intake.check_archive(folder)`.
- [Inventory additions](discoveries.jsonl) record raw IDs, measurement IDs, ingredients, uses, exclusions and evidence. [Entry decisions](entry.json) supplement the [published Step 9–11 records](../decisions-9-11.jsonl). The internal decision keys in the catalogue start at zero for the inventory. Public step numbers start at one.
- [Aggregates](curves.jsonl) contain the measurement grid, fitted mean loss, uncertainty of the contrast, projected score, the measured slice with exclusive upper index, histogram, protocol direction and fit parameters. No participant rows are published.
- [Review inputs](cases.json) and [request hashes](frozen.json) lock the comparisons. Make both readings only for a newly frozen batch with explicit authorization. `python -m research.selection.reviewer .artifacts/fresh-readings` uses the configured Responses API account and costs money. Use a new empty directory. The answers include request digests and hashed response identifiers.
- [Selection](results.json) binds the inputs, readings, pair-level identities by sex, pooled repeatability data, eligibility and edition changes. To regenerate from the same scores use `python -m research.selection.results .artifacts/new-scores`. To refresh the three Markdown pages run `python -c "from research.selection import atlas,report; report.save(atlas.dataset())"`. Finish with the public replay.
