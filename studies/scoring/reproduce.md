# Reproduce the combined score

For one profile, install the Python 3.12 analysis dependencies from the [project instructions](../../docs/reproduce.md) and run `python -m lwc.score --sex men --fields`. The file passed with `--input` is a JSON object. For example, `{"grip":50,"other_grip":40}` gives the man’s maximum and combined grip. Omit unmeasured fields. Use `women` for the women’s equation. No personal age, credentials or survey downloads are needed.

The [selection](../../research/selection/README.md) supplies the sex-specific step 14 identities and score grids. [Weights](weights.json) give the independently calibrated multipliers, discounts and normalized coefficients. The two model files add development transforms, covariance matrices and yearly lookups. The browser and Python implementation use the same weighted sum and 13 quadrature nodes. Their reproducible normal draws use different random generators, so missing-data standard deviations can differ slightly.

## Refit from the study records

Use an isolated copy with the [linked study data](../../docs/reproduce.md) and the same upstream screening and private measurement tables. Point LWC_DATA at its data directory. Check the people, values and weights digests against [the comparison](comparison.json). Set OpenBLAS, MKL, NumExpr and OpenMP to one thread per worker. Keep all participant data private.

1. Run `python -m lwc.combined_calibration` to re-estimate every multiplier and discount, check the recorded weights and verify measured pair counts in development and each training fold. Calibration uses only pairs with both readings available for that biomarker. The overlap calculation includes estimated scores. For faster calibration, compile lwc/calibrate.c as a shared library with optimization, floating point contraction disabled and libm. Set LWC_CALIBRATE to the resulting absolute path. The default implementation uses NumPy and SciPy.
2. Run `python -m lwc.combined_study` for the development transforms, reference simulation and score-to-year maps. Each sex uses its own fixed seed. A proposal for a missing pair of grip quantities can be drawn conditional on a nonnegative difference between hands before enforcing the remaining restrictions. Draws preserve recorded ingredients.
3. Run `python -m lwc.combined_validation` to evaluate the internal and later tests. We use the same frozen development age adjustment for all 16 comparisons. The additional check refits age adjustment on the eligible development sample. For a change confined to calibration, `--refresh-calibration` updates methods 15 and 16 and their paired contrasts after checking the samples and simple average. [All methods and intervals](../../docs/full-results.md).
4. Review numerical differences before refreshing the calculation lock. The optional benchmark and masking experiments are preserved as aggregate results. Their participant-level predictions are private. The release check replays the fitted formula, checks the exact identity of every term and field, validates the score comparisons and exercises both calculators.

The first three commands accept 1 for men, 2 for women or both numbers. A change to the eligible set or score functions requires a new development fit and repeating affected experiments. A fixed curve multiplier cannot be transferred to a different input or target.

## Earlier fit

The [previous analysis](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-29.1) supplies the different-panel comparison. Its underlying data preparation and evidence are retained in the repository. To run those archived formulas explicitly, pass `--family primary` or `--family common` to the scoring command with the corresponding complete profile.
