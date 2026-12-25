# Fit a score that ranks mortality risk

> This page describes the [v2026-12-25.5 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-25.5). For the current screening through Step 13, see the [survival study](../research/README.md).

We want the person who dies first to have the higher score.

Each biomarker contributes points. We learn how many by trying to get the order right for as many [pairs of people the same age](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/screen.md) as possible.

### Where the points come from

Take systolic blood pressure. Going from 90 to 100 mmHg might mean something quite different from going from 150 to 160. So we let the points follow a curve.

We fit all the curves together. That lets us ask how much blood pressure adds once we already know the other readings.

Here’s how the [woman in the calculator](women.md#how-the-curves-add-up) gets her score.

| Reading | Points |
|---|---:|
| Systolic blood pressure of 118 mmHg | −0.0019 |
| Resting pulse of 68 beats per minute | −0.0860 |
| Waist of 78 cm | −0.0311 |
| Other 17 terms combined | −0.2700 |
| **Total** | **−0.3890** |

**These points only tell us the order.** A score below zero puts her at lower predicted risk than a woman who scores zero. We’ll [convert the total to years](years.md) at the end.

<details>
<summary>How we learned the curves</summary>

Suppose the equation puts two people in the wrong order. A small adjustment brings their scores closer together. The C-index gives us no credit until they tie or switch places.

To learn from those small improvements, we used a penalty that gets smaller as the score of the person who died first rises relative to the other score.

| Score of the person who died first | Credit in the C-index | Penalty during fitting |
|---|---:|---:|
| One point lower | 0 | 1.313 |
| Equal | ½ | 0.693 |
| One point higher | 1 | 0.313 |

For a score difference of d, the penalty is ln(1 + exp(−d)). We minimized the weighted average across pairs while discouraging large contributions, sharp bends and reliance on uncertain estimates. We used the C-index to judge the resulting rankings.

Where possible, we used five points along the range of training values to shape each curve. Beyond the outer points, a more extreme reading can raise the score or leave it flat.

[How we fitted the curves](fitting.md#estimate-a-separate-mortality-curve-per-term)

</details>

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#fit/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#fit/women)

[Next → Find how few readings keep 95% of the gain over chance](panel.md)
