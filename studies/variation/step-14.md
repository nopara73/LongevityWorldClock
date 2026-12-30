# Eliminate unreliable measurements

> **Published clock · v2026-12-29.1**. This page documents the fitted clocks. The [current screening](../../research/selection/README.md) retains [75 biomarkers at Step 13](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/kept) and [53 at Step 14](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept).

**Step 14 · Short-term repeatability**

[All 111 decisions](decisions-14.md) · [Retained biomarkers](decisions-14.md#retained-86) · [Reproduce Step 14](README.md#reproduce-step-14)

Does a reading tell us something about the person that we can observe again? For everyone who returned we made two predictions of the same second reading. One used the population median. The other used that person’s first reading.

**86 of 111 biomarkers qualify.** We required evidence that knowing the first result reduces the average absolute error. Even a small improvement can show that a measurement carries reproducible information about an individual.

| Requirement | Biomarkers remaining |
|---|---:|
| [13 · Medical direction](../../research/retained-13.md) | 111 |
| Comparable repeat readings | 90 |
| Smaller mean absolute error using the first reading | 88 |
| One-sided p ≤ 0.05 for an improvement | 87 |
| Adjusted p ≤ 0.05 for the biomarker itself | 86 |
| [14 · All required readings also pass](decisions-14.md#required-readings) | **86** |

### A worked example

Of the 10,204 people who had their **red cell distribution width (RDW)** measured, 828 had it measured again. We used all 10,204 first readings to find the median (12.95%). We checked both predictions against the same 828 second readings.

Predicting the median for everyone gave an average absolute error of 0.695 percentage points. Predicting each person’s own first result reduced this to 0.273 points. The reduction was **60.7%**, with adjusted p = 1.368e-43.

The average improvement was 0.695 − 0.273 = **0.422** percentage points. For each person, we subtracted the error of their own prediction from the error of the median. We tested whether the average of these differences was above zero.

This comparison works even when results occupy a narrow range. A change of measurement units rescales both errors together. The mix of people still matters. Persistent differences between age groups or sexes can make the population median a weaker predictor.

### Combined biomarkers

A formula can give repeatable results even when one of its inputs varies considerably. We require both the formula and every measurement it uses to beat the median. For example, a person’s previous Fatty Liver Index reduced error by 85.6%. All five inputs passed too, including fasting triglycerides at 37.9%.

We checked [**38 combinations**](decisions-14.md#required-readings). All 86 biomarkers that passed their own test also passed the input check. We checked [**12 additional readings**](decisions-14.md#additional-input-tests) only as inputs.

### Grip strength

At each visit we took the best effort across both hands for grip strength. For combined handgrip strength we added each hand’s maximum, following the [NHANES protocol](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm). Each person contributes one pair per biomarker.

| Reduction in error | 32 people, 3–7 days | 21 people, 10–14 days | All 53 people | Adjusted p |
|---|---:|---:|---:|---:|
| Maximum handgrip strength | 60.4% | 84.8% | 69.6% | 1.698e-09 |
| Maximum grip strength of the weaker hand | 49.3% | 85.2% | 63.4% | 5.304e-09 |
| Combined handgrip strength (sum of both hand maxima) | 61.0% | 87.3% | 71.5% | 1.998e-09 |

The [Santos workbook](https://doi.org/10.7717/peerj.17576/supp-3) covers women who had breast cancer. We verified all 128 hand maxima against the three stored readings per hand and visit. The [article](https://peerj.com/articles/17576/) also mentions selecting the best three of five efforts. That leaves some uncertainty about how many attempts participants made. The [Kozinc workbook](https://zenodo.org/records/15846498) covers healthy young adults who made three efforts per hand and visit. The datasets are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The stronger and weaker hand maxima each passed, as did their sum. The combined evidence covers at most two weeks. The [search for later measurements](keep.md#grip-strength-remains-open) found different protocols, including a dominant-hand test that cannot supply the maximum across both hands.

## Breakdown of exclusions

**2 improvements were inconclusive.** Total serum calcium met the statistical criterion on its own but fell short after correction for testing multiple biomarkers. Adjusting calcium for albumin yielded a smaller improvement. That combination also depended on the unqualified calcium reading.

**2 readings made predictions worse.** The median beat the previous reading for serum sodium and total CO₂. Negative reductions show how much the error increased.

| Biomarker | Error reduction | p | Adjusted p |
|---|---:|---:|---:|
| Total serum calcium | 5.37% | 0.04565 | 0.05824 |
| Albumin-adjusted serum calcium | 1.80% | 0.3039 | 0.3833 |
| Serum sodium | -5.90% | 0.9522 | 1 |
| Serum total CO₂ (bicarbonate estimate) | -10.17% | 0.9964 | 1 |

**21 biomarkers could not be tested.** These include the ECG measurements, two-hour glucose, first-morning urine albumin and calf circumference. The [calf data](keep.md#calf-circumference) come from a different anatomical site or supply only summary correlations. We cannot reconstruct the two errors for each participant. The [full list](decisions-14.md#untested-21) explains each gap. Missing evidence cannot qualify a biomarker.

## How the test works

Use the union of the verified [Step 13 candidates](../../research/retained-13.md). Test each name once across all eligible participants. Preserve the original measurement definitions, including sex where a formula requires it. There is no adjustment for age or sex, no percentile ranking and no mortality or clock input. Relative fat mass and waist-to-height ratio are distinct on their original scales. They reduce error by 87.9% and 80.7%, respectively.

For [NHANES III](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx), start with 10,708 development participants. For each biomarker use the median $M$ of all eligible first readings, including people who never returned. The paired comparison uses only people with both readings under the [matching protocol](pairs.py). Give each pair equal weight. For grip, calculate $M$ and the interquartile range separately for each study and biomarker from the first visit. Subtract that median and divide both visits by that same range before pooling people. This expresses the two errors in comparable units.

For simple visual reaction time, 236 of 3,551 people had a matching second test. At the [first](https://wwwn.cdc.gov/nchs/data/nhanes3/1a/exam-acc.pdf#page=804) and [second](https://wwwn.cdc.gov/nchs/data/nhanes3/3a/EXAMSE-acc.pdf#page=806) visits, we discarded the first ten trials and kept responses strictly between 50 and 750 ms. We required at least 20 valid trials out of the remaining 40. We checked each reported average against the trial times. The previous test reduced error by 25.5%.

We kept two triglyceride tests separate. For the routine chemistry panel, 429 people had the same assay at both visits (TRP and TRR), regardless of fasting. For fasting triglycerides and the derived VLDL estimate we required a verified fast and the reference assay (TGP and TGR). The [laboratory manual](https://wwwn.cdc.gov/nchs/data/nhanes3/3a/LABSE-acc.pdf#page=80) generally recommends the reference assay. Substituting it at the second visit would change the test we are evaluating.

The Friedewald and Sampson equations use the same total cholesterol, HDL and fasting triglyceride measurements. We calculated each estimate separately at both exams. Fasting triglycerides had to be below 400 mg/dL for Friedewald and below 800 mg/dL for Sampson. Both equations required positive LDL estimates.

Timed creatinine clearance needs a complete timed collection, its volume and duration, and a corresponding blood measurement. The repeat visit supplied only spot urine. Those pairs can test spot urine creatinine but cannot establish repeatability for timed clearance.

The [chair test instructions](https://wwwn.cdc.gov/nchs/data/nhanes3/manuals/physical.pdf#page=20) asked people to stand up five times at their usual pace. This cannot tell us how repeatable their fastest time would be.

For each pair let $B_i=|X_{2i}-M|$ be the error from using the median and $A_i=|X_{2i}-X_{1i}|$ the error from using the first reading. Report the reduction in mean absolute error

$$
1-\frac{\operatorname{mean}(A)}{\operatorname{mean}(B)}.
$$

Average each error across people before taking the ratio. Large errors contribute more to the means. A person whose second reading equals the median contributes a zero to the baseline mean and stays in the analysis.

Compute $D_i=B_i-A_i$. Under the null hypothesis, the first reading is no better than the population median on average ($\mathbb{E}[D]\leq 0$). The one-sided paired t-test asks whether $\mathbb{E}[D]>0$. With $n$ pairs the statistic is $\bar D\sqrt{n}/s_D$ with $n-1$ degrees of freedom. Treat the estimated population medians and grip scales as fixed. The test assumes independent participants. Asymmetry and influential readings can matter, especially in small samples.

Apply Benjamini–Hochberg at 5% across the 111 candidates. Reuse each input’s result wherever it appears. Test the 12 additional inputs together as a separate family using the same correction, so checking them leaves the candidate tests unchanged. In each family enter 1 for a missing test for correction alone. Report missing results separately with blank probabilities.

Require a positive reduction and an adjusted p-value at most 0.05 for the biomarker and each base reading. An untested input cannot qualify. Use all eligible pairs for each reading, including people without the other inputs. Repeat the same rule within each timing and reference check.

## Does the interval matter?

The decision pools every eligible short-term pair. The 875 returning NHANES participants came back after 1–48 days. As a separate check we split participants at their median return time of 16 days. We used the same population medians and repeated the correction in each period.

| Retest period | NHANES participants | NHANES biomarkers passing | Grip measures passing |
|---|---:|---:|---:|
| All dates | 875 | 84 | 2 |
| Days 1–16 | 454 | 81 | 2 |
| Days 17–48 | 421 | 80 | No comparable pairs |

**79 of the 84 retained NHANES biomarkers qualified in both periods.** Serum iron qualified only when we pooled the two periods. Transferrin saturation passed its own test in each period but requires serum iron. The urine albumin-to-creatinine ratio missed in the earlier period. Serum chloride and reaction time missed in the later one. For reaction time we had 141 pairs in the first period and 95 in the second. Different people returned at different times, so these comparisons cannot isolate the effect of waiting longer.

We also recomputed each NHANES median using only people outside that biomarker’s paired sample. The grip studies stayed fixed. The same 86 biomarkers qualified.

This step measures the predictive value of a reading under ordinary retest conditions. A predictable measurement can still be easy to manipulate. Repeat readings alone cannot establish that changing a biomarker improves health or survival.
