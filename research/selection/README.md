# Biomarker curves before clock fitting

**[Explore all 70 finalists →](https://nopara73.github.io/LongevityWorldClock/curves/)** · [All decisions](decisions.md) · [Methods](methods.md) · [Source ranges](sources.md)

The proposed pool contains 56 biomarkers for men and 63 for women. The [published clocks](../../README.md) still use v2026-12-29.1. This analysis ends at Step 14.

On the [grip curves](https://nopara73.github.io/LongevityWorldClock/curves/#m53), a stronger effort stops changing the score at about 45.2 kgf for men and 34.4 kgf for women. The plateau continues beyond the strongest measured grip. The same principle applies to every capacity test, including timed tasks where faster is better.

On the [LDL curves](https://nopara73.github.io/LongevityWorldClock/curves/#m93), the score improves as LDL rises through part of the range where the recommendations call for a reduction. All three LDL calculations fail for both sexes. The [cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m1226) also fails in both sexes.

## What changed

Each arrow runs from v2026-12-29.1 to this review. Either sex counts a biomarker once when it passes in one or both groups.

| Step | Men | Women | Either sex |
|---|---|---|---|
| 13 · Recommendations | 91 → 74 | 100 → 83 | 111 → 94 |
| 14 · Repeatability | 72 → 56 | 79 → 63 | 86 → 70 |

Women's ferritin entered the pool. Three examples show why the size of a conflict matters when interpreting these results.

- [Fasting glucose](https://nopara73.github.io/LongevityWorldClock/curves/#m85) in women reaches its lowest score at 5.07 mmol/L. The proposed range ends at 4.88 mmol/L. Men's fasting glucose fell out at Step 12.
- [CRP](https://nopara73.github.io/LongevityWorldClock/curves/#m1125) in men reaches its lowest score near 0.72 mg/L. The source proposes below 0.6 mg/L. Women's CRP stays.
- [HbA1c](https://nopara73.github.io/LongevityWorldClock/curves/#m87) in men reaches its lowest score at 5.40%. The source's upper boundary is 5.3%. Women's HbA1c stays.

The rule counts any opposing interval. Small disagreements can therefore eliminate a biomarker. A narrow gap here does not show that a change of that size matters medically.

## Sources

We kept the [registered sources and access limits](../sources.md), expanded source 78 to [all 87 individual profiles](sources.md) and added the [British Heart Foundation’s cholesterol guide](https://www.bhf.org.uk/informationsupport/risk-factors/high-cholesterol/understanding-your-cholesterol-levels) as source 101. Source 13 remains retired, giving 100 active sources. We chose these additions after inspecting curves. Longevity Tools gives its own proposed ranges. They carry the same veto as a clinical guideline in this experiment.

All 442 existing Step 9 decisions stand. We added [every distinct calculation](sources.md#new-measurements) to the inventory and screened it from the beginning. None passed Step 10. The same 239 measurements reached the data search.

## From data to the pool

| Step | Men | Women | Either sex |
|---|---|---|---|
| 11 · Linked data | 161 | 159 | 161 |
| 12 · Mortality association | 101 | 106 | 116 |
| 13 · No opposing recommendation | 74 | 83 | 94 |
| 14 · Repeatable, including inputs | 56 | 63 | 70 |

Of 320 sex-specific entries, 296 have fitted scores. The [decision table](decisions.md) distinguishes missing follow-up or an unstable fit from a failed association test. Dashed sections extend beyond observed readings. Neither extrapolations nor score minima set treatment targets.

### Painful losses

Across 157 sex-specific passes of Step 13, 47 have a recommendation in agreement and 110 have no applicable direction. The [full list](decisions.md) links each loss to its curve, reason and source. A measurement can still supply a repeatable ingredient to a distinct calculation. For example, fasting glucose contributes to HOMA-IR even though its own curve is out.

At Step 14, 20 lacked comparable repeats, including [heart rate variability](https://nopara73.github.io/LongevityWorldClock/curves/#m13), [magnesium](https://nopara73.github.io/LongevityWorldClock/curves/#m133) and the [timed chair test](https://nopara73.github.io/LongevityWorldClock/curves/#m911). A previous [sodium](https://nopara73.github.io/LongevityWorldClock/curves/#m111) or [bicarbonate](https://nopara73.github.io/LongevityWorldClock/curves/#m114) reading predicted the next one worse than the population median. [Total calcium](https://nopara73.github.io/LongevityWorldClock/curves/#m115) improved prediction by 5.4%, but fell short after correction (q = 0.060). [Albumin-adjusted calcium](https://nopara73.github.io/LongevityWorldClock/curves/#m7235) failed both its own test and the calcium input check.

## Independent repeat

Two fresh readings used identical questions, settings and passages. The first determined selection. The repeat measures consistency.

| Group | Matching verdict | Matching pass or exclude |
|---|---|---|
| Men | 100/101 (99.0%) | 100/101 (99.0%) |
| Women | 105/106 (99.1%) | 105/106 (99.1%) |
| Both | 205/207 (99.0%) | 205/207 (99.0%) |

The two disagreements were [Body Adiposity Index](https://nopara73.github.io/LongevityWorldClock/curves/#m7088) in men and women. The first reading applied body-fat percentage targets to the estimate and excluded it. The second questioned whether the proxy was accurate enough to apply those limits. No readings were missing.
