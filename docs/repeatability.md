# Eliminate unreliable measurements

If your health hasn’t changed, your biological age shouldn’t either.

But some biomarkers fluctuate considerably from one day to the next. How do we decide whether a single measurement is reliable enough?

**How much better can we predict your next test result if we know your previous one?**

Take red cell distribution width (RDW), for example.

In NHANES III, 10,204 people had their RDW measured. The median was 12.95%.

Of those 10,204 people, **828 had their RDW measured again** between 1 and 48 days later.

We tried predicting the second result for each of these 828 people in two ways.

| Prediction | Average error |
|---|---:|
| Everyone gets 12.95%, the population median | 0.695 percentage points |
| Everyone gets their own previous result | 0.273 percentage points |

Knowing someone’s previous result reduced our prediction error by **60.7%**.

## Where do we draw the line?

If knowing your previous result barely improves our prediction, a single measurement tells us very little about you.

We want your previous result to **eliminate more prediction error than it leaves behind**. That means cutting the error by more than half.

For RDW, we eliminated 0.695 − 0.273 = **0.422** percentage points of error and had **0.273** left.

Here’s how some familiar biomarkers performed.

| Biomarker | Reduction in prediction error |
|---|---:|
| Combined grip strength | 71.5% |
| Grip strength | 69.6% |
| Red cell distribution width | 60.7% |
| Fasting glucose | 55.9% |
| HDL cholesterol | 50.02% |
| Urine albumin-to-creatinine ratio | 49.96% |
| C-reactive protein | 29.8% |
| Resting heart rate | 18.2% |

We also required statistical evidence that the reduction exceeded 50%.

Of our 105 remaining biomarkers, we could obtain repeated measurements for [87](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#step-14/tested). Of these, 48 exceeded 50%, 42 did so with statistical significance and 41 survived correction for multiple testing.

[Statistical methods and calculations](../studies/variation/step-14.md#how-the-test-works) · [Does the interval matter?](../studies/variation/step-14.md#does-the-interval-matter)

**[41 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#step-14/kept) remain.**

## Painful losses

| Measurement | Why it fell out |
|---|---|
| [Fasting glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/85) | The error fell by 55.9% in 432 people. We still couldn’t rule out a reduction of 50% or less. Hemoglobin A1c passed at 67.7%. |
| [Platelet count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/107) | The 54.1% reduction passed the test on its own. This was the only result we lost when we corrected for multiple testing (p rose from 0.027 to 0.067). |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/94), [Total-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/1226) | HDL barely cleared the cutoff at 50.02%. The ratio reached 52.0%. Neither reduction was statistically distinguishable from 50%. |
| [A Body Shape Index (ABSI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/6638) | Waist circumference passed at 80.9%. Once we adjusted waist size for height and BMI, the reduction fell to 53.1% and no longer passed the statistical test. |
| [Triglyceride–glucose index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/6626) | The index alone failed the statistical test at 50.6%. The version that multiplies it by waist circumference passed at 75.7%. |
| [Spot urine albumin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/1239) | The estimated reduction was 52.3%. Even with 835 repeat tests, we couldn’t establish that it exceeded 50%. |
| [Urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/118) | Dividing urine albumin by urine creatinine gave an error reduction of 49.96%, just 0.04 percentage points short. |
| [Systolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/7), [Diastolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/8), [Pulse pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/7414) | Even with readings averaged at each visit, the error fell by only 46.5% for systolic pressure and 35.7% for diastolic pressure. For pulse pressure the reduction was 39.2%. |
| [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/9) | Knowing the previous pulse brought the average error down from 8.9 to 7.3 beats per minute, a reduction of just 18.2%. |
| [Serum glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/958), [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/951), [Insulin resistance (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/6603) | Serum glucose without a fasting requirement reached 43.4%. Fasting insulin reached 40.4% and combining it with fasting glucose reached 44.4%. |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/1125), [White blood cell count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/108), [Lymphocyte count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/972) | The error fell by 29.8% for C-reactive protein and 42.6% for white cells. Counting lymphocytes alone came closer at 48.6%. |
| [Mean corpuscular hemoglobin concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/105) | Hemoglobin in whole blood passed at 62.0%. Its concentration inside red cells reached only 14.2%. |
| [Vitamin D](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/130), [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/131), [Homocysteine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/960) | Vitamin D came closest at 47.5%, followed by B12 at 43.5% and homocysteine at 28.9%. |
| [Serum iron](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/127), [Transferrin saturation](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/129) | Ferritin passed at 72.7%. The previous serum iron reading cut the error by only 8.4% and transferrin saturation by 13.6%. |
| [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/110) | Knowing the first result cut the error by 25.2%. Another kidney marker, creatinine, passed at 60.6%. |
| [Serum albumin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/123), [Total protein](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/124) | Albumin cut the error by 31.4%. Measuring all serum proteins together did worse at 22.9%. |
| [Calcium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/115), [Albumin-adjusted calcium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/7235) | Calcium cut the error by just 5.4%. Adjusting for albumin reduced that advantage to 1.8%. |
| [Sodium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/111), [Bicarbonate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/114) | The population median was a better guess. Using the first reading increased the error by 5.9% for sodium and 10.2% for bicarbonate. |
| [Calf circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/30) | We needed two readings at the widest point of the calf. The available studies measured elsewhere on the calf or published only summary statistics. |
| [Two-hour glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/966) | At the repeat visit we couldn’t verify how long after the glucose drink the blood was drawn. |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/1275) | We had repeat spot samples, but couldn’t confirm two first-morning samples from the same person. |
| [QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/691), [Corrected QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/545), [QRS duration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/690) | The repeat visit files lacked the electrocardiogram readings needed to compare visits. |
| [Neutrophil count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/974), [Monocyte count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/973) | The automated blood count grouped these cells with others. We couldn’t recover separate counts. |
| [Magnesium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/133), [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#test/135) | We had no matching second test for either measurement. |

We couldn’t judge repeatability for the [18 biomarkers without comparable readings](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#step-14/untested). Among those we could test, [39 cut the error by 50% or less](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#step-14/below) and [7 exceeded 50% without enough statistical support](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#step-14/insufficient).

[Every decision](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.4#step-14/all) · [Further examples and calculations](../studies/variation/step-14.md#painful-losses) · [Data and reproduction instructions](../studies/variation/README.md#reproduce-step-14)

The published equations use the sex-specific candidates from [Step 13](direction.md). This pooled test tells us how well a reading predicts a repeat visit. It does not establish that changing the reading will improve health.

[Next → Count the readings behind each biomarker](model.md)
