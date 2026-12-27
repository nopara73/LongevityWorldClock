# Eliminate unreliable measurements

**Step 14 · Short-term repeatability**

[All 102 decisions](decisions-14.md) · [Retained biomarkers](decisions-14.md#retained-34) · [Reproduce Step 14](README.md#reproduce-step-14)

If we know your first result, how much closer can we get to your next one? We make two predictions for each person who returned. One is their own first reading. The other is the median first reading in the population.

**34 of 102 biomarkers qualify.** We require the first reading to eliminate more prediction error than it leaves behind. That means a reduction greater than 50%, with statistical support after correction for multiple comparisons.

| Requirement | Biomarkers remaining |
|---|---:|
| [13 · Medical direction](../../research/retained-13.md) | 102 |
| Comparable repeat readings | 85 |
| Estimated error reduction above 50% | 46 |
| One-sided p ≤ 0.05 for a reduction above 50% | 40 |
| Adjusted p ≤ 0.05 for the biomarker itself | 39 |
| [14 · All required readings also pass](decisions-14.md#required-readings) | **34** |

### A worked example

Of the 10,204 people who had their **red cell distribution width (RDW)** measured, 828 had it measured again. We used all 10,204 first readings to find the median (12.95%). We checked both predictions against the same 828 second readings.

Predicting the median for everyone gave an average absolute error of 0.695 percentage points. Predicting each person’s own first result reduced this to 0.273 points. The reduction was **60.7%**, with adjusted p = 2.859e-06.

The first reading removed 0.695 − 0.273 = **0.422** percentage points of error. That exceeds the **0.273** points left over.

This comparison works even when results occupy a narrow range. A change of measurement units rescales both errors together. The mix of people still matters. Persistent differences between age groups or sexes can make the population median a weaker predictor.

### Combined biomarkers

A formula can give repeatable results even when one of its inputs varies considerably. Knowing the previous Fatty Liver Index cut prediction error by 85.6%. Knowing the previous fasting triglyceride level cut its error by only 37.9%. We excluded the index because it requires that reading.

We checked all [**35 combinations**](decisions-14.md#required-readings) against the readings in their formulas. Of the 39 biomarkers that passed their own test, [**5 lost at least one required reading**](decisions-14.md#excluded-by-an-input-5). We tested [**9 additional readings**](decisions-14.md#additional-input-tests) only as inputs.

### Grip strength

At each visit we took the best effort across both hands for grip strength. For combined handgrip strength we added each hand’s maximum, following the [NHANES protocol](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm). Each person contributes one pair per biomarker.

| Reduction in error | 32 people, 3–7 days | 21 people, 10–14 days | All 53 people | Adjusted p |
|---|---:|---:|---:|---:|
| Grip strength | 60.4% | 84.8% | 69.6% | 0.002132 |
| Other hand maximum | 49.3% | 85.2% | 63.4% | 0.04311 |
| Combined handgrip strength | 61.0% | 87.3% | 71.5% | 0.001529 |

The [Santos workbook](https://doi.org/10.7717/peerj.17576/supp-3) covers women who had breast cancer. We verified all 128 hand maxima against the three stored readings per hand and visit. The [article](https://peerj.com/articles/17576/) also mentions selecting the best three of five efforts. That leaves some uncertainty about how many attempts participants made. The [Kozinc workbook](https://zenodo.org/records/15846498) covers healthy young adults who made three efforts per hand and visit. The datasets are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The stronger and weaker hand maxima each passed, as did their sum. In the Santos study alone the reductions for the best hand and the sum exceeded half, but neither one-sided test cleared 0.05 (p = 0.119 and 0.128). The combined evidence covers at most two weeks. The [search for later measurements](keep.md#grip-strength-remains-open) found different protocols, including a dominant-hand test that cannot supply the maximum across both hands.

## Breakdown of exclusions

**7 estimates exceeded half without enough evidence to qualify.** Platelet count was the only loss at the correction stage. Fasting glucose had a larger estimated reduction and greater uncertainty. HDL cholesterol barely crossed the numerical boundary.

| Biomarker | Error reduction | p | Adjusted p |
|---|---:|---:|---:|
| Fasting glucose | 55.90% | 0.08362 | 0.2031 |
| Platelet count | 54.09% | 0.02689 | 0.06856 |
| A Body Shape Index (ABSI) | 53.08% | 0.06963 | 0.1732 |
| Spot urine albumin concentration | 52.33% | 0.3937 | 0.9086 |
| Cholesterol Ratio | 52.02% | 0.2052 | 0.4867 |
| Triglyceride–glucose index (TyG) | 50.64% | 0.4009 | 0.9086 |
| HDL cholesterol | 50.02% | 0.4963 | 1 |

**39 estimates were at or below half.** Several families lost familiar measurements.

- **Glucose metabolism.** Hemoglobin A1c qualified at 67.7%. Fasting insulin reached 40.4%, HOMA-IR 44.4% and C-peptide 47.9%.
- **Blood pressure and pulse.** The systolic and diastolic means reached 46.5% and 35.7%. Resting heart rate reached 18.2%.
- **Kidney and liver measures.** Creatinine qualified at 60.6%. The urine albumin-to-creatinine ratio came close at 49.96%. Albumin, total bilirubin and blood urea nitrogen reached 31.4%, 29.2% and 25.2%.
- **Blood cells and inflammation.** The absolute lymphocyte count reached 48.6%, white blood cell count 42.6% and C-reactive protein 29.8%.
- **Nutrition and iron.** Vitamin D reached 47.5%, vitamin B12 43.5% and homocysteine 28.9%. Ferritin qualified at 72.7%, while serum iron reached 8.4% and transferrin saturation 13.6%.
- **Electrolytes.** For sodium (-5.9%) and bicarbonate (-10.2%), using the person’s first result increased average prediction error.

**17 biomarkers could not be tested.** These include the ECG measurements, two-hour glucose, first-morning urine albumin and calf circumference. The [calf data](keep.md#calf-circumference) come from a different anatomical site or supply only summary correlations. We cannot reconstruct the two errors for each participant. The [full list](decisions-14.md#untested-17) explains each gap. Missing evidence cannot qualify a biomarker.

## How the test works

Use the union of the verified [Step 13 candidates](../../research/retained-13.md). Test each name once across all eligible participants. Preserve the original measurement definitions, including sex where a formula requires it. There is no adjustment for age or sex, no percentile ranking and no mortality or clock input. Relative fat mass and waist-to-height ratio are distinct on their original scales. They reduce error by 87.9% and 80.7%, respectively.

For [NHANES III](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx), start with 10,708 development participants. For each biomarker use the median $M$ of all eligible first readings, including people who never returned. The paired comparison uses only people with both readings under the [matching protocol](pairs.py). Give each pair equal weight. For grip, calculate $M$ and the interquartile range separately for each study and biomarker from the first visit. Subtract that median and divide both visits by that same range before pooling people. This expresses the two errors in comparable units.

For each pair let $B_i=|X_{2i}-M|$ be the error from using the median and $A_i=|X_{2i}-X_{1i}|$ the error from using the first reading. Report the reduction in mean absolute error

$$
1-\frac{\operatorname{mean}(A)}{\operatorname{mean}(B)}.
$$

Average each error across people before taking the ratio. Large errors contribute more to the means. A person whose second reading equals the median contributes a zero to the baseline mean and stays in the analysis.

Compute $D_i=0.5 B_i-A_i$. Use a one-sided paired t-test of whether the mean of $D$ exceeds zero. With $n$ pairs the statistic is $\bar D\sqrt{n}/s_D$ with $n-1$ degrees of freedom. Treat the estimated population medians and grip scales as fixed. The test assumes independent participants. Asymmetry and influential readings can matter, especially in small samples.

Apply Benjamini–Hochberg at 5% across the 102 candidates. Reuse each input’s result wherever it appears. Test the 9 additional inputs together as a separate family using the same correction, so checking them leaves the candidate tests unchanged. In each family enter 1 for a missing test for correction alone. Report missing results separately with blank probabilities.

Require a reduction strictly above 50% and an adjusted p-value at most 0.05 for the biomarker and each base reading. An untested input cannot qualify. Use all eligible pairs for each reading, including people without the other inputs. Repeat the same rule within each timing and reference check.

## Does the interval matter?

The decision pools every eligible short-term pair. The 875 returning NHANES participants came back after 1–48 days. These data cannot tell us how well a first reading predicts a result 55 days later. As a separate check we split participants at their median return time of 16 days. We used the same population medians and repeated the correction in each period.

| Retest period | NHANES participants | NHANES biomarkers passing | Grip measures passing |
|---|---:|---:|---:|
| All dates | 875 | 32 | 2 |
| Days 1–16 | 454 | 33 | 2 |
| Days 17–48 | 421 | 32 | No comparable pairs |

**31 of the 32 retained NHANES biomarkers qualified in both periods.** Folate went from 62.4% to 54.8% and lacked support in the later period (adjusted p = 0.157). Vitamin B12 passed only in the earlier check and platelet count only in the later one. Neither passed the pooled test. Different people returned at different times, so these comparisons cannot isolate the effect of waiting longer.

We also recomputed each NHANES median using only people outside that biomarker’s paired sample. The grip studies stayed fixed. The same 34 biomarkers qualified.

This step measures the predictive value of a reading under ordinary retest conditions. A predictable measurement can still be easy to manipulate. Repeat readings alone cannot establish that changing a biomarker improves health or survival.
