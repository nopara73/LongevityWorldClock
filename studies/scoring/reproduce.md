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

The calibration files contain observed pair counts, fitted multipliers, correlations and the individual benchmarks, including all five training folds. The [score benchmark](../../lwc/stability.py) starts from the individual weights. COBYLA uses initial radius 0.4, tolerance 0.0005 and up to 1,500 evaluations. Keep the best feasible result. Use every Step 14 term for this fit. Keep the same tests at both visits and reconstruct the two visits independently. Freeze the Step 20 factors. The [Step 15 list](finalists.json) reports the positive terms.

1. Use the [influence calculation](../../lwc/spread.py) on those positive terms. Compute each mean absolute gap from measured development contributions before the repeatability adjustment. Include participants without mortality linkage. Use the exact mortality comparisons, age adjustment, expected missing values and paired visit matrices from Step 20.
2. Fit the [constrained objective](../../docs/fitting.md#distributing-influence) starting from the Step 20 weights scaled to unit RMS mortality gap. Use coordinates xⱼ = √Mⱼⱼ wⱼ, analytic gradients, SLSQP, tolerance 1e−11 and a maximum of 1,100 iterations.
3. Require solver success and the unit gap constraint within 1e−9. Treat nonnegative xⱼ up to machine epsilon times dimension times max(x) as numerical zero. Restore the Step 20 zeros, then normalize the factors to mean one across the full Step 14 panel.
4. Check the signed gap, retest movement and influence objective within 1e−9, and recheck the normalized results directly on the pairs. Record the actual C-index. The numerical library can affect a local solution. Apply the final factors once to the original calibrated, overlap-discounted contributions.
5. Apply the frozen factors to the ordinary full reference and evaluate on the same participants. Compare [men’s](visits-men.json) and [women’s](visits-women.json) matched visits, timing and blood-only results. Recheck partial scoring by hiding whole groups of measurements in the later surveys, with and without compatible local comparison data.

The [aggregate comparison](comparison.json) uses the same people and age-adjusted pairs for all nine combinations. The [frozen comparator](../reconstruction/baseline/comparison.json) records a separate 16-way experiment. Its sampling weights, reconstruction and comparison sets differ. Use [the corresponding code](https://github.com/nopara73/LongevityWorldClock/tree/v2027-01-01.5) to reproduce that experiment. Compare the fixed equations directly on common records via the score-baseline entries in [men](performance-men.json) and [women](performance-women.json). The frozen women’s comparator includes estimated VLDL when its inputs are available. Both test groups informed development.
