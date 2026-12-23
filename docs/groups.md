# Group biomarkers that carry similar information

Entering the same waist measurement four times can change a prediction without giving the model any new information.

To limit how much any one test can sway the prediction, we penalize large weights. In a simple example the penalty is the sum of the squared weights. One waist measurement with weight 1 incurs a penalty of 1. Four copies with weight ¼ each give exactly the same prediction for a penalty of only 4 × (¼)² = ¼.

[Waist circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-23.1#test/20) and [waist divided by height](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-23.1#test/31) aren’t identical copies. They’re close enough for a similar problem to arise.

For grouping we first removed each test’s usual age pattern and differences between surveys. We repeated the correlation estimates on these adjusted readings. We grouped tests only when every pair had a correlation of at least 0.707 in magnitude. That corresponds to half the variation in one reading being predictable from the other with a straight line.

| Group | Waist vs waist/height | Terms | Groups | Waist group multiplier |
|---|---:|---:|---:|---:|
| Men | 0.950 | 44 | 26 | 0.370 |
| Women | 0.966 | 42 | 27 | 0.461 |

We used **multiple factor analysis** to scale down groups with stronger shared patterns. For four identical copies, it multiplies each reading by ½. To reproduce the original prediction we now need four weights of ½. The penalty is back to 4 × (½)² = 1.

We kept every pattern and made it harder to fit a large effect to tiny differences within a group. The grouping changes how we learn the formula. A person still enters their original measurements, without supplying their age.

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-23.1#groups/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-23.1#groups/women)

[Next → Fit a score that ranks mortality risk](ranking.md)
