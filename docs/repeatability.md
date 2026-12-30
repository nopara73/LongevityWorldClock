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

We had comparable retests for **56 of 75 biomarkers**. The first result beat the median for 54. The improvement was statistically significant for 54 before correcting for multiple tests and 53 after correction.

## What if we combine several measurements?

**The combination and every reading it uses must pass.**

[Combined grip strength](https://nopara73.github.io/LongevityWorldClock/curves/#m7074) adds the strongest effort of each hand. The sum reduced prediction error by 71.5%. The stronger hand reduced it by 69.6% and the weaker hand by 63.4%. All three passed. Only the men’s sum had reached this step.

We checked [5 additional inputs](../research/selection/decisions.md#step-14-input-checks) separately. Every combination that passed its own test also passed the input check.

**[53 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept) remain**, 45 for men and 48 for women. [All results and adjusted probabilities](../research/selection/decisions.md#step-14-input-checks) · [Methods](../research/selection/methods.md#repeatability)

## Painful losses

- **[Heart rate variability](https://nopara73.github.io/LongevityWorldClock/curves/#m13), [magnesium](https://nopara73.github.io/LongevityWorldClock/curves/#m133), [neutrophil count](https://nopara73.github.io/LongevityWorldClock/curves/#m974) and [timed chair rises](https://nopara73.github.io/LongevityWorldClock/curves/#m911)** were among the 19 biomarkers without comparable retests. We couldn’t judge their repeatability.
- **[Serum sodium](https://nopara73.github.io/LongevityWorldClock/curves/#m111) and [bicarbonate](https://nopara73.github.io/LongevityWorldClock/curves/#m114)** were better predicted by the median.
- **[Total calcium](https://nopara73.github.io/LongevityWorldClock/curves/#m115)** reduced the error by 5.4%. The evidence fell short after correction (adjusted p = 0.063).

[The current screening](../research/selection/README.md) ends here. [Step 15](model.md) describes the published v2026-12-29.1 clocks, which use the [screening from that release](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-29.1/docs/repeatability.md).
