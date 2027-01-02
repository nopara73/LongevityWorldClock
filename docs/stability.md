# Optimize the clock for repeatability

Take the same test twice. A small change in mortality score might move your biological age by a few months in one part of the scale and several years in another. We want the age you see to be repeatable.

Three things matter when we decide how much weight to give a biomarker.

- How well each biomarker predicts mortality.
- How much information it shares with other biomarkers.
- How much it contributes to the instability of the entire clock.

### Measure the change in years

We had two visits for 404 men and 470 women in development. We scored each visit independently using the same set of tests. Each time we tried new weights, we rebuilt the [conversion to years](years.md). We converted each possible profile separately, then averaged the ages for that visit.

Suppose two people’s ages change by 2 and 6 years. Square those changes, average them and take the square root. That gives **√((4 + 36) / 2) = 4.47 years**. This root mean square (RMS) gives large swings more influence.

### Prevent an easy win

A clock that always says 50 would never change. We first built a benchmark that kept the mortality score steady. We required the new clock to do at least as well at ranking mortality and to keep at least as much variation between people’s average ages across the two visits.

![RMS change in biological years · development visits](assets/step-20.svg)

Within those limits we searched for weights that minimized RMS change in years. A weight could reach zero, as [Step 15](finalists.md) shows. It couldn’t reverse a curve. The limits apply in development. [Step 22](performance.md) shows what happened in the test samples.

[Exact objective and constraints](fitting.md#repeatability) · [Paired tests and timing](full-results.md#repeat-visits)

[Next → Estimate uncertainty from missing readings](risk-curves.md)
