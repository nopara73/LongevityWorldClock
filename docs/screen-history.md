# Screening and clock archive

[v2026-12-25.5 and earlier releases](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/screen-history.md) · [Screening evidence for this fit](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/) · [Source access](../research/sources.md)

## Between releases

The first row counts individual names, excluding the family rows. Step 2 counts distinct measurements after splitting and merging. Steps 11–13 count the union of the two sex-specific sets.

| End of step | v2026-12-25.5 | v2026-12-26.3 | Difference across editions |
|---|---:|---:|---:|
| [1. Inventory all the ways a human being can be measured](inventory.md) | 4,266 | 4,272 | +6 |
| [2. Decide what qualifies as a biomarker](filters.md) | 2,351 | 2,356 | +5 |
| [3. Eliminate measurements that require chronological age](age-dependency.md) | 2,273 | 2,278 | +5 |
| [4. Eliminate measurements of personal history](personal-history.md) | 2,239 | 2,244 | +5 |
| [5. Eliminate measurements of progression](progression.md) | 2,202 | 2,207 | +5 |
| [6. Eliminate measurements of volition](behavior.md) | 1,924 | 1,922 | -2 |
| [7. Eliminate practically immutable measurements](modifiability.md) | 1,614 | 1,611 | -3 |
| [8. Eliminate inaccessible measurements](access.md) | 459 | 453 | -6 |
| [9. Require a recommended use](recognition.md) | 358 | 341 | -17 |
| [10. Require a dedicated systematic review or meta-analysis](reviews.md) | 253 | 247 | -6 |
| [11. Acquire age and mortality data](surveys.md) | 169 | 162 | -7 |
| [12. Require predictive value for mortality](screen.md) | 94 | 109 | +15 |
| [13. Exclude conflicts with recommendations](direction.md) | 58 | 105 | +47 |

## Filtering within v2026-12-26.3

| Step | Entered | Removed here | Remain |
|---|---:|---:|---:|
| [3. Eliminate measurements that require chronological age](age-dependency.md) | 2,356 | 78 | 2,278 |
| [4. Eliminate measurements of personal history](personal-history.md) | 2,278 | 34 | 2,244 |
| [5. Eliminate measurements of progression](progression.md) | 2,244 | 37 | 2,207 |
| [6. Eliminate measurements of volition](behavior.md) | 2,207 | 285 | 1,922 |
| [7. Eliminate practically immutable measurements](modifiability.md) | 1,922 | 311 | 1,611 |
| [8. Eliminate inaccessible measurements](access.md) | 1,611 | 1,158 | 453 |
| [9. Require a recommended use](recognition.md) | 453 | 112 | 341 |
| [10. Require a dedicated systematic review or meta-analysis](reviews.md) | 341 | 94 | 247 |
| [11. Acquire age and mortality data](surveys.md) | 247 | 85 | 162 |
| [12. Require predictive value for mortality](screen.md) | 162 | 53 | 109 |
| [13. Exclude conflicts with recommendations](direction.md) | 109 | 4 | 105 |

## Inputs and validation

The two studies used different screening rules and risk comparisons. The older model used completed-year matches. The current model uses continuous age adjustment. Differences between their reported C-indices cannot be attributed to the new equations alone.

### Men

v2026-12-25.5 used 14 readings. v2026-12-26.3 uses 20.

**Added.** Glycated hemoglobin, Blood urea nitrogen, Total calcium, C-reactive protein, Heart rate on the same ECG, QT interval on a resting ECG, Red cell count, Mean seated systolic pressure, Total protein, White cell count

**No longer required.** Forced expiratory volume in 1 second, Standing height, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 8 | 14 | 26 | 2,418 | 0.644  (0.622, 0.665) |
| v2026-12-26.3 | 11 | 20 | 37 | 434 | 0.655  (0.631, 0.679) |

### Women

v2026-12-25.5 used 17 readings. v2026-12-26.3 uses 26.

**Added.** Alkaline phosphatase, Blood urea nitrogen, Mean seated diastolic pressure, Forced expiratory volume in 1 second, Serum folate, Hematocrit, Serum magnesium, Red cell count, Triceps skinfold, Spot urine albumin, Spot urine creatinine, Total 25-hydroxyvitamin D, White cell count

**No longer required.** Standing height, Absolute lymphocyte count, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 12 | 17 | 20 | 0 | 0.612  (0.589, 0.635) |
| v2026-12-26.3 | 18 | 26 | 36 | 0 | 0.639  (0.612, 0.664) |

## The sleep revision from v2026-12-26.2 to v2026-12-26.3

We moved [seven sleep measurements](behavior-review.md) to Step 6. Six had reached the mortality screen. Only the Sleep Regularity Index had qualified for both full panels. Neither shorter equation had required it.

Testing fewer measurements changed the correction for multiple comparisons. Two more measurements qualified in women. [Transferrin](model.md) lacked measurements on admission. The triglyceride–glucose index multiplied by waist-to-height ratio entered the full panel.

We repeated the panel search. Men now supply systolic blood pressure and no longer need serum creatinine, prothrombin time or triceps skinfold. Women no longer need a lymphocyte count.

For each row we scored both equations on the same people and pairs, using the revised age weights for both. Each model estimated its own missing readings. The difference is the revised C-index minus the earlier one.

| Test | Sex | People | Pairs | v2026-12-26.2 C | v2026-12-26.3 C | Difference (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Internal | Men | 13,443 | 3,575,298 | 0.6577 | 0.6553 | −0.0024  (−0.0094, +0.0046) |
| Internal | Women | 15,010 | 3,770,959 | 0.6384 | 0.6387 | +0.0003  (−0.0021, +0.0027) |
| Later | Men | 4,795 | 343,474 | 0.6563 | 0.6584 | +0.0021  (−0.0287, +0.0330) |
| Later | Women | 5,158 | 188,166 | 0.7730 | 0.7744 | +0.0014  (−0.0053, +0.0082) |

All four intervals include zero. In the internal test, 434 men had every reading for the revised equation. No one had every reading for both editions, so we could only compare the equations by estimating missing values.

[Changes to each panel and numbers of complete records](../provenance/sleep-comparison.json) · [How to compare the two fits](reproduce.md#compare-editions)
