# How well did the equations predict earlier death?

Someone using the calculator supplies every reading. We could reproduce that situation for **1,819 men and 925 women** in the internal test group. For everyone else the research model had to estimate at least one reading.

| Group | Internal holdout | People | Deaths | Pairs | C (95% interval) |
|---|---|---:|---:|---:|---:|
| Men | Estimates allowed | 7,736 | 1,898 | 29,111 | 0.682  (0.644, 0.718) |
| Men | Every input measured | 1,819 | 732 | 13,893 | 0.678  (0.616, 0.734) |
| Women | Estimates allowed | 8,340 | 1,546 | 26,393 | 0.642  (0.610, 0.672) |
| Women | Every input measured | 925 | 310 | 2,799 | 0.656  (0.572, 0.731) |

We can’t subtract these rows to measure the cost of missing data. The rows include different people from different surveys. For a fair comparison with the full panel, both equations had to rank the same pairs. That required estimates.

The shorter panels kept **91.9% (81.6%–102.4%)** of the full panel’s improvement over chance in men and **86.1% (74.3%–98.0%)** in women when we estimated missing inputs. Both intervals cross 95%. The women’s full panel beat the shorter one by 0.023 in C (95% interval 0.003 to 0.042). We can see a loss in accuracy without knowing if it exceeded the 5% allowance.

| Look closer | Men | Women |
|---|---|---|
| Full panel and straight lines on the same pairs | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#results/men) | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#results/women) |
| All readings measured, including shorter alternatives | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#direct/men) | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#direct/women) |
| Remove early deaths or change assumptions | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#robust/men) | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#robust/women) |
| Compare the previous edition | [Changes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#changes/men) | [Changes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#changes/women) |

The later surveys had **no complete records** for either equation. Both tests are exploratory because we had seen earlier results before revising the study. On the internal test, allowing curves to bend gave no clear advantage over straight lines on the same inputs.

We now have a score that can put people in order. Its units are arbitrary. Where do the years in a biological age come from?

[Next → Turning the score into years](years.md) · [Technical appendix](reproduce.md)
