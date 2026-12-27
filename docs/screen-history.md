# Screening and clock archive

[v2026-12-25.5 and earlier releases](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/screen-history.md) · [Screening evidence for this fit](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.1/) · [Source access](../research/sources.md)

## Between releases

The first row counts individual names, excluding the family rows. Step 2 counts distinct measurements after splitting and merging. Steps 11–13 count the union of the two sex-specific sets.

| End of step | v2026-12-25.5 | v2026-12-27.7 | Difference across editions |
|---|---:|---:|---:|
| [1. Inventory all the ways a human being can be measured](inventory.md) | 4,266 | 4,272 | +6 |
| [2. Decide what qualifies as a biomarker](filters.md) | 2,351 | 2,356 | +5 |
| [3. Eliminate measurements that require chronological age](age-dependency.md) | 2,273 | 2,278 | +5 |
| [4. Eliminate measurements of personal history](personal-history.md) | 2,239 | 2,244 | +5 |
| [5. Eliminate measurements of progression](progression.md) | 2,202 | 2,207 | +5 |
| [6. Eliminate measurements of volition](behavior.md) | 1,924 | 1,922 | -2 |
| [7. Eliminate practically immutable measurements](modifiability.md) | 1,614 | 1,611 | -3 |
| [8. Eliminate inaccessible measurements](access.md) | 459 | 432 | -27 |
| [9. Require a recommended use](recognition.md) | 358 | 325 | -33 |
| [10. Require a dedicated systematic review or meta-analysis](reviews.md) | 253 | 234 | -19 |
| [11. Acquire age and mortality data](surveys.md) | 169 | 157 | -12 |
| [12. Require predictive value for mortality](screen.md) | 94 | 106 | +12 |
| [13. Exclude conflicts with recommendations](direction.md) | 58 | 102 | +44 |

## Filtering within v2026-12-27.7

Step 14 pools the sexes. The extra input checks can eliminate combinations without adding candidates.

| Step | Entered | Removed here | Remain |
|---|---:|---:|---:|
| [3. Eliminate measurements that require chronological age](age-dependency.md) | 2,356 | 78 | 2,278 |
| [4. Eliminate measurements of personal history](personal-history.md) | 2,278 | 34 | 2,244 |
| [5. Eliminate measurements of progression](progression.md) | 2,244 | 37 | 2,207 |
| [6. Eliminate measurements of volition](behavior.md) | 2,207 | 285 | 1,922 |
| [7. Eliminate practically immutable measurements](modifiability.md) | 1,922 | 311 | 1,611 |
| [8. Eliminate inaccessible measurements](access.md) | 1,611 | 1,179 | 432 |
| [9. Require a recommended use](recognition.md) | 432 | 107 | 325 |
| [10. Require a dedicated systematic review or meta-analysis](reviews.md) | 325 | 91 | 234 |
| [11. Acquire age and mortality data](surveys.md) | 234 | 77 | 157 |
| [12. Require predictive value for mortality](screen.md) | 157 | 51 | 106 |
| [13. Exclude conflicts with recommendations](direction.md) | 106 | 4 | 102 |
| [14. Eliminate unreliable measurements](repeatability.md) | 102 | 68 | 34 |

## Inputs and validation

The two studies used different screening rules and risk comparisons. The older model used completed-year matches. The current model uses continuous age adjustment. Differences between their reported C-indices cannot be attributed to the new equations alone.

### Men

v2026-12-25.5 used 14 readings. v2026-12-27.7 uses 20.

**Added.** Glycated hemoglobin, Blood urea nitrogen, Total calcium, C-reactive protein, Heart rate on the same ECG, QT interval on a resting ECG, Red cell count, Mean seated systolic pressure, Total protein, White cell count

**No longer required.** Forced expiratory volume in 1 second, Standing height, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 8 | 14 | 26 | 2,418 | 0.644  (0.622, 0.665) |
| v2026-12-27.7 | 11 | 20 | 37 | 434 | 0.656  (0.632, 0.679) |

### Women

v2026-12-25.5 used 17 readings. v2026-12-27.7 uses 25.

**Added.** Alkaline phosphatase, Blood urea nitrogen, Mean seated diastolic pressure, Hematocrit, Serum iron, Red cell count, Triceps skinfold, Spot urine albumin, Spot urine creatinine, Total 25-hydroxyvitamin D, White cell count

**No longer required.** Standing height, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 12 | 17 | 20 | 0 | 0.612  (0.589, 0.635) |
| v2026-12-27.7 | 21 | 25 | 34 | 0 | 0.635  (0.608, 0.662) |

## Access to the exact reading in v2026-12-27.5 and v2026-12-27.6

At Step 8 we removed [21 measurements](../research/changes.md) for which we could not establish routine access to the required result. Mid-expiratory flow and FEV₁/FEV₆ left the full panels in both sexes. Apolipoprotein A-I left the women’s full panel.

The two lung measurements also left the [repeatability list](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.6/studies/variation/decisions-14.md), which went from 41 to 39. Both clocks used Step 13 for candidate selection in both editions.

We reran the search with the smaller candidate sets. The table counts the readings a person needs to supply.

| Sex | Readings in v2026-12-27.5 | Readings in v2026-12-27.6 | Added | Removed |
|---|---:|---:|---|---|
| Men | 20 | 20 | None | None |
| Women | 26 | 25 | Serum iron, Absolute lymphocyte count | Forced expiratory volume in 1 second, Serum folate, Serum magnesium |

We compared both equations on the same people and pairs. Each model estimated its missing readings. Both used the same age weights for this comparison. The difference subtracts the earlier C-index from the revised one. We had already seen these test samples.

| Test | Sex | People | Pairs | v2026-12-27.5 C | v2026-12-27.6 C | Difference (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Internal | Men | 13,443 | 3,575,298 | 0.6553 | 0.6555 | +0.0002  (−0.0004, +0.0007) |
| Internal | Women | 15,010 | 3,770,959 | 0.6387 | 0.6354 | −0.0033  (−0.0090, +0.0024) |
| Later | Men | 4,795 | 343,474 | 0.6584 | 0.6581 | −0.0003  (−0.0019, +0.0013) |
| Later | Women | 5,158 | 188,166 | 0.7744 | 0.7678 | −0.0066  (−0.0234, +0.0102) |

All four 95% intervals for the change include zero. In the internal test, 434 men and 0 women had all the readings their equation required in both editions.

[Full paired results and complete records](../provenance/readout-comparison.json) · [Reproduce the comparison](reproduce.md#compare-editions) · [Archive through v2026-12-27.5](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.5/docs/screen-history.md)

## Repeatability in v2026-12-27.7

Of the 39 biomarkers that passed their own test, 5 fell out because an input failed. [34 remain](../studies/variation/decisions-14.md). This check is separate from the published equations.
