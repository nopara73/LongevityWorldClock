# Check for U-shaped curves and plateaus

If most people have blood pressure near the middle of the range, a model can get a good average result while ranking unusually low readings badly. The panel search used the same limit on bending for every measurement. We then held the inputs fixed and varied that limit for each curve.

We gave equal weight to three comparisons using measured values. Low against middle, middle against middle, and high against middle. We kept the smoothest setting close to the best result, then refitted the curves together.

| Group | Reading | Fitted curve | Refits with a turn |
|---|---|---|---:|
| Men | [Red cell distribution width (%)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/106) | No turn | 0 of 5 |
| Women | [Red cell distribution width (%)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/106) | min at 12.0 | 5 of 5 |
| Women | [Systolic pressure (mmHg)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7) | min at 122.2 | 5 of 5 |

Red cell distribution width measures variation in red blood cell size. The men’s fitted curve flattens at low readings. The women’s bends upwards again. Each refit left out one fifth of the development records. We counted how often the bend returned.

The table holds other inputs fixed. It cannot establish an ideal blood pressure or a treatment target. The model restricts the shape at the extremes, where there are few observations.

[See each fitted curve and the limits of the method](curves.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#bends/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#bends/women)

[Next → Test the equations on people held out of training](performance.md)
