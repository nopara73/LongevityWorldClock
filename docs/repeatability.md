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

Of our 105 remaining biomarkers, we could obtain repeated measurements for [87](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.3#step-14/tested). Of these, 48 exceeded 50%, 42 did so with statistical significance and 41 survived correction for multiple testing.

[Statistical methods and calculations](../studies/variation/step-14.md#how-the-test-works) · [Does the interval matter?](../studies/variation/step-14.md#does-the-interval-matter)

**[41 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.3#step-14/kept) remain.**

## Painful losses

- **[7 cleared 50% without enough statistical evidence](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.3#step-14/insufficient).** Platelet count reached 54.1%. It was the only biomarker to pass before correction and fall out afterward, with an adjusted p-value of 0.067.
- **[39 fell at or below 50%](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.3#step-14/below).** The urine albumin-to-creatinine ratio missed by just 0.04 percentage points.
- **[18 lacked comparable readings](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.3#step-14/untested).** These included calf circumference, the ECG measurements and two-hour glucose. We could draw no conclusion about their repeatability.

[Every decision](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.3#step-14/all) · [Further examples and calculations](../studies/variation/step-14.md#painful-losses) · [Data and reproduction instructions](../studies/variation/README.md#reproduce-step-14)

The published equations use the sex-specific candidates from [Step 13](direction.md). This pooled test tells us how well a reading predicts a repeat visit. It does not establish that changing the reading will improve health.

[Next → Count the readings behind each biomarker](model.md)
