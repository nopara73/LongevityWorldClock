# Optimize the clock for repeatability

If two tests tend to rise and fall together, giving both a large weight can make your score jump from one visit to the next. If their changes offset each other, the combination can be steadier than either test alone.

Three things matter when we decide how much weight to give a biomarker.

- How well each biomarker predicts mortality.
- How much information it shares with other biomarkers.
- How much it contributes to the instability of the entire clock.

### Start with each test on its own

We gave more weight to biomarkers whose scores varied little between visits compared with the differences between people. That gave us a first set of weights and a benchmark for predicting mortality.

### Check the whole score

We scored two visits independently for 404 men and 470 women in development. We used the same tests at both visits. We squared each person’s change, averaged the squares and took the square root. Large swings count more this way.

Simply halving all weights would halve that number. So we divided it by the standard deviation of the scores across both visits. Halving the weights now halves both numbers and buys us nothing.

![Repeat-visit movement · pooled score standard deviations](assets/step-20.svg)

We looked for the weights that minimized this movement while ranking at least as many mortality pairs correctly as our benchmark. A weight could reach zero, as [Step 15](finalists.md) shows. It couldn’t reverse a curve.

[Calculation](fitting.md#repeatability) · [Repeat visits and timing](full-results.md#repeat-visits)

[Next → Distribute influence across biomarkers](influence.md)
