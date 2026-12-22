# Test the equations on people held out of training

Someone using the calculator supplies every reading. We could reproduce that situation for **3,474 men and 0 women** in the internal test group. For everyone else the research model had to estimate at least one reading.

| Group | Internal holdout | People | Deaths | Pairs | C (95% interval) |
|---|---|---:|---:|---:|---:|
| Men | Estimates allowed | 11,556 | 3,203 | 61,045 | 0.641  (0.616, 0.666) |
| Men | Every input measured | 3,474 | 903 | 16,062 | 0.677  (0.626, 0.723) |
| Women | Estimates allowed | 13,454 | 2,609 | 59,349 | 0.607  (0.586, 0.626) |
| Women | Every input measured | 0 | 0 | 0 | Unknown |

We can’t subtract these rows to measure the cost of missing data. The rows include different people from different surveys. For a fair comparison with the full panel, both equations had to rank the same pairs. That required estimates.

The shorter panels kept **92.0% (82.9%–101.5%)** of the full panel’s improvement over chance in men and **94.5% (87.9%–101.9%)** in women when we estimated missing inputs. Both intervals cross 95%. The development target was a way to choose a panel. Neither test result establishes that we achieved it.

**What we could measure directly in women.** 3,020 women provided every reading except sedimentation rate (ESR). The measured terms alone gave C = 0.635. Adding an estimate of ESR changed C by -0.0020 (-0.0066 to +0.0026) on the same 12,375 pairs. Those predictions could borrow information from other tests. We still need a study that measures all 13 readings together.

| Look closer | Men | Women |
|---|---|---|
| Full panel and straight lines on the same pairs | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#results/men) | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#results/women) |
| All readings measured, including shorter alternatives | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#direct/men) | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#direct/women) |
| Remove early deaths or change assumptions | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#robust/men) | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#robust/women) |
| Compare with the earlier US-only study | [Changes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#changes/men) | [Changes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#changes/women) |

We refitted the same inputs with straight lines. We tried raw values and then let the straight lines use the same transformations as the curves. In both comparisons the interval for the difference included zero for each sex.

The later surveys had **no complete records** for either equation. We had seen earlier results from both test samples when we revised the study. The [paired comparisons with the earlier release](screen-history.md#the-equations-on-the-same-people) therefore remain exploratory.

[Next → Convert the mortality score to years](years.md) · [Technical appendix](reproduce.md)
