# What changed when we moved the filters?

In [v2026-12-22.6](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-22.6), we looked for a recommendation immediately after defining the measurement. That left 5,613 without a recorded match. We moved the practical checks ahead of recognition and made an explicit decision for every measurement that reached each one.

Read the table across. The previous edition ran these filters in a different order, so each column starts with the measurements that actually reached that test. Step 2 can turn one name into several tests. Below Step 8 the counts include a measurement if it passed for either sex.

| Step now | Before · in | Out | Left | Now · in | Out | Left |
|---|---:|---:|---:|---:|---:|---:|
| [1. Inventory](inventory.md) | — | — | 9,668 | — | — | **9,682** |
| [2. Definitions](filters.md) | 9,668 | — | 6,984 | 9,682 | — | **6,970** |
| [3. Age input](age-dependency.md) | 1,371 | 73 | 1,298 | 6,970 | 98 | **6,872** |
| [4. Behavior](behavior.md) | 1,298 | 154 | 1,144 | 6,872 | 754 | **6,118** |
| [5. Modifiability](modifiability.md) | 260 | 9 | 251 | 6,118 | 414 | **5,704** |
| [6. Access](access.md) | 1,144 | 769 | 375 | 5,704 | 5,262 | **442** |
| [7. Recognition](recognition.md) | 6,984 | 5,613 | 1,371 | 442 | 57 | **385** |
| [8. Reviews](reviews.md) | 375 | 115 | 260 | 385 | 119 | **266** |
| [9. Data](surveys.md) | 251 | 90 | 161 | 266 | 98 | **168** |
| [10. Age trend](trajectories.md) | 161 | 36 | 125 | 168 | 40 | **128** |
| [11. Direction](direction.md) | 125 | 62 | 63 | 128 | 64 | **64** |
| [12. Mortality](screen.md) | 63 | 7 | 56 | 64 | 8 | **56** |

We added 14 names to the inventory for protocols and targets we had already considered. One more [pulse entry](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#entry/703) now shares an identity with resting heart rate. We removed 13 procedure and quality-control fields from the list of human measurements.

Changing the order exposed gaps in our earlier work. We documented [26 additional recommendation matches](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#step-7/rechecked) and [15 more measurements](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#step-9/new) met the review rule. We reused earlier decisions where they still applied. We could not retrieve every source in full, so missed matches remain possible.

| Passed | Men · before → now | Women · before → now | Either · before → now |
|---|---:|---:|---:|
| 9. Data | 161 → 168 | 160 → 167 | 161 → 168 |
| 10. Age trend | 101 → 104 | 109 → 112 | 125 → 128 |
| 11. Direction | 52 → 53 | 61 → 62 | 63 → 64 |
| 12. Mortality | 44 → 44 | 54 → 54 | 56 → 56 |

## The 15 additional candidates we checked for data

Of these, 7 had suitable data, 3 had a sustained trend and 1 passed the direction test. None passed the mortality screen. Each link leads to the evidence for that measurement.

| Measurement | Men · first exclusion | Women · first exclusion |
|---|---|---|
| [Blood beta-hydroxybutyrate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/950) | 9 · No matched data | 9 · No matched data |
| [Days of menstrual bleeding](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/147) | 9 · No matched data | 9 · No matched data |
| [Estimated ovulation day](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/151) | 9 · No matched data | 9 · No matched data |
| [EUROFIT 10 × 5 m shuttle-run time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/6522) | 9 · No matched data | 9 · No matched data |
| [Menstrual cycle length](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/146) | 9 · No matched data | 9 · No matched data |
| [Free PSA as a percentage of total PSA](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/508) | 9 · No young reference | 9 · No development linkage |
| [Tissue Transglutaminase Ab, IgA](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/1217) | 9 · No matched data | 9 · No matched data |
| [Weight-bearing lunge test ankle dorsiflexion](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/6863) | 9 · No matched data | 9 · No matched data |
| [Serum anion gap](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/779) | 10 · Flat or at resolution floor | 10 · Inconsistent or insufficient trend |
| [Mean automated brachial diastolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/556) | 10 · Unresolved reversal | 10 · Unresolved reversal |
| [Frontal P-wave axis](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/678) | 10 · Unresolved reversal | 10 · Unresolved reversal |
| [Urine pH](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/140) | 10 · Flat or at resolution floor | 10 · Flat or at resolution floor |
| [HOMA1-β beta-cell function estimate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/6644) | 11 · Uncertain direction | 11 · Uncertain direction |
| [Resting PR interval (PQ)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/682) | 11 · Uncertain direction | 11 · Uncertain direction |
| [Mean automated brachial systolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/742) | 12 · C 0.488, adjusted p 0.656 | 12 · C 0.528, adjusted p 0.254 |

Only [automated systolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/742) reached the mortality test. The more general [resting systolic average](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#test/7) still passes. It includes the same automated readings and many more observations. This comparison cannot tell us which cuff works better.

## Mortality finalists

**Men** · 44 passed, 0 gained and 0 lost. [See every test.](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#step-12/all?sex=men)

**Women** · 54 passed, 0 gained and 0 lost. [See every test.](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.8#step-12/all?sex=women)

Additional age data shifted the fitted bracket for QT intervals in both sexes and the second systolic reading in women. See the [age windows and their effects](criteria.md#sensitivity-of-the-new-profiles).

We repeated the adjustment for multiple testing over the revised set of tests in each sex. The same people had already contributed to earlier evaluations. These results remain exploratory.

[See every measurement](inventory.md) · [Inspect the mortality comparisons](screen.md) · [Earlier accessibility comparison](access-changes.md)
