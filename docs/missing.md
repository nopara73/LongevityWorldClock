# Estimate the contributions of missing readings

Suppose we know the man’s stronger hand managed 50 kgf. We’re missing the second hand. His maximum is known, but we can’t add the two results.

We could drop the combined grip curve. Then two men with identical readings on every other test could get different weights for all those readings simply because one man skipped a test.

### Keep the same equation

We learned how readings vary together in the development sample. When we know only the maximum grip, some values of combined grip become more likely than others.

![What the second hand adds to the score](assets/step-16.svg)

Here are three possible results for the other hand. The curve gives each sum a contribution to the same final score.

| Other hand | Two hands | Combined grip contribution |
| --- | ---: | ---: |
| 30 kgf | 80 kgf | 0.0006523 |
| 40 kgf | 90 kgf | 0.0000044 |
| 50 kgf | 100 kgf | 0.0000000 |

### Average the contributions

We average the contributions across the whole range of possible readings, giving more weight to likely results. The order matters. On a U-shaped curve, two readings can both score poorly even if their average sits at the best point.

For this man the estimated contribution of combined grip is **0.0000007**. With the second hand actually measured at 40 kgf, we’d use **0.0000044** instead.

We repeat that calculation for each missing biomarker. We use the readings available to us, without asking for the person’s age or how long they lived. The statistical model estimates missing terms together but cannot guarantee every reconstructed combination is physically exact.

[How we calculate the average](fitting.md#partial-records) · [What happened when we hid real readings](risk-curves.md)

[Next → Put the mortality curves on a common scale](groups.md)
