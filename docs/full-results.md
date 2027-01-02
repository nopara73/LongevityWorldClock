# Comparing the mortality scores

[Why we kept the individual curves](model.md) · [Tests and limitations](performance.md)

Each difference is relative to the simple average, in percentage points with a paired 95% interval. Intervals account for shared participants, sampling clusters and strata. They describe uncertainty conditional on the fitted equations. They omit selection and imputation uncertainty and have no correction for comparing methods. Both test groups informed research decisions.

### Internal test

| Method | Men · C (95% CI) | Δ points | Women · C (95% CI) | Δ points |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.6405 (0.6275–0.6533) | — | 0.6288 (0.6148–0.6427) | — |
| Average of observed scores only | 0.6315 (0.6184–0.6444) | -0.90 (-1.47 to -0.34) | 0.6246 (0.6105–0.6384) | -0.43 (-1.19 to +0.34) |
| Root mean square | 0.6327 (0.6201–0.6451) | -0.78 (-1.09 to -0.48) | 0.6197 (0.6054–0.6338) | -0.92 (-1.22 to -0.61) |
| Overlap discount alone | 0.6429 (0.6302–0.6553) | +0.24 (+0.05 to +0.42) | 0.6309 (0.6168–0.6448) | +0.21 (+0.04 to +0.37) |
| Calibration alone | 0.6424 (0.6297–0.6550) | +0.19 (+0.02 to +0.37) | 0.6328 (0.6188–0.6466) | +0.39 (+0.19 to +0.60) |
| Calibration and overlap discount | 0.6442 (0.6319–0.6564) | +0.37 (+0.08 to +0.66) | 0.6329 (0.6189–0.6467) | +0.41 (+0.11 to +0.70) |
| Individual repeatability weights | 0.6443 (0.6317–0.6567) | +0.38 (+0.12 to +0.64) | 0.6320 (0.6180–0.6457) | +0.31 (+0.06 to +0.57) |
| Whole-clock repeatability | 0.6438 (0.6310–0.6564) | +0.33 (-0.04 to +0.70) | 0.6314 (0.6175–0.6450) | +0.25 (-0.14 to +0.64) |

### Later surveys

| Method | Men · C (95% CI) | Δ points | Women · C (95% CI) | Δ points |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.7331 (0.6778–0.7819) | — | 0.6749 (0.5886–0.7508) | — |
| Average of observed scores only | 0.7373 (0.6821–0.7860) | +0.43 (-0.86 to +1.72) | 0.6580 (0.5663–0.7392) | -1.70 (-4.72 to +1.33) |
| Root mean square | 0.7248 (0.6666–0.7763) | -0.82 (-1.67 to +0.03) | 0.6473 (0.5644–0.7222) | -2.76 (-4.50 to -1.02) |
| Overlap discount alone | 0.7366 (0.6805–0.7860) | +0.36 (-0.11 to +0.83) | 0.6873 (0.5989–0.7639) | +1.24 (+0.29 to +2.18) |
| Calibration alone | 0.7300 (0.6753–0.7786) | -0.30 (-0.62 to +0.02) | 0.6910 (0.5988–0.7702) | +1.61 (+0.20 to +3.01) |
| Calibration and overlap discount | 0.7332 (0.6778–0.7822) | +0.02 (-0.68 to +0.72) | 0.6997 (0.6061–0.7792) | +2.48 (+0.68 to +4.28) |
| Individual repeatability weights | 0.7311 (0.6744–0.7812) | -0.19 (-0.87 to +0.49) | 0.6971 (0.6059–0.7750) | +2.22 (+0.50 to +3.94) |
| Whole-clock repeatability | 0.7260 (0.6652–0.7794) | -0.71 (-2.12 to +0.70) | 0.6918 (0.6053–0.7666) | +1.69 (-0.41 to +3.78) |

### What differed

We compared a simple average with averaging only measured terms, taking the root mean square of expected curve scores, discounting overlap alone, calibrating alone, adding the overlap discount and using either individual or whole-clock repeatability. The first and last rows use identical estimated readings. Their weights differ. The [numerical results](../studies/scoring/comparison.json) include the paired intervals.

### Changes in mortality ranking

Our score minus the comparison score, in C-index percentage points. “Calibrated” uses only the mortality multipliers. “Overlap” adds the overlap discount. “Individual” also weights each score by its own repeatability.

| Panel | Sample | Comparison | Difference (95% CI) |
| --- | ---: | ---: | ---: |
| Men | Internal | mean | +0.33 (-0.04 to +0.70) |
| Men | Internal | calibrated | +0.14 (-0.20 to +0.47) |
| Men | Internal | individual | -0.05 (-0.30 to +0.20) |
| Men | Internal | overlap | -0.04 (-0.40 to +0.31) |
| Men | Later | mean | -0.71 (-2.12 to +0.70) |
| Men | Later | calibrated | -0.41 (-1.76 to +0.94) |
| Men | Later | individual | -0.52 (-1.71 to +0.68) |
| Men | Later | overlap | -0.73 (-2.19 to +0.73) |
| Women | Internal | mean | +0.25 (-0.14 to +0.64) |
| Women | Internal | calibrated | -0.14 (-0.51 to +0.23) |
| Women | Internal | individual | -0.06 (-0.36 to +0.24) |
| Women | Internal | overlap | -0.16 (-0.54 to +0.23) |
| Women | Later | mean | +1.69 (-0.41 to +3.78) |
| Women | Later | calibrated | +0.08 (-1.62 to +1.78) |
| Women | Later | individual | -0.53 (-2.16 to +1.10) |
| Women | Later | overlap | -0.79 (-2.90 to +1.32) |

### Checks on age and coverage

Follow-up is the median in years. The age column uses age alone as a predictor after adjustment. The last column uses the biomarker score. Both columns use the same continuous age adjustment learned in development.

| Panel | Sample | People | Follow-up | Age | Biomarkers |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,442 | 12.4 | 0.4907 | 0.6438 |
| Men | Later | 4,795 | 3.0 | 0.4989 | 0.7260 |
| Women | Internal | 15,006 | 13.6 | 0.4895 | 0.6314 |
| Women | Later | 5,158 | 3.0 | 0.4921 | 0.6918 |

An age-only C-index of 0.50 would indicate perfect balance on that check. Age adjustment cannot make populations interchangeable.

### Repeat visits

We scored the same measurements at both NHANES III visits, using only people outside weight fitting. Visits were a median of 15.5 days apart for men and 16 for women. We pooled all short intervals. The split at 16 days checks how much timing matters. It plays no part in selecting weights.

| Panel | Interval | People | Weighting | Movement in SD | Median change in years | Over 10 years (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | All | 178 | Before weighting | 0.377 (0.295 to 0.507) | 6.645 (5.483 to 8.337) | 36.517 (30.120 to 42.553) |
| Men | All | 178 | Individual | 0.316 (0.247 to 0.435) | 5.609 (4.857 to 6.690) | 28.652 (22.727 to 34.118) |
| Men | All | 178 | Whole clock | 0.276 (0.216 to 0.398) | 5.721 (4.719 to 6.215) | 24.157 (17.977 to 30.097) |
| Men | 1–16 days | 101 | Before weighting | 0.371 (0.264 to 0.534) | 6.141 (3.362 to 8.973) | 36.634 (27.775 to 45.098) |
| Men | 1–16 days | 101 | Individual | 0.308 (0.231 to 0.448) | 5.167 (3.485 to 7.202) | 29.703 (21.739 to 37.255) |
| Men | 1–16 days | 101 | Whole clock | 0.264 (0.205 to 0.401) | 5.093 (3.716 to 6.282) | 22.772 (13.333 to 32.000) |
| Men | 17–48 days | 77 | Before weighting | 0.387 (0.261 to 0.663) | 6.808 (5.483 to 9.079) | 36.364 (26.829 to 45.946) |
| Men | 17–48 days | 77 | Individual | 0.327 (0.212 to 0.585) | 5.651 (4.540 to 7.429) | 27.273 (18.605 to 36.111) |
| Men | 17–48 days | 77 | Whole clock | 0.294 (0.182 to 0.541) | 5.910 (4.561 to 7.365) | 25.974 (17.143 to 35.294) |
| Women | All | 217 | Before weighting | 0.454 (0.353 to 0.545) | 8.263 (6.620 to 10.066) | 42.857 (35.514 to 50.476) |
| Women | All | 217 | Individual | 0.378 (0.305 to 0.450) | 7.397 (6.080 to 8.561) | 32.719 (26.471 to 39.317) |
| Women | All | 217 | Whole clock | 0.292 (0.244 to 0.348) | 5.596 (4.684 to 6.754) | 23.502 (17.708 to 29.412) |
| Women | 1–16 days | 117 | Before weighting | 0.361 (0.284 to 0.463) | 8.328 (5.989 to 10.066) | 41.880 (32.202 to 50.877) |
| Women | 1–16 days | 117 | Individual | 0.325 (0.265 to 0.411) | 7.397 (5.631 to 8.681) | 33.333 (25.000 to 41.270) |
| Women | 1–16 days | 117 | Whole clock | 0.282 (0.231 to 0.369) | 6.038 (4.311 to 7.232) | 20.513 (11.667 to 27.869) |
| Women | 17–48 days | 100 | Before weighting | 0.513 (0.353 to 0.644) | 8.212 (5.904 to 10.858) | 44.000 (34.146 to 55.556) |
| Women | 17–48 days | 100 | Individual | 0.415 (0.299 to 0.528) | 7.417 (5.600 to 9.011) | 32.000 (21.818 to 43.187) |
| Women | 17–48 days | 100 | Whole clock | 0.301 (0.219 to 0.389) | 5.526 (4.630 to 7.008) | 27.000 (17.239 to 36.368) |

Movement is the root mean square score change divided by the standard deviation of scores across both visits. Changes in years are absolute. Each weighting uses its own reference scores and the same conversion procedure. The 95% intervals resample survey units within strata 4,000 times, with fitted weights fixed.

We estimated missing contributions on both visits. These results cannot establish repeatability for a fully measured panel. No joint grip and laboratory retests were available. Agreement in a reconstructed grip contribution may come from stability in the other readings.

[Paired changes in men](../studies/scoring/visits-men.json) · [Paired changes in women](../studies/scoring/visits-women.json) · [Weighting rule](stability.md)
