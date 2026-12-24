# How the study changed

We changed both the pool of measurements and how we tested them. [The previous release](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-22.12) required an age trend, then judged its direction, then tested mortality. In v2026-12-24.1 a flat age profile can still predict an earlier death among peers.

The study grew from 94,120 to 111,028 examinations linked to mortality. The [study list](surveys.md) describes what each source contributed.

## Comparing editions

Each column describes a separate analysis. A count can increase between releases even though a filter only removes candidates within one release.

| Result | v2026-12-22.12 | v2026-12-24.1 | Difference across editions |
|---|---:|---:|---:|
| [Inventory](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#inventory/individual) | 3,797 | 4,167 | +370 |
| [Definitions](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-2/kept) | 2,210 | 2,272 | +62 |
| [Age input](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-3/kept) | 2,112 | 2,194 | +82 |
| [Behavior](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-4/kept) | 1,794 | 1,882 | +88 |
| [Modifiability](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-5/kept) | 1,483 | 1,554 | +71 |
| [Access](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-6/kept) | 543 | 479 | -64 |
| [Recommended use](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-7/kept) | 450 | 364 | -86 |
| [Reviews](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-8/kept) | 332 | 259 | -73 |

Of the [370 names added since v2026-12-22.12](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#inventory/edition), 247 refer to existing decisions. We assessed [123 candidates](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#inventory/edition?from=screened) at Step 2, merged 7 with existing quantities and excluded 11 ratings. That left 105 distinct additions. Rechecks of older names also changed the list.

**New entries in the final pool.** [Geriatric Nutritional Risk Index (GNRI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7482). **New entries in the equations.** [Geriatric Nutritional Risk Index (GNRI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7482).

In v2026-12-22.11, 471 measurements passed the access filter. In v2026-12-22.12 the figure was 543. That difference of 72 compares editions. Within v2026-12-22.12, Step 6 removed 940 of 1,483 readings.

[What changed at the access check](access-changes.md) · [What we did with the 67 unresolved names](rechecks.md) · [Which methods now count once](methods.md)

## Filtering within v2026-12-24.1

The inventory contains 4,167 individual entries and 97 additional families. Step 2 changed what we counted. It produced 2,272 distinct readings after splits, combinations and exclusions. The next table starts with those readings. From Step 9 onward a reading leaves the combined count only when neither sex qualifies.

| Step | Entering | Removed here | Remaining |
|---|---:|---:|---:|
| [3. Age input](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-3) | 2,272 | [78](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-3/lost) | [2,194](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-3/kept) |
| [4. Behavior](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-4) | 2,194 | [312](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-4/lost) | [1,882](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-4/kept) |
| [5. Modifiability](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-5) | 1,882 | [328](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-5/lost) | [1,554](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-5/kept) |
| [6. Access](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-6) | 1,554 | [1,075](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-6/lost) | [479](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-6/kept) |
| [7. Recommended use](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-7) | 479 | [115](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-7/lost) | [364](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-7/kept) |
| [8. Reviews](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-8) | 364 | [105](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-8/lost) | [259](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-8/kept) |
| [9. Data](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-9) | 259 | [89](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-9/lost) | [170](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-9/kept) |
| [10. Mortality](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-10) | 170 | [76](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-10/lost) | [94](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-10/kept) |
| [11. Medical evidence](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-11) | 94 | [36](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-11/lost) | [58](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#step-11/kept) |

## Which measurements qualified?

| Edition and rule | Men | Women | Either | Both |
|---|---:|---:|---:|---:|
| v2026-12-22.12 · Age and follow-up evidence | 177 | 175 | 177 | 175 |
| v2026-12-22.12 · Age trend | 110 | 117 | 137 | 90 |
| v2026-12-22.12 · Unfavorable age trend | 52 | 60 | 63 | 49 |
| v2026-12-22.12 · Mortality | 41 | 52 | 54 | 39 |
| v2026-12-24.1 · Linked records | 170 | 168 | 170 | 168 |
| v2026-12-24.1 · Mortality | 79 | 76 | 94 | 61 |
| v2026-12-24.1 · Medical consistency | 45 | 43 | 58 | 30 |

For the next lists we followed methods to their new identity first. A retired label alone does not imply loss of a measurement. A change in the protocol used to represent the same quantity can still change its estimate.

### Men

**New to the final pool.** [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/9), [Body mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/27), [Upper arm circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/28), [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/82), [FEV1 to FVC ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/83), [Hematocrit](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/101), [Creatinine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/109), [Aspartate aminotransferase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/120), [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/121), [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/125), [25-Hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/130), [Folate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/132), [Absolute Lymphocyte Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/972), [Baseline mid-expiratory flow (FEF₂₅–₇₅)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/1594), [FEV₁/FEV₆ ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6629), [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7088), [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7414), [Geriatric Nutritional Risk Index (GNRI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7482).

**Left the final pool.** [Cystatin C](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/117), [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/135), [Bioimpedance phase angle](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/221), [High-sensitivity cardiac troponin T (hs-cTnT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/570), [Glucose, refrigerated serum](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/958), [Two-hour plasma glucose (OGTT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/966), [Plasma fibrinogen](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/999), [Methylmalonic acid](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/2235), [Creatinine-to-cystatin C ratio (sarcopenia index)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7076), [Lipid accumulation product (LAP)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7079).

**Previous definitions combined or corrected.** [Resting systolic blood pressure, first cuff reading](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/528), [Resting systolic blood pressure, second cuff reading](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/529), [Plasma glucose at first draw (no fasting restriction)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/953), [Body roundness index (BRI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6637).

### Women

**New to the final pool.** [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/9), [Upper arm circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/28), [Calf circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/30), [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/82), [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/94), [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/100), [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/121), [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/125), [25-Hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/130), [Folate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/132), [Urate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/864), [Serum lactate dehydrogenase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/965), [Absolute Lymphocyte Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/972), [Absolute Monocyte Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/973), [Cholesterol Ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/1226), [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/1239), [Baseline mid-expiratory flow (FEF₂₅–₇₅)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/1594), [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7414), [Geriatric Nutritional Risk Index (GNRI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7482).

**Left the final pool.** [Grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/53), [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/87), [Triglycerides (fasting panel)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/97), [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/98), [Cystatin C](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/117), [Urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/118), [Bioimpedance phase angle](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/221), [High-sensitivity cardiac troponin T (hs-cTnT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/570), [Five-times sit-to-stand completion time (5×STS)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/911), [Plasma fibrinogen](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/999), [Methylmalonic acid](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/2235), [Apolipoprotein B to Apolipoprotein A1 ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/2489), [Calculated remnant cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/2655), [VLDL cholesterol (estimated from triglycerides)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/2719), [Homeostatic Model Assessment of Insulin Resistance (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6603), [Visceral adiposity index (VAI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6640), [Relative grip strength per body mass](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6641), [Creatinine-to-cystatin C ratio (sarcopenia index)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7076), [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7077), [Lipid accumulation product (LAP)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7079), [Triglyceride-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7080), [Metabolic score for insulin resistance (METS-IR)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7082).

**Previous definitions combined or corrected.** [Resting systolic blood pressure, first cuff reading](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/528), [Resting systolic blood pressure, second cuff reading](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/529), [Plasma glucose at first draw (no fasting restriction)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/953), [Body roundness index (BRI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6637), [QUICKI insulin sensitivity index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6645), [Atherogenic index of plasma (AIP)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7081).

## The measurements behind each equation

Each row gives the smallest number of readings we found that retained the stated fraction of the full model’s gain over chance in development. The last column counts the readings in the full panel. We used the 95% choice for publication.

| Edition | Sex | 90% | 95% | 99% | Full |
|---|---|---:|---:|---:|---:|
| v2026-12-22.12 | Men | 5 | 6 | 14 | 32 |
| v2026-12-22.12 | Women | 12 | 13 | 23 | 33 |
| v2026-12-24.1 | Men | 8 | 14 | 26 | 35 |
| v2026-12-24.1 | Women | 12 | 17 | 20 | 36 |

### Men’s inputs

- Both equations — Serum albumin, Forced expiratory volume in 1 second, Peak expiratory flow, Red cell distribution width, CV, Spot urine albumin, Spot urine creatinine.
- v2026-12-22.12 alone — none.
- v2026-12-24.1 alone — Alkaline phosphatase, Upper arm circumference, Gamma-glutamyltransferase, Hematocrit, Standing height, Body weight, Resting pulse, Waist circumference.

### Women’s inputs

- Both equations — Serum albumin, C-reactive protein, Erythrocyte sedimentation rate, Serum glucose, Standing height, Body weight, Peak expiratory flow, Red cell distribution width, CV, Mean seated systolic pressure, Waist circumference.
- v2026-12-22.12 alone — Forced expiratory volume in 1 second, Spot urine albumin, Spot urine creatinine.
- v2026-12-24.1 alone — Upper arm circumference, Gamma-glutamyltransferase, Hemoglobin, HDL cholesterol, Absolute lymphocyte count, Resting pulse, Serum uric acid.

### How many people had every reading?

| Edition | Sex | Inputs | Internal test | Complete | Complete · deaths | Complete · pairs | C when complete (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|
| v2026-12-22.12 | Men | 6 | 11,556 | 3,474 | 903 | 16,062 | 0.6766  (0.6261, 0.7234) |
| v2026-12-22.12 | Women | 13 | 13,454 | 0 | 0 | 0 | — |
| v2026-12-24.1 | Men | 14 | 13,449 | 2,418 | 453 | 3,978 | 0.7064  (0.6447, 0.7614) |
| v2026-12-24.1 | Women | 17 | 14,013 | 0 | 0 | 0 | — |

The group with a complete set of readings changes with the equation. These C-indices describe separate samples. A dash means there were no comparable pairs.

## The equations on the same people

We recalculated the predictions from v2026-12-22.12 on its own records. The comparisons below use the overlap with v2026-12-24.1. We kept the same age, sex, follow-up, survey wave and weights. Each equation can estimate missing terms in these research comparisons. The calculator requires all inputs.

| Group and data | People | Deaths | Pairs | v2026-12-22.12 | v2026-12-24.1 | Difference (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Men · internal, estimates allowed | 11,556 | 3,203 | 61,045 | 0.6412  (0.6159, 0.6658) | 0.6516  (0.6284, 0.6742) | +0.0104  (−0.0058, +0.0266) |
| Men · internal, fully measured | 2,416 | 453 | 3,978 | 0.7108  (0.6383, 0.7739) | 0.7064  (0.6447, 0.7614) | −0.0044  (−0.0494, +0.0405) |
| Women · internal, estimates allowed | 13,454 | 2,609 | 59,349 | 0.6066  (0.5864, 0.6264) | 0.6120  (0.5890, 0.6346) | +0.0055  (−0.0141, +0.0250) |
| Women · internal, fully measured | 0 | 0 | 0 | — | — | — |
| Men · later US, estimates allowed | 4,794 | 162 | 5,421 | 0.7038  (0.6020, 0.7887) | 0.7064  (0.5953, 0.7974) | +0.0026  (−0.0507, +0.0560) |
| Men · later US, fully measured | 0 | 0 | 0 | — | — | — |
| Women · later US, estimates allowed | 5,158 | 81 | 2,820 | 0.7305  (0.6118, 0.8234) | 0.7433  (0.6028, 0.8468) | +0.0128  (−0.0247, +0.0504) |
| Women · later US, fully measured | 0 | 0 | 0 | — | — | — |

A positive difference favors the current equation. The intervals account for sharing the same people and pairs. They condition on the fitted equations. These samples had already been used to assess earlier designs.

## What happens if we leave something out?

We reran the filters and selection separately by sex. One analysis removed every cohort recruited through the clinical settings marked in [the study list](surveys.md). Another removed all support credited to the twelve added guidance documents. It retained the two updated editions and the expanded inventory. A test with a second possible source may also disappear in that exercise. This is a stress test of the recorded citations.

The access revision was an earlier development run with the old statistical design. It includes changes needed to process the revised measurements. It does not isolate the effect of a single decision.

| Analysis | Finalists in either sex | Men · inputs | C | Women · inputs | C |
|---|---:|---:|---:|---:|---:|
| v2026-12-22.12 | 54 | 6 | 0.6412  (0.6159, 0.6658) | 13 | 0.6066  (0.5864, 0.6264) |
| Access revision · earlier design | 55 | 8 | 0.6482  (0.6237, 0.6719) | 13 | 0.6095  (0.5876, 0.6309) |
| Without clinical cohorts | 58 | 13 | 0.6532  (0.6317, 0.6741) | 17 | 0.6128  (0.5899, 0.6353) |
| Without support from documents 86–97 | 56 | 14 | 0.6438  (0.6218, 0.6653) | 18 | 0.6117  (0.5885, 0.6343) |
| v2026-12-24.1 | 58 | 14 | 0.6438  (0.6218, 0.6653) | 17 | 0.6123  (0.5895, 0.6347) |

Each estimate above uses its own internal test sample, which can change with eligibility. The next comparisons use only matched records.

### Without clinical cohorts

| Group and data | People | Deaths | Pairs | Alternative | v2026-12-24.1 | Difference (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Men · internal, estimates allowed | 12,480 | 3,454 | 62,418 | 0.6532  (0.6317, 0.6741) | 0.6478  (0.6253, 0.6697) | −0.0053  (−0.0123, +0.0016) |
| Men · internal, fully measured | 2,418 | 453 | 3,978 | 0.7257  (0.6674, 0.7772) | 0.7064  (0.6447, 0.7614) | −0.0193  (−0.0506, +0.0120) |
| Women · internal, estimates allowed | 13,580 | 2,643 | 60,059 | 0.6128  (0.5899, 0.6353) | 0.6123  (0.5893, 0.6347) | −0.0006  (−0.0018, +0.0007) |
| Women · internal, fully measured | 0 | 0 | 0 | — | — | — |
| Men · later US, estimates allowed | 4,798 | 162 | 5,421 | 0.7175  (0.6086, 0.8059) | 0.7064  (0.5953, 0.7974) | −0.0111  (−0.0367, +0.0145) |
| Men · later US, fully measured | 0 | 0 | 0 | — | — | — |
| Women · later US, estimates allowed | 5,158 | 81 | 2,820 | 0.7425  (0.6013, 0.8465) | 0.7433  (0.6028, 0.8468) | +0.0008  (−0.0013, +0.0029) |
| Women · later US, fully measured | 0 | 0 | 0 | — | — | — |

**Men** · Inputs exclusive to v2026-12-24.1 — Alkaline phosphatase. Inputs exclusive to this alternative — none.

Finalists only in v2026-12-24.1 after matching methods — None. Finalists only in the alternative — None.

**Women** · Inputs exclusive to v2026-12-24.1 — none. Inputs exclusive to this alternative — none.

Finalists only in v2026-12-24.1 after matching methods — None. Finalists only in the alternative — None.

### Without support from documents 86–97

| Group and data | People | Deaths | Pairs | Alternative | v2026-12-24.1 | Difference (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Men · internal, estimates allowed | 13,449 | 3,612 | 63,619 | 0.6438  (0.6218, 0.6653) | 0.6438  (0.6218, 0.6653) | 0.0000  (0.0000, 0.0000) |
| Men · internal, fully measured | 2,418 | 453 | 3,978 | 0.7064  (0.6447, 0.7614) | 0.7064  (0.6447, 0.7614) | 0.0000  (0.0000, 0.0000) |
| Women · internal, estimates allowed | 14,013 | 2,701 | 60,264 | 0.6117  (0.5885, 0.6343) | 0.6123  (0.5895, 0.6347) | +0.0007  (−0.0051, +0.0064) |
| Women · internal, fully measured | 0 | 0 | 0 | — | — | — |
| Men · later US, estimates allowed | 4,798 | 162 | 5,421 | 0.7064  (0.5953, 0.7974) | 0.7064  (0.5953, 0.7974) | 0.0000  (0.0000, 0.0000) |
| Men · later US, fully measured | 0 | 0 | 0 | — | — | — |
| Women · later US, estimates allowed | 5,158 | 81 | 2,820 | 0.7631  (0.6242, 0.8620) | 0.7433  (0.6028, 0.8468) | −0.0197  (−0.0315, −0.0080) |
| Women · later US, fully measured | 0 | 0 | 0 | — | — | — |

**Men** · Inputs exclusive to v2026-12-24.1 — none. Inputs exclusive to this alternative — none.

Finalists only in v2026-12-24.1 after matching methods — None. Finalists only in the alternative — None.

**Women** · Inputs exclusive to v2026-12-24.1 — Serum glucose. Inputs exclusive to this alternative — Mean seated diastolic pressure, Spot urine albumin.

Finalists only in v2026-12-24.1 after matching methods — [Glucose, refrigerated serum](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/958), [Cholesterol Ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/1226). Finalists only in the alternative — None.

### Access revision · earlier design

| Group and data | People | Deaths | Pairs | Alternative | v2026-12-24.1 | Difference (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Men · internal, estimates allowed | 11,556 | 3,203 | 61,045 | 0.6482  (0.6237, 0.6719) | 0.6516  (0.6284, 0.6742) | +0.0035  (−0.0142, +0.0211) |
| Men · internal, fully measured | 1,886 | 419 | 3,759 | 0.7158  (0.6550, 0.7696) | 0.7009  (0.6355, 0.7591) | −0.0148  (−0.0560, +0.0264) |
| Women · internal, estimates allowed | 13,454 | 2,609 | 59,349 | 0.6095  (0.5876, 0.6309) | 0.6120  (0.5890, 0.6346) | +0.0025  (−0.0184, +0.0235) |
| Women · internal, fully measured | 0 | 0 | 0 | — | — | — |
| Men · later US, estimates allowed | 4,794 | 162 | 5,421 | 0.7133  (0.6155, 0.7946) | 0.7064  (0.5953, 0.7974) | −0.0069  (−0.0565, +0.0427) |
| Men · later US, fully measured | 0 | 0 | 0 | — | — | — |
| Women · later US, estimates allowed | 5,158 | 81 | 2,820 | 0.7383  (0.6275, 0.8253) | 0.7433  (0.6028, 0.8468) | +0.0051  (−0.0406, +0.0508) |
| Women · later US, fully measured | 0 | 0 | 0 | — | — | — |

**Men** · Inputs exclusive to v2026-12-24.1 — Alkaline phosphatase, Upper arm circumference, Gamma-glutamyltransferase, Hematocrit, Standing height, Body weight, Resting pulse, Waist circumference. Inputs exclusive to this alternative — C-reactive protein, Mean seated systolic pressure.

Finalists only in v2026-12-24.1 after matching methods — [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/9), [Body mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/27), [Upper arm circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/28), [Hematocrit](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/101), [Creatinine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/109), [Aspartate aminotransferase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/120), [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/121), [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/125), [25-Hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/130), [Folate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/132), [Absolute Lymphocyte Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/972), [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7088), [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7414), [Geriatric Nutritional Risk Index (GNRI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7482). Finalists only in the alternative — [Sleep Regularity Index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/75), [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/135), [Glucose, refrigerated serum](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/958), [Two-hour plasma glucose (OGTT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/966), [Plasma fibrinogen](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/999), [Laboratory Frailty Index (FI-Lab)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6615), [Lipid accumulation product (LAP)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7079).

**Women** · Inputs exclusive to v2026-12-24.1 — Upper arm circumference, Gamma-glutamyltransferase, Hemoglobin, HDL cholesterol, Standing height, Absolute lymphocyte count, Body weight, Resting pulse, Serum uric acid. Inputs exclusive to this alternative — Forced expiratory volume in 1 second, Forced vital capacity, Thigh circumference, Spot urine albumin, Spot urine creatinine.

Finalists only in v2026-12-24.1 after matching methods — [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/9), [Upper arm circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/28), [Calf circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/30), [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/94), [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/100), [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/121), [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/125), [25-Hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/130), [Folate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/132), [Urate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/864), [Serum lactate dehydrogenase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/965), [Absolute Lymphocyte Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/972), [Absolute Monocyte Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/973), [Cholesterol Ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/1226), [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/1239), [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7414), [Geriatric Nutritional Risk Index (GNRI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7482). Finalists only in the alternative — [Grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/53), [Sleep Regularity Index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/75), [FEV1 to FVC ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/83), [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/87), [Triglycerides (fasting panel)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/97), [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/98), [Urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/118), [Five-times sit-to-stand completion time (5×STS)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/911), [Plasma fibrinogen](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/999), [Apolipoprotein B to Apolipoprotein A1 ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/2489), [Calculated remnant cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/2655), [VLDL cholesterol (estimated from triglycerides)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/2719), [Homeostatic Model Assessment of Insulin Resistance (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6603), [FEV₁/FEV₆ ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6629), [Visceral adiposity index (VAI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6640), [Relative grip strength per body mass](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/6641), [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7077), [Lipid accumulation product (LAP)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7079), [Triglyceride-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7080), [Metabolic score for insulin resistance (METS-IR)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7082).

## The same fictional people in each analysis

We kept one [set of example measurements](../examples/synthetic.json) per sex, then used the inputs each equation calls for. Each equation has its own reference scale. A change here reflects both the weights and the conversion to years.

| Equation | Man · years | Woman · years |
|---|---:|---:|
| v2026-12-22.12 | 51.82 | 21.20 |
| Access revision · earlier design | 48.34 | 23.08 |
| Without clinical cohorts | 36.38 | 21.49 |
| Without support from documents 86–97 | 36.42 | 20.46 |
| v2026-12-24.1 | 36.42 | 21.63 |

[Testing the equations](performance.md) · [Reference years](years.md) · [Reproduce these comparisons](reproduce.md)
