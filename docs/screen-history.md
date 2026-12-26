# Screening and clock archive

[v2026-12-25.5 and earlier releases](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/screen-history.md) · [Screening evidence for this fit](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.2/) · [Source access](../research/sources.md)

## Between releases

The first row counts individual names, excluding the family rows. Step 2 counts distinct measurements after splitting and merging. Steps 11–13 count the union of the two sex-specific sets.

| End of step | v2026-12-25.5 | v2026-12-26.1 | Difference across editions |
|---|---:|---:|---:|
| [1. Inventory all the ways a human being can be measured](inventory.md) | 4,266 | 4,272 | +6 |
| [2. Decide what qualifies as a biomarker](filters.md) | 2,351 | 2,356 | +5 |
| [3. Eliminate measurements that require chronological age](age-dependency.md) | 2,273 | 2,278 | +5 |
| [4. Eliminate measurements of personal history](personal-history.md) | 2,239 | 2,244 | +5 |
| [5. Eliminate measurements of progression](progression.md) | 2,202 | 2,207 | +5 |
| [6. Eliminate measurements of volition](behavior.md) | 1,924 | 1,929 | +5 |
| [7. Eliminate practically immutable measurements](modifiability.md) | 1,614 | 1,618 | +4 |
| [8. Eliminate inaccessible measurements](access.md) | 459 | 459 | +0 |
| [9. Require a recommended use](recognition.md) | 358 | 347 | -11 |
| [10. Require a dedicated systematic review or meta-analysis](reviews.md) | 253 | 253 | +0 |
| [11. Acquire age and mortality data](surveys.md) | 169 | 168 | -1 |
| [12. Require predictive value for mortality](screen.md) | 94 | 109 | +15 |
| [13. Exclude conflicts with recommendations](direction.md) | 58 | 105 | +47 |

## Filtering within v2026-12-26.1

| Step | Entered | Removed here | Remain |
|---|---:|---:|---:|
| [3. Eliminate measurements that require chronological age](age-dependency.md) | 2,356 | 78 | 2,278 |
| [4. Eliminate measurements of personal history](personal-history.md) | 2,278 | 34 | 2,244 |
| [5. Eliminate measurements of progression](progression.md) | 2,244 | 37 | 2,207 |
| [6. Eliminate measurements of volition](behavior.md) | 2,207 | 278 | 1,929 |
| [7. Eliminate practically immutable measurements](modifiability.md) | 1,929 | 311 | 1,618 |
| [8. Eliminate inaccessible measurements](access.md) | 1,618 | 1,159 | 459 |
| [9. Require a recommended use](recognition.md) | 459 | 112 | 347 |
| [10. Require a dedicated systematic review or meta-analysis](reviews.md) | 347 | 94 | 253 |
| [11. Acquire age and mortality data](surveys.md) | 253 | 85 | 168 |
| [12. Require predictive value for mortality](screen.md) | 168 | 59 | 109 |
| [13. Exclude conflicts with recommendations](direction.md) | 109 | 4 | 105 |

## Inputs and validation

The two studies used different screening rules and risk comparisons. The older model used completed-year matches. The current model uses continuous age adjustment. Differences between their reported C-indices cannot be attributed to the new equations alone.

### Men

v2026-12-25.5 used 14 readings. v2026-12-26.1 uses 22.

**Added.** Glycated hemoglobin, Blood urea nitrogen, Total calcium, Serum creatinine, C-reactive protein, Heart rate on the same ECG, Prothrombin time, QT interval on a resting ECG, Red cell count, Total protein, Triceps skinfold, White cell count

**No longer required.** Forced expiratory volume in 1 second, Standing height, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 8 | 14 | 26 | 2,418 | 0.644  (0.622, 0.665) |
| v2026-12-26.1 | 12 | 22 | 38 | 0 | 0.658  (0.635, 0.679) |

### Women

v2026-12-25.5 used 17 readings. v2026-12-26.1 uses 27.

**Added.** Alkaline phosphatase, Blood urea nitrogen, Mean seated diastolic pressure, Forced expiratory volume in 1 second, Serum folate, Hematocrit, Serum magnesium, Red cell count, Triceps skinfold, Spot urine albumin, Spot urine creatinine, Total 25-hydroxyvitamin D, White cell count

**No longer required.** Standing height, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 12 | 17 | 20 | 0 | 0.612  (0.589, 0.635) |
| v2026-12-26.1 | 19 | 27 | 34 | 0 | 0.638  (0.612, 0.664) |
