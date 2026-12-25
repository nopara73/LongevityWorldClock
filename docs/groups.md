# Group biomarkers that carry similar information

If you entered your waist measurement four times, should it have more say in your score?

Something similar can happen when we use [waist circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/20) alongside [waist divided by height](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#test/31). People with a larger waist tend to have a larger ratio too.

We grouped measurements that told us much the same thing. **The more information they shared, the less weight we gave each one during training.**

| | Terms | Groups | Correlation between waist and waist-to-height ratio |
|---|---:|---:|---:|
| Men | 44 | 26 | 0.950 |
| Women | 42 | 27 | 0.966 |

A correlation of 1 would mean the two moved perfectly in step. Waist and the ratio came close in both sexes, so we grouped them together.

We kept both. The ratio still tells us something waist alone can’t. A 78 cm waist takes up a larger share of your height if you’re short.

<details>
<summary>How we stop four copies from getting extra weight</summary>

We discourage the equation from relying too heavily on any one test. To see the problem, imagine charging a penalty equal to the square of each weight.

- One copy with weight 1 costs 1.
- Four copies with weight ¼ each make the same prediction for a total cost of just ¼.

We used **multiple factor analysis** to scale the readings in each group. With four identical copies, it halves each reading. To make the same prediction, each copy now needs a weight of ½. The total penalty is back to 1.

Before grouping, we removed typical age patterns and differences between surveys. We estimated the correlations again and required every pair in a group to have a correlation of at least 0.707 in either direction. Age helps us form the groups. The calculator never asks for it.

[Grouping and weights](fitting.md#use-multiple-factor-analysis-to-control-redundancy)

</details>

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#groups/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.4#groups/women)

[Next → Fit a score that ranks mortality risk](ranking.md)
