# Check for U-shaped curves and plateaus

> This page describes the [v2026-12-25.5 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-25.5). For the current screening through Step 13, see the [survival study](../research/README.md).

A clock could get almost every prediction wrong at very low blood pressure and still look good overall. Most people have readings closer to the middle.

We gave the extremes more say. For each biomarker, we gave equal weight to three comparisons.

- Low readings against middle readings.
- Middle readings against each other.
- High readings against middle readings.

### Did the same bend show up again?

[Red cell distribution width](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/106) tells us how much red blood cells vary in size. In women, the score fell as this reading rose, then started climbing again.

We left out a fifth of the people at a time and fitted the equation again.

| | Curve using everyone in training | Refits with a turn |
|---|---|---:|
| Men | No turn | 1 of 5 |
| Women | Low point at 12.0% | 5 of 5 |

The turn kept showing up in women. Its location could move, and the five groups we trained on shared many of the same people.

**Even a flat stretch can look like a turn.** We simulated a test where risk fell and then stayed flat. With the settings we used for women, we found a turn in **36 of 40 trials**. We counted even tiny bends. We wouldn’t use the lowest point to set a health target.

### One reading can change several curves

Take the [woman from Step 17](ranking.md). Suppose we change her waist measurement from 78 to 88 cm in the calculator.

| What we count | Change in score |
|---|---:|
| Waist circumference alone | +0.0211 |
| Waist and all four calculations that use it | **+0.3237** |

[Try changing her waist measurement](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#bends/women?input=waist). This shows how the equation responds when everything else stays the same. It can’t tell us what losing weight would do to her health.

<details>
<summary>How we chose how much each curve could bend</summary>

In Step 12 we allowed one turn when testing a biomarker on its own. In the combined equation we allowed more than one. We initially discouraged bending equally for all terms.

Once we had picked the readings, we tried different amounts of smoothing for each curve. Both people in a comparison had to have the reading we were checking. We chose the smoothest curve within one standard error of the best result and fitted all the curves together again.

We designed this check knowing how the equations had performed in both test samples. We used only the development data to fit the curves. The simulation above used a strong signal and counted any reversal on the plateau.

[All curves and their limits](curves.md) · [Fitting procedure](fitting.md#let-each-selected-term-choose-how-much-to-bend)

</details>

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#bends/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#bends/women)

[Next → Test the equations on people held out of training](performance.md)
