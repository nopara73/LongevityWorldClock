# Group biomarkers that carry similar information

If we added ten copies of the same blood test, the test shouldn’t become ten times as important.

To spot less obvious copies, we compared readings after allowing for age and differences between studies. Two measurements can look similar simply because both rise with age.

We grouped tests when every pair in the group had a correlation of at least 0.707 in either direction. That amounts to sharing about half their variation or more. Here’s how closely hip circumference tracked a ratio that uses it.

| Sex | Terms | Groups | Hip vs waist-to-hip ratio | Hip multiplier |
|---|---:|---:|---:|---:|
| Men | 92 | 67 | 0.350 | 0.480 |
| Women | 92 | 62 | 0.176 | 0.360 |

We used multiple factor analysis to reduce the influence of very similar readings. Four identical copies would each get a multiplier of ½. Their squared multipliers would add up to one, just like a single reading.

**We kept all the terms.** The grouping changes how much the model relies on each one. It doesn’t yet save you any measurements.

[How the multipliers work](fitting.md#use-multiple-factor-analysis-to-control-redundancy)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#groups/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-26.1#groups/women)

[Next → Fit a score that ranks mortality risk](ranking.md)
