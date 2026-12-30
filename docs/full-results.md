# Comparing the mortality scores

[Why we kept the individual curves](model.md) · [Tests and limitations](performance.md)

Each difference is relative to the simple average, in percentage points with a paired 95% interval. Intervals account for shared participants, sampling clusters and strata. They describe uncertainty conditional on the fitted equations. They omit selection and imputation uncertainty and have no correction for comparing methods. Both test groups informed research decisions.

### Internal test

| Method | Men · C (95% CI) | Δ points | Women · C (95% CI) | Δ points |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.6385 (0.6153–0.6611) | — | 0.6232 (0.5984–0.6473) | — |
| Average of observed scores only | 0.6330 (0.6088–0.6566) | -0.55 (-1.21 to +0.11) | 0.6172 (0.5921–0.6417) | -0.60 (-1.59 to +0.39) |
| Root mean square | 0.6271 (0.6056–0.6481) | -1.14 (-1.79 to -0.48) | 0.6159 (0.5891–0.6421) | -0.73 (-1.33 to -0.12) |
| Average rarity of adverse scores | 0.6393 (0.6132–0.6646) | +0.08 (-0.68 to +0.85) | 0.6263 (0.6037–0.6483) | +0.31 (-0.59 to +1.21) |
| Overlap discount alone | 0.6370 (0.6136–0.6598) | -0.15 (-0.62 to +0.32) | 0.6257 (0.6016–0.6492) | +0.26 (-0.09 to +0.60) |
| Calibration alone | 0.6400 (0.6169–0.6625) | +0.15 (-0.22 to +0.52) | 0.6256 (0.6007–0.6499) | +0.25 (-0.13 to +0.62) |
| Calibration and overlap discount | 0.6391 (0.6158–0.6618) | +0.06 (-0.50 to +0.63) | 0.6287 (0.6045–0.6523) | +0.56 (+0.09 to +1.02) |
| Cox regression | 0.6357 (0.6130–0.6578) | -0.28 (-0.88 to +0.32) | 0.6268 (0.6017–0.6513) | +0.37 (-0.38 to +1.12) |
| Principal components + Cox | 0.6340 (0.6115–0.6559) | -0.45 (-1.06 to +0.16) | 0.6268 (0.6017–0.6513) | +0.37 (-0.38 to +1.12) |
| Multiple factor analysis + Cox | 0.6353 (0.6122–0.6578) | -0.32 (-0.86 to +0.23) | 0.6268 (0.6017–0.6513) | +0.37 (-0.38 to +1.12) |
| Elastic net Cox | 0.6357 (0.6130–0.6578) | -0.28 (-0.88 to +0.32) | 0.6268 (0.6011–0.6517) | +0.36 (-0.37 to +1.09) |
| Ridge Cox | 0.6341 (0.6110–0.6566) | -0.44 (-0.93 to +0.05) | 0.6290 (0.6039–0.6534) | +0.58 (-0.00 to +1.17) |
| Lasso Cox | 0.6357 (0.6130–0.6578) | -0.28 (-0.88 to +0.32) | 0.6267 (0.6012–0.6515) | +0.35 (-0.39 to +1.09) |
| Joint pairwise weights | 0.6359 (0.6129–0.6584) | -0.26 (-1.06 to +0.55) | 0.6331 (0.6091–0.6564) | +0.99 (+0.21 to +1.77) |
| Jointly refitted curves, same panel | 0.6495 (0.6252–0.6732) | +1.11 (+0.20 to +2.01) | 0.6388 (0.6141–0.6628) | +1.56 (+0.60 to +2.52) |
| Prior clock, different panel | 0.6535 (0.6295–0.6767) | +1.50 (+0.23 to +2.77) | 0.6353 (0.6081–0.6617) | +1.21 (-0.38 to +2.81) |

### Later surveys

| Method | Men · C (95% CI) | Δ points | Women · C (95% CI) | Δ points |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.6856 (0.5766–0.7773) | — | 0.6917 (0.5305–0.8167) | — |
| Average of observed scores only | 0.6910 (0.5828–0.7817) | +0.54 (-0.97 to +2.05) | 0.6958 (0.5437–0.8145) | +0.42 (-2.45 to +3.28) |
| Root mean square | 0.6807 (0.5740–0.7713) | -0.49 (-2.21 to +1.23) | 0.6731 (0.5091–0.8035) | -1.85 (-4.36 to +0.65) |
| Average rarity of adverse scores | 0.6853 (0.5783–0.7757) | -0.02 (-2.08 to +2.03) | 0.6942 (0.5310–0.8198) | +0.25 (-3.34 to +3.85) |
| Overlap discount alone | 0.6923 (0.5899–0.7787) | +0.67 (-0.50 to +1.85) | 0.7072 (0.5507–0.8264) | +1.56 (-0.43 to +3.54) |
| Calibration alone | 0.6859 (0.5838–0.7728) | +0.04 (-0.95 to +1.03) | 0.6986 (0.5370–0.8225) | +0.70 (-0.60 to +1.99) |
| Calibration and overlap discount | 0.6940 (0.5983–0.7755) | +0.85 (-0.75 to +2.44) | 0.7129 (0.5516–0.8336) | +2.12 (-0.02 to +4.26) |
| Cox regression | 0.6816 (0.5753–0.7719) | -0.39 (-1.65 to +0.87) | 0.7130 (0.5359–0.8424) | +2.13 (-3.01 to +7.28) |
| Principal components + Cox | 0.6779 (0.5723–0.7681) | -0.76 (-2.44 to +0.91) | 0.7130 (0.5359–0.8424) | +2.13 (-3.01 to +7.28) |
| Multiple factor analysis + Cox | 0.6746 (0.5691–0.7650) | -1.09 (-2.64 to +0.45) | 0.7130 (0.5359–0.8424) | +2.13 (-3.01 to +7.28) |
| Elastic net Cox | 0.6815 (0.5751–0.7719) | -0.40 (-1.67 to +0.86) | 0.7139 (0.5356–0.8437) | +2.22 (-2.81 to +7.25) |
| Ridge Cox | 0.6720 (0.5564–0.7699) | -1.36 (-3.12 to +0.40) | 0.7165 (0.5428–0.8432) | +2.48 (-1.01 to +5.97) |
| Lasso Cox | 0.6816 (0.5752–0.7720) | -0.40 (-1.67 to +0.87) | 0.7137 (0.5356–0.8434) | +2.20 (-2.93 to +7.33) |
| Joint pairwise weights | 0.6939 (0.5892–0.7819) | +0.84 (-0.64 to +2.31) | 0.7234 (0.5545–0.8460) | +3.17 (-0.32 to +6.66) |
| Jointly refitted curves, same panel | 0.6818 (0.5807–0.7682) | -0.38 (-4.51 to +3.75) | 0.7261 (0.5624–0.8455) | +3.45 (+0.01 to +6.88) |
| Prior clock, different panel | 0.6581 (0.5286–0.7676) | -2.75 (-8.10 to +2.60) | 0.7820 (0.6379–0.8795) | +9.03 (+4.47 to +13.60) |

### What differed

- We averaged the annualized scores, averaged only observed scores, took the square root of their mean square, and averaged the negative log fraction of measured development scores at least as adverse (with one added to numerator and denominator).
- We also tried discounting overlap alone, calibrating curves separately, and doing both. Our equation does both.
- Cox regression weights were nonnegative. We allowed different baseline hazards by wave and accounted for entry, tied deaths, sampling weights and age. We tried the individual scores, principal components, multiple factor analysis, elastic net, ridge and lasso. Five development folds selected tuning settings with the individual curves held fixed.
- Joint pairwise weights let the curves compete for weight. The joint spline refit also let their shapes change. It used the full eligible panel with shared smoothing. The [prior equation](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-29.1) started from a different pool and used its own reconstruction.
- The [complete numerical comparison](../studies/scoring/comparison.json) uses the same age adjustment and pairs for every method. Later surveys had few deaths and different follow-up.

### What the two adjustments bought us

Our score minus the comparison score, in C-index percentage points. “Short” allows only the readings up to the first 95% crossing. “Calibrated” omits the overlap discount.

| Panel | Sample | Comparison | Difference (95% CI) |
| --- | ---: | ---: | ---: |
| Men | Internal | mean | +0.06 (-0.50 to +0.63) |
| Men | Internal | short | +0.19 (-0.39 to +0.76) |
| Men | Internal | calibrated | -0.09 (-0.56 to +0.38) |
| Men | Later | mean | +0.85 (-0.75 to +2.44) |
| Men | Later | short | -0.39 (-2.26 to +1.48) |
| Men | Later | calibrated | +0.81 (-0.44 to +2.06) |
| Women | Internal | mean | +0.56 (+0.09 to +1.02) |
| Women | Internal | short | +0.57 (-0.21 to +1.36) |
| Women | Internal | calibrated | +0.31 (-0.03 to +0.65) |
| Women | Later | mean | +2.12 (-0.02 to +4.26) |
| Women | Later | short | -2.42 (-6.41 to +1.58) |
| Women | Later | calibrated | +1.43 (-0.01 to +2.86) |

### Checks on age and coverage

Follow-up is the median in years. The age column uses age alone as a predictor after adjustment. Empty counts people with none of the shorter list available. We assigned them the unconditional estimate for this comparison. The last column repeats evaluation of the full score with the age adjustment re-estimated from this panel’s development records.

| Panel | Sample | People | Follow-up | Age | Short list C (95% CI) | Empty | Refitted adjustment |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,443 | 12.4 | 0.4884 | 0.6372 (0.6133–0.6605) | 905 | 0.6391 |
| Men | Later | 4,795 | 3.0 | 0.4487 | 0.6979 (0.6070–0.7756) | 0 | 0.6940 |
| Women | Internal | 15,006 | 13.6 | 0.4851 | 0.6230 (0.5987–0.6467) | 947 | 0.6286 |
| Women | Later | 5,158 | 3.0 | 0.4936 | 0.7370 (0.5798–0.8506) | 0 | 0.7128 |

An age-only C-index of 0.50 would indicate perfect balance on that check. The later male sample shows the largest departure. Age adjustment cannot make populations interchangeable.

## Reading order

The list is the order chosen on all development records. C-indices use separate orders learned in the training portion of each fold. Gain is (C − 0.5) divided by the corresponding full-list difference. These averages need not improve at every single addition.

### Men

| Readings | Added | C-index | Gain kept |
| --- | ---: | ---: | ---: |
| 1 | Baseline FEV1 | 0.5368 | 24.1% |
| 2 | Spot urine albumin | 0.5602 | 39.4% |
| 3 | C-reactive protein | 0.5730 | 47.8% |
| 4 | Red cell count | 0.5908 | 59.4% |
| 5 | Mid-upper arm circumference | 0.6047 | 68.6% |
| 6 | Blood urea nitrogen | 0.6051 | 68.8% |
| 7 | Serum albumin | 0.6081 | 70.8% |
| 8 | Resting pulse | 0.6119 | 73.3% |
| 9 | Red cell distribution width (RDW-CV) | 0.6165 | 76.3% |
| 10 | Random blood glucose | 0.6206 | 79.0% |
| 11 | Spot urine creatinine | 0.6243 | 81.4% |
| 12 | Alkaline phosphatase | 0.6258 | 82.4% |
| 13 | Platelet count | 0.6270 | 83.2% |
| 14 | Phosphorus | 0.6262 | 82.6% |
| 15 | Serum uric acid | 0.6272 | 83.3% |
| 16 | Total bilirubin | 0.6276 | 83.6% |
| 17 | Lymphocyte percentage | 0.6283 | 84.1% |
| 18 | Total serum protein | 0.6337 | 87.5% |
| 19 | Serum C-peptide | 0.6364 | 89.3% |
| 20 | Maximum handgrip strength | 0.6383 | 90.6% |
| 21 | Mean seated systolic pressure | 0.6403 | 91.9% |
| 22 | Total blood homocysteine | 0.6398 | 91.6% |
| 23 | Hemoglobin | 0.6422 | 93.1% |
| 24 | Serum chloride | 0.6421 | 93.1% |
| 25 | Hip circumference | 0.6426 | 93.4% |
| 26 | Serum iron | 0.6427 | 93.4% |
| 27 | Serum potassium | 0.6446 | 94.7% |
| 28 | Serum folate | 0.6461 | 95.7% |
| 29 | Simple visual reaction time | 0.6462 | 95.8% |
| 30 | Total iron-binding capacity | 0.6471 | 96.3% |
| 31 | Serum creatinine | 0.6483 | 97.1% |
| 32 | Mean seated diastolic pressure | 0.6494 | 97.9% |
| 33 | HDL cholesterol | 0.6496 | 98.0% |
| 34 | Glycated hemoglobin | 0.6506 | 98.6% |
| 35 | Triceps skinfold | 0.6513 | 99.1% |
| 36 | Vitamin B12 | 0.6519 | 99.5% |
| 37 | Absolute lymphocyte count | 0.6529 | 100.1% |
| 38 | Ferritin | 0.6526 | 99.9% |
| 39 | Baseline peak expiratory flow | 0.6529 | 100.1% |
| 40 | Maximum grip strength of the weaker hand | 0.6532 | 100.3% |
| 41 | Mid-thigh circumference | 0.6533 | 100.4% |
| 42 | Hematocrit | 0.6533 | 100.4% |
| 43 | Baseline forced vital capacity | 0.6527 | 100.0% |

### Women

| Readings | Added | C-index | Gain kept |
| --- | ---: | ---: | ---: |
| 1 | Serum C-peptide | 0.5167 | 11.1% |
| 2 | Spot urine albumin | 0.5447 | 29.7% |
| 3 | Baseline forced vital capacity | 0.5528 | 35.0% |
| 4 | Hemoglobin | 0.5623 | 41.4% |
| 5 | C-reactive protein | 0.5677 | 45.0% |
| 6 | Mid-upper arm circumference | 0.5762 | 50.6% |
| 7 | Total blood homocysteine | 0.5847 | 56.2% |
| 8 | Lymphocyte percentage | 0.5934 | 62.0% |
| 9 | Gamma-glutamyltransferase | 0.5986 | 65.5% |
| 10 | Serum iron | 0.6019 | 67.7% |
| 11 | HDL cholesterol | 0.6076 | 71.5% |
| 12 | Total serum protein | 0.6119 | 74.3% |
| 13 | Serum albumin | 0.6162 | 77.1% |
| 14 | Glycated hemoglobin | 0.6179 | 78.3% |
| 15 | Blood urea nitrogen | 0.6215 | 80.7% |
| 16 | Serum folate | 0.6265 | 84.0% |
| 17 | White blood cell count | 0.6292 | 85.8% |
| 18 | Mean seated diastolic pressure | 0.6339 | 88.9% |
| 19 | Red cell count | 0.6370 | 91.0% |
| 20 | Red cell distribution width (RDW-CV) | 0.6392 | 92.4% |
| 21 | Fasting triglycerides | 0.6427 | 94.7% |
| 22 | Triceps skinfold | 0.6451 | 96.3% |
| 23 | Alkaline phosphatase | 0.6457 | 96.7% |
| 24 | Total 25-hydroxyvitamin D | 0.6453 | 96.5% |
| 25 | Platelet count | 0.6472 | 97.7% |
| 26 | Serum creatinine | 0.6467 | 97.4% |
| 27 | Spot urine creatinine | 0.6466 | 97.3% |
| 28 | Hip circumference | 0.6469 | 97.6% |
| 29 | Serum potassium | 0.6464 | 97.2% |
| 30 | Random blood glucose | 0.6464 | 97.2% |
| 31 | Total bilirubin | 0.6462 | 97.1% |
| 32 | Absolute lymphocyte count | 0.6469 | 97.6% |
| 33 | Serum chloride | 0.6470 | 97.6% |
| 34 | Serum uric acid | 0.6478 | 98.2% |
| 35 | Baseline peak expiratory flow | 0.6472 | 97.8% |
| 36 | Ferritin | 0.6472 | 97.7% |
| 37 | Phosphorus | 0.6476 | 98.0% |
| 38 | Mid-thigh circumference | 0.6481 | 98.3% |
| 39 | Hematocrit | 0.6486 | 98.7% |
| 40 | Maximum handgrip strength | 0.6483 | 98.5% |
| 41 | Fasting insulin | 0.6489 | 98.9% |
| 42 | Standing height | 0.6501 | 99.7% |
| 43 | Total iron-binding capacity | 0.6502 | 99.7% |
| 44 | Baseline FEV1 | 0.6509 | 100.2% |
| 45 | Fasting plasma glucose | 0.6512 | 100.4% |
| 46 | Serum triglycerides without a fasting requirement | 0.6506 | 100.0% |
