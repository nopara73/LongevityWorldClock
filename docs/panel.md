# Find how few readings keep 95% of the gain over chance

If a panel ranks 70% of pairs correctly, it improves on chance by 20 percentage points. Keeping 95% of that gain means ranking at least **69%** correctly.

We searched for the smallest panel to clear that bar. We used five-fold cross-validation. Each fifth of the development sample took a turn as the test group while the other four supplied the fitted panels.

At each budget we compared panels on the same participants, estimating missing readings. The 90%, 95% and 99% columns give the first budget that reached each target.

| Sex | Full C | 90% | **95%** | 99% | Selected C | Gain kept |
|---|---:|---:|---:|---:|---:|---:|
| Men | 0.66829 | 10 | 16 | 31 | 0.65989 | 95.01% |
| Women | 0.65994 | 15 | 22 | 29 | 0.65371 | 96.11% |

For men, the full panel scored 0.66829, so the target was 0.50 + 0.95 × (0.66829 − 0.50) ≈ **0.65988**. We chose the first budget to reach the target before rounding.

The search tried promising combinations and swaps. A smaller combination may exist. We also used the development records to screen individual biomarkers, so we checked the chosen panels again on people held out from the start.

[Every budget and input list](full-results.md) · [Selected readings](measurements.md)

### How stable was the selection?

Grip strength passed every filter. At the chosen budgets, none of the five panels fitted for each sex included it. Both final equations also left it out.

The following biomarkers appeared in at least one training panel at that budget but missed the final cut. The counts show how often they appeared.

**Men** · [Total serum protein](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/124/men) (4/5)

**Women** · [Absolute lymphocyte count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/972/women) (2/5), [Onodera prognostic nutritional index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/7152/women) (2/5), [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/109/women) (2/5), [Serum iron](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/127/women) (2/5), [A Body Shape Index (ABSI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/6638/women) (1/5), [Conicity index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/6639/women) (1/5), [FEV₁/FVC ratio at baseline](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/83/women) (1/5), [Fat-free mass index from relative fat mass (RFM)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/36/women) (1/5), [Forced expiratory volume in one second (FEV₁, best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/81/women) (1/5), [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/82/women) (1/5), [Geriatric Nutritional Risk Index (Lorentz reference weight)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/7482/women) (1/5), [Geriatric Nutritional Risk Index with BMI 22 as reference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/7569/women) (1/5), [Total blood homocysteine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/960/women) (1/5), [Waist circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/20/women) (1/5), [Waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/31/women) (1/5), [Weight-adjusted waist index (WWI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#test/7052/women) (1/5)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#panel/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.9#panel/women)

[Next → Check for U-shaped curves and plateaus](risk-curves.md)
