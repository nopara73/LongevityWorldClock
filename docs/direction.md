# Require consistency with established medical knowledge

[Body weight](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/19) helped predict who died first. Does that mean the clock should give you a better score for losing weight?

You could lose fat. You could also lose muscle. The scale can’t tell the difference.

**We dropped body weight as a target.** We can still use it to calculate other biomarkers.

For each test we checked what [medical evidence](eligibility.md#medical-evidence) gave us reason to worry about. High readings? Low readings? Both? We only kept a test when the pattern of deaths made sense in light of that evidence.

### When both extremes matter

For [body mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/27) (BMI), we expected higher risk at both ends. That’s also what the curves suggested. The curves dipped near 26.0 kg/m² in [men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/27/men) and 23.9 kg/m² in [women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/27/women).

We checked each half of the curve separately.

| Among people with… | Who tended to die first? | Men | Women |
|---|---|---|---|
| Low BMI | The person with the lower BMI | Supported | Uncertain |
| High BMI | The person with the higher BMI | Supported | Supported |

**BMI passed in men only.** In women, we couldn’t tell whether the pattern at the low end was real. That doesn’t establish a difference between men and women. Neither curve tells us anyone’s ideal weight.

### When one side is enough

For [systolic blood pressure in women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/7/women), we had clear evidence that higher readings predicted earlier death. We could make sense of that finding on its own. We kept the measurement and marked the low end as uncertain.

For [blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/110), high readings concerned us because they can signal kidney problems. Only the low end showed a clear pattern in our data. We dropped it.

<details>
<summary>How much evidence did we need on each side?</summary>

We compared people on the same side of the dip, matching age, sex and study round as before. Here’s how often the ordering in the BMI table was right.

| BMI | Men · C-index and interval | Women · C-index and interval |
|---|---:|---:|
| Low | 56.6% (52.9%–60.3%) | 55.8% (49.8%–61.6%) |
| High | 56.6% (53.3%–59.9%) | 56.1% (53.3%–58.9%) |

We allowed for the different places we could split the curve. We required the whole interval to sit above 50%. Only the low end in women missed that mark.

Why tolerate an uncertain bend? In [a simulation](criteria.md#which-shapes-did-we-recover), we made risk fall and then stay flat. The fitted curve still turned upward in 24 of 40 trials.

To keep a measurement on the strength of one side alone, that side had to make medical sense by itself, reach at least the median and agree with the direction from one end of the curve to the other.

[Requiring evidence on both sides of every turn](sensitivity.md#uncertain-tails) would leave 38 of the 58 biomarkers.

[Decision rules](criteria.md#medical-interpretation) · [Medical evidence for each decision](eligibility.md#medical-evidence)

</details>

Of the 94 biomarkers that predicted mortality, **[58](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#step-13/kept) passed** in at least one sex and [36](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#step-13/lost) fell out. We kept [45](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#step-13/kept?sex=men) for men and [43](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#step-13/kept?sex=women) for women.

## Painful losses

- [Body weight](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/19) (both sexes) — Losing muscle and losing fat can look the same on a scale.
- [Fat-free mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/36) (both sexes) — People at both extremes tended to die earlier. We couldn’t justify giving someone a worse score for having more lean mass.
- [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/110) (both sexes) — High values can signal impaired kidney function. Only the association with low values was clear.
- [Rate-corrected QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/545) (both sexes) — Our predictions favored shorter intervals, even though an unusually short interval on an ECG can also be a warning sign.
- [Body mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/27/women) (women) — We found a clear pattern at high BMI only. We needed evidence at both ends.
- [Diastolic blood pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/8/women) (women) — The whole curve predicted mortality. When we checked low and high readings separately, neither result was clear.

[Next → Count the readings behind each biomarker](model.md)
