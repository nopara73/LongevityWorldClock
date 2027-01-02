# Reproduce the combined score

For one profile, install the Python 3.12 analysis dependencies from the [project instructions](../../docs/reproduce.md) and run `python -m lwc.score --sex men --fields`. The file passed with `--input` is a JSON object. For example, `{"grip":50,"other_grip":40}` gives the man’s best grip and the other hand’s best effort. Both help estimate missing readings. Neither grip term receives direct weight in the men’s equation. Omit unmeasured fields. Use `women` for the women’s equation. No personal age, credentials or survey downloads are needed.

The [selection](../../research/selection/README.md) supplies the sex-specific Step 14 identities and score grids. [Weights](weights.json) give the independently calibrated multipliers, discounts, Step 20 and Step 21 factors and final coefficients. The two model files contain the joint reconstruction, rank permutations and age lookup. The offline calculator runs locally. Its release checks compare individual contributions, uncertainty and converted years with Python.

## Refit from the study records

Use the [linked study data](../../docs/reproduce.md) and [protocol-qualified input tables](../reconstruction/adjusted/README.md). Point LWC_DATA at the data directory. Set BLAS, MKL, NumExpr and OpenMP to one thread. Keep participant data private. For faster calibration compile lwc/calibrate.c as a shared library with optimization and floating point contraction disabled. Set LWC_CALIBRATE to that library’s absolute path.

Use an empty private output directory for a new fit. To reproduce the constrained search, compile the concordance accumulator with floating point contraction disabled as well. For example, on Linux run `cc -O3 -ffp-contract=off -fPIC -shared lwc/concordance.c -o "$PWD/rank.so"` and `export LWC_CONCORDANCE="$PWD/rank.so"`. The independent Python implementation checks the final constraint. The input directory contains the participant and recorded measurement files under private-1 and private-2. Within a run the scoring module can resume individual wave checkpoints. Use fresh output after changing data, settings or methods.

```sh
for sex in 1 2
do
  python -m lwc.production "$db" "$out" "$sex"
  python -m studies.reconstruction.clock "$db" "$out" "$sex"
done
python -m studies.reconstruction.export "$db" "$out"
for sex in 1 2
do
  python -m lwc.visit_scores "$db" "$out" "$sex"
  python -m studies.reconstruction.scoring "$db" "$out" "$sex"
  for stage in reference validate reveal offline
  do
    python -m lwc.clock_results "$db" "$out" "$sex" "$stage"
  done
  python -m lwc.visit_audit "$db" "$out" "$sex"
done
python -m lwc.clock_export "$out"
python -m paper.combined_lock
```

The calibration files contain observed pair counts, fitted multipliers, correlations and the individual benchmarks, including all five training folds. The [score benchmark](../../lwc/stability.py) starts from the individual weights. COBYLA uses initial radius 0.4, tolerance 0.0005 and up to 1,500 evaluations. Keep the best feasible result. All Step 14 terms, including those with zero benchmark weight, remain available to the [years search](../../lwc/year_stability.py).

1. Use development retests only. Keep the same tests at both visits. Reconstruct each visit independently using the personal procedure. Build each candidate age map on the development and reference-only participants aged 18–79 in the US survey series. Use the existing annual lookup and apply it to the 2,048 visit profiles before averaging.
2. Start at the score benchmark. Scale coordinates by the SD of each starting contribution across the pooled visits. Use SLSQP with nonnegative bounds, mean one, 30 iterations, tolerance 0.00002 and a budget of 65 distinct objective evaluations including the start. The empirical objective is RMS change in displayed ages. Constrain the development C-index and population SD of between-person mean ages to their score benchmark values or higher.
3. Approximate derivatives only for proposing steps. For the years derivatives, use every eighth profile and a Gaussian kernel of 3% of the visit score SD, at least 1.25 grid ticks. For ranking, use an Epanechnikov kernel within 4.5% of the score SD. Aim proposals slightly inside the feasible region (0.025 years and 0.000004 C-index units). These margins do not change the acceptance criteria.
4. Check the best feasible candidates on the full age lookup and exact concordance. Clear bound residue up to machine epsilon times the panel dimension times the largest factor. Renormalize and verify both constraints again. The local search can vary across numerical libraries. The calibration files record the benchmark weights, both floors, the attained values and solver status. Never fit a second time on just the [positive terms](finalists.json).

### Distribute influence

1. Use [Step 21](../../lwc/spread.py) on positive Step 20 terms. Use measured contributions in development to calculate their mean absolute gaps. Include participants without mortality linkage. Use the exact Step 20 mortality pairs, age adjustment, expected missing contributions, reference profiles and paired visit profiles for the three constraints.
2. In coordinates xⱼ proportional to √Mⱼⱼ wⱼ, fix the sum of x at one. Divide the signed gap and each influence by the trial RMS mortality gap. This implements the [unit-gap objective](../../docs/fitting.md#distributing-influence) regardless of the starting scale.
3. Use SLSQP (tolerance 1e−11, up to 250 iterations per proposal). Approximate the two year statistics locally, using the Step 20 derivatives. Subtract a penalty on squared step length from both predicted margins. Start its coefficient at 100, double it after a rejected proposal and multiply it by 0.75 after an accepted one. Aim 1e−10 inside the signed gap limit. Stop at a step length below 1e−7 or 60 proposals.
4. Clear numerical zeros in x using machine epsilon times dimension times max(x). Restore the Step 20 zeros and rescale factors to mean one across the original panel. Rebuild the exact development age map at every trial. Accept only improvements preserving the actual signed gap, RMS change in years and between-person SD. Check the best feasible trial again with the production lookup and original mortality pairs. Report the C-index. Multiply the starting contributions by the final factors once.
5. Apply the frozen factors to the ordinary full reference and evaluate on the same participants. Compare [men’s](visits-men.json) and [women’s](visits-women.json) matched visits, timing and blood-only results. Recheck partial scoring by hiding whole groups of measurements in the later surveys, with and without compatible local comparison data.

The [aggregate comparison](comparison.json) uses the same people and age-adjusted pairs for all nine combinations. The [frozen comparator](../reconstruction/baseline/comparison.json) records a separate 16-way experiment. Its sampling weights, reconstruction and comparison sets differ. Use [the corresponding code](https://github.com/nopara73/LongevityWorldClock/tree/v2027-01-01.5) to reproduce that experiment. Compare the fixed equations directly on common records via the score-baseline entries in [men](performance-men.json) and [women](performance-women.json). The frozen women’s comparator includes estimated VLDL when its inputs are available. Both test groups informed development.
