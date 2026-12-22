# Test the equations on people held out of training

Someone using the calculator supplies every reading. We could reproduce that situation for **1,736 men and 0 women** in the internal test group. For everyone else the research model had to estimate at least one reading.

| Group | Internal holdout | People | Deaths | Pairs | C (95% interval) |
|---|---|---:|---:|---:|---:|
| Men | Estimates allowed | 11,565 | 3,206 | 61,065 | 0.655  (0.632, 0.678) |
| Men | Every input measured | 1,736 | 687 | 12,507 | 0.708  (0.657, 0.754) |
| Women | Estimates allowed | 13,468 | 2,612 | 59,381 | 0.610  (0.589, 0.630) |
| Women | Every input measured | 0 | 0 | 0 | Unknown |

We can’t subtract these rows to measure the cost of missing data. The rows include different people from different surveys. For a fair comparison with the full panel, both equations had to rank the same pairs. That required estimates.

The shorter panels kept **98.2% (91.7%–104.9%)** of the full panel’s improvement over chance in men and **95.1% (88.1%–102.1%)** in women when we estimated missing inputs. Both intervals cross 95%. The development target was a way to choose a panel. Neither test result establishes that we achieved it.

**What we could measure directly in women.** 893 women provided every reading except sedimentation rate and blood cadmium. The measured terms alone gave C = 0.630. Adding estimates for both missing tests changed C by +0.0158 (+0.0034 to +0.0282) on the same 2,614 pairs. Those predictions could borrow information from other tests. We still need a study that measures all 14 readings together.

| Look closer | Men | Women |
|---|---|---|
| Full panel and straight lines on the same pairs | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#results/men) | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#results/women) |
| All readings measured, including shorter alternatives | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#direct/men) | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#direct/women) |
| Remove early deaths or change assumptions | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#robust/men) | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#robust/women) |
| Compare with the earlier US-only study | [Changes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#changes/men) | [Changes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#changes/women) |

For women, curves beat straight lines fitted to raw measurements in the internal test. When we let both models use the same transformations, such as taking the logarithm of a concentration, neither sex showed a clear advantage for the curves.

The later surveys had **no complete records** for either equation. We had seen earlier results from both test samples when we revised the study. [Comparing the larger panels with the previous equations on the same pairs](behavior-review.md#the-equations-on-the-same-people) showed no clear improvement.

[Next → Convert the mortality score to years](years.md) · [Technical appendix](reproduce.md)
