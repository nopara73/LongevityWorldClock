# Check for U-shaped curves and plateaus

If most people have blood pressure near the middle of the range, a model can get a good average result while ranking unusually low readings badly. Step 12 let the curve for a reading turn once when used alone. In the combined equation we let each term turn more than once. The panel search applied the same penalty for bending to all terms. We then held the inputs fixed and tried a different penalty for each term.

For each measured biomarker we gave equal weight to comparisons of low against middle values, middle against middle, and high against middle. We kept the smoothest setting close to the best result, then refitted the curves together.

| Group | Reading | Fitted curve | Refits with a turn |
|---|---|---|---:|
| Men | [Red cell distribution width (%)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/106) | No turn | 1 of 5 |
| Women | [Red cell distribution width (%)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/106) | min at 12.0 | 5 of 5 |

Red cell distribution width measures variation in red blood cell size. A consistent turn should recur when we leave out different people. Each refit omitted a fifth of the development records. The table counts refits with a turn anywhere on the curve. The location can shift.

Waist circumference enters five terms in each equation. In the women’s example, changing waist from 78 to 88 cm moves the waist term from −0.0311 to −0.0101. All five waist terms together go from −0.3073 to +0.0164. The total score changes by +0.3237.

[Change the waist reading](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#bends/women?input=waist) to see the terms together. This calculation tells us what the equation would report if every other input stayed fixed. It can’t predict the effect of losing weight.

We also simulated a test that gets better up to a point and then stops improving. With the women’s smoothing settings, the fit put a turn in that plateau in **36 of 40 trials** with a strong signal. We counted even tiny reversals. A bend alone is weak evidence for an ideal value.

[See each fitted curve and the limits of the method](curves.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#bends/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#bends/women)

[Next → Test the equations on people held out of training](performance.md)
