# Check for U-shaped curves and plateaus

> This page describes the [v2026-12-28.2 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-28.2). For the current screening through Step 13, see the [survival study](../research/README.md).

In [Step 12](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-28.2/docs/screen.md) we studied each biomarker on its own. Here we fit the measurements together. A curve can change when we take the other readings into account. We fit each term again, allowing its contribution to fall and then rise, to go in just one direction or to flatten out. Once it rises, it cannot turn back down.

We held the selected measurements fixed. For each curve we tried five degrees of smoothing. A change near the middle of the distribution would affect many more people than a change at either end. To give the ends a fair test, we gave equal importance to comparisons at the low end, in the middle and at the high end where all three were available.

| Sex | Curves | Changed direction | Flat at one or both ends | Less smoothing selected |
|---|---:|---:|---:|---:|
| Men | 18 | 9 | 9 | 1 |
| Women | 27 | 22 | 6 | 3 |

A turn can shift or disappear if we change the training sample. We repeated each fit five times, each time leaving out a different fifth of participants. The [curve tables](curves.md) show how often each turn reappeared.

One measurement may enter several curves. To see the total change in a person’s age, change that reading in the [calculator](https://nopara73.github.io/LongevityWorldClock/) and let it recompute all affected terms. A fitted minimum does not establish a treatment target.

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.2#bends/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-28.2#bends/women)

[Next → Test the equations on people held out of training](performance.md)
