# Comparing the mortality scores

[Why we kept the individual curves](model.md) · [Tests and limitations](performance.md)

Each difference is relative to the simple average, in percentage points with a paired 95% interval. Intervals account for shared participants, sampling clusters and strata. They describe uncertainty conditional on the fitted equations. They omit selection and imputation uncertainty and have no correction for comparing methods. Both test groups informed research decisions.

### Internal test

| Method | Men · C (95% CI) | Δ points | Women · C (95% CI) | Δ points |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.6336 (0.6209–0.6461) | — | 0.6319 (0.6178–0.6458) | — |
| Average of observed scores only | 0.6269 (0.6139–0.6397) | -0.67 (-1.21 to -0.13) | 0.6255 (0.6116–0.6393) | -0.64 (-1.35 to +0.08) |
| Root mean square | 0.6237 (0.6111–0.6361) | -0.99 (-1.29 to -0.69) | 0.6233 (0.6090–0.6375) | -0.86 (-1.16 to -0.56) |
| Overlap discount alone | 0.6340 (0.6218–0.6461) | +0.04 (-0.15 to +0.23) | 0.6332 (0.6190–0.6472) | +0.13 (-0.03 to +0.29) |
| Calibration alone | 0.6364 (0.6240–0.6486) | +0.28 (+0.07 to +0.49) | 0.6346 (0.6206–0.6484) | +0.27 (+0.08 to +0.46) |
| Calibration and overlap discount | 0.6355 (0.6235–0.6474) | +0.19 (-0.12 to +0.51) | 0.6343 (0.6202–0.6481) | +0.24 (-0.04 to +0.52) |
| Individual repeatability weights | 0.6365 (0.6243–0.6485) | +0.29 (-0.02 to +0.60) | 0.6337 (0.6198–0.6474) | +0.18 (-0.06 to +0.43) |
| Repeatability in years | 0.6331 (0.6203–0.6456) | -0.05 (-0.40 to +0.29) | 0.6322 (0.6183–0.6459) | +0.03 (-0.36 to +0.42) |
| Distributed influence | 0.6329 (0.6200–0.6456) | -0.07 (-0.41 to +0.26) | 0.6320 (0.6182–0.6457) | +0.01 (-0.36 to +0.39) |

### Later surveys

| Method | Men · C (95% CI) | Δ points | Women · C (95% CI) | Δ points |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.7294 (0.6683–0.7828) | — | 0.6772 (0.5930–0.7514) | — |
| Average of observed scores only | 0.7283 (0.6683–0.7810) | -0.11 (-1.17 to +0.96) | 0.6554 (0.5670–0.7343) | -2.18 (-5.02 to +0.66) |
| Root mean square | 0.7202 (0.6562–0.7763) | -0.92 (-1.83 to -0.01) | 0.6483 (0.5682–0.7209) | -2.89 (-4.69 to -1.09) |
| Overlap discount alone | 0.7317 (0.6704–0.7852) | +0.23 (-0.29 to +0.75) | 0.6897 (0.6043–0.7639) | +1.25 (+0.30 to +2.20) |
| Calibration alone | 0.7275 (0.6659–0.7815) | -0.19 (-0.67 to +0.29) | 0.6929 (0.6032–0.7700) | +1.57 (+0.09 to +3.05) |
| Calibration and overlap discount | 0.7289 (0.6680–0.7823) | -0.05 (-0.87 to +0.78) | 0.7005 (0.6108–0.7771) | +2.33 (+0.56 to +4.11) |
| Individual repeatability weights | 0.7275 (0.6649–0.7821) | -0.19 (-0.94 to +0.55) | 0.6989 (0.6104–0.7746) | +2.17 (+0.33 to +4.00) |
| Repeatability in years | 0.7245 (0.6612–0.7798) | -0.49 (-1.52 to +0.54) | 0.6887 (0.6035–0.7628) | +1.15 (-0.82 to +3.12) |
| Distributed influence | 0.7257 (0.6622–0.7812) | -0.37 (-1.26 to +0.53) | 0.6863 (0.6030–0.7591) | +0.91 (-0.81 to +2.63) |

### What differed

The simple average gives each curve one vote. We checked what happens if we drop missing readings or give larger scores more emphasis by taking the root mean square. We also tested calibration, overlap discounts and repeatability weights, alone or in combination. The final approach distributes influence across biomarkers. The first and last rows use the same estimated readings. Only their weights differ. The [numerical results](../studies/scoring/comparison.json) include the paired intervals.

### Changes in mortality ranking

Our score minus the comparison score, in C-index percentage points. “Calibrated” uses only the mortality multipliers. “Overlap” adds the overlap discount. “Individual” weights each score by its own repeatability. “Repeatability in years” is the Step 20 result before distributing influence. A negative difference means the final clock ranked fewer pairs correctly.

| Panel | Sample | Comparison | Difference (95% CI) |
| --- | ---: | ---: | ---: |
| Men | Internal | mean | -0.07 (-0.41 to +0.26) |
| Men | Internal | calibrated | -0.35 (-0.62 to -0.09) |
| Men | Internal | individual | -0.36 (-0.65 to -0.08) |
| Men | Internal | repeatability in years | -0.02 (-0.14 to +0.10) |
| Men | Internal | overlap | -0.27 (-0.65 to +0.11) |
| Men | Later | mean | -0.37 (-1.26 to +0.53) |
| Men | Later | calibrated | -0.18 (-1.02 to +0.66) |
| Men | Later | individual | -0.17 (-1.26 to +0.91) |
| Men | Later | repeatability in years | +0.13 (-0.22 to +0.47) |
| Men | Later | overlap | -0.32 (-1.64 to +1.00) |
| Women | Internal | mean | +0.01 (-0.36 to +0.39) |
| Women | Internal | calibrated | -0.26 (-0.64 to +0.13) |
| Women | Internal | individual | -0.17 (-0.49 to +0.16) |
| Women | Internal | repeatability in years | -0.02 (-0.18 to +0.14) |
| Women | Internal | overlap | -0.23 (-0.64 to +0.19) |
| Women | Later | mean | +0.91 (-0.81 to +2.63) |
| Women | Later | calibrated | -0.66 (-2.10 to +0.78) |
| Women | Later | individual | -1.26 (-2.47 to -0.05) |
| Women | Later | repeatability in years | -0.24 (-0.96 to +0.47) |
| Women | Later | overlap | -1.42 (-3.15 to +0.30) |

The Step 20 comparison isolates the effect of distributing influence. We examined these samples while choosing the method.

### Checks on age and coverage

Follow-up is the median in years. The age column uses age alone as a predictor after adjustment. The last column uses the biomarker score. Both columns use the same continuous age adjustment learned in development.

| Panel | Sample | People | Follow-up | Age | Biomarkers |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 12,865 | 12.8 | 0.4914 | 0.6329 |
| Men | Later | 4,795 | 3.0 | 0.4941 | 0.7257 |
| Women | Internal | 15,006 | 13.6 | 0.4895 | 0.6320 |
| Women | Later | 5,158 | 3.0 | 0.4921 | 0.6863 |

An age-only C-index of 0.50 would indicate perfect balance on that check. Age adjustment cannot make populations interchangeable.

### Repeat visits

All comparisons use the final panel. For each NHANES III participant outside weight fitting, we used only inputs available at both visits. Visits were a median of 15.5 days apart for men and 16 for women. We pooled all short intervals. The split at 16 days checks how much timing matters. It plays no part in selecting weights.

| Panel | Visits | People | Weighting | RMS years | Between-person SD | Median absolute years | Over 10 years (%) | Score movement (SD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | All | 178 | Before weighting | 15.559 (12.529 to 18.159) | 40.442 (29.026 to 49.120) | 7.461 (6.009 to 9.209) | 39.326 (32.468 to 45.455) | 0.374 (0.293 to 0.510) |
| Men | All | 178 | Individual | 13.004 (10.637 to 15.022) | 39.715 (28.266 to 48.193) | 6.643 (4.658 to 8.137) | 38.202 (31.506 to 44.318) | 0.317 (0.249 to 0.441) |
| Men | All | 178 | Score benchmark | 10.838 (9.137 to 12.334) | 36.909 (25.864 to 45.233) | 5.969 (5.135 to 7.108) | 28.652 (21.649 to 35.165) | 0.282 (0.221 to 0.411) |
| Men | All | 178 | Step 20 | 9.105 (7.867 to 10.234) | 31.310 (23.956 to 37.136) | 4.709 (4.131 to 5.879) | 25.843 (19.753 to 31.633) | 0.279 (0.226 to 0.376) |
| Men | All | 178 | Step 21 | 9.427 (7.881 to 10.787) | 31.385 (24.043 to 37.223) | 4.614 (3.929 to 6.031) | 26.404 (19.565 to 32.955) | 0.287 (0.230 to 0.387) |
| Men | 1–16 days | 101 | Before weighting | 15.435 (11.062 to 19.038) | 41.231 (25.635 to 52.474) | 6.232 (5.007 to 9.028) | 34.653 (25.581 to 43.478) | 0.366 (0.267 to 0.515) |
| Men | 1–16 days | 101 | Individual | 12.625 (9.551 to 15.213) | 40.122 (25.272 to 50.828) | 5.048 (4.171 to 8.327) | 37.624 (28.846 to 46.296) | 0.309 (0.236 to 0.437) |
| Men | 1–16 days | 101 | Score benchmark | 10.447 (8.518 to 12.083) | 38.142 (23.880 to 48.388) | 5.716 (4.256 to 7.444) | 27.723 (18.420 to 36.735) | 0.270 (0.212 to 0.412) |
| Men | 1–16 days | 101 | Step 20 | 8.503 (6.905 to 9.866) | 31.560 (22.027 to 38.513) | 4.375 (3.766 to 5.840) | 22.772 (13.725 to 31.710) | 0.266 (0.216 to 0.367) |
| Men | 1–16 days | 101 | Step 21 | 8.669 (6.926 to 10.144) | 31.582 (22.005 to 38.736) | 4.408 (3.671 to 6.136) | 23.762 (14.894 to 32.653) | 0.268 (0.216 to 0.375) |
| Men | 17–48 days | 77 | Before weighting | 15.719 (11.730 to 18.784) | 39.380 (22.247 to 50.826) | 8.962 (6.593 to 11.206) | 45.455 (34.884 to 56.410) | 0.386 (0.258 to 0.675) |
| Men | 17–48 days | 77 | Individual | 13.484 (9.659 to 16.356) | 39.173 (21.793 to 50.769) | 7.195 (5.453 to 9.105) | 38.961 (29.268 to 48.649) | 0.329 (0.211 to 0.608) |
| Men | 17–48 days | 77 | Score benchmark | 11.330 (8.348 to 13.742) | 35.225 (20.450 to 45.617) | 6.492 (4.774 to 8.018) | 29.870 (20.000 to 40.000) | 0.300 (0.186 to 0.560) |
| Men | 17–48 days | 77 | Step 20 | 9.838 (7.788 to 11.578) | 30.979 (20.149 to 38.905) | 5.126 (4.024 to 7.478) | 29.870 (21.736 to 38.235) | 0.296 (0.197 to 0.508) |
| Men | 17–48 days | 77 | Step 21 | 10.337 (7.680 to 12.452) | 31.124 (20.279 to 38.890) | 5.753 (3.907 to 7.317) | 29.870 (21.429 to 38.638) | 0.311 (0.203 to 0.523) |
| Men | Blood only | 175 | Before weighting | 15.226 (12.416 to 17.584) | 34.844 (25.317 to 41.970) | 8.945 (7.262 to 11.060) | 45.714 (38.158 to 52.874) | 0.423 (0.337 to 0.558) |
| Men | Blood only | 175 | Individual | 12.740 (10.583 to 14.542) | 33.525 (24.449 to 40.325) | 7.988 (6.697 to 9.318) | 39.429 (31.765 to 46.604) | 0.368 (0.288 to 0.498) |
| Men | Blood only | 175 | Score benchmark | 10.867 (9.325 to 12.162) | 29.366 (22.019 to 35.095) | 7.206 (5.430 to 8.354) | 34.286 (27.500 to 40.509) | 0.357 (0.278 to 0.484) |
| Men | Blood only | 175 | Step 20 | 8.866 (7.648 to 9.907) | 24.798 (19.450 to 29.166) | 5.849 (4.528 to 6.680) | 22.857 (16.484 to 29.114) | 0.342 (0.270 to 0.456) |
| Men | Blood only | 175 | Step 21 | 9.135 (7.734 to 10.308) | 25.158 (19.869 to 29.502) | 5.686 (4.911 to 6.979) | 23.429 (17.018 to 29.762) | 0.348 (0.272 to 0.464) |
| Women | All | 217 | Before weighting | 15.402 (11.899 to 18.257) | 33.292 (28.863 to 36.864) | 8.583 (6.625 to 10.032) | 42.857 (35.294 to 50.000) | 0.449 (0.356 to 0.532) |
| Women | All | 217 | Individual | 13.371 (11.055 to 15.333) | 34.139 (29.377 to 38.001) | 7.621 (6.148 to 8.872) | 35.945 (28.431 to 43.397) | 0.382 (0.321 to 0.445) |
| Women | All | 217 | Score benchmark | 9.493 (8.180 to 10.689) | 31.457 (26.991 to 35.042) | 5.722 (5.017 to 6.435) | 27.650 (22.314 to 33.333) | 0.297 (0.246 to 0.359) |
| Women | All | 217 | Step 20 | 8.689 (7.491 to 9.784) | 30.175 (26.004 to 33.565) | 5.482 (4.700 to 6.393) | 22.120 (16.807 to 28.037) | 0.285 (0.235 to 0.344) |
| Women | All | 217 | Step 21 | 8.777 (7.511 to 9.911) | 31.106 (26.536 to 34.689) | 5.317 (4.655 to 6.145) | 22.120 (16.379 to 28.126) | 0.280 (0.232 to 0.335) |
| Women | 1–16 days | 117 | Before weighting | 11.598 (9.759 to 13.033) | 31.159 (24.585 to 36.069) | 8.738 (6.419 to 10.481) | 41.880 (29.825 to 52.176) | 0.361 (0.282 to 0.471) |
| Women | 1–16 days | 117 | Individual | 10.959 (9.408 to 12.163) | 32.356 (25.106 to 37.672) | 7.902 (6.197 to 9.283) | 35.043 (25.000 to 43.939) | 0.331 (0.263 to 0.432) |
| Women | 1–16 days | 117 | Score benchmark | 8.598 (7.463 to 9.462) | 30.084 (22.490 to 35.688) | 5.502 (4.704 to 6.546) | 26.496 (18.605 to 33.333) | 0.281 (0.223 to 0.377) |
| Women | 1–16 days | 117 | Step 20 | 7.879 (6.756 to 8.717) | 28.922 (21.928 to 33.983) | 5.330 (4.351 to 6.575) | 20.513 (12.727 to 28.000) | 0.266 (0.213 to 0.355) |
| Women | 1–16 days | 117 | Step 21 | 7.837 (6.757 to 8.679) | 30.189 (22.781 to 35.658) | 5.143 (4.389 to 6.234) | 20.513 (12.698 to 27.419) | 0.255 (0.203 to 0.344) |
| Women | 17–48 days | 100 | Before weighting | 18.906 (12.700 to 23.884) | 35.625 (29.603 to 40.900) | 7.901 (5.046 to 11.717) | 44.000 (33.929 to 54.545) | 0.512 (0.363 to 0.624) |
| Women | 17–48 days | 100 | Individual | 15.730 (11.607 to 19.276) | 36.113 (29.473 to 41.718) | 7.353 (5.505 to 9.977) | 37.000 (25.926 to 48.936) | 0.423 (0.327 to 0.514) |
| Women | 17–48 days | 100 | Score benchmark | 10.443 (8.008 to 12.519) | 32.990 (27.917 to 37.325) | 5.762 (4.757 to 7.289) | 29.000 (19.608 to 38.462) | 0.312 (0.225 to 0.406) |
| Women | 17–48 days | 100 | Step 20 | 9.550 (7.408 to 11.442) | 31.576 (26.569 to 35.725) | 5.638 (4.760 to 7.117) | 24.000 (14.894 to 33.333) | 0.301 (0.220 to 0.393) |
| Women | 17–48 days | 100 | Step 21 | 9.761 (7.468 to 11.743) | 32.146 (27.025 to 36.441) | 5.560 (4.733 to 7.341) | 24.000 (14.583 to 34.043) | 0.303 (0.227 to 0.378) |
| Women | Blood only | 209 | Before weighting | 16.357 (12.172 to 19.789) | 31.891 (28.151 to 35.171) | 7.624 (6.381 to 10.253) | 42.584 (34.737 to 50.980) | 0.499 (0.375 to 0.609) |
| Women | Blood only | 209 | Individual | 14.391 (11.467 to 16.905) | 32.300 (28.304 to 35.722) | 7.797 (6.391 to 8.852) | 36.364 (29.245 to 43.878) | 0.435 (0.349 to 0.521) |
| Women | Blood only | 209 | Score benchmark | 10.421 (8.730 to 12.003) | 29.496 (25.265 to 32.908) | 5.850 (4.898 to 6.656) | 27.751 (20.952 to 34.862) | 0.343 (0.274 to 0.427) |
| Women | Blood only | 209 | Step 20 | 9.849 (8.219 to 11.378) | 28.171 (24.135 to 31.403) | 5.169 (4.213 to 6.741) | 26.794 (19.820 to 33.696) | 0.339 (0.270 to 0.424) |
| Women | Blood only | 209 | Step 21 | 10.022 (8.230 to 11.676) | 28.328 (24.443 to 31.443) | 5.367 (4.596 to 6.968) | 24.880 (18.085 to 31.777) | 0.345 (0.274 to 0.427) |

RMS years is the root mean square change in displayed age. For the between-person SD we first average the two ages for each person. Score movement is the RMS change in mortality score divided by its pooled standard deviation. The blood-only check hides every other reading at both visits.

### What changed when we distributed influence?

Each difference below compares the same people at Step 21 versus Step 20. Negative differences mean smaller swings with the final clock. The 95% intervals resample survey units within strata 4,000 times, with weights and age maps fixed.

| Panel | Visits | Δ RMS years | Δ median absolute years | Δ over 10 years (points) |
| --- | ---: | ---: | ---: | ---: |
| Men | All | +0.32 (-0.05 to +0.64) | -0.10 (-0.48 to +0.93) | +0.56 (-2.30 to +3.53) |
| Men | Blood only | +0.27 (+0.01 to +0.49) | -0.16 (-0.48 to +0.61) | +0.57 (-1.27 to +2.33) |
| Women | All | +0.09 (-0.16 to +0.31) | -0.17 (-0.55 to +0.28) | +0.00 (-2.94 to +2.73) |
| Women | Blood only | +0.17 (-0.14 to +0.47) | +0.20 (-0.40 to +0.79) | -1.91 (-4.85 to +1.01) |

Each weighting uses its own reference scores and the same conversion procedure. The published reference includes the test surveys, so these are checks of the fitted clocks using previously examined samples. No joint grip and laboratory retests were available. Estimated readings can move less than actual readings.

[Paired changes in men](../studies/scoring/visits-men.json) · [Paired changes in women](../studies/scoring/visits-women.json) · [Weighting rule](influence.md)
