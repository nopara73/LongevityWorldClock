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
| Repeatability of mortality scores | 0.6438 (0.6310–0.6564) | +0.33 (-0.04 to +0.70) | 0.6314 (0.6175–0.6450) | +0.25 (-0.14 to +0.64) |
| Repeatability in years | 0.6412 (0.6283–0.6539) | +0.07 (-0.33 to +0.47) | 0.6323 (0.6185–0.6459) | +0.35 (-0.06 to +0.75) |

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
| Repeatability of mortality scores | 0.7260 (0.6652–0.7794) | -0.71 (-2.12 to +0.70) | 0.6918 (0.6053–0.7666) | +1.69 (-0.41 to +3.78) |
| Repeatability in years | 0.7221 (0.6607–0.7761) | -1.09 (-2.67 to +0.48) | 0.6893 (0.6042–0.7633) | +1.44 (-0.62 to +3.49) |

### What differed

We compared a simple average with averaging only measured terms, taking the root mean square of expected curve scores, discounting overlap alone, calibrating alone, adding the overlap discount and weighting for repeatability of individual terms, the mortality score or biological age. The first and last rows use identical estimated readings. Their weights differ. The [numerical results](../studies/scoring/comparison.json) include the paired intervals.

### Changes in mortality ranking

Our score minus the comparison score, in C-index percentage points. “Calibrated” uses only the mortality multipliers. “Overlap” adds the overlap discount. “Individual” weights each score by its own repeatability. “Score stability” minimizes standardized mortality-score movement. We use it as the benchmark for optimizing years. A negative difference means the final clock ranked fewer pairs correctly.

| Panel | Sample | Comparison | Difference (95% CI) |
| --- | ---: | ---: | ---: |
| Men | Internal | mean | +0.07 (-0.33 to +0.47) |
| Men | Internal | calibrated | -0.12 (-0.48 to +0.23) |
| Men | Internal | individual | -0.31 (-0.59 to -0.02) |
| Men | Internal | score stability | -0.26 (-0.41 to -0.10) |
| Men | Internal | overlap | -0.30 (-0.68 to +0.08) |
| Men | Later | mean | -1.09 (-2.67 to +0.48) |
| Men | Later | calibrated | -0.79 (-2.27 to +0.69) |
| Men | Later | individual | -0.90 (-2.25 to +0.45) |
| Men | Later | score stability | -0.39 (-0.81 to +0.04) |
| Men | Later | overlap | -1.11 (-2.67 to +0.44) |
| Women | Internal | mean | +0.35 (-0.06 to +0.75) |
| Women | Internal | calibrated | -0.05 (-0.43 to +0.34) |
| Women | Internal | individual | +0.03 (-0.29 to +0.36) |
| Women | Internal | score stability | +0.09 (-0.01 to +0.20) |
| Women | Internal | overlap | -0.06 (-0.46 to +0.34) |
| Women | Later | mean | +1.44 (-0.62 to +3.49) |
| Women | Later | calibrated | -0.17 (-2.10 to +1.76) |
| Women | Later | individual | -0.78 (-2.67 to +1.11) |
| Women | Later | score stability | -0.25 (-0.80 to +0.29) |
| Women | Later | overlap | -1.04 (-3.35 to +1.26) |

Compared with optimizing mortality scores, optimizing repeatability in years reduced the men’s internal C-index. The other three paired intervals for that comparison include zero. We examined these samples while choosing the method.

### Checks on age and coverage

Follow-up is the median in years. The age column uses age alone as a predictor after adjustment. The last column uses the biomarker score. Both columns use the same continuous age adjustment learned in development.

| Panel | Sample | People | Follow-up | Age | Biomarkers |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,442 | 12.4 | 0.4907 | 0.6412 |
| Men | Later | 4,795 | 3.0 | 0.4989 | 0.7221 |
| Women | Internal | 15,006 | 13.6 | 0.4895 | 0.6323 |
| Women | Later | 5,158 | 3.0 | 0.4921 | 0.6893 |

An age-only C-index of 0.50 would indicate perfect balance on that check. Age adjustment cannot make populations interchangeable.

### Repeat visits

We scored the same measurements at both NHANES III visits, using only people outside weight fitting. Visits were a median of 15.5 days apart for men and 16 for women. We pooled all short intervals. The split at 16 days checks how much timing matters. It plays no part in selecting weights.

| Panel | Visits | People | Weighting | RMS years | Between-person SD | Median absolute years | Over 10 years (%) | Score movement (SD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | All | 178 | Before weighting | 12.441 (10.255 to 14.299) | 30.904 (23.654 to 36.532) | 6.645 (5.483 to 8.337) | 36.517 (30.120 to 42.553) | 0.377 (0.295 to 0.507) |
| Men | All | 178 | Individual | 10.373 (8.607 to 11.834) | 30.501 (23.188 to 36.067) | 5.609 (4.857 to 6.690) | 28.652 (22.727 to 34.118) | 0.316 (0.247 to 0.435) |
| Men | All | 178 | Optimize scores | 9.367 (7.946 to 10.611) | 31.938 (23.026 to 38.629) | 5.721 (4.719 to 6.215) | 24.157 (17.977 to 30.097) | 0.276 (0.216 to 0.398) |
| Men | All | 178 | Optimize years | 9.273 (7.952 to 10.456) | 31.654 (24.123 to 37.554) | 5.095 (4.121 to 5.985) | 24.157 (18.665 to 29.545) | 0.282 (0.227 to 0.381) |
| Men | 1–16 days | 101 | Before weighting | 12.265 (9.232 to 14.804) | 31.805 (21.871 to 39.118) | 6.141 (3.362 to 8.973) | 36.634 (27.775 to 45.098) | 0.371 (0.264 to 0.534) |
| Men | 1–16 days | 101 | Individual | 9.926 (7.737 to 11.784) | 31.147 (21.278 to 38.283) | 5.167 (3.485 to 7.202) | 29.703 (21.739 to 37.255) | 0.308 (0.231 to 0.448) |
| Men | 1–16 days | 101 | Optimize scores | 8.913 (7.171 to 10.377) | 32.897 (21.460 to 41.234) | 5.093 (3.716 to 6.282) | 22.772 (13.333 to 32.000) | 0.264 (0.205 to 0.401) |
| Men | 1–16 days | 101 | Optimize years | 8.624 (6.887 to 10.067) | 32.007 (22.120 to 39.247) | 4.751 (3.750 to 5.993) | 21.782 (13.333 to 30.612) | 0.266 (0.216 to 0.369) |
| Men | 17–48 days | 77 | Before weighting | 12.668 (9.449 to 15.195) | 29.670 (18.801 to 37.285) | 6.808 (5.483 to 9.079) | 36.364 (26.829 to 45.946) | 0.387 (0.261 to 0.663) |
| Men | 17–48 days | 77 | Individual | 10.932 (8.007 to 13.197) | 29.627 (18.547 to 37.385) | 5.651 (4.540 to 7.429) | 27.273 (18.605 to 36.111) | 0.327 (0.212 to 0.585) |
| Men | 17–48 days | 77 | Optimize scores | 9.930 (7.473 to 11.918) | 30.632 (18.977 to 39.025) | 5.910 (4.561 to 7.365) | 25.974 (17.143 to 35.294) | 0.294 (0.182 to 0.541) |
| Men | 17–48 days | 77 | Optimize years | 10.061 (7.868 to 11.893) | 31.184 (20.344 to 39.101) | 5.381 (4.021 to 7.514) | 27.273 (19.512 to 35.135) | 0.302 (0.198 to 0.517) |
| Men | Blood only | 175 | Before weighting | 12.330 (10.371 to 13.977) | 26.064 (20.458 to 30.697) | 6.842 (5.551 to 8.722) | 37.714 (30.588 to 44.565) | 0.447 (0.360 to 0.580) |
| Men | Blood only | 175 | Individual | 10.297 (8.777 to 11.564) | 25.029 (19.364 to 29.528) | 5.773 (4.706 to 7.353) | 33.143 (25.287 to 40.506) | 0.386 (0.307 to 0.513) |
| Men | Blood only | 175 | Optimize scores | 9.433 (8.193 to 10.481) | 24.905 (19.157 to 29.472) | 6.001 (4.656 to 7.188) | 25.143 (18.277 to 32.039) | 0.359 (0.285 to 0.484) |
| Men | Blood only | 175 | Optimize years | 9.003 (7.780 to 10.074) | 24.849 (19.463 to 29.163) | 5.369 (4.568 to 6.341) | 24.000 (17.778 to 30.338) | 0.345 (0.274 to 0.457) |
| Women | All | 217 | Before weighting | 15.021 (11.300 to 18.000) | 32.247 (27.463 to 36.146) | 8.263 (6.620 to 10.066) | 42.857 (35.514 to 50.476) | 0.454 (0.353 to 0.545) |
| Women | All | 217 | Individual | 12.609 (10.026 to 14.759) | 32.648 (27.580 to 36.687) | 7.397 (6.080 to 8.561) | 32.719 (26.471 to 39.317) | 0.378 (0.305 to 0.450) |
| Women | All | 217 | Optimize scores | 8.967 (7.683 to 10.127) | 30.222 (25.973 to 33.640) | 5.596 (4.684 to 6.754) | 23.502 (17.708 to 29.412) | 0.292 (0.244 to 0.348) |
| Women | All | 217 | Optimize years | 8.686 (7.389 to 9.847) | 30.005 (25.760 to 33.444) | 5.571 (4.754 to 6.529) | 22.120 (16.190 to 28.283) | 0.286 (0.236 to 0.346) |
| Women | 1–16 days | 117 | Before weighting | 10.893 (9.234 to 12.188) | 29.310 (23.353 to 33.696) | 8.328 (5.989 to 10.066) | 41.880 (32.202 to 50.877) | 0.361 (0.284 to 0.463) |
| Women | 1–16 days | 117 | Individual | 9.915 (8.518 to 10.958) | 29.862 (23.543 to 34.500) | 7.397 (5.631 to 8.681) | 33.333 (25.000 to 41.270) | 0.325 (0.265 to 0.411) |
| Women | 1–16 days | 117 | Optimize scores | 8.247 (7.021 to 9.119) | 28.700 (21.508 to 33.972) | 6.038 (4.311 to 7.232) | 20.513 (11.667 to 27.869) | 0.282 (0.231 to 0.369) |
| Women | 1–16 days | 117 | Optimize years | 7.947 (6.661 to 8.854) | 28.528 (21.578 to 33.564) | 5.523 (4.456 to 6.849) | 20.513 (12.280 to 27.692) | 0.273 (0.225 to 0.356) |
| Women | 17–48 days | 100 | Before weighting | 18.729 (12.206 to 24.069) | 35.375 (27.720 to 41.590) | 8.212 (5.904 to 10.858) | 44.000 (34.146 to 55.556) | 0.513 (0.353 to 0.644) |
| Women | 17–48 days | 100 | Individual | 15.164 (10.557 to 19.130) | 35.631 (27.403 to 42.084) | 7.417 (5.600 to 9.011) | 32.000 (21.818 to 43.187) | 0.415 (0.299 to 0.528) |
| Women | 17–48 days | 100 | Optimize scores | 9.743 (7.484 to 11.715) | 31.911 (26.991 to 36.059) | 5.526 (4.630 to 7.008) | 27.000 (17.239 to 36.368) | 0.301 (0.219 to 0.389) |
| Women | 17–48 days | 100 | Optimize years | 9.477 (7.257 to 11.420) | 31.642 (26.346 to 35.956) | 5.669 (4.740 to 7.306) | 24.000 (14.582 to 33.333) | 0.298 (0.215 to 0.394) |
| Women | Blood only | 209 | Before weighting | 15.925 (11.605 to 19.459) | 30.883 (26.802 to 34.282) | 8.798 (7.381 to 10.200) | 44.019 (37.000 to 50.944) | 0.501 (0.374 to 0.607) |
| Women | Blood only | 209 | Individual | 13.591 (10.406 to 16.254) | 30.914 (26.739 to 34.439) | 7.641 (6.267 to 8.650) | 35.885 (29.412 to 42.453) | 0.428 (0.337 to 0.512) |
| Women | Blood only | 209 | Optimize scores | 9.894 (8.237 to 11.403) | 28.214 (24.225 to 31.411) | 6.209 (5.114 to 7.197) | 27.751 (21.622 to 34.545) | 0.338 (0.270 to 0.419) |
| Women | Blood only | 209 | Optimize years | 9.726 (8.058 to 11.261) | 28.018 (23.979 to 31.243) | 5.937 (4.878 to 7.308) | 26.794 (20.791 to 33.010) | 0.336 (0.266 to 0.422) |

RMS years is the root mean square change in displayed age. For the between-person SD we first average the two ages for each person. Score movement is the RMS change in mortality score divided by its pooled standard deviation. The blood-only check hides every other reading at both visits.

### What changed when we optimized years?

Each difference below compares the same people under both weightings. Negative differences mean smaller swings with the final clock. The 95% intervals resample survey units within strata 4,000 times, with weights and age maps fixed.

| Panel | Visits | Δ RMS years | Δ median absolute years | Δ over 10 years (points) |
| --- | ---: | ---: | ---: | ---: |
| Men | All | -0.09 (-0.45 to +0.32) | -0.63 (-1.31 to +0.45) | +0.00 (-3.37 to +3.61) |
| Men | Blood only | -0.43 (-0.75 to -0.09) | -0.63 (-1.38 to +0.40) | -1.14 (-4.49 to +2.44) |
| Women | All | -0.28 (-0.53 to -0.05) | -0.02 (-0.61 to +0.48) | -1.38 (-4.47 to +1.80) |
| Women | Blood only | -0.17 (-0.35 to -0.00) | -0.27 (-0.77 to +0.42) | -0.96 (-3.16 to +1.08) |

Each weighting uses its own reference scores and the same conversion procedure. The published reference includes the test surveys, so these are checks of the fitted clocks using previously examined samples. No joint grip and laboratory retests were available. Estimated readings can move less than actual readings.

[Paired changes in men](../studies/scoring/visits-men.json) · [Paired changes in women](../studies/scoring/visits-women.json) · [Weighting rule](stability.md)
