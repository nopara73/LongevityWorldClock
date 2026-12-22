# Require mortality prediction among peers

Higher blood pressure is more common at older ages. Comparing a 30-year-old with a 70-year-old could make a test look useful just because it distinguishes their ages. We only gave it credit for distinguishing people of the same age, sex and survey wave.

Imagine two 55-year-old men from one survey. The first had higher systolic pressure and died after six years. If we know the second was alive at year six, the higher reading ranked this pair correctly. If we lost track of him in year four, we cannot tell.

Only the age at measurement had to be in the window we chose. We kept every subsequent year of follow-up.

Count a tie as half and weight the comparisons for the survey design. The fraction ranked correctly is the **C-index**. Chance gives 0.50. Age alone cannot win a comparison here.

| Requirement | Men | Women | Either | Out for both |
|---|---:|---:|---:|---:|
| [Predict the earlier death in the expected direction](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-12) | [41](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-12/kept?sex=men) | [52](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-12/kept?sex=women) | [54](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-12/kept) | [9](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-12/lost) |

We required C above 0.50 in the expected direction. Testing many candidates creates more chances for a lucky result. We used the Benjamini–Hochberg adjustment separately in each sex and required an adjusted p-value of at most 0.05.

| Test | Men | Deaths | C | Women | Deaths | C |
|---|---:|---:|---:|---:|---:|---:|
| [Systolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7) | 23,845 | 6,096 | 0.546 | 26,453 | 4,900 | 0.543 |
| [Best grip](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/53) | 3,917 | 604 | 0.605 | 4,479 | 537 | 0.564 |
| [Combined grip](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7074) | 2,552 | 206 | 0.676 | 2,623 | 155 | 0.587 |
| [High-sensitivity troponin T](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/570) | 3,780 | 1,014 | 0.585 | 4,132 | 782 | 0.611 |
| [ApoB-to-ApoA-I ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2489) | 1,927 | 611 | 0.525 | 2,406 | 885 | 0.581 |

In women, combined grip had a higher C than systolic pressure. Pressure passed and combined grip fell short. We observed 4,900 deaths for pressure and 155 for combined grip. The pressure estimate was more precise. The adjusted p-values were 0.0001 for pressure and 0.0570 for combined grip.

Best grip passed in women. Costa Rica measured one hand. Those observations contributed to best grip, but couldn’t supply a two-hand sum. [Compare the result with and without the Costa Rican studies](cohorts.md#what-changed).

Each row uses whoever took that test. A head-to-head comparison requires the same people. Screening in one direction can also miss a U-shaped association. [Check the readings this rule rejected](criteria.md#could-this-screen-miss-a-curved-association).

[Every result for men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-12/all?sex=men) · [Every result for women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-12/all?sex=women) · [All counts and intervals](eligibility.md)

## Notable exclusions

- [Heart rate recovery at about 110 seconds](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6656) (both sexes) — In women, C reached 0.687 with only 21 deaths. The adjusted p-value was 0.0596.
- [Heart rate recovery at about 50 seconds](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/17) (both sexes) — C was 0.462 in men and 0.636 in women, based on 32 and 21 deaths respectively.
- [Visual reaction time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/165) (both sexes) — C was 0.573 in men and 0.503 in women. Neither passed after adjustment.
- [Time awake after falling asleep](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/73) (both sexes) — C was 0.562 in men and 0.569 in women. Both estimates were inconclusive.
- [Five fast chair rises](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/911/men) (men) — The result missed the cutoff in men (adjusted p = 0.0652). It passed in women.
- [ApoB-to-ApoA-I ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2489/men) (men) — C was 0.525 in men (adjusted p = 0.1043). The ratio passed in women.
- [Combined grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7074/women) (women) — The sum of both hand maxima fell short (adjusted p = 0.0570). The strongest single grip passed.
- [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/93/women) (women) — C was 0.502, close to chance. Men’s readings had already fallen out at the age-trend check.

[Next → Count the readings behind each biomarker](model.md) · [Weights and uncertainty](criteria.md)
