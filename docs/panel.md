# Find how few readings keep 95% of the gain over chance

The full men’s equation needs 35 readings. How much would we lose if we asked for just 14?

During development, the full equation got **65.67%** of the comparisons right. Guessing would get 50%. That gives us **15.67 percentage points** to work with.

We decided to keep at least 95% of that gain. For men, that meant getting **64.89%** of the comparisons right.

### Where we crossed the line

We tried different combinations at each size. We compared them on the same people, [estimating missing readings](missing.md) where necessary.

| | Full equation | Target | Just short | First to reach it |
|---|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#panel/men) | 65.67% | 64.89% | 13 readings · 64.82% | **14 readings · 64.93%** |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#panel/women) | 64.38% | 63.67% | 16 readings · 63.22% | **17 readings · 63.76%** |

**We chose 14 readings for men and 17 for women.** These were the smallest sets we found. We didn’t try every possible combination.

The choice of 95% matters. Here’s how many readings we’d need to keep more or less of the gain.

| | 90% | 95% | 99% | Full equation |
|---|---:|---:|---:|---:|
| Men | 8 | 14 | 26 | 35 |
| Women | 12 | 17 | 20 | 36 |

These results helped us choose the equations. [Step 20](performance.md) shows how much of the gain we kept when we tested them on other people.

<details>
<summary>How we searched for combinations</summary>

At each size we kept up to ten promising sets and tried swapping readings in and out. We could drop a reading even if it had been part of the best smaller set.

We fitted each leading combination on four groups and scored it on the fifth. All five groups took a turn. They also helped us screen the individual biomarkers and decide how strongly to discourage large weights and sharp bends. That can make these results optimistic.

Once we chose the number of readings, we repeated the search at that size using everyone in the development sample to select the final inputs.

[Every size and selected combination](full-results.md) · [Search method](fitting.md#find-a-small-set-of-readings)

</details>

A test can predict well on its own and add little to a combination. The percentages below come from testing each biomarker alone, on the people who had it measured.

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#panel/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#panel/women)

## Finalists left out of the shorter equations

- [Grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/53/men) (men) — Used alone, it got 60.2% right across 3,089 pairs.
- [Combined handgrip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/7074/men) (men) — Used alone, it got 66.9% right across 923 pairs.
- [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/7/men) (men) — Used alone, it got 54.1% right across 44,725 pairs.
- [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/87/men) (men) — Used alone, it got 56.9% right across 29,237 pairs.
- [C-reactive protein (CRP / hs-CRP)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/1125/men) (men) — Used alone, it got 58.1% right across 27,153 pairs.
- [FEV₁ (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/81/women) (women) — Used alone, it got 61.9% right across 18,664 pairs.
- [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#test/82) (both sexes) — Used alone, it got 58.8% right across 18,838 pairs in men and 60.4% right across 18,575 pairs in women.

[Next → Check for U-shaped curves and plateaus](risk-curves.md)
