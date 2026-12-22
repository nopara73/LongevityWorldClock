# What changed when we moved the filters?

In [v2026-12-22.6](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-22.6), we looked for a recommendation immediately after defining the measurement. That left 5,613 without a recorded match. We moved the practical checks ahead of recognition and made an explicit decision for every measurement that reached each one.

Read the table across. The previous edition ran these filters in a different order, so each column starts with the measurements that actually reached that test. Step 2 can turn one name into several tests. Below Step 8 the counts include a measurement if it passed for either sex.

| Step now | Before · in | Out | Left | Now · in | Out | Left |
|---|---:|---:|---:|---:|---:|---:|
| [1. Inventory](inventory.md) | — | — | 9,668 | — | — | **9,691** |
| [2. Definitions](filters.md) | 9,668 | — | 6,984 | 9,691 | — | **6,971** |
| [3. Age input](age-dependency.md) | 1,371 | 73 | 1,298 | 6,971 | 98 | **6,873** |
| [4. Behavior](behavior.md) | 1,298 | 154 | 1,144 | 6,873 | 155 | **6,718** |
| [5. Modifiability](modifiability.md) | 260 | 9 | 251 | 6,718 | 414 | **6,304** |
| [6. Access](access.md) | 1,144 | 769 | 375 | 6,304 | 5,833 | **471** |
| [7. Recognition](recognition.md) | 6,984 | 5,613 | 1,371 | 471 | 67 | **404** |
| [8. Reviews](reviews.md) | 375 | 115 | 260 | 404 | 124 | **280** |
| [9. Data](surveys.md) | 251 | 90 | 161 | 280 | 103 | **177** |
| [10. Age trend](trajectories.md) | 161 | 36 | 125 | 177 | 42 | **135** |
| [11. Direction](direction.md) | 125 | 62 | 63 | 135 | 68 | **67** |
| [12. Mortality](screen.md) | 63 | 7 | 56 | 67 | 9 | **58** |

The inventory grew by 23 names. [See the subsequent corrections to exposure and walking tests](behavior-review.md). One more [pulse entry](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#entry/703) now shares an identity with resting heart rate. We removed 13 procedure and quality-control fields from the list of human measurements.

Changing the order exposed gaps in our earlier work. We documented [26 additional recommendation matches](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#step-7/rechecked) and [29 more measurements](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#step-9/new) met the review rule. We reused earlier decisions where they still applied. We could not retrieve every source in full, so missed matches remain possible.

| Passed | Men · before → now | Women · before → now | Either · before → now |
|---|---:|---:|---:|
| 9. Data | 161 → 177 | 160 → 176 | 161 → 177 |
| 10. Age trend | 101 → 111 | 109 → 116 | 125 → 135 |
| 11. Direction | 52 → 56 | 61 → 64 | 63 → 67 |
| 12. Mortality | 44 → 46 | 54 → 56 | 56 → 58 |

## The 29 additional candidates we checked for data

Of these, 17 had suitable data, 10 had a sustained trend and 4 passed the direction test. 2 passed the mortality screen. Each link leads to the evidence for that measurement.

| Measurement | Men · first exclusion | Women · first exclusion |
|---|---|---|
| [Blood beta-hydroxybutyrate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/950) | 9 · No matched data | 9 · No matched data |
| [Days of menstrual bleeding](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/147) | 9 · No matched data | 9 · No matched data |
| [Estimated ovulation day](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/151) | 9 · No matched data | 9 · No matched data |
| [EUROFIT 10 × 5 m shuttle-run time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/6522) | 9 · No matched data | 9 · No matched data |
| [Exhaled carbon monoxide](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/1529) | 9 · No matched data | 9 · No matched data |
| [Fluoride, urine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/1530) | 9 · No matched data | 9 · No matched data |
| [Menstrual cycle length](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/146) | 9 · No matched data | 9 · No matched data |
| [Nicotine, urine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/2291) | 9 · No matched data | 9 · No matched data |
| [Free PSA as a percentage of total PSA](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/508) | 9 · No young reference | 9 · No development linkage |
| [Sodium, Urine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/1436) | 9 · No matched data | 9 · No matched data |
| [Tissue Transglutaminase Ab, IgA](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/1217) | 9 · No matched data | 9 · No matched data |
| [Weight-bearing lunge test ankle dorsiflexion](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/6863) | 9 · No matched data | 9 · No matched data |
| [Serum anion gap](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/779) | 10 · Flat or at resolution floor | 10 · Inconsistent or insufficient trend |
| [Total urinary arsenic](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/2097) | 10 · Inconsistent or insufficient trend | 10 · Inconsistent or insufficient trend |
| [Mean automated brachial diastolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/556) | 10 · Unresolved reversal | 10 · Unresolved reversal |
| [Urinary iodine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/1534) | 10 · Unresolved reversal | 10 · Unresolved reversal |
| [Urinary mercury](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/2231) | 10 · Unresolved reversal | 10 · Unresolved reversal |
| [Frontal P-wave axis](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/678) | 10 · Unresolved reversal | 10 · Unresolved reversal |
| [Urine pH](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/140) | 10 · Flat or at resolution floor | 10 · Flat or at resolution floor |
| [Serum cotinine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/1517) | 11 · Uncertain direction | 11 · Uncertain direction |
| [Total urinary cotinine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/2168) | 11 · Uncertain direction | 10 · Unresolved reversal |
| [HOMA1-β beta-cell function estimate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/6644) | 11 · Uncertain direction | 11 · Uncertain direction |
| [Urinary lead](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/1539) | 11 · Uncertain direction | 11 · Uncertain direction |
| [Resting PR interval (PQ)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/682) | 11 · Uncertain direction | 11 · Uncertain direction |
| [Urinary cadmium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/2475) | 11 · Uncertain direction | 10 · Unresolved reversal |
| [Blood mercury](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/2145) | 12 · C 0.416, adjusted p &lt;0.0001 | 10 · Unresolved reversal |
| [Mean automated brachial systolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/742) | 12 · C 0.488, adjusted p 0.6543 | 12 · C 0.528, adjusted p 0.2541 |
| [Blood cadmium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/2125) | Passed | Passed |
| [Blood lead](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/1512) | Passed | Passed |

Blood lead and cadmium passed in both sexes. Mercury ranked deaths in the unexpected direction in men. The estimate for [automated systolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/742) was inconclusive in both sexes. The more general [resting systolic average](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#test/7) still passes. It includes the same automated readings and many more observations. This comparison cannot tell us which cuff works better.

## Mortality finalists

**Men** · 46 passed, 2 gained and 0 lost. [See every test.](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#step-12/all?sex=men)

**Women** · 56 passed, 2 gained and 0 lost. [See every test.](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.10#step-12/all?sex=women)

Additional age data shifted the fitted bracket for QT intervals in both sexes and the second systolic reading in women. See the [age windows and their effects](criteria.md#sensitivity-of-the-new-profiles).

We repeated the adjustment for multiple testing over the revised set of tests in each sex. The same people had already contributed to earlier evaluations. These results remain exploratory.

[See every measurement](inventory.md) · [Inspect the mortality comparisons](screen.md) · [Earlier accessibility comparison](access-changes.md)
