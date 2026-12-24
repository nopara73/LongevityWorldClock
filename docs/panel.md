# Find how few readings keep 95% of the gain over chance

A formula built from every useful test would be hard to complete. We tried smaller sets of readings and measured how much predictive ability we could keep.

The men’s full panel ranked 65.671% of comparable pairs correctly during development. We estimated missing measurements to compare all panel sizes on the same people. A coin flip would get 50%. We chose to keep at least 95% of the **improvement over chance**.

**50% + 0.95 × (65.671% − 50%) ≈ 64.887%**

With 13 readings the search reached 64.819%. With 14 it reached 64.935%, just 0.047 percentage points above the target. A different sample could move the cutoff.

| Group | Full C | Chosen C | Inputs for 90% | 95% | 99% |
|---|---:|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#panel/men) | 0.6567 | 0.6493 | 8 | **14** | 26 |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#panel/women) | 0.6438 | 0.6376 | 12 | **17** | 20 |

At each size we kept up to ten promising combinations and tried swaps. We refitted the leading combination and scored it on people left out of fitting. Five groups took turns as that check. A larger budget could replace earlier choices.

These are the smallest budgets we **found** that reached each target. An exhaustive search might find smaller ones. All five groups helped screen the individual biomarkers and choose the overall penalties. The estimates in this table belong to model development. We repeated the search at the selected budget on all development records to choose the final inputs.

A strong predictor on its own may add little to the readings already selected. The individual C-indices below each use the people who had that particular test. The search judged whole combinations on the same people.

[Every budget and selected combination](full-results.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#panel/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#panel/women)

## Finalists left out of the shorter equations

- [Grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/53/men) (men) — C = 0.602 on 3,089 pairs.
- [Combined handgrip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7074/men) (men) — C = 0.669 on 923 pairs.
- [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/7/men) (men) — C = 0.541 on 44,725 pairs.
- [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/87/men) (men) — C = 0.569 on 29,237 pairs.
- [C-reactive protein (CRP / hs-CRP)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/1125/men) (men) — C = 0.581 on 27,153 pairs.
- [FEV₁ (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/81/women) (women) — C = 0.619 on 18,664 pairs.
- [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.1#test/82) (both sexes) — C = 0.588 on 18,838 pairs in men and 0.604 on 18,575 pairs in women.

[Next → Check for U-shaped curves and plateaus](risk-curves.md)
