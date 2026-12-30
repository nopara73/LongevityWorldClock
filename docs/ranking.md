# Discount information the curves share

Imagine copying the grip result into a second column. A simple average would give grip twice the influence. We learned nothing from the copy.

### Give identical information one vote

Start each curve with one vote. Two identical curves that share no information with the rest should get half a vote each. Three copies should get a third each.

For men, the correlation between the scores for maximum grip and combined grip was **0.938** after accounting for age and study wave. Squaring it gives **0.879**. Either sign of correlation can indicate shared information.

We include estimated scores when calculating overlap. That can make two tests look more alike if one helped us estimate the other.

### Count the overlap with every curve

For each curve we add up its squared correlations with all the curves, including itself. Its correlation with itself is one. Divide one by that sum to get the share it keeps.

![How much influence does each grip curve keep?](assets/step-18.svg)

Maximum grip keeps **0.277** of a vote and combined grip keeps **0.288**. The discount includes their overlap with all the other scores. The discount limits double counting. Some dependence can remain.

### Take the weighted average

The men’s shares add up to 26.452. For the 30 kgf result alone the contribution is

**15.1877 × 0.032817 × 0.2766 ÷ 26.4520 = 0.005212.**

Add the contributions. Higher totals predict earlier death. We keep the same shares when readings are missing.

The discount changed the internal C-index by -0.13 percentage points in men and +0.20 in women. Both [95% intervals](full-results.md) include zero.

[Next → Find how few readings keep 95% of the gain over chance](panel.md)
