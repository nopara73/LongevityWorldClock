# Require consistency with established medical knowledge

Two people can lose the same amount of weight. One planned to lose it. The other lost their appetite during an illness. The scales can’t tell us which happened.

[Change in body mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7524) predicted mortality in men (C = 0.626) and women (C = 0.590). But the change alone tells us neither where someone started nor why their weight changed. We couldn’t justify a target for everyone and excluded it.

For each measurement, we used [published medical evidence](eligibility.md#medical-evidence) to specify what would be cause for concern. For some tests only a range made sense. For others we could defend a direction. We excluded measurements with no defensible interpretation.

### The same shape can lead to two decisions

Body mass index itself carried different information. Its curve dipped near 26.0 kg/m² in [men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/27/men) and 23.9 in [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/27/women). Both curves predicted mortality. To justify using a range, we also needed evidence on each side of the dip.

We compared people on the same side of the dip, still matching age and study wave. Below the dip, does the person with the lower body mass index tend to die first? Above it, does the person with the higher index tend to die first?

| Side of the dip | Men · C (interval) | Women · C (interval) |
|---|---:|---:|
| Lower | 0.566  (0.529, 0.603) | 0.558  (0.498, 0.616) |
| Higher | 0.566  (0.533, 0.599) | 0.561  (0.533, 0.589) |

The intervals allow for the different places we could have split the curve. Only the lower side in women includes 0.50. We kept body mass index for men alone. The difference in decisions doesn’t establish a sex difference, and neither dip identifies an ideal weight.

### When only one side is clear

A bend can be a fitting error. In [a simulation](criteria.md#which-shapes-did-we-recover) where risk fell and then stayed flat, the curve turned upward in 24 of 40 trials.

A single side can suffice when the medical evidence supports that direction on its own. We required it to cover at least as far as the median and agree with the ordering from one end of the curve to the other.

In [women’s systolic pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7/women), the evidence supported concern about high pressure. The small bend at low pressure was inconclusive. We kept the reading and flagged the uncertainty. For [blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/110), only the low side was clear. That would miss the concern about high values in kidney disease. We excluded it in both sexes.

We also checked how much the list depended on that judgment. [Requiring evidence on both sides of every turn](sensitivity.md#uncertain-tails) would leave 38 of the 58 biomarkers.

| At this step | Men | Women | Either sex | Dropped from either-sex total |
|---|---:|---:|---:|---:|
| [Medical evidence](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-11) | [45](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-11/kept?sex=men) | [43](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-11/kept?sex=women) | [58](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-11/kept) | [39](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-11/lost) |

[How we checked each side](criteria.md#medical-interpretation) · [All medical expectations and decisions](eligibility.md#medical-evidence)

## Painful losses

- [Body weight](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/19) (both sexes) — Height, muscle and fat contribute to weight. A general direction of improvement is hard to defend.
- [Change in body weight](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7522) (both sexes) — C was 0.617 in men and 0.588 in women. The difference in kilograms cannot separate intended loss from illness.
- [Fat-free mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/36) (both sexes) — Earlier death at both ends. We could justify concern about low lean mass but could not justify penalizing high values of this estimate.
- [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/110) (both sexes) — High values can signal impaired kidney function. Only the association with low values was clear.
- [Rate-corrected QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/545) (both sexes) — The data favored shorter intervals. A pathologically short interval is also a concern.
- [Body mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/27/women) (women) — The low end of the curve remained uncertain. We needed evidence for both ends.
- [Diastolic blood pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/8/women) (women) — The curve passed the overall test, but neither side of its dip gave clear evidence alone.

[Next → Count the readings behind each biomarker](model.md)
