# Estimate missing measurements and check the estimates

We had grip strength for some women and thigh circumference for others. No woman in the training sample had both readings.

We had **4,997** women with both grip strength and upper arm circumference, and **11,506** with both thigh and upper arm circumference. The arm measurement gave us a link between the groups. Combining all the links, we estimated a correlation of **0.26** between grip strength and thigh circumference.

### How close did we get?

We hid correlations we could measure, then tried three ways to recover them. We assumed zero, made the smallest adjustments needed to fit the correlations together, or used links through shared tests. The table gives the average absolute error. Smaller is better.

| Sex | Hidden | Entries | Assume zero | Adjust together | Shared tests |
|---|---:|---:|---:|---:|---:|
| Men | Individual correlations | 2533 | 0.138 | 0.073 | 0.027 |
| Men | Links between groups | 2157 | 0.117 | 0.105 | 0.046 |
| Women | Individual correlations | 2997 | 0.175 | 0.073 | 0.025 |
| Women | Links between groups | 2501 | 0.146 | 0.127 | 0.047 |

For a missing test, we estimated a range of plausible readings from the tests that person did have. We averaged the score contributions across that range. On a U-shaped curve, a single average reading can hide risk at both ends.

### What an estimate can borrow

We hid the men’s grip results. The estimates correlated **0.68** with the measured values. Grip strength ranked **56.3%** of comparable pairs correctly when measured and **55.8%** when estimated. The other readings used to estimate grip can carry survival information of their own.

That is why we report results on complete records separately. **The calculator requires every input.**

[How we estimate missing values](fitting.md#fit-two-correlation-matrices-on-each-training-sample)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#gaps/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#gaps/women)

[Next → Group biomarkers that carry similar information](groups.md)
