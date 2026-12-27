# Eliminate unreliable measurements

Suppose your first blood test shows a red cell distribution width of 14.5%. What would we predict for your next test? We could use 14.5% again, or we could give everyone the same prediction.

That common prediction was **12.95%**, the median of 10,204 first readings in the development sample. If your next test came back at 14.7%, your first reading would have missed by 0.2 percentage points and the median by 1.75 points.

Among the 828 people with both readings, the median missed by 0.695 percentage points on average. Using each person’s own first reading cut the error to 0.273 points, a **60.7% reduction**.

## How much better is enough?

We chose a reduction of more than half. We took the absolute value of each error so that high and low guesses could never cancel out. We averaged each set of errors before comparing the two averages.

We pooled the sexes and used the original measurements without adjusting for age or sex. For each person we compared the error from their first reading with half the error from the median. We tested the mean difference with a one-sided paired t-test and applied the Benjamini–Hochberg correction at 5% across all 105 candidates. Missing tests counted as p = 1 for this correction alone.

Of the [87 biomarkers we could test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.2#step-14/tested), 48 cleared the numerical threshold and 42 passed the test before correction. **[41 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.2#step-14/kept) remain.**

NHANES III participants returned after 1–48 days. The two grip studies covered 3–14 days. We used each grip study’s own first-visit median and divided both visits by its first-visit interquartile range before pooling. Grip strength reduced error by 69.6% and combined grip strength by 71.5%. We used every available interval for selection and [checked the effect of timing separately](../studies/variation/step-14.md#does-the-interval-matter).

## Painful losses

- **[7 estimates exceeded half without enough evidence](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.2#step-14/insufficient).** Fasting glucose reached 55.9%, platelet count 54.1% and HDL cholesterol 50.02%. Platelet count passed before correction, but its adjusted p-value was 0.067.
- **[39 estimates fell at or below half](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.2#step-14/below).** The urine albumin-to-creatinine ratio came close at 49.96%. C-reactive protein reached 29.8% and resting heart rate 18.2%.
- **[18 lacked comparable readings](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.2#step-14/untested).** These included calf circumference, the ECG measurements and two-hour glucose. We could draw no conclusion about their repeatability.

[Every decision](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.2#step-14/all) · [Further examples and calculations](../studies/variation/step-14.md#painful-losses) · [Data and reproduction instructions](../studies/variation/README.md#reproduce-step-14)

The published equations use the sex-specific candidates from [Step 13](direction.md). This pooled test tells us how well a reading predicts a repeat visit. It does not establish that changing the reading will improve health.

[Next → Count the readings behind each biomarker](model.md)
