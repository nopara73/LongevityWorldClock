# Comparing the mortality scores

[Why we kept the individual curves](model.md) · [Tests and limitations](performance.md)

Each difference is relative to the simple average, in percentage points with a paired 95% interval. Intervals account for shared participants, sampling clusters and strata. They describe uncertainty conditional on the fitted equations. They omit selection and imputation uncertainty and have no correction for comparing methods. Both test groups informed research decisions.

### Internal test

| Method | Men · C (95% CI) | Δ points | Women · C (95% CI) | Δ points |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.6410 (0.6280–0.6538) | — | 0.6277 (0.6137–0.6416) | — |
| Average of observed scores only | 0.6324 (0.6192–0.6453) | -0.87 (-1.44 to -0.29) | 0.6240 (0.6100–0.6378) | -0.37 (-1.12 to +0.37) |
| Root mean square | 0.6331 (0.6205–0.6455) | -0.80 (-1.12 to -0.47) | 0.6188 (0.6045–0.6329) | -0.89 (-1.20 to -0.59) |
| Overlap discount alone | 0.6438 (0.6311–0.6563) | +0.28 (+0.09 to +0.47) | 0.6298 (0.6156–0.6437) | +0.20 (+0.04 to +0.36) |
| Calibration alone | 0.6429 (0.6302–0.6555) | +0.19 (+0.01 to +0.37) | 0.6322 (0.6182–0.6460) | +0.44 (+0.25 to +0.64) |
| Calibration and overlap discount | 0.6451 (0.6328–0.6572) | +0.40 (+0.12 to +0.69) | 0.6322 (0.6181–0.6460) | +0.44 (+0.15 to +0.73) |

### Later surveys

| Method | Men · C (95% CI) | Δ points | Women · C (95% CI) | Δ points |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.7343 (0.6798–0.7825) | — | 0.6696 (0.5821–0.7468) | — |
| Average of observed scores only | 0.7383 (0.6835–0.7865) | +0.40 (-0.88 to +1.67) | 0.6524 (0.5556–0.7381) | -1.72 (-4.73 to +1.28) |
| Root mean square | 0.7256 (0.6680–0.7766) | -0.87 (-1.73 to -0.01) | 0.6438 (0.5583–0.7210) | -2.59 (-4.30 to -0.87) |
| Overlap discount alone | 0.7380 (0.6828–0.7866) | +0.36 (-0.06 to +0.79) | 0.6792 (0.5893–0.7575) | +0.95 (-0.09 to +2.00) |
| Calibration alone | 0.7310 (0.6768–0.7791) | -0.33 (-0.64 to -0.02) | 0.6862 (0.5911–0.7679) | +1.66 (+0.13 to +3.19) |
| Calibration and overlap discount | 0.7348 (0.6799–0.7833) | +0.05 (-0.61 to +0.70) | 0.6933 (0.5959–0.7761) | +2.37 (+0.29 to +4.45) |

### What differed

We compared a simple average with averaging only measured terms, taking the root mean square of expected curve scores, discounting overlap alone, calibrating alone and combining both adjustments. The first and last rows use identical estimated readings. Their weights differ. The [numerical results](../studies/scoring/comparison.json) include the paired intervals.

### What the two adjustments bought us

Our score minus the comparison score, in C-index percentage points. “Calibrated” omits the overlap discount.

| Panel | Sample | Comparison | Difference (95% CI) |
| --- | ---: | ---: | ---: |
| Men | Internal | mean | +0.40 (+0.12 to +0.69) |
| Men | Internal | calibrated | +0.21 (+0.02 to +0.41) |
| Men | Later | mean | +0.05 (-0.61 to +0.70) |
| Men | Later | calibrated | +0.38 (-0.13 to +0.89) |
| Women | Internal | mean | +0.44 (+0.15 to +0.73) |
| Women | Internal | calibrated | 0.00 (-0.16 to +0.16) |
| Women | Later | mean | +2.37 (+0.29 to +4.45) |
| Women | Later | calibrated | +0.71 (-0.17 to +1.60) |

### Checks on age and coverage

Follow-up is the median in years. The age column uses age alone as a predictor after adjustment. The last column uses the biomarker score. Both columns use the same continuous age adjustment learned in development.

| Panel | Sample | People | Follow-up | Age | Biomarkers |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,442 | 12.4 | 0.4907 | 0.6451 |
| Men | Later | 4,795 | 3.0 | 0.4989 | 0.7348 |
| Women | Internal | 15,006 | 13.6 | 0.4895 | 0.6322 |
| Women | Later | 5,158 | 3.0 | 0.4921 | 0.6933 |

An age-only C-index of 0.50 would indicate perfect balance on that check. Age adjustment cannot make populations interchangeable.
