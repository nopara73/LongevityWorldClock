# Distribute influence across biomarkers

We want the clock to reflect your overall health without any single measurement having disproportionate influence.

### How much can one test matter?

Take two women at random from the 19,419 with a serum folate reading in development. Look up how much folate adds to each score and take the absolute difference. We averaged that difference across every possible pair.

To put it in perspective, we used the root mean square gap in the **whole score** between people in our mortality comparisons as one unit. With the Step 20 weights, the average folate difference alone was **0.091** units. With the final weights it was **0.039**.

![Serum folate · average contribution gap in units of the whole score gap](assets/step-21.svg)

### Why square the differences?

One gap of 0.10 contributes 0.0100 to the sum of squares. Two gaps of 0.05 contribute only 0.0050 together. Minimizing this sum favors spreading influence across tests. The sum fell by **16.2% in men and 24.4% in women**.

We held the whole-score gap fixed on the RMS scale. On average, the person who died first still had to score at least as far above the other person. Repeatability had to be at least as good. Neither condition guarantees the same fraction of correct predictions. [Step 23](performance.md) checks that separately.

### Painful losses

The men’s fit gave zero weight to [Hematocrit](https://nopara73.github.io/LongevityWorldClock/curves/#m101), [Serum total CO₂ (bicarbonate estimate)](https://nopara73.github.io/LongevityWorldClock/curves/#m114), [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/curves/#m131). Hematocrit and bicarbonate still contribute in women. Vitamin B12 drops out entirely.

**[53 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-21/kept) remain**, [41 for men](https://nopara73.github.io/LongevityWorldClock/curves/#step-21/kept?sex=men) and [45 for women](https://nopara73.github.io/LongevityWorldClock/curves/#step-21/kept?sex=women). [Calculations and each biomarker’s influence](fitting.md#distributing-influence)

[Next → Estimate uncertainty from missing readings](risk-curves.md)
