# Find how few readings keep 95% of the gain over chance

The men’s full panel ranked 64.08% of comparable pairs correctly during development. A coin flip would get 50%. We chose to keep at least 95% of the **improvement over chance**.

**50% + 0.95 × (64.08% − 50%) = 63.37%**

With 12 readings the search reached 63.35%. That fell just short. With 13 it reached 63.82%. Those few hundredths of a percentage point at the boundary are a reason to treat the exact panel size cautiously.

| Group | Full C | Chosen C | Inputs for 90% | 95% | 99% |
|---|---:|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#panel/men) | 0.6408 | 0.6382 | 6 | **13** | 15 |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#panel/women) | 0.6311 | 0.6252 | 12 | **14** | 23 |

At each size we kept up to ten promising combinations and tried swaps. We refitted the leading combination and scored it on people left out of fitting. Five groups took turns as that check. A larger budget could replace earlier choices.

These are the smallest budgets we **found** that reached each target. An exhaustive search might find smaller ones. The table describes the search across groups. We chose the final inputs by repeating the search at the selected budget on all development records.

[Every budget and selected combination](full-results.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#panel/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#panel/women)

[Next → Check for U-shaped curves and plateaus](risk-curves.md)
