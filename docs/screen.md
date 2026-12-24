# Require mortality prediction among peers

Given two people, can we predict which one will die first using this biomarker alone?

A biomarker could do that simply by telling us who’s older. So we control for age.

But why not control for smoking as well?

Because we want our biomarkers to capture the effects of smoking.

Don’t we want them to capture the effects of aging as well? Isn’t that the whole point of a biological aging clock?

We control for how old you are chronologically. If that also controls for how old you are biologically, we might as well wrap up this entire research project.

### Counting correct predictions

Two men take a grip test at 55. Suppose the man with the weaker grip dies four years later. If the other man is still alive after five years, a prediction that the weaker man would die first earns one point. If we lost track of the other man after two years, we can’t tell who died first. We leave that pair out.

We compared people of the same sex and age in completed years within each study wave. We used all their follow-up. We left out pairs with tied follow-up times. For the rest, a correct prediction scores one, equal scores earn half a point and a wrong prediction scores zero. The weighted average is the **C-index**. Guessing gives 0.50.

### Learning the shape of the relationship

For grip strength, the strongest men might fare best and the weakest worst. For body mass index, both extremes could be bad. We fitted a smooth curve that could flatten out or change direction once. It could rise slowly on one side of a dip and steeply on the other.

To test each prediction on people the curve hadn’t seen, we divided the development sample into five groups. We learned the shape and smoothness from four groups and scored pairs in the fifth. Each group took a turn where we had enough comparisons. The clock’s two test samples stayed out of this exercise.

In men, weaker [grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/53/men) predicted earlier death. Across **3,089 pairs** the weighted score was **60.2%**. Only 598 men accounted for the first deaths in all those pairs. A man who died before ten peers contributed ten comparisons.

### Deciding what to keep

The [Sleep Regularity Index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/75/men) scored 65.1% in men. Those 770 comparisons rested on just 192 first deaths. A high C-index alone tells us little about how easily such a result could arise by chance.

The C-index tells us how often we got the order right. It gives as much credit for a tiny difference in scores as for a large one. Its 95% confidence interval takes the fitted scores as given.

A flexible curve can pick up patterns even in random noise. So we also tested whether the person who died first had a higher score **on average**. We used all comparable development pairs and accounted for repeated appearances by the same people, the survey design and the freedom to choose the curve. The more ways a curve can fit noise, the stronger the evidence we demand.

For men’s sleep regularity the C-index interval ran from 0.529 to 0.756. Even though the whole interval sits above 0.50, the evidence for a consistent score difference was weak once we allowed for the choice of curve (p = 0.347).

We counted 173 distinct signals in men and 171 in women. Within each sex, the tape estimate of body fat is a change of scale for waist divided by height, so the two shared a test. With that many chances to get lucky, we applied the Benjamini–Hochberg correction separately in each sex.

We required a C-index above 0.50 and an adjusted p-value (**q**) at or below 0.05. This aims to limit false discoveries to 5% on average among the findings, subject to the [assumptions of the test](criteria.md#allowing-for-direction-and-shape).

| Reading | Men · pairs | C | q | Women · pairs | C | q |
|---|---:|---:|---:|---:|---:|---:|
| [Strongest grip](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/53) | 3,089 | 0.602 | 0.004 | 3,454 | 0.558 | 0.656 |
| [Sleep Regularity Index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/75) | 770 | 0.651 | 0.584 | 577 | 0.686 | 0.145 |
| [Systolic blood pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7) | 44,725 | 0.541 | <0.001 | 41,088 | 0.562 | <0.001 |

Sleep regularity fell out in both sexes. Systolic pressure passed in men with only 54.1% correct across 44,725 pairs. Each test used the people who took it. To decide which of two tests worked better we would need to compare them on the same pairs.

For 34 of the 344 sex-specific tests we couldn’t obtain a valid p-value. Some had too few deaths to test the fit on a separate group. We set them aside for lack of evidence.

| At this step | Men | Women | Either sex | Dropped from either-sex total |
|---|---:|---:|---:|---:|
| [Mortality](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-10) | [82](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-10/kept?sex=men) | [79](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-10/kept?sex=women) | [97](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-10/kept) | [77](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-10/lost) |

[Men’s curves](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-10/all?sex=men) · [Women’s curves](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-10/all?sex=women) · [Estimates, uncertainty and missing evidence](eligibility.md)

## Painful losses

- [Fast walking speed](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6860) (both sexes) — C was 0.455 in men and 0.667 in women. Only 15 comparable pairs were available in women.
- [Five fast chair rises](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/911) (both sexes) — The adjusted p-value was 1.0000 in men and 0.8353 in women. Neither cleared 0.05.
- [Resting heart rate variability (RMSSD)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6462) (both sexes) — Only 22 pairs in men could test the curve. In women we couldn’t fit and test it on separate groups.
- [LDL cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/93) (both sexes) — C was 0.462 in men and 0.505 in women, close to chance in both groups.
- [Total testosterone](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/138) (both sexes) — After correcting for shape and multiple tests, neither group showed a clear signal.
- [Percentage weight loss over six months](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7227) (both sexes) — We found weights six months apart, but no comparable pairs in the training data.
- [Combined grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7074/women) (women) — We couldn’t establish a signal for the sum of the two best efforts in women. It passed in men.
- [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/98) (both sexes) — C was 0.531 in men and 0.550 in women. Neither association was clear after correction.
- [Mini-Mental State Examination](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/884) (both sexes) — C reached 0.770 in men on just 63 pairs. In women the adjusted p-value was 0.0522.

[Next → Require consistency with established medical knowledge](direction.md)
