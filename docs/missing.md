# Estimate missing measurements and check the estimates

No woman in the training sample had both a waist measurement and a blood test called erythrocyte sedimentation rate (ESR). How could we estimate the relationship between them?

We had **17,820** women with both waist and serum albumin, and **4,007** with both ESR and albumin. Albumin gave us one link between the two groups. Combining all the links suggested a correlation of **0.19** between waist and ESR.

### How close did we get?

We hid correlations we could measure, then tried three ways to recover them. We assumed zero, made the smallest adjustments needed to fit the correlations together, or used links through shared tests. The table gives the average absolute error. Smaller is better.

| Sex | Hidden | Entries | Assume zero | Adjust together | Shared tests |
|---|---:|---:|---:|---:|---:|
| Men | Individual correlations | 3859 | 0.133 | 0.069 | 0.040 |
| Men | Links between groups | 3291 | 0.113 | 0.100 | 0.053 |
| Women | Individual correlations | 3880 | 0.160 | 0.078 | 0.043 |
| Women | Links between groups | 3300 | 0.135 | 0.116 | 0.050 |

For a missing test, we estimated a range of plausible readings from the tests that person did have. We averaged the score contributions across that range. On a U-shaped curve, a single average reading can hide risk at both ends.

### What an estimate can borrow

We hid systolic blood pressure in men. The correlation between measured and estimated pressure was **0.40**. Yet pressure ranked **53.4%** of comparable pairs correctly when measured and **57.7%** when estimated. Other readings used to estimate pressure carry survival information of their own.

That is why we report results on complete records separately. **The calculator requires every input.**

[How we estimate missing values](fitting.md#fit-two-correlation-matrices-on-each-training-sample)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.3#gaps/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.3#gaps/women)

[Next → Group biomarkers that carry similar information](groups.md)
