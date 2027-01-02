# Estimate the contributions of missing readings

Suppose we know the man’s stronger hand managed 50 kgf. We’re missing the second hand. His maximum is known, but we can’t add the two results.

We could drop the combined grip curve. Then two men with identical readings on every other test could get different weights for all those readings simply because one man skipped a test.

### Keep the same equation

We learned how readings vary together in the development sample. When we know only the maximum grip, some values of combined grip become more likely than others.

![What the second hand adds to the score](assets/step-17.svg)

Here are three possible results for the other hand. The curve gives each sum a contribution to the same final score.

| Other hand | Two hands | Combined grip contribution |
| --- | ---: | ---: |
| 30 kgf | 80 kgf | 0.0002542 |
| 40 kgf | 90 kgf | 0.0000017 |
| 50 kgf | 100 kgf | 0.0000000 |

### Average the contributions

We average the contributions across the whole range of possible readings, giving more weight to likely results. The order matters. On a U-shaped curve, two readings can both score poorly even if their average sits at the best point.

For this man the estimated contribution of combined grip is **0.0000017**. With the second hand actually measured at 40 kgf, we’d use **0.0000017** instead.

Each possible profile uses the same two hands in both calculations. We also use one set of blood and urine readings to calculate every ratio. This preserves the links between measurements that share an ingredient.

The research database uses age at examination. For a visitor we average over the possible ages given the submitted readings. The calculator never asks for age.

[How we calculate the average](fitting.md#partial-records) · [What happened when we hid real readings](risk-curves.md)

[Next → Put the mortality curves on a common scale](groups.md)
