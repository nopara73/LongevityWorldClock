# Which readings predicted earlier death?

Higher blood pressure is more common at older ages. Comparing a 30-year-old with a 70-year-old could make a test look useful just because it distinguishes their ages. We only gave it credit for distinguishing people of the same age, sex and survey wave.

Imagine two 55-year-old men from one survey. The first had higher systolic pressure and died after six years. If we know the second was alive at year six, the higher reading ranked this pair correctly. If we lost track of him in year four, we cannot tell.

Count a tie as half and weight the comparisons for the survey design. The fraction ranked correctly is the **C-index**. Chance gives 0.50. Age alone cannot win a comparison here.

| Requirement | Men | Women | Either | Out for both |
|---|---:|---:|---:|---:|
| [Predict the earlier death in the expected direction](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#r11) | [44](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#r11/kept?sex=men) | [54](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#r11/kept?sex=women) | [56](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#r11/kept) | [7](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#r11/lost) |

Look at the women’s results. Combined grip ranked more pairs correctly than systolic pressure, yet only pressure passed.

| Test | Men · C | Women · C |
|---|---:|---:|
| [Systolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#test/7) | 0.546 | 0.543 |
| [Combined grip](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#test/7074) | 0.676 | 0.587 |

In women we had 4,900 deaths for pressure and 155 for combined grip. The smaller pressure result was more precise. We required C above 0.50 in the expected direction and an adjusted p-value at most 0.05. Pressure passed (0.0001). Combined grip narrowly missed (0.0559).

Why does [best grip](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#test/53) survive? The sum of the best readings from both hands requires measurements on both sides. Costa Rica measured one hand. It could contribute to the best effort test, which had 537 deaths in women, but it couldn’t supply the missing hand. The protocols still differ. [Check the effect of excluding Costa Rica](cohorts.md#what-changed).

We applied Benjamini–Hochberg separately within each sex because testing many candidates gives more chances for a lucky result. A single direction can miss a U-shaped link. We checked that [separately](criteria.md#could-this-screen-miss-a-curved-association).

[Every result for men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#r11/all?sex=men) · [Every result for women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#r11/all?sex=women) · [All counts and intervals](eligibility.md)

A test can beat chance alone and add nothing once we already know another result. How many of the 56 finalists would we have to measure together?

[Next → Select sparse panels and tune each biomarker curve](model.md) · [Weights and uncertainty](criteria.md)
