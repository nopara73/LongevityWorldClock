# Find how few readings keep 95% of the gain over chance

If a panel ranks 70% of pairs correctly, it improves on chance by 20 percentage points. Keeping 95% of that gain means ranking at least **69%** correctly.

We searched for the smallest panel to clear that bar. We used five-fold cross-validation. Each fifth of the development sample took a turn as the test group while the other four supplied the fitted panels.

At each budget we compared panels on the same participants, estimating missing readings. The 90%, 95% and 99% columns give the first budget that reached each target.

| Sex | Full C | 90% | **95%** | 99% | Selected C | Gain kept |
|---|---:|---:|---:|---:|---:|---:|
| Men | 0.6724 | 12 | 22 | 38 | 0.6642 | 95.22% |
| Women | 0.6618 | 19 | 27 | 34 | 0.6544 | 95.37% |

For men, the full panel scored 0.6724, so the target was 0.50 + 0.95 × (0.6724 − 0.50) ≈ **0.6638**.

The search tried promising combinations and swaps. A smaller combination may exist. We also used the development records to screen individual biomarkers, so we checked the chosen panels again on people held out from the start.

[Every budget and input list](full-results.md) · [Selected readings](measurements.md)

### Finalists left out of the shorter equations

These biomarkers made at least one of the five training panels at the chosen budget. The counts show how often. Other combinations took their place when we repeated the search on all development records.

**Men** · [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/847/men) (3/5), [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/7/men) (3/5), [FEV₁ (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/81/men) (2/5), [Serum lactate dehydrogenase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/965/men) (2/5), [Chloride](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/113/men) (1/5), [Serum phosphorus](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/850/men) (1/5)

**Women** · [Thigh circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/29/women) (3/5), [Waist circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/20/women) (3/5), [Waist-to-thigh circumference ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/7048/women) (3/5), [Creatinine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/109/women) (2/5), [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/87/women) (2/5), [Serum iron](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/127/women) (2/5), [Absolute Neutrophil Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/974/women) (1/5), [Corrected QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/545/women) (1/5), [Homocysteine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/960/women) (1/5), [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/7234/women) (1/5), [QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/691/women) (1/5), [Total protein](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#test/124/women) (1/5)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#panel/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.2#panel/women)

[Next → Check for U-shaped curves and plateaus](risk-curves.md)
