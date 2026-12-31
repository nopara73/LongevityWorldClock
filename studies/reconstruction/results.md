# Can we recover the missing readings?

Calculating combinations from their ingredients reduced individual prediction error for **89 of 93** sex-specific biomarkers. The hardest problem was recovering strong relationships between measurements that nobody in training had together.

[All biomarker results](by-biomarker.md) · [Method and reproduction](README.md)

## Hiding readings from individuals

We split each held-out person's readings into two groups. We used each group in turn to estimate the other, keeping related readings together. We compared two versions of the same model on 875,663 hidden results. One estimated each quantity directly. The other used the underlying measurements and calculated each combination from them.

| Result | Men, direct | Men, inputs | Women, direct | Women, inputs |
| --- | ---: | ---: | ---: | ---: |
| Hidden readings | 395,836 | 395,836 | 479,827 | 479,827 |
| Mean distribution gap, percentage points | 5.80 | 5.80 | 5.78 | 5.84 |
| Readings inside the proposed 95% interval | 88.3% | 89.9% | 88.9% | 90.1% |
| Mean absolute error in correlations between readings | 0.078 | 0.072 | 0.072 | 0.069 |
| Same error after applying the fixed biomarker curves | 0.096 | 0.094 | 0.082 | 0.079 |

We compared the median prediction with the actual reading. Mean absolute error fell for 44 of 45 biomarkers in men and 45 of 48 in women. The median reductions were 3.12% and 1.94%. Spot urine albumin got worse in both sexes. Estimated VLDL cholesterol and skinfold-corrected arm circumference also got slightly worse in women.

**Spot urine albumin and the albumin-to-creatinine ratio** share the same albumin result. Reusing it closed much of the gap for the readings themselves. In men, the correlation between their curve contributions barely improved.

| Correlation | Paired readings | Measured | Direct | Inputs |
| --- | ---: | ---: | ---: | ---: |
| Men, readings | 7,520 | 0.902 | 0.554 | 0.728 |
| Men, curve contributions | 7,520 | 0.918 | 0.668 | 0.679 |
| Women, readings | 8,113 | 0.845 | 0.583 | 0.771 |
| Women, curve contributions | 8,113 | 0.856 | 0.746 | 0.819 |

We calculated each correlation and distribution gap separately by sex, source and mask, then averaged by the number of eligible observations. The gap is the largest difference between cumulative percentages at any reading, including ties. Each participant contributes one unit of probability per comparison. These figures differ from pooled correlations across assays. All tests use the recorded age, 128 deterministic integration points per batch prediction and the original participant partitions unless stated otherwise.

## Hiding the relationship itself

We split development participants into groups. One group supplied the first measurement, the other the second. We removed all joint observations of the two sets of ingredients and checked that no direct overlap remained. The model used other measurements as links. We compared the implied correlations at the ages of separate audit participants with their measured correlations.

| Result | Men | Women |
| --- | ---: | ---: |
| Distinct pairs tested | 966 | 1,110 |
| Comparisons across sources | 6,651 | 8,467 |
| Mean absolute correlation error, readings | 0.082 | 0.085 |
| Mean absolute correlation error, curve contributions | 0.109 | 0.095 |

The main test hid several links together. We repeated four consequential examples in the original studies, removing just one pairing at a time. The table shows measured → inferred correlations. Systolic pressure was eligible only in men.

| Pair | Men | Women |
| --- | ---: | ---: |
| Hemoglobin and hematocrit | 0.925 → 0.518 | 0.932 → 0.522 |
| HbA1c and random glucose | 0.762 → 0.248 | 0.786 → 0.594 |
| Upper arm circumference and triceps skinfold | 0.636 → 0.389 | 0.781 → 0.403 |
| Systolic and diastolic pressure | 0.524 → 0.255 | — |

For hemoglobin and hematocrit the corresponding curve correlations fell from 0.892 to 0.200 in men and from 0.868 to 0.282 in women. An inferred link can substantially understate how much information two measurements share.

Among source-specific pairs observed in at least two audit participants, 69 male and 81 female comparisons shared ingredients. Removing their joint observations would break the formula. Another 178 and 195 were disconnected or insufficient after masking. Three male comparisons lacked the original training overlap.

## Hiding a study, wave or panel

We checked every observed source and biomarker against development participants outside its entire study. **None had a verified matching protocol in another study.** This covered 22 study groups in men and 21 in women. The [compatibility register](../../lwc/profiles/README.md) currently authorizes sharing across certain continuous NHANES waves only. We cannot infer performance in an independent study from these data.

We could remove each of the ten continuous NHANES waves in turn. We kept the entire wave out of training, then hid a biomarker or a whole [panel](checks.py) from its audit or later participants. Related tests and shared inputs were hidden together. We required a visible predictor and compatible training data.

| Target | Hidden readings | Distribution gap | 95% interval coverage | Correlation error, readings / curves |
| --- | ---: | ---: | ---: | ---: |
| Men, single | 223,308 | 7.41 pp | 86.5% | — |
| Women, single | 266,515 | 7.78 pp | 86.6% | — |
| Men, panel | 191,775 | 7.35 pp | 89.6% | 0.053 / 0.117 |
| Women, panel | 237,681 | 7.69 pp | 89.7% | 0.062 / 0.088 |

Compared with individual masking, median biomarker error rose 1.9% in men and 1.5% in women for single targets, and 5.9% and 5.7% for panels. Case mix differed. With one biomarker hidden, the proposed 95% intervals covered just 65% and 71% of serum creatinine results and 67% and 69% of urine albumin results. For women's C-peptide, coverage was 56% across 542 readings.

### Can the last two waves help each other?

In a separate experiment we added 2015–16 to development for estimating 2017–18, then reversed the roles. Only measurements entered this experiment. The original clock partitions stayed intact.

Of 97,190 hidden readings without development support, 47,220 gained a compatible source. We could evaluate 24,133 from 2015–16 and 23,081 from 2017–18. Six more urine results had no usable prediction. Of the 49,970 still without a compatible source, 49,964 were in 2017–18 and six in Boston. They included hip measurements, several chemistry assays and the iron panel.

| Newly testable readings | Count | Gap | 95% interval coverage |
| --- | ---: | ---: | ---: |
| Men | 22,721 | 7.39 pp | 87.0% |
| Women | 24,493 | 8.15 pp | 87.2% |
| HDL cholesterol, both sexes | 9,378 | 6.64 pp | 91.2% |
| Hematocrit | 9,488 | 4.82 pp | 90.4% |
| Urine albumin-to-creatinine ratio | 9,740 | 13.75 pp | 90.8% |
| Spot urine albumin | 9,742 | 3.50 pp | 73.7% |
| High-sensitivity CRP | 8,866 | 10.31 pp | 89.9% |

## Grip data

We added 1,396 examinations aged 20–79, including 1,055 in development. Of 24 missing sex-specific grip pairings we located records for 17. **Thirteen had usable observations within their own protocols**, nine in men and four in women. No study earned automatic interchangeability with another. We kept separate columns for these procedures and retained the original development-only comparison above.

| Data and local filename | Examinations | What they supply |
| --- | ---: | --- |
| [KOMPAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12748659/) · [cz.tsv](https://raw.githubusercontent.com/filip-tichanek/kompas_clinical/702f3b7b7466c17312459b63e83d89b146411518/data/dat_adult.txt) | 187 | Reported maximum grip with ferritin, total iron-binding capacity, transferrin saturation and homocysteine in both sexes. Binding capacity comes from transferrin. The single grip maximum cannot supply a bilateral sum. |
| [Rink hockey](https://doi.org/10.1371/journal.pone.0274894) · 0274894.s001 | 90 | Men's maximum and sum with right mid-thigh circumference, plus sum with triceps skinfold. |
| [EDOC](https://doi.org/10.1371/journal.pone.0211452) · DataSet.sav from the first supplement | 1,043 | Men's bilateral sum with hip circumference. The file lacked individual IDs. We removed exact duplicate rows. |
| [Surgical patients](https://doi.org/10.1371/journal.pone.0220334) · 0220334.s001 | 76 | Men's bilateral sum with skinfold-corrected arm circumference. The triceps pair also occurs in rink hockey and counts once. |

The [importer](external.py) pins all four files. It keeps families, teams, sampling units or patients together in the training and audit split. It uses the same visit for both hands and the paired readings. Each sum uses two hand-specific results. We retain the reported hand protocols separately.

Four located pairs remain unresolved. The [exercise trial](https://doi.org/10.7717/peerj.19017) supplied only dominant-hand grip for women's thigh circumference. The [C-peptide trial](https://doi.org/10.1002/oby.24204) lacked exact fasting hours in both sexes. We could not verify the [Health ABC](https://doi.org/10.1371/journal.pone.0186289) year-two CRP procedure and units for the men's bilateral sum. We kept those participants in their original partitions.

Seven further male pairings lacked suitable participant files. These were maximum grip with simple reaction time and bilateral grip with reaction time, ferritin, iron-binding capacity, transferrin saturation, C-peptide or homocysteine.

## What the checks establish

The unified fit used 35,086 men and 39,127 women in development. We verified 267,339 calculations against the available inputs, allowing for reporting precision. For each of 1,138 representative cases, both the known-age and age-integrated procedures preserved the supplied measurements and assigned total probability one. This checks internal consistency. The accuracy tables evaluate the known-age procedure only.

These exploratory checks reuse masked data during method development. The results leave two practical limits. Some inferred relationships are too weak, and individual intervals miss too often. No clock was rebuilt or validated here.
