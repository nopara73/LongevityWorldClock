# Can we reconstruct an entire missing panel?

This is the original reconstruction before [adjusted empirical pairing](../adjusted/README.md).

We saved 128 possible profiles for each of 122,460 participants. **120,676 people had at least one complete profile informed by their own measurements.** For 105,223 people, all 128 profiles met that standard.

When we hid entire panels from entire studies, individual estimates beat a simple median by a small margin overall. Some panels transferred poorly. For example, in 11,761 women from Continuous NHANES the correlation between fasting glucose and HbA1c was **0.85**. When we hid all their glucose tests, we recovered **0.36**. A complete row can give a misleading picture of how measurements vary together.

## What the database contains

[People by source](people.csv) · [Every biomarker and underlying input by source](grid.csv)

| Coverage | Men | Women |
| --- | ---: | ---: |
| Participants | 58,136 | 64,324 |
| Biomarkers per participant | 45 | 48 |
| Additional underlying inputs | 3 | 3 |
| At least one complete profile, including age-only estimates | 58,130 | 64,077 |
| At least one complete profile informed by readings | 57,461 | 63,215 |
| All 128 complete and informed by readings | 57,461 | 47,762 |
| Age and sex alone for some estimates | 669 | 862 |
| No complete profile | 6 | 247 |

We audited **5,703,672** participant–biomarker combinations, plus the additional inputs. All 9,944 participants in the [later mortality comparison](../validation.md) now have individual grip estimates. The reconstruction uses no mortality outcomes. The comparison and published clocks have not been recalculated with these profiles.

- **Age and sex alone.** 1,528 people had no qualifying panel or auxiliary reading. Three more lacked a usable comparison distribution for their readings. Most of these gaps came from Olmsted, where creatinine was the only panel measurement and was missing for 1,316 people. Individual estimates would need another linked reading with a measurable relationship to the panel.
- **Grip.** For six men, every available weaker-hand value under the assigned procedure exceeded their recorded maximum. We left that hand and the sum blank. We would need observations further down the range or an actual second-hand test.
- **Estimated VLDL cholesterol.** The formula requires fasting triglycerides below 400 mg/dL. In 224 women the measured value ruled it out. Another 23 had no eligible value among 128 possibilities. For 16,315 women only some possibilities qualified. We retained the higher triglyceride values and left VLDL undefined there. Additional measurements could resolve uncertain cases. They cannot make this formula valid outside its range.

### How a missing reading gets an estimate

Suppose a study measured lung function but never tested grip. We place the person's lung readings in the distribution for that procedure. We use other studies to estimate how grip varies with those readings, age and the rest of the person's available measurements. We express the estimated grip on a named procedure's scale. This tests whether the relationships between ranks carry across studies. A difference between populations or instruments can defeat that assumption.

The [model](../unified.py) learns separately by sex from development participants, with equal weight per person. Each procedure has its own empirical distribution. We transform ranks to normal scores, remove age and wave trends for the correlations, use direct pairs where available and estimate missing links through shared measurements within connected groups. We condition on age at examination and visible readings, including BMI and cognitive test scores where available. The age trend stops at each measurement's development age limits within 20–79. An individual estimate means there is a path to a measured predictor. That label alone says nothing about its accuracy.

We use the local procedure when it has a development distribution. Otherwise we use the procedure with the most development observations, choosing related inputs together where possible. The [grid](grid.csv) names the observed procedure and the procedures for missing inputs. `alternate` flags a possible change of scale. A donor result cannot establish what an unobserved local assay would have reported.

We use a deterministic Sobol grid to generate joint possibilities. Each participant has total probability one. Each profile preserves the original results and calculates combinations from the same underlying values. For example, the albumin in a urine albumin-to-creatinine ratio is the same reading that appears separately. We enforce ordering constraints such as the two hand maxima. Sparse constraints can leave fewer distinct possibilities.

We preserved source-specific ingredients separately. We checked total iron-binding capacity against iron plus unsaturated iron-binding capacity in 4,787 NHANES 2017–18 records and against transferrin in 187 KOMPAS records. For 364 NHANES participants the unsaturated measurement was missing. That procedure had no development sample. We estimated total capacity on a donor scale and left the original ingredient missing. The table counts the standardized panel and its required inputs. It does not claim to reconstruct every alternative laboratory procedure.

## Can other studies recover real measurements?

[Results by sex, panel and study](summary.csv) · [Each study and panel](panels.csv) · [Individual measurements and units](measurements.csv) · [Pairs measured together](correlations.csv)

We removed one study at a time from fitting, including its development participants. For each panel we then hid every reading in that panel across the entire study, including its ingredients, formulas and related predictors such as BMI for the body measurements. We used only visible development readings in that study to rank visible predictors. All relationships and hidden measurement distributions came from other studies.

We grouped all ten Continuous NHANES waves together. NHANES I, II and III were separate studies. We also grouped the years or sites of Olmsted, Health ABC and CRELES within each study. Of 24 studies, 22 had a measured panel result to test. Houston and Kitano supplied auxiliary information only. We ran 81 study–panel tests in men and 76 in women. All recorded results entered the audit, including those with no usable prediction.

| Hidden biomarkers | Men | Women |
| --- | ---: | ---: |
| Recorded readings hidden | 1,289,742 | 1,533,104 |
| Individual predictions | 1,284,132 | 1,529,392 |
| Age and sex alone | 3,268 | 3,712 |
| No donor measurement | 2,342 | 0 |
| Mean reduction in absolute error versus the donor median | 5.7% | 3.6% |
| Observed readings inside the central 90% range | 83.7% | 81.8% |
| Mean distribution gap, percentage points | 16.5 | 16.9 |
| Mean absolute difference in correlations | 0.066 | 0.070 |

**What worked.** When we hid grip throughout Continuous NHANES, predicting everyone's maximum with the donor median missed by 10.34 kgf in men and 6.96 kgf in women on average. The individual predictions missed by 6.53 and 4.87 kgf. Across studies, hiding the entire spirometry panel gave a 23% reduction in error in men and 26% in women.

**What failed.** In Continuous NHANES, serum creatinine error rose from 0.18 to 0.21 mg/dL in men and from 0.16 to 0.19 mg/dL in women. Serum folate distributions differed by as much as 57 and 47 percentage points respectively. For women's C-reactive protein, only 37% of the actual values fell inside the predicted 90% range. Removing NHANES III left no donor study for 2,342 male reaction times. That measurement needs another compatible study for an external check.

### Reading the results

- Each person's median prediction competes with the median of the sex-specific donor readings. We compare mean absolute errors within each study and measurement, then weight the percentage reductions by the number of individual predictions. A zero baseline error has no percentage reduction. The model improved 147 of 209 comparable results for men and 137 of 209 for women.
- The distribution gap is the largest absolute difference in cumulative percentages at any value (Kolmogorov–Smirnov distance). Correlation error compares measured pairs with joint profiles of the same participants when both readings were hidden. We average gaps by reading count and correlation errors by paired count.
- Coverage counts measured readings between the 5th and 95th percentiles. Each person has equal mass across their applicable possibilities. For a partially defined formula the comparison uses only the possibilities where the formula applies.
- Performance summaries cover individual predictions of panel biomarkers. The detail tables include the additional inputs, separate age-only errors and counts of unsupported cases. We suppress detailed estimates for groups under ten. The tests measure transfer to these studies. Differences in populations, procedures and time periods all contribute to the errors.
- In the grid, `observed` counts original qualified results, including formulas from measured inputs. `calculated` counts additional results determined entirely by recorded readings. `individual`, `age_only` and `missing` cover the remaining cells. `partial` flags cases where only some profiles yield a value and overlaps those counts.

## Reproduce the database and checks

Use the [verified study files and additional grip sources](../README.md#reproduce-the-checks) and a new private output folder.

```powershell
python -m studies.reconstruction.database $store $extras $out --original
python -m studies.reconstruction.transfer_report $out studies/reconstruction/transfer --released
```

The [database writer](../database.py) reads the saved profiles back and verifies participant coverage, recorded values and calculated results. Each sex has a private directory with participant and partition keys in `people.parquet`, original readings in `recorded.parquet`, field flags in `status.parquet` and the 128 possibilities in `profiles.parquet`. Use `layout.json` for the flags and protocols. In `read_blocks`, the row number indexes the participant table from zero. The same position across measurement arrays identifies one joint profile.

The [whole-study tests](../transfer_check.py) run independently of the saved profiles. The [report](../transfer_report.py) checks the hidden counts against every observed field. Only the aggregate tables are public.
