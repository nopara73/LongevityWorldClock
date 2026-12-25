# Require predictive value for mortality

Given two people, can this biomarker help predict who dies first?

A biomarker could do that simply by telling us who’s older. So we control for age.

But why not control for smoking as well?

Because we want our biomarkers to capture the effects of smoking.

Don’t we want them to capture the effects of aging as well?

We control for how old you are chronologically. If that also controls for how old you are biologically, we might as well wrap up this entire research project.

### Comparing pairs

We paired people of the same age and sex examined in the same round of the same study.

We only compare people when we know who died first. We don’t need to know when both died. Knowing that the other person was still alive when the first one died is enough.

### How often did we get it right?

Take two men of the same age. We found that the man with the weaker grip was more likely to die first.

We tested that prediction on men we hadn’t used to discover the pattern. Across 3,089 pairs, we got it right **60.2%** of the time. A coin toss would average **50%**.

That percentage is the **C-index**. A correct prediction earns one point, a tie earns half a point and a wrong prediction earns nothing.

Sometimes the risk is higher at both ends of the scale. To allow for that, we fitted a curve to each biomarker. It could rise, fall, level off or change direction once.

| Biomarker | Men | Women |
|---|---|---|
| Strongest grip | [60.2%](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/53/men) · Passed | [55.8%](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/53/women) · Excluded |
| Sleep Regularity Index | [65.1%](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/75/men) · Excluded | [68.6%](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/75/women) · Excluded |
| Systolic blood pressure | [54.1%](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/7/men) · Passed | [56.2%](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/7/women) · Passed |

### Why we kept blood pressure and dropped sleep regularity

In men, sleep regularity scored **65.1%**. Systolic blood pressure scored just **54.1%**.

We had 44,725 pairs for blood pressure and only 770 for sleep regularity. And one person can appear in many pairs. Those 770 sleep comparisons came down to just 192 deaths.

We required two things.

1. **How often were we right?** We had to beat 50% on people we hadn’t used to fit the curve.
2. **How strong was the evidence?** We checked whether the people who died first had higher risk scores on average. We allowed for the extra chances to get lucky when fitting different curves and testing so many biomarkers.

Sleep regularity beat chance in both sexes, but the evidence was too weak to pass the second test. Blood pressure passed both.

Different people took the two tests. To find out which predicts better, we’d have to compare them on the same pairs.

<details>
<summary>How we tested the predictions</summary>

We matched age in whole years, used all available follow-up and excluded pairs with equal follow-up times. We weighted pairs to account for how the studies sampled people.

We split the development sample into five groups. We learned the curve from four groups and tested it on the fifth. Each group took a turn where we had enough pairs. We reserved two other samples for testing the finished clock.

The C-index gives a narrow win and a wide win the same credit. The second test also uses the size of the gap between risk scores. We tested the average gap across all comparable development pairs, allowing for repeated appearances by the same people, the survey design and the choice of curve.

For sleep regularity in men, the 95% confidence interval for the C-index was 52.9% to 75.6%. That interval takes the fitted predictions as given. The evidence for an average gap was weak once we allowed for the choice of curve (p = 0.347).

We counted 168 distinct tests in men and 166 in women. The tape estimate of body fat and the waist-to-height ratio share a test because one is a change of scale for the other within each sex.

We applied the Benjamini–Hochberg correction separately in each sex. We required an adjusted p-value of 0.05 or less to limit false discoveries to 5% on average among the findings. For sleep regularity in men, the adjusted p-value was 0.584.

[Statistical methods and assumptions](criteria.md#allowing-for-direction-and-shape) · [All estimates and confidence intervals](eligibility.md)

</details>

### What survived

In 31 of 334 tests we lacked enough data for the second check. We set those results aside as inconclusive.

Of the 169 biomarkers, **[94](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#step-12/kept) passed** in at least one sex and [75](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#step-12/lost) fell out. We kept [79](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#step-12/kept?sex=men) for men and [76](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#step-12/kept?sex=women) for women.

[Men’s curves](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#step-12/all?sex=men) · [Women’s curves](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#step-12/all?sex=women)

## Painful losses

- [Fast walking speed](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/6860) (both sexes) — We had just 22 pairs of men and 15 pairs of women.
- [Five fast chair rises](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/911) (both sexes) — We got 55.6% right in men and 58.5% in women. Neither result gave us much confidence.
- [Resting heart rate variability (RMSSD)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/6462) (both sexes) — We could test the prediction on only 22 pairs of men. In women we couldn’t learn the curve in one group and test it in another.
- [LDL cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/93) (both sexes) — We got 46.2% right in men and 50.5% in women, close to the 50% we’d expect by chance.
- [Total testosterone](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/138) (both sexes) — Predictions were barely above chance in men (52.5%) and women (53.4%).
- [Combined grip strength](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/7074/women) (women) — Adding up the best effort from each hand worked in men. In women the evidence was too weak.
- [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/98) (both sexes) — We got 53.1% right in men and 55.0% in women. Neither result passed the second test.
- [Mini-Mental State Examination](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.3#test/884) (both sexes) — This test of memory and thinking scored 77.0% in men on just 63 pairs. In women the adjusted p-value was 0.0527, just above our cutoff of 0.05.

[Next → Require consistency with established medical knowledge](direction.md)
