# Group biomarkers that carry similar information

If we added ten copies of the same blood test, the test shouldn’t become ten times as important.

To spot less obvious copies, we compared readings after allowing for age and differences between studies. Two measurements can look similar simply because both rise with age.

We grouped tests when every pair in the group had a correlation of at least 0.707 in either direction. That amounts to sharing about half their variation or more.

For example, a blood pressure of 120/80 mmHg gives us a systolic pressure of 120 and a pulse pressure of 120 − 80 = 40 mmHg. Both numbers use that same 120. Here’s how closely they tracked one another.

| Sex | Terms | Groups | Systolic vs pulse pressure | Group multiplier |
|---|---:|---:|---:|---:|
| Men | 72 | 53 | 0.728 | 0.761 |
| Women | 78 | 49 | 0.780 | 0.749 |

We used multiple factor analysis to reduce the influence of very similar readings. Four identical copies would each get a multiplier of ½. Their squared multipliers would add up to one, just like a single reading.

**We kept all the terms.** The grouping changes how much the model relies on each one. It doesn’t yet save you any measurements.

[How the multipliers work](fitting.md#use-multiple-factor-analysis-to-control-redundancy)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#groups/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#groups/women)

[Next → Fit a score that ranks mortality risk](ranking.md)
