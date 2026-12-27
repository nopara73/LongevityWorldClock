# Screening and clock archive

[v2026-12-25.5 and earlier releases](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/screen-history.md) · [Screening evidence for this fit](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-27.2) · [Source access](../research/sources.md)

## From v2026-12-27.8 to v2026-12-27.9

[v2026-12-27.8](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-27.8) required the first reading to cut prediction error by more than half. In v2026-12-27.9 we tested whether it predicted the next reading better than the population median. The paired readings, prediction errors and multiple-testing correction stayed the same. Step 14 retained 81 of 102 biomarkers, up from 34. Both editions required each underlying input to pass.

The arrows compare editions. The example ages use the same two [fictional profiles](../examples/synthetic.json) and each edition’s own age conversion. A larger panel can also change the reference population. Participants need at least one measurement from the full panel to enter it.

| Sex | Step 13 | Step 14 | Full panel terms | Equation terms | Inputs | Example age (years) |
|---|---:|---:|---:|---:|---:|---:|
| Men | 90 → 90 | 31 → 74 | 31 → 74 | 12 → 17 | 10 → 16 | 25.3 → 25.9 |
| Women | 90 → 90 | 31 → 72 | 30 → 71 | 15 → 27 | 12 → 22 | 20.9 → 20.1 |

**Men**

Added · Serum albumin, Blood urea nitrogen, C-reactive protein, Resting pulse, Mean seated systolic pressure, Spot urine albumin, Spot urine creatinine, White blood cell count

Removed · Serum creatinine, Triceps skinfold

**Women**

Added · Serum albumin, Blood urea nitrogen, C-reactive protein, Mean seated diastolic pressure, Random blood glucose, Hemoglobin, HDL cholesterol, Resting pulse, Mean seated systolic pressure, Serum uric acid, Spot urine albumin, Spot urine creatinine, Total 25-hydroxyvitamin D, White blood cell count

Removed · Glycated hemoglobin, Serum creatinine, Mid-thigh circumference, Waist circumference

### Comparing the same participants

We estimated missing readings using the other eligible measurements in each edition. We applied the same age weights to both scores on the same pairs. The intervals describe uncertainty in the difference on these test samples. We had seen results from both samples during development.

| Sample | Sex | Common participants | Pairs | v2026-12-27.8 C | v2026-12-27.9 C | Difference (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Internal | Men | 13,247 | 3,549,193 | 0.6174 | 0.6544 | +0.0370  (+0.0197, +0.0543) |
| Internal | Women | 14,804 | 3,744,899 | 0.6005 | 0.6317 | +0.0313  (+0.0151, +0.0474) |
| Later | Men | 4,761 | 334,436 | 0.6676 | 0.6588 | −0.0087  (−0.0439, +0.0265) |
| Later | Women | 5,109 | 183,983 | 0.7451 | 0.7644 | +0.0193  (−0.0712, +0.1098) |

### Internal comparison with every input measured in both editions

- Men · 1,868 participants, C 0.6613 → 0.6437. Difference −0.0176  (−0.0593, +0.0241) (95% CI).
- Women · 1,066 participants, C 0.6304 → 0.6851. Difference +0.0547  (+0.0074, +0.1020) (95% CI).

[Paired results, changes in coverage and complete cases](../provenance/repeatability-comparison.json) · [Reproduction](reproduce.md#compare-editions)

## Between releases

The first row counts individual names, excluding the family rows. Step 2 counts distinct measurements after splitting and merging. Steps 11–13 count the union of the two sex-specific sets.

| End of step | v2026-12-25.5 | v2026-12-27.9 | Difference across editions |
|---|---:|---:|---:|
| [1. Inventory all the ways a human being can be measured](inventory.md) | 4,266 | 4,272 | +6 |
| [2. Decide what qualifies as a biomarker](filters.md) | 2,351 | 2,417 | +66 |
| [3. Eliminate measurements that require chronological age](age-dependency.md) | 2,273 | 2,316 | +43 |
| [4. Eliminate measurements of personal history](personal-history.md) | 2,239 | 2,282 | +43 |
| [5. Eliminate measurements of progression](progression.md) | 2,202 | 2,245 | +43 |
| [6. Eliminate measurements of volition](behavior.md) | 1,924 | 1,960 | +36 |
| [7. Eliminate practically immutable measurements](modifiability.md) | 1,614 | 1,649 | +35 |
| [8. Eliminate inaccessible measurements](access.md) | 459 | 442 | -17 |
| [9. Require a recommended use](recognition.md) | 358 | 335 | -23 |
| [10. Require a dedicated systematic review or meta-analysis](reviews.md) | 253 | 239 | -14 |
| [11. Acquire age and mortality data](surveys.md) | 169 | 161 | -8 |
| [12. Require predictive value for mortality](screen.md) | 94 | 106 | +12 |
| [13. Exclude conflicts with recommendations](direction.md) | 58 | 102 | +44 |

## Filtering within v2026-12-27.9

Step 14 pools the sexes. The extra input checks can eliminate combinations without adding candidates.

| Step | Entered | Removed here | Remain |
|---|---:|---:|---:|
| [3. Eliminate measurements that require chronological age](age-dependency.md) | 2,417 | 101 | 2,316 |
| [4. Eliminate measurements of personal history](personal-history.md) | 2,316 | 34 | 2,282 |
| [5. Eliminate measurements of progression](progression.md) | 2,282 | 37 | 2,245 |
| [6. Eliminate measurements of volition](behavior.md) | 2,245 | 285 | 1,960 |
| [7. Eliminate practically immutable measurements](modifiability.md) | 1,960 | 311 | 1,649 |
| [8. Eliminate inaccessible measurements](access.md) | 1,649 | 1,207 | 442 |
| [9. Require a recommended use](recognition.md) | 442 | 107 | 335 |
| [10. Require a dedicated systematic review or meta-analysis](reviews.md) | 335 | 96 | 239 |
| [11. Acquire age and mortality data](surveys.md) | 239 | 78 | 161 |
| [12. Require predictive value for mortality](screen.md) | 161 | 55 | 106 |
| [13. Exclude conflicts with recommendations](direction.md) | 106 | 4 | 102 |
| [14. Eliminate unreliable measurements](repeatability.md) | 102 | 21 | 81 |

## Inputs and validation

The two studies used different screening rules and risk comparisons. The older model used completed-year matches. The current model uses continuous age adjustment. Differences between their reported C-indices cannot be attributed to the new equations alone.

### Men

v2026-12-25.5 used 14 readings. v2026-12-27.9 uses 16.

**Added.** Glycated hemoglobin, Blood urea nitrogen, C-reactive protein, Red cell count, Mean seated systolic pressure, White blood cell count

**No longer required.** Baseline FEV1, Standing height, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 8 | 14 | 26 | 2,418 | 0.644  (0.622, 0.665) |
| v2026-12-27.9 | 10 | 16 | 31 | 1,903 | 0.654  (0.631, 0.677) |

### Women

v2026-12-25.5 used 17 readings. v2026-12-27.9 uses 22.

**Added.** Alkaline phosphatase, Blood urea nitrogen, Mean seated diastolic pressure, Hematocrit, Red cell count, Triceps skinfold, Spot urine albumin, Spot urine creatinine, Total 25-hydroxyvitamin D, White blood cell count

**No longer required.** Erythrocyte sedimentation rate, Standing height, Absolute lymphocyte count, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 12 | 17 | 20 | 0 | 0.612  (0.589, 0.635) |
| v2026-12-27.9 | 15 | 22 | 29 | 2,013 | 0.632  (0.604, 0.658) |

[v2026-12-27.7 to v2026-12-27.8](../provenance/reliability-comparison.json) · [How enforcing Step 14 affected both clocks](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.8/docs/screen-history.md) · [Changes to Steps 2–13](../research/changes.md)

## Access to the exact reading in v2026-12-27.5 and v2026-12-27.6

At Step 8 we removed [21 measurements](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.6/research/changes.md) for which we could not establish routine access to the required result. Mid-expiratory flow and FEV₁/FEV₆ left the full panels in both sexes. Apolipoprotein A-I left the women’s full panel.

The two lung measurements also left the [repeatability list](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.6/studies/variation/decisions-14.md), which went from 41 to 39. Both clocks used Step 13 for candidate selection in both editions.

We reran the search with the smaller candidate sets. The table counts the readings a person needs to supply.

| Sex | Readings in v2026-12-27.5 | Readings in v2026-12-27.6 | Added | Removed |
|---|---:|---:|---|---|
| Men | 20 | 20 | None | None |
| Women | 26 | 25 | Serum iron, Absolute lymphocyte count | Baseline FEV1, Serum folate, Serum magnesium |

We compared both equations on the same people and pairs. Each model estimated its missing readings. Both used the same age weights for this comparison. The difference subtracts the earlier C-index from the revised one. We had already seen these test samples.

| Test | Sex | People | Pairs | v2026-12-27.5 C | v2026-12-27.6 C | Difference (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Internal | Men | 13,443 | 3,575,298 | 0.6553 | 0.6555 | +0.0002  (−0.0004, +0.0007) |
| Internal | Women | 15,010 | 3,770,959 | 0.6387 | 0.6354 | −0.0033  (−0.0090, +0.0024) |
| Later | Men | 4,795 | 343,474 | 0.6584 | 0.6581 | −0.0003  (−0.0019, +0.0013) |
| Later | Women | 5,158 | 188,166 | 0.7744 | 0.7678 | −0.0066  (−0.0234, +0.0102) |

All four 95% intervals for the change include zero. In the internal test, 434 men and 0 women had all the readings their equation required in both editions.

[Full paired results and complete records](../provenance/readout-comparison.json) · [Reproduce the comparison](reproduce.md#compare-editions) · [Archive through v2026-12-27.5](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.5/docs/screen-history.md)
