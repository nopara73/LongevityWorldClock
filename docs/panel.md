# Find how few readings keep 95% of the gain over chance

If a panel ranks 70% of pairs correctly, it improves on chance by 20 percentage points. Keeping 95% of that gain means ranking at least **69%** correctly.

We searched for the smallest panel to clear that bar. We used five-fold cross-validation. Each fifth of the development sample took a turn as the test group while the other four supplied the fitted panels.

At each budget we compared panels on the same participants, estimating missing readings. The 90%, 95% and 99% columns give the first budget that reached each target.

| Sex | Full C | 90% | **95%** | 99% | Selected C | Gain kept |
|---|---:|---:|---:|---:|---:|---:|
| Men | 0.6449 | 9 | 10 | 18 | 0.6383 | 95.47% |
| Women | 0.6303 | 9 | 12 | 16 | 0.6253 | 96.18% |

For men, the full panel scored 0.6449, so the target was 0.50 + 0.95 × (0.6449 − 0.50) ≈ **0.6376**.

The search tried promising combinations and swaps. A smaller combination may exist. We also used the development records to screen individual biomarkers, so we checked the chosen panels again on people held out from the start.

[Every budget and input list](full-results.md) · [Selected readings](measurements.md)

### Finalists left out of the shorter equations

Grip strength passed every filter for both sexes. At the chosen budget, it appeared in 0 of five training panels for men and 0 of five for women. Peak expiratory flow made both final equations.

The following biomarkers appeared in at least one training panel at that budget but missed the final cut. The counts show how often they appeared.

**Men** · [FEV₁ (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/81/men) (2/5), [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/100/men) (1/5), [Mean corpuscular hemoglobin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/104/men) (1/5)

**Women** · [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/100/women) (3/5), [Mean corpuscular hemoglobin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/104/women) (3/5), [Urate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/864/women) (2/5), [Folate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#test/132/women) (1/5)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#panel/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.8#panel/women)

[Next → Check for U-shaped curves and plateaus](risk-curves.md)
