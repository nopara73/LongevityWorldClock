# Eliminate unreliable measurements

If your health hasn’t changed, your biological age shouldn’t either.

A single measurement mixes two things. People differ from one another, and the same person can get different results on different days. We wanted to know whether a reading tells us something about you that we can still detect on a second visit.

**Does your first result predict your next one better than the population median does?**

Take red cell distribution width (RDW), for example.

In NHANES III, 10,204 people had their RDW measured. The median was 12.95%.

Of those 10,204 people, **828 had their RDW measured again** between 1 and 48 days later.

We tried predicting the second result for each of these 828 people in two ways.

| Prediction | Average error |
|---|---:|
| Everyone gets 12.95%, the population median | 0.695 percentage points |
| Everyone gets their own previous result | 0.273 percentage points |

Knowing someone’s previous result reduced our prediction error by **60.7%**.

## How do we know the improvement is real?

For each person, we checked which prediction came closer and by how much. We then tested whether the first reading reduced the average error. We pooled men and women and corrected for the number of biomarkers we tested.

A small improvement can still tell us something about you. For resting heart rate, for instance, knowing the previous reading reduced the average error from 8.9 to 7.3 beats per minute. That was enough to distinguish the improvement from chance.

Here’s how some familiar biomarkers performed.

| Biomarker | Reduction in prediction error |
|---|---:|
| Combined grip strength | 71.5% |
| Grip strength | 69.6% |
| Red cell distribution width | 60.7% |
| Fasting plasma glucose | 55.9% |
| Random blood glucose | 43.4% |
| HDL cholesterol | 50.02% |
| Urine albumin-to-creatinine ratio | 49.96% |
| C-reactive protein | 29.8% |
| Resting heart rate | 18.2% |

We had comparable repeat readings for [90 of 111 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#step-14/tested). The first reading beat the median for 88. The improvement was statistically significant for 87 before correction and 86 after it.

## What if we combine several measurements?

**The combination and every reading it uses must pass.**

The Fatty Liver Index uses waist circumference, weight, height, fasting triglycerides and a liver enzyme called GGT. Knowing the previous index reduced the error by 85.6%. Each of the five inputs also beat its own median, including fasting triglycerides at 37.9%. The index passed the repeatability test. It remained eligible only for men because it had already fallen out for women at [Step 12](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/7077/women).

We checked [every combination](../studies/variation/decisions-14.md#required-readings), including [12 readings](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#step-14/readings) that appeared only as inputs. Every combination that passed its own test also passed the input check.

[Statistical methods and calculations](../studies/variation/step-14.md#how-the-test-works) · [Does the interval matter?](../studies/variation/step-14.md#does-the-interval-matter)

**[86 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#step-14/kept) remain.**

## Painful losses

| Measurement | Why it fell out |
|---|---|
| [Total serum calcium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/115), [Albumin-adjusted calcium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/7235) | The first reading cut the error by 5.4% for total calcium. Its p-value rose from 0.0456 to 0.0582 after correction. Adjusting calcium for albumin gave an inconclusive 1.8% improvement. |
| [Serum sodium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/111), [Serum total CO₂](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/114) | Using each person’s own result increased the average error by 5.9% for sodium and 10.2% for total CO₂. |
| [Two-hour plasma glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/966) | We couldn’t verify the timing of the second glucose challenge. Fasting and random blood glucose answer different questions. |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/1275) | We had repeat spot urine samples but couldn’t identify paired first-morning specimens. |
| [Corrected QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/545), [QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/691), [QRS duration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/690), [PR interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/682), [QRS axis](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/692) | The repeat examination files lack the ECG readings needed to compare visits. |
| [Monocyte count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/973), [Neutrophil count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/974), [Monocyte percentage](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/1040) | The automated blood count didn’t report these cell types separately. Only selected samples had a manual count. |
| [Resting heart rate variability (SDNN)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/13), [RMSSD](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/6462), [Low-frequency power](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/6466) | No paired five-minute ECG recordings for the beat-to-beat intervals at rest. |
| [Measured creatinine clearance](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/6705) | A spot urine test can’t replace a timed collection. The second visit lacked the urine volume, collection time and creatinine concentration for the same interval. |
| [Animal naming](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/866) | We had one count of animals named in a minute, with no second test to compare it with. |
| [Time for five rapid chair rises](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/911) | The NHANES examiner asked for five stands at the usual pace. The rapid test requires the fastest possible time. |
| [Maximum calf circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#test/30) | Mid-upper arm and mid-thigh circumference passed at 83.6% and 79.1%. We couldn’t find paired calf measurements at the widest point. |

We lacked comparable readings for [21 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#step-14/untested). Among the rest, [2 were better predicted by the median](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#step-14/below) and [2 had inconclusive results](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#step-14/insufficient).

[All 111 decisions](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#step-14/all) · [Breakdown of exclusions](../studies/variation/step-14.md#breakdown-of-exclusions) · [Data and reproduction instructions](../studies/variation/README.md#reproduce-step-14)

We applied the pooled results to each sex’s [Step 13 list](direction.md). That leaves [**72 candidates for men**](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#step-14/kept?sex=men) and [**79 for women**](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#step-14/kept?sex=women).

[Next → Count the readings behind each biomarker](model.md)
