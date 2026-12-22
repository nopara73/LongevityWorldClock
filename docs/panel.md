# Find how few readings keep 95% of the gain over chance

A formula built from every useful test would be expensive to use. We tried smaller sets of readings and measured how much predictive ability we could keep.

The men’s full panel ranked 63.93% of comparable pairs correctly during development. A coin flip would get 50%. We chose to keep at least 95% of the **improvement over chance**.

**50% + 0.95 × (63.93% − 50%) = 63.24%**

With 5 readings the search reached 63.06%. That fell just short. With 6 it reached 63.28%. The selected panel clears the target by only 0.04 percentage points. A different sample could move the cutoff.

| Group | Full C | Chosen C | Inputs for 90% | 95% | 99% |
|---|---:|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#panel/men) | 0.6393 | 0.6328 | 5 | **6** | 14 |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#panel/women) | 0.6306 | 0.6243 | 12 | **13** | 23 |

At each size we kept up to ten promising combinations and tried swaps. We refitted the leading combination and scored it on people left out of fitting. Five groups took turns as that check. A larger budget could replace earlier choices.

These are the smallest budgets we **found** that reached each target. An exhaustive search might find smaller ones. The table describes the search across groups. We chose the final inputs by repeating the search at the selected budget on all development records.

[Every budget and selected combination](full-results.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#panel/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#panel/women)

## Finalists left out of the shorter equations

- [Best grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/53) (both sexes) — It passed the mortality screen with C = 0.605 in men and 0.564 in women.
- [Cystatin C](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/117) (both sexes) — Its individual C-index was 0.593 in men and 0.600 in women.
- [Waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/31/men) (men) — The women’s equation uses this ratio. The men’s equation requires neither height nor waist.
- [High-sensitivity cardiac troponin T](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/570) (both sexes) — Its C-index was 0.585 in men and 0.611 in women. Neither short equation needs this test.
- [Fasting plasma glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/85) (both sexes) — The women’s equation uses serum glucose from the routine chemistry panel, which did not require fasting.
- [HbA1c](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/87) (both sexes) — It passed individually (C = 0.563 in men and 0.566 in women) but did not make either short equation.
- [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/98/women) (women) — Women’s readings passed the mortality test (C = 0.553). Men’s readings had already failed the age-trend check.

[Next → Check for U-shaped curves and plateaus](risk-curves.md)
