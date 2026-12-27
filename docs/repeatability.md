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

Of our 102 remaining biomarkers, we could obtain repeated measurements for [85](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/tested). Of these, 46 exceeded 50%, 40 did so with statistical significance and 39 survived correction for multiple testing.

## What if we combine several measurements?

**The combination and every reading it uses must pass.**

Take the Fatty Liver Index. Knowing your previous index cut our prediction error by 85.6%. But to calculate it, we need your fasting triglycerides. Knowing your previous triglyceride level cut our error by only 37.9%. So we dropped the index.

We checked [every combination](../studies/variation/decisions-14.md#required-readings), testing [9 additional readings](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/readings) that appeared only as inputs. Weight passed, for example, so we could keep the weight-adjusted waist index.

Of the 39 biomarkers that passed on their own, 5 fell out here.

[Statistical methods and calculations](../studies/variation/step-14.md#how-the-test-works) · [Does the interval matter?](../studies/variation/step-14.md#does-the-interval-matter)

**[34 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/kept) remain.**

## Painful losses

| Measurement | Why it fell out |
|---|---|
| [Systolic blood pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/7), [Diastolic blood pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/8) | Even after averaging readings at each visit, we cut the error by only 46.5% for systolic pressure and 35.7% for diastolic pressure. |
| [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/9) | Knowing the previous pulse brought the average error down from 8.9 to 7.3 beats per minute, a reduction of just 18.2%. |
| [Fasting glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/85) | The error fell by 55.9% in 432 people. We still couldn’t rule out a reduction of 50% or less. Hemoglobin A1c passed at 67.7%. |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/951), [Insulin resistance (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/6603) | Knowing the previous insulin level cut the error by 40.4%. Combining insulin with fasting glucose in HOMA-IR brought that to 44.4%. |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/94) | At 50.02%, HDL cleared the cutoff by just 0.02 percentage points. We couldn’t distinguish that tiny margin from chance. |
| [Fatty Liver Index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/7077) | The index passed at 85.6%. Of its five inputs, only fasting triglycerides failed. |
| [Metabolic score for insulin resistance (METS-IR)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/7082) | The score passed at 79.9%. Fasting glucose, fasting triglycerides and HDL cholesterol all fell short. |
| [TyG × BMI](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/7083), [TyG × waist](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/7084), [TyG × waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/7085) | Each combines the triglyceride–glucose index with a body measurement. All three passed on their own, but neither fasting triglycerides nor fasting glucose passed. |
| [Urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/118) | The reduction was 49.96%, just 0.04 percentage points short. |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/1125) | CRP predicted survival in both sexes. Knowing someone’s previous CRP level cut the error in predicting their next one by only 29.8%, from 2.60 to 1.83 mg/L. |
| [Calf circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/30) | Upper arm and thigh circumference passed at 83.6% and 79.1%. For the calf, we couldn’t get paired readings at its widest point. |

We couldn’t judge repeatability for the [17 biomarkers without comparable readings](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/untested). Among those we could test, [39 cut the error by 50% or less](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/below) and [7 exceeded 50% without enough statistical support](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/insufficient). We excluded [5 more because of their inputs](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/inputs).

[All 102 decisions](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/all) · [Breakdown of exclusions](../studies/variation/step-14.md#breakdown-of-exclusions) · [Data and reproduction instructions](../studies/variation/README.md#reproduce-step-14)

We removed unreliable measurements from each sex’s [Step 13 list](direction.md). That leaves [**31 candidates for men**](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/kept?sex=men) and [**31 for women**](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#step-14/kept?sex=women).

[Next → Count the readings behind each biomarker](model.md)
