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
| Calibration alone | 0.6383 (0.6143–0.6617) | -0.02 (-0.34 to +0.31) | 0.6267 (0.6021–0.6507) | +0.36 (-0.05 to +0.76) |
| Calibration and overlap discount | 0.6370 (0.6127–0.6606) | -0.15 (-0.81 to +0.51) | 0.6287 (0.6048–0.6520) | +0.55 (-0.03 to +1.14) |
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
| Calibration alone | 0.6881 (0.5853–0.7751) | +0.25 (-0.59 to +1.08) | 0.7066 (0.5448–0.8289) | +1.49 (+0.21 to +2.77) |
| Calibration and overlap discount | 0.6985 (0.6037–0.7790) | +1.29 (-0.50 to +3.09) | 0.7167 (0.5552–0.8368) | +2.51 (+0.25 to +4.76) |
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
- We also tried discounting overlap alone, calibrating curves separately, and doing both. Both calibrated models learn each multiplier from measured pairs only. The overlap calculation and personal scoring include estimated contributions.
- Cox regression weights were nonnegative. We allowed different baseline hazards by wave and accounted for entry, tied deaths, sampling weights and age. We tried the individual scores, principal components, multiple factor analysis, elastic net, ridge and lasso. Five development folds selected tuning settings with the individual curves held fixed.
- Joint pairwise weights let the curves compete for weight. The joint spline refit also let their shapes change. It used the full eligible panel with shared smoothing. The [prior equation](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-29.1) started from a different pool and used its own reconstruction.
- The [complete numerical comparison](../studies/scoring/comparison.json) uses the same age adjustment and pairs for every method. Later surveys had few deaths and different follow-up.

### What the two adjustments bought us

Our score minus the comparison score, in C-index percentage points. “Short” allows only the readings up to the first 95% crossing. “Calibrated” omits the overlap discount.

| Panel | Sample | Comparison | Difference (95% CI) |
| --- | ---: | ---: | ---: |
| Men | Internal | mean | -0.15 (-0.81 to +0.51) |
| Men | Internal | short | +0.75 (+0.07 to +1.42) |
| Men | Internal | calibrated | -0.13 (-0.60 to +0.34) |
| Men | Later | mean | +1.29 (-0.50 to +3.09) |
| Men | Later | short | -0.03 (-1.66 to +1.59) |
| Men | Later | calibrated | +1.05 (-0.44 to +2.53) |
| Women | Internal | mean | +0.55 (-0.03 to +1.14) |
| Women | Internal | short | +0.72 (-0.00 to +1.44) |
| Women | Internal | calibrated | +0.20 (-0.17 to +0.56) |
| Women | Later | mean | +2.51 (+0.25 to +4.76) |
| Women | Later | short | -2.87 (-5.74 to +0.01) |
| Women | Later | calibrated | +1.02 (-0.57 to +2.60) |

### Checks on age and coverage

Follow-up is the median in years. The age column uses age alone as a predictor after adjustment. Empty counts people with none of the shorter list available. We assigned them the unconditional estimate for this comparison. The last column repeats evaluation of the full score with the age adjustment re-estimated from this panel’s development records.

| Panel | Sample | People | Follow-up | Age | Short list C (95% CI) | Empty | Refitted adjustment |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,443 | 12.4 | 0.4884 | 0.6295 (0.6042–0.6542) | 576 | 0.6370 |
| Men | Later | 4,795 | 3.0 | 0.4487 | 0.6989 (0.6103–0.7747) | 0 | 0.6985 |
| Women | Internal | 15,006 | 13.6 | 0.4851 | 0.6215 (0.5980–0.6444) | 81 | 0.6286 |
| Women | Later | 5,158 | 3.0 | 0.4936 | 0.7454 (0.5930–0.8547) | 0 | 0.7167 |

An age-only C-index of 0.50 would indicate perfect balance on that check. The later male sample shows the largest departure. Age adjustment cannot make populations interchangeable.

## Reading order

The list is the order chosen on all development records. C-indices use separate orders learned in the training portion of each fold. Gain is (C − 0.5) divided by the corresponding full-list difference. These averages need not improve at every single addition.

### Men

| Readings | Added | C-index | Gain kept |
| --- | ---: | ---: | ---: |
| 1 | Baseline FEV1 | 0.5369 | 24.1% |
| 2 | Spot urine albumin | 0.5624 | 40.7% |
| 3 | Hematocrit | 0.5664 | 43.3% |
| 4 | C-reactive protein | 0.5782 | 51.1% |
| 5 | Mid-upper arm circumference | 0.6021 | 66.6% |
| 6 | Blood urea nitrogen | 0.6035 | 67.6% |
| 7 | Platelet count | 0.6056 | 69.0% |
| 8 | Random blood glucose | 0.6102 | 72.0% |
| 9 | Red cell distribution width (RDW-CV) | 0.6161 | 75.8% |
| 10 | Resting pulse | 0.6201 | 78.4% |
| 11 | Spot urine creatinine | 0.6246 | 81.4% |
| 12 | Total serum protein | 0.6276 | 83.3% |
| 13 | Alkaline phosphatase | 0.6278 | 83.4% |
| 14 | Phosphorus | 0.6288 | 84.1% |
| 15 | Total bilirubin | 0.6312 | 85.6% |
| 16 | Absolute lymphocyte count | 0.6307 | 85.3% |
| 17 | Serum uric acid | 0.6310 | 85.5% |
| 18 | Serum folate | 0.6333 | 87.0% |
| 19 | Mean seated systolic pressure | 0.6381 | 90.2% |
| 20 | Serum creatinine | 0.6398 | 91.2% |
| 21 | Serum albumin | 0.6426 | 93.1% |
| 22 | Serum chloride | 0.6434 | 93.6% |
| 23 | Hip circumference | 0.6436 | 93.7% |
| 24 | Serum iron | 0.6429 | 93.3% |
| 25 | Serum potassium | 0.6442 | 94.1% |
| 26 | HDL cholesterol | 0.6459 | 95.2% |
| 27 | Total iron-binding capacity | 0.6455 | 95.0% |
| 28 | Lymphocyte percentage | 0.6465 | 95.6% |
| 29 | Mean seated diastolic pressure | 0.6466 | 95.7% |
| 30 | Triceps skinfold | 0.6478 | 96.5% |
| 31 | Glycated hemoglobin | 0.6494 | 97.5% |
| 32 | Maximum handgrip strength | 0.6501 | 98.0% |
| 33 | Ferritin | 0.6510 | 98.5% |
| 34 | Red cell count | 0.6504 | 98.2% |
| 35 | Total blood homocysteine | 0.6511 | 98.6% |
| 36 | Simple visual reaction time | 0.6506 | 98.3% |
| 37 | Vitamin B12 | 0.6509 | 98.5% |
| 38 | Serum C-peptide | 0.6510 | 98.5% |
| 39 | Mid-thigh circumference | 0.6515 | 98.9% |
| 40 | Hemoglobin | 0.6529 | 99.8% |
| 41 | Baseline peak expiratory flow | 0.6535 | 100.2% |
| 42 | Baseline forced vital capacity | 0.6531 | 100.0% |
| 43 | Maximum grip strength of the weaker hand | 0.6532 | 100.0% |

### Women

| Readings | Added | C-index | Gain kept |
| --- | ---: | ---: | ---: |
| 1 | Serum C-peptide | 0.5167 | 11.0% |
| 2 | Spot urine albumin | 0.5445 | 29.4% |
| 3 | Red cell distribution width (RDW-CV) | 0.5564 | 37.2% |
| 4 | Baseline FEV1 | 0.5636 | 42.0% |
| 5 | Lymphocyte percentage | 0.5682 | 45.1% |
| 6 | Red cell count | 0.5816 | 53.9% |
| 7 | Alkaline phosphatase | 0.5938 | 61.9% |
| 8 | Mid-upper arm circumference | 0.6021 | 67.4% |
| 9 | Serum folate | 0.6052 | 69.5% |
| 10 | Total serum protein | 0.6079 | 71.3% |
| 11 | Serum creatinine | 0.6130 | 74.7% |
| 12 | Serum iron | 0.6188 | 78.5% |
| 13 | Fasting plasma glucose | 0.6235 | 81.6% |
| 14 | White blood cell count | 0.6265 | 83.6% |
| 15 | Gamma-glutamyltransferase | 0.6308 | 86.4% |
| 16 | HDL cholesterol | 0.6332 | 88.0% |
| 17 | Serum albumin | 0.6366 | 90.3% |
| 18 | Mean seated diastolic pressure | 0.6423 | 94.0% |
| 19 | Hemoglobin | 0.6447 | 95.6% |
| 20 | Serum potassium | 0.6446 | 95.5% |
| 21 | Absolute lymphocyte count | 0.6457 | 96.3% |
| 22 | Serum uric acid | 0.6461 | 96.5% |
| 23 | Triceps skinfold | 0.6453 | 96.0% |
| 24 | Total 25-hydroxyvitamin D | 0.6451 | 95.8% |
| 25 | Spot urine creatinine | 0.6467 | 96.9% |
| 26 | Serum triglycerides without a fasting requirement | 0.6482 | 97.9% |
| 27 | Platelet count | 0.6477 | 97.6% |
| 28 | Phosphorus | 0.6479 | 97.7% |
| 29 | C-reactive protein | 0.6473 | 97.3% |
| 30 | Blood urea nitrogen | 0.6471 | 97.2% |
| 31 | Total blood homocysteine | 0.6470 | 97.1% |
| 32 | Hip circumference | 0.6474 | 97.4% |
| 33 | Serum chloride | 0.6474 | 97.4% |
| 34 | Total bilirubin | 0.6480 | 97.8% |
| 35 | Maximum handgrip strength | 0.6477 | 97.6% |
| 36 | Hematocrit | 0.6479 | 97.7% |
| 37 | Mid-thigh circumference | 0.6498 | 98.9% |
| 38 | Ferritin | 0.6499 | 99.0% |
| 39 | Total iron-binding capacity | 0.6497 | 98.9% |
| 40 | Glycated hemoglobin | 0.6507 | 99.6% |
| 41 | Baseline peak expiratory flow | 0.6507 | 99.5% |
| 42 | Fasting insulin | 0.6509 | 99.7% |
| 43 | Random blood glucose | 0.6513 | 100.0% |
| 44 | Baseline forced vital capacity | 0.6513 | 99.9% |
| 45 | Standing height | 0.6509 | 99.7% |
| 46 | Fasting triglycerides | 0.6514 | 100.0% |
