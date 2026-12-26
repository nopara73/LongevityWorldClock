# Find how few readings keep 95% of the gain over chance

If a panel ranks 70% of pairs correctly, it improves on chance by 20 percentage points. Keeping 95% of that gain means ranking at least **69%** correctly.

We searched for the smallest panel to clear that bar. We used five-fold cross-validation. Each fifth of the development sample took a turn as the test group while the other four supplied the fitted panels.

At each budget we compared panels on the same participants, estimating missing readings. The 90%, 95% and 99% columns give the first budget that reached each target.

| Sex | Full C | 90% | **95%** | 99% | Selected C | Gain kept |
|---|---:|---:|---:|---:|---:|---:|
| Men | 0.6721 | 11 | 20 | 37 | 0.6645 | 95.60% |
| Women | 0.6616 | 18 | 26 | 36 | 0.6543 | 95.48% |

For men, the full panel scored 0.6721, so the target was 0.50 + 0.95 × (0.6721 − 0.50) ≈ **0.6635**.

The search tried promising combinations and swaps. A smaller combination may exist. We also used the development records to screen individual biomarkers, so we checked the chosen panels again on people held out from the start.

[Every budget and input list](full-results.md) · [Selected readings](measurements.md)

### Finalists left out of the shorter equations

Triceps skinfold illustrates how a result can depend on the sample. Together with arm circumference, it lets us estimate arm muscle circumference. Four of the five training panels for men used both the skinfold and the muscle estimate. The search on all the training records kept arm circumference alone.

Hand grip predicted mortality in both sexes. Neither shorter equation needed it to reach the target. The same happened with the triglyceride–glucose index multiplied by waist-to-height ratio. A test can be informative on its own and still miss the cut when it competes with combinations of other tests.

The following biomarkers made at least one of the five training panels at the chosen budget. The counts show how often.

**Men** · [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/6628/men) (4/5), [Triceps skinfold thickness](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/474/men) (4/5), [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/1064/men) (2/5), [Creatinine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/109/men) (1/5)

**Women** · [Absolute Lymphocyte Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/972/women) (2/5), [Creatinine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/109/women) (2/5), [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/87/women) (2/5), [Onodera prognostic nutritional index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/7152/women) (2/5), [Serum iron](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/127/women) (2/5), [A Body Shape Index (ABSI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/6638/women) (1/5), [Absolute Neutrophil Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/974/women) (1/5), [Conicity index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/6639/women) (1/5), [Corrected QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/545/women) (1/5), [Fat-free mass index (FFMI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/36/women) (1/5), [Geriatric Nutritional Risk Index (GNRI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/7482/women) (1/5), [Homocysteine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/960/women) (1/5), [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/7234/women) (1/5), [QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/691/women) (1/5), [Total protein](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/124/women) (1/5), [Waist circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/20/women) (1/5), [Waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/31/women) (1/5), [Weight-adjusted waist index (WWI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#test/7052/women) (1/5)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#panel/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.4#panel/women)

[Next → Check for U-shaped curves and plateaus](risk-curves.md)
