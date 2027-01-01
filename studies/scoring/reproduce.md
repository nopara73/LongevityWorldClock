# Reproduce the combined score

For one profile, install the Python 3.12 analysis dependencies from the [project instructions](../../docs/reproduce.md) and run `python -m lwc.score --sex men --fields`. The file passed with `--input` is a JSON object. For example, `{"grip":50,"other_grip":40}` gives the man’s maximum and combined grip. Omit unmeasured fields. Use `women` for the women’s equation. No personal age, credentials or survey downloads are needed.

The [selection](../../research/selection/README.md) supplies the sex-specific step 14 identities and score grids. [Weights](weights.json) give the independently calibrated multipliers, discounts and normalized coefficients. The two model files contain the joint reconstruction, rank permutations and age lookup. The offline calculator runs locally. Its release checks compare individual contributions, uncertainty and converted years with Python.

## Refit from the study records

Use the [linked study data](../../docs/reproduce.md) and [protocol-qualified input tables](../reconstruction/adjusted/README.md). Point LWC_DATA at the data directory. Set BLAS, MKL, NumExpr and OpenMP to one thread. Keep participant data private. For faster calibration compile lwc/calibrate.c as a shared library with optimization and floating point contraction disabled. Set LWC_CALIBRATE to that library’s absolute path.

Use an empty private output directory for a new fit. The input directory contains the participant and recorded measurement files under private-1 and private-2. Within a run the scoring module can resume individual wave checkpoints. Use fresh output after changing data, settings or methods.

```sh
for sex in 1 2
do
  python -m lwc.production "$db" "$out" "$sex"
  python -m studies.reconstruction.clock "$db" "$out" "$sex"
  python -m studies.reconstruction.scoring "$db" "$out" "$sex"
  for stage in reference validate reveal offline
  do
    python -m lwc.clock_results "$db" "$out" "$sex" "$stage"
  done
done
python -m studies.reconstruction.export "$db" "$out"
python -m lwc.clock_export "$out"
python -m paper.combined_lock
```

The calibration files contain observed pair counts, fitted multipliers, correlations and final weights, including all five training folds. The clock module creates private joint profiles and verifies every participant and measurement. The same development fit supplies every personal estimate. The scoring checks use the actual test participants, then hide whole groups within each participant in the later waves. The offline check repeats those masks on development reference procedures without local data.

The [aggregate comparison](comparison.json) uses the same people and age-adjusted pairs for all six combinations. The [frozen comparator](../reconstruction/baseline/comparison.json) records a separate 16-way experiment. Its sampling weights, reconstruction and comparison sets differ. Use [the corresponding code](https://github.com/nopara73/LongevityWorldClock/tree/v2027-01-01.5) to reproduce that experiment. Compare the fixed equations directly on common records via the score-baseline entries in [men](performance-men.json) and [women](performance-women.json). The frozen women’s comparator includes estimated VLDL when its inputs are available. Both test groups informed development.
