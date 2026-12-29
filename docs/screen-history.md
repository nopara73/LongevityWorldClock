# Screening and clock archive

[v2026-12-25.5 and earlier releases](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/screen-history.md) · [Screening evidence for this fit](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3) · [Source access](../research/sources.md)

## From v2026-12-28.2 to v2026-12-29.1

The [previous screen](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-28.2/docs/screen.md) compared each measurement with the average for a person’s age. We now estimate the association with the reading itself, adjusting for age separately in each month and shuffle. We also let uncertainty grow when we extend an individual curve beyond measured values. That penalty affects illustrations. The equations use the measurements that pass screening and fit their contributions together. [See the changes for each biomarker](../research/changes.md).

Step 14 retained 86 of 111 biomarkers. Of the 116 candidates and ingredients checked in both editions, 96 had repeat measurements. Their prediction errors were identical. We corrected for multiple testing across the current set.

The arrows compare editions. The example ages use the same two [fictional profiles](../examples/synthetic.json) and each edition’s own age conversion. A single reading can appear in several terms.

| Sex | Step 12 | Step 13 | Step 14 | Full panel terms | Equation terms | Inputs | Example age (years) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Men | 106 → 101 | 96 → 91 | 75 → 72 | 75 → 72 | 18 → 18 | 17 → 17 | 25.0 → 25.3 |
| Women | 106 → 106 | 98 → 100 | 79 → 79 | 78 → 78 | 27 → 26 | 22 → 21 | 19.5 → 19.2 |

| Sex | Where the list changed | Added | Removed |
|---|---|---|---|
| Men | Step 12 | — | [Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/32/men), [Serum magnesium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/133/men), [Absolute basophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/967/men), [Conicity index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6639/men), [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7483/men) |
| Men | Step 13 | — | [Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/32/men), [Serum magnesium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/133/men), [Absolute basophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/967/men), [Conicity index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6639/men), [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7483/men) |
| Men | Step 14 | — | [Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/32/men), [Conicity index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6639/men), [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7483/men) |
| Women | Step 12 | [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/690/women), [Animals named in one minute](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/866/women), [Timed urine creatinine clearance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6705/women) | [Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1454/women), [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7077/women), [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7483/women) |
| Women | Step 13 | [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/93/women), [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/690/women), [Animals named in one minute](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/866/women), [Calculated LDL cholesterol (Sampson, NIH equation 2)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1230/women), [Timed urine creatinine clearance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6705/women) | [Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1454/women), [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7077/women), [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7483/women) |
| Women | Step 14 | [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/93/women), [Calculated LDL cholesterol (Sampson, NIH equation 2)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1230/women) | [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7077/women), [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7483/women) |
| Women | Required readings | — | Serum uric acid |
| Women | Equation terms | — | [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/864/women) |

### Comparing the same participants

We estimated missing readings using the other eligible measurements in each edition. We applied the same age weights to both scores on the same pairs. The intervals describe uncertainty in the difference on these test samples. We had seen results from both samples during development.

| Sample | Sex | Common participants | Pairs | v2026-12-28.2 C | v2026-12-29.1 C | Difference (95% CI) |
|---|---|---:|---:|---:|---:|---:|
| Internal | Men | 13,443 | 3,575,298 | 0.6538 | 0.6535 | −0.0004  (−0.0010, +0.0003) |
| Internal | Women | 15,010 | 3,770,959 | 0.6344 | 0.6354 | +0.0009  (−0.0013, +0.0032) |
| Later | Men | 4,795 | 343,474 | 0.6579 | 0.6581 | +0.0002  (−0.0036, +0.0040) |
| Later | Women | 5,158 | 188,166 | 0.7710 | 0.7820 | +0.0110  (−0.0033, +0.0254) |

### Internal comparison with every input measured in both editions

- Men · 1,901 participants, C 0.6398 → 0.6387. Difference −0.0011  (−0.0029, +0.0007) (95% CI).
- Women · 2,013 participants, C 0.6990 → 0.6980. Difference −0.0009  (−0.0074, +0.0055) (95% CI).

[Paired results, changes in coverage and complete cases](../provenance/scale-comparison.json) · [Reproduction](reproduce.md#compare-editions)

## Between releases

The first row counts individual names, excluding the family rows. Step 2 counts distinct measurements after splitting and merging. Steps 11–13 count the union of the two sex-specific sets.

| End of step | v2026-12-25.5 | v2026-12-29.1 | Difference across editions |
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
| [12. Require predictive value for mortality](screen.md) | 94 | 116 | +22 |
| [13. Exclude conflicts with recommendations](direction.md) | 58 | 111 | +53 |

## Filtering within v2026-12-29.1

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
| [12. Require predictive value for mortality](screen.md) | 161 | 45 | 116 |
| [13. Exclude conflicts with recommendations](direction.md) | 116 | 5 | 111 |
| [14. Eliminate unreliable measurements](repeatability.md) | 111 | 25 | 86 |

## Inputs and validation

The two studies used different screening rules and risk comparisons. The older model used completed-year matches. The current model uses continuous age adjustment. Differences between their reported C-indices cannot be attributed to the new equations alone.

### Men

v2026-12-25.5 used 14 readings. v2026-12-29.1 uses 17.

**Added.** Glycated hemoglobin, Blood urea nitrogen, C-reactive protein, Red cell count, Mean seated systolic pressure, Total serum protein, White blood cell count

**No longer required.** Baseline FEV1, Standing height, Body weight, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 8 | 14 | 26 | 2,418 | 0.644  (0.622, 0.665) |
| v2026-12-29.1 | 10 | 17 | 30 | 1,901 | 0.653  (0.630, 0.677) |

### Women

v2026-12-25.5 used 17 readings. v2026-12-29.1 uses 21.

**Added.** Alkaline phosphatase, Blood urea nitrogen, Mean seated diastolic pressure, Hematocrit, Red cell count, Triceps skinfold, Spot urine albumin, Spot urine creatinine, Total 25-hydroxyvitamin D, White blood cell count

**No longer required.** Erythrocyte sedimentation rate, Standing height, Absolute lymphocyte count, Body weight, Serum uric acid, Waist circumference

| Edition | 90% | 95% | 99% | Complete in internal test | C with gaps filled (95% CI) |
|---|---:|---:|---:|---:|---|
| v2026-12-25.5 | 12 | 17 | 20 | 0 | 0.612  (0.589, 0.635) |
| v2026-12-29.1 | 16 | 21 | 28 | 2,013 | 0.635  (0.608, 0.662) |

[v2026-12-27.7 to v2026-12-27.8](../provenance/reliability-comparison.json) · [v2026-12-27.8 to v2026-12-27.9](../provenance/repeatability-comparison.json) · [v2026-12-27.9 to v2026-12-28.1](../provenance/shape-comparison.json) · [v2026-12-28.1 to v2026-12-28.2](../provenance/rms-comparison.json) · [How the single-turn restriction affected both clocks](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-28.2/docs/screen-history.md) · [Changes to Steps 2–13](../research/changes.md)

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
