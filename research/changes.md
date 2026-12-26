# Screening changes from screening-v2026-12-26.2 to screening-v2026-12-26.3

[Earlier comparisons](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-26.2/research/changes.md) · [Compare the releases](https://github.com/nopara73/LongevityWorldClock/compare/screening-v2026-12-26.2...screening-v2026-12-26.3)

## Sleep and volition

A choice can improve a reading even when part of it is involuntary. We excluded seven measurements at [Step 6](../docs/behavior.md). Six had reached the survival analysis.

[Sleep duration](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/71), [Wake after sleep onset](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/73), [Sleep Regularity Index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/75), [Night-to-night sleep duration variability](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/6480), [Night-to-night sleep onset variability](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/6481), [Sleep midpoint variability](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/7066).

The seventh, [Sleep fraction of available monitoring time](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/7285), had already fallen out at Step 8. Its exclusion moved earlier.

| Step | screening-v2026-12-26.2 | screening-v2026-12-26.3 |
|---|---:|---:|
| 1 · Inventory all the ways a human being can be measured | 4,272 | 4,272 |
| 2 · Decide what qualifies as a biomarker | 2,356 | 2,356 |
| 3 · Eliminate measurements that require chronological age | 2,278 | 2,278 |
| 4 · Eliminate measurements of personal history | 2,244 | 2,244 |
| 5 · Eliminate measurements of progression | 2,207 | 2,207 |
| 6 · Eliminate measurements of volition | 1,929 | 1,922 |
| 7 · Eliminate practically immutable measurements | 1,618 | 1,611 |
| 8 · Eliminate inaccessible measurements | 459 | 453 |
| 9 · Require a recommended use | 347 | 341 |
| 10 · Require a dedicated systematic review or meta-analysis | 253 | 247 |
| 11 · Men | 168 | 162 |
| 11 · Women | 166 | 160 |
| 11 · Either sex | 168 | 162 |
| 12 · Men | 99 | 98 |
| 12 · Women | 98 | 99 |
| 12 · Either sex | 109 | 109 |
| 13 · Men | 92 | 91 |
| 13 · Women | 93 | 94 |
| 13 · Either sex | 105 | 105 |

These columns compare releases. The inventory counts names. Steps 2–10 count distinct measurements. In Steps 11–13 a measurement can qualify in just one sex.

The 322 remaining tests by sex use the same records, monthly fits and permutations. We repeated the multiple-testing correction in each sex. In women, [Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/1454) and [Triglyceride–glucose index × waist-to-height ratio (TyG-WHtR)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/7085) moved from *q* = 0.05067 to 0.04932. Both now pass. The simulation intervals span 0.05.

We froze the [two changed requests](../provenance/sleep-review-plan.json) and obtained two independent readings of each. Neither reading found a directional recommendation. We replayed both original answers for every unchanged request. The superseded [first](../provenance/superseded-step-13-sleep-primary.jsonl) and [repeat](../provenance/superseded-step-13-sleep-repeat.jsonl) responses remain available.

### Men · Step 12

**Added (0)**
None.

**Removed (1)**
[Sleep Regularity Index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/75)

### Women · Step 12

**Added (2)**
[Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/1454), [Triglyceride–glucose index × waist-to-height ratio (TyG-WHtR)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/7085)

**Removed (1)**
[Sleep Regularity Index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/75)

### Men · Step 13

**Added (0)**
None.

**Removed (1)**
[Sleep Regularity Index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/75)

### Women · Step 13

**Added (2)**
[Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/1454), [Triglyceride–glucose index × waist-to-height ratio (TyG-WHtR)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/7085)

**Removed (1)**
[Sleep Regularity Index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#metric/75)
