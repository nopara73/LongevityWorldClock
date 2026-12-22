# Find how few readings keep 95% of the gain over chance

The men’s full panel ranked 64.08% of comparable pairs correctly during development. A coin flip would get 50%. We chose to keep at least 95% of the **improvement over chance**.

**50% + 0.95 × (64.08% − 50%) = 63.37%**

With 12 readings the search reached 63.35%. That fell just short. With 13 it reached 63.82%. Those few hundredths of a percentage point at the boundary are a reason to treat the exact panel size cautiously.

| Group | Full C | Chosen C | Inputs for 90% | 95% | 99% |
|---|---:|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#panel/men) | 0.6408 | 0.6382 | 6 | **13** | 15 |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#panel/women) | 0.6311 | 0.6252 | 12 | **14** | 23 |

At each size we kept up to ten promising combinations and tried swaps. We refitted the leading combination and scored it on people left out of fitting. Five groups took turns as that check. A larger budget could replace earlier choices.

These are the smallest budgets we **found** that reached each target. An exhaustive search might find smaller ones. The table describes the search across groups. We chose the final inputs by repeating the search at the selected budget on all development records.

[Every budget and selected combination](full-results.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#panel/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#panel/women)

## Finalists left out of the shorter equations

- [Best grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#test/53) (both sexes) — It passed the mortality screen with C = 0.605 in men and 0.564 in women.
- [Cystatin C](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#test/117) (both sexes) — Its individual C-index was 0.593 in men and 0.600 in women.
- [Waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#test/31) (both sexes) — Both shorter equations use waist and thigh measurements. Neither asks for height.
- [Blood lead](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#test/1512) (both sexes) — It predicted mortality in both groups but neither shorter equation uses it.
- [Blood cadmium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#test/2125/men) (men) — It ranked deaths well on its own (C = 0.621). Only the women’s equation kept it.
- [Fasting glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#test/85/men) (men) — The men’s equation uses HbA1c. The women’s equation uses fasting glucose.
- [HbA1c](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#test/87/women) (women) — It passed individually (C = 0.566). Only the men’s equation kept it.
- [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#test/98/women) (women) — Women’s readings passed the mortality test (C = 0.553). Men’s readings had already failed the age-trend check.

[Next → Check for U-shaped curves and plateaus](risk-curves.md)
