# Screening and clock archive

[v2026-12-25.5 and earlier releases](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/screen-history.md) · [Screening evidence for this fit](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2) · [Source access](../research/sources.md)

## From v2026-12-28.1 to v2026-12-28.2

The [Step 12 test](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-28.1/docs/screen.md) and its shuffles stayed the same. We now show how uncertainty affects the score for each biomarker. We also distinguished measurements below the detection limit from measured concentrations. The same biomarkers passed Steps 12 and 13 in each sex. We refitted both clocks with a new restriction. Each term can fall and then rise once, stay flat or run in one direction. [See the changes for each biomarker](../research/changes.md).

Step 14 retained 85 of 110 biomarkers. Of the 119 candidates and ingredients checked in both editions, 97 had repeat measurements. Their prediction errors and repeatability decisions were identical.

The arrows compare editions. The example ages use the same two [fictional profiles](../examples/synthetic.json) and each edition’s own age conversion. A single reading can appear in several terms. For instance, the lymphocyte count also entered the nutritional index.

| Sex | Step 12 | Step 13 | Step 14 | Full panel terms | Equation terms | Inputs | Example age (years) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Men | 106 → 106 | 96 → 96 | 75 → 75 | 75 → 75 | 18 → 18 | 17 → 17 | 25.0 → 25.0 |
| Women | 106 → 106 | 98 → 98 | 79 → 79 | 78 → 78 | 28 → 27 | 22 → 22 | 19.6 → 19.5 |

| Sex | Where the list changed | Added | Removed |
|---|---|---|---|
| Women | Required readings | Blood urea nitrogen, Serum uric acid | Serum creatinine, Absolute lymphocyte count |
| Women | Equation terms | [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/110/women), [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/864/women) | [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/109/women), [Absolute lymphocyte count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/972/women), [Onodera prognostic nutritional index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7152/women) |

### Comparing the same participants

We estimated missing readings using the other eligible measurements in each edition. We applied the same age weights to both scores on the same pairs. The intervals describe uncertainty in the difference on these test samples. We had seen results from both samples during development.

| Sample | Sex | Common participants | Pairs | v2026-12-28.1 C | v2026-12-28.2 C | Difference (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Internal | Men | 13,443 | 3,575,298 | 0.6538 | 0.6538 | 0.0000  (0.0000, 0.0000) |
| Internal | Women | 15,010 | 3,770,959 | 0.6337 | 0.6344 | +0.0007  (−0.0041, +0.0056) |
| Later | Men | 4,795 | 343,474 | 0.6579 | 0.6579 | 0.0000  (0.0000, 0.0000) |
| Later | Women | 5,158 | 188,166 | 0.7763 | 0.7710 | −0.0053  (−0.0233, +0.0127) |

### Internal comparison with every input measured in both editions

- Men · 1,901 participants, C 0.6398 → 0.6398. Difference 0.0000  (0.0000, 0.0000) (95% CI).
- Women · 2,011 participants, C 0.6903 → 0.6990. Difference +0.0087  (−0.0075, +0.0248) (95% CI).

### Both curve changes together, starting from v2026-12-27.9

The first comparison starts after we changed the individual biomarker tests. Here we go back to the equations in use before either change. We compare the predictions directly on the same people. The small gain in women on the internal sample was less certain in the later sample.

| Sample | Sex | Common participants | Pairs | v2026-12-27.9 C | v2026-12-28.2 C | Difference (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Internal | Men | 13,443 | 3,575,298 | 0.6544 | 0.6538 | −0.0005  (−0.0031, +0.0020) |
| Internal | Women | 15,010 | 3,770,959 | 0.6319 | 0.6344 | +0.0026  (+0.0008, +0.0044) |
| Later | Men | 4,795 | 343,474 | 0.6562 | 0.6579 | +0.0017  (−0.0022, +0.0056) |
| Later | Women | 5,158 | 188,166 | 0.7649 | 0.7710 | +0.0061  (−0.0047, +0.0169) |

[Paired results, changes in coverage and complete cases](../provenance/rms-comparison.json) · [Reproduction](reproduce.md#compare-editions)

## Between releases

The first row counts individual names, excluding the family rows. Step 2 counts distinct measurements after splitting and merging. Steps 11–13 count the union of the two sex-specific sets.

| End of step | v2026-12-25.5 | v2026-12-28.2 | Difference across editions |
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
| [12. Require predictive value for mortality](screen.md) | 94 | 117 | +23 |
| [13. Exclude conflicts with recommendations](direction.md) | 58 | 110 | +52 |

## Filtering within v2026-12-28.2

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
| [12. Require predictive value for mortality](screen.md) | 161 | 44 | 117 |
| [13. Exclude conflicts with recommendations](direction.md) | 117 | 7 | 110 |
| [14. Eliminate unreliable measurements](repeatability.md) | 110 | 25 | 85 |

## Inputs and validation

The two studies used different screening rules and risk comparisons. The older model used completed-year matches. The current model uses continuous age adjustment. Differences between their reported C-indices cannot be attributed to the new equations alone.

### Men

v2026-12-25.5 used 14 readings. v2026-12-28.2 uses 17.

**Added.** Glycated hemoglobin, Blood urea nitrogen, C-reactive protein, Red cell count, Mean seated systolic pressure, Total serum protein, White blood cell count

**No longer required.** Baseline FEV1, Standing height, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 8 | 14 | 26 | 2,418 | 0.644  (0.622, 0.665) |
| v2026-12-28.2 | 10 | 17 | 31 | 1,901 | 0.654  (0.630, 0.677) |

### Women

v2026-12-25.5 used 17 readings. v2026-12-28.2 uses 22.

**Added.** Alkaline phosphatase, Blood urea nitrogen, Mean seated diastolic pressure, Hematocrit, Red cell count, Triceps skinfold, Spot urine albumin, Spot urine creatinine, Total 25-hydroxyvitamin D, White blood cell count

**No longer required.** Erythrocyte sedimentation rate, Standing height, Absolute lymphocyte count, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 12 | 17 | 20 | 0 | 0.612  (0.589, 0.635) |
| v2026-12-28.2 | 16 | 22 | 28 | 2,013 | 0.634  (0.607, 0.661) |

[v2026-12-27.7 to v2026-12-27.8](../provenance/reliability-comparison.json) · [v2026-12-27.8 to v2026-12-27.9](../provenance/repeatability-comparison.json) · [v2026-12-27.9 to v2026-12-28.1](../provenance/shape-comparison.json) · [How the shape restriction affected both clocks](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-28.1/docs/screen-history.md) · [Changes to Steps 2–13](../research/changes.md)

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
