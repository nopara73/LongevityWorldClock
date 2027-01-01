# Discount information the curves share

Imagine copying the grip result into a second column. A simple average would give grip twice the influence. We learned nothing from the copy.

### Give identical information one vote

Start each curve with one vote. Two identical curves that share no information with the rest should get half a vote each. Three copies should get a third each.

For men, the correlation between the scores for maximum grip and combined grip was **0.950** after accounting for age and study wave. Squaring it gives **0.902**. Either sign of correlation can indicate shared information.

We used people who had both tests for 2,057 of 2,071 comparisons across the two panels. For the remaining 14, all involving grip, we estimated the overlap through [other measurements](../studies/reconstruction/overlap.md).

### Count the overlap with every curve

For each curve we add up its squared correlations with all the curves, including itself. Its correlation with itself is one. Divide one by that sum to get the share it keeps.

![How much influence does each grip curve keep?](assets/step-18.svg)

Maximum grip keeps **0.382** of a vote and combined grip keeps **0.383**. The discount includes their overlap with all the other scores. The discount limits double counting. Some dependence can remain.

### Take the weighted average

The men’s shares add up to 26.971. For the 30 kgf result alone the contribution is

**15.1877 × 0.032789 × 0.3822 ÷ 26.9709 = 0.007058.**

Add the contributions. Higher totals predict earlier death. We keep the same shares when readings are missing.

The discount changed the internal C-index by +0.21 percentage points in men and less than 0.01 in women. [Paired 95% intervals](full-results.md)

[Next → Estimate uncertainty from missing readings](risk-curves.md)
