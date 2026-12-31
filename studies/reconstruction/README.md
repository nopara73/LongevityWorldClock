# Reconstructing participant profiles

The reference here is the set of people enrolled in the contributing studies. Each development participant counts once, regardless of how many people a survey weight says they represent.

Use [Reconstruction.fit](profiles.py) for the unified database experiment. Fit separately by sex. Keep the original record, study, partition, measurement flags and survey weights with the results. An observed value stays fixed in every possible profile. If a person has 500 feasible profiles, each carries 1/500 of their mass. If another has 2,000, each carries 1/2,000.

```python
from lwc.combined_study import sample
from studies.reconstruction.profiles import Reconstruction

frame, measurements, partition = sample(sex=1)
train = partition == "development"
model = Reconstruction.fit(frame[train], measurements[train])
```

Pass a row of measurements in the same column order, with missing entries marked by NaN. Use the age at examination and the measured height in centimetres when available. For a masking test, hide every quantity sharing an input with the hidden measurement.

```python
profiles, mass = model.profiles(row, age_at_exam, height_cm=measured_height)
```

The empirical distribution counts each available reading once. Ties share the same rank. The age fits, estimated spread and correlations use unit weights throughout. Each pair uses the people with both readings. The model predicts missing ranks and couples the residuals using a correlation matrix calibrated to the original units. A deterministic grid starts with 2,048 proposals. The physical constraints and the nested grid check determine how many profiles remain.

This experiment uses age to reconstruct research records. It leaves personal scoring, mortality analyses, the population reference for age conversion and their weighting rules unchanged.

## Masked comparison

The comparison used the measurement files and partitions at `c9cbba9`. There were 31,471 men and 35,138 women in development. We hid each shared-input group once per eligible test participant, in two complementary halves. The same 16,620 men and 18,792 women supplied 985,944 hidden readings for the two methods. No laboratory conversions changed in this comparison.

| Result | Men, survey | Men, equal | Women, survey | Women, equal |
| --- | ---: | ---: | ---: | ---: |
| Median distribution gap, percentage points | 4.77 | 2.96 | 4.33 | 2.92 |
| Mean absolute error in correlations between readings | 0.0427 | 0.0392 | 0.0424 | 0.0371 |
| Mean absolute error in correlations between curve contributions | 0.0590 | 0.0585 | 0.0504 | 0.0497 |

The distribution gap is the largest difference in cumulative percentages between hidden readings and reconstructed profiles for one biomarker. For 62 of 93 comparisons by sex this gap shrank. The mean absolute error of each person’s median estimate fell for 74. The median relative decrease in individual error across biomarkers was 0.32% for men and 0.34% for women. CRP worsened on both measures in both sexes.

Correlation errors cover 972 male and 1,122 female pairs with both readings hidden together. The curve comparison retains the original age, wave and survey adjustments in evaluation. The same holdouts have been used for method development, so these are exploratory results. They measure recovery of participants in these studies and do not establish population representativeness.
