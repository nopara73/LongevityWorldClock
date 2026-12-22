# How well did the equations predict earlier death?

Someone using the calculator supplies every reading. We could reproduce that situation for **2,931 men and 0 women** in the internal test group. For everyone else the research model had to estimate at least one reading.

| Group | Internal holdout | People | Deaths | Pairs | C (95% interval) |
|---|---|---:|---:|---:|---:|
| Men | Estimates allowed | 11,565 | 3,206 | 61,065 | 0.650  (0.625, 0.674) |
| Men | Every input measured | 2,931 | 867 | 15,824 | 0.691  (0.647, 0.733) |
| Women | Estimates allowed | 13,467 | 2,612 | 59,380 | 0.607  (0.586, 0.628) |
| Women | Every input measured | 0 | 0 | 0 | Unknown |

We can’t subtract these rows to measure the cost of missing data. The rows include different people from different surveys. For a fair comparison with the full panel, both equations had to rank the same pairs. That required estimates.

The shorter panels kept **96.8% (87.4%–106.6%)** of the full panel’s improvement over chance in men and **94.0% (86.2%–102.1%)** in women when we estimated missing inputs. Both intervals cross 95%. The development target was a way to choose a panel. Neither test result establishes that we achieved it.

**What can we check directly in women?** 1,951 women had every input except ESR. The measured part of the equation scored 0.633. Adding an estimate of ESR changed C by -0.0014 (-0.0047 to +0.0019) on the same 12,029 pairs. We still need a test with real ESR alongside the other readings. [Where the study is most exposed to missing data](cohorts.md#what-changed).

| Look closer | Men | Women |
|---|---|---|
| Full panel and straight lines on the same pairs | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#results/men) | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#results/women) |
| All readings measured, including shorter alternatives | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#direct/men) | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#direct/women) |
| Remove early deaths or change assumptions | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#robust/men) | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#robust/women) |
| Compare the previous edition | [Changes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#changes/men) | [Changes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.5#changes/women) |

The later surveys had **no complete records** for either equation. Both tests are exploratory because we had seen earlier results before revising the study. On the internal test, allowing curves to bend gave no clear advantage over straight lines on the same inputs.

We now have a score that can put people in order. Its units are arbitrary. Where do the years in a biological age come from?

[Next → Convert scores to years using age-informed reference distributions](years.md) · [Technical appendix](reproduce.md)
