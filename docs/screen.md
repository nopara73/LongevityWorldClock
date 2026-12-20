# Round 11 · Which measurements rank survival among peers?

Compare two participants from the **same sex, survey wave and completed year of baseline age**. The pair is informative if one dies before the other dies or is last known alive. If both follow-up times are equal or the shorter follow-up ends with censoring, skip that pair. Keep the full observed follow-up even if the person later passes a reversal age.

[See all 102 individual tests and the disposition of all 270 candidates](eligibility.md)

## What is estimated

For participant $i$ let $T_i$ be months from examination, $D_i$ indicate death and $r_i$ be the risk-oriented measurement. For a marker that usually declines with age, use its negative. For a marker that usually rises, use its original value. The [phase ledger](../results/phases.json) fixes the direction and baseline age window.

```math
\begin{aligned}
\mathcal{P}&=\{(i,j):D_i=1,\ T_i<T_j,\ \text{matched at entry}\}\\
C&=\frac{\sum_{\mathcal{P}}w_iw_j\bigl[1(r_i>r_j)+\tfrac12 1(r_i=r_j)\bigr]}
         {\sum_{\mathcal{P}}w_iw_j}.
\end{aligned}
```

A value of 0.60 means the score got 60% of the weighted comparable pairs right, counting a tie as half. The calculation is sensitive to censoring and the mix of ages and survey periods. It gives no absolute risk. Age matching reduces confounding by age, with residual variation within a year. It does not control for existing disease, socioeconomic factors or treatment.

The one-measurement screen uses the applicable examination, fasting, phase or specialized [subsample weight](../lwc/measure.py). The joint analysis uses examination weights. Each weight is divided by its survey mean among participants in the comparison. This defines a study-specific weighted pair distribution. Product weights approximate pair sampling, without joint inclusion probabilities. Do not read these values as national population estimates.

## Uncertainty and decisions

Each pair's weighted credit minus the weighted mean credit, divided by total pair weight, contributes to **both** people. Sum these influences by primary sampling unit within survey and stratum. Center unit totals within strata, multiplying squared deviations by $m/(m-1)$ for $m$ units. Include frame units with zero contributions where available. For a single unit use its squared total about zero. Degrees of freedom are limited by both the design and the number of units contributing earlier deaths. This is a first-order, design-aware approximation. The effective number of independent observations is much smaller than the number of pairs.

Calculate pointwise 95% intervals and two-sided tests against 0.50 on the logit scale using a Student reference. Use [Benjamini–Hochberg](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) separately for 50 tests in men and 52 in women. A test with no usable standard error receives $p=1$ for adjustment. A marker passes when adjusted $p\leq 0.05$ **and** $C>0.50$ in its specified direction. There is no 0.60 threshold and no post hoc sign flip. Correlated hypotheses, previous exploration and subjective screening limit formal error-control claims.

The [results](../results/screening.json) include 39 passes in men and 45 in women, with 35 in common. [Analysis code](../lwc/screen.py) · [Pair calculation](../lwc/rank.py)

## Could this screen miss a curved association?

Yes. In a separate [post-lock check](../lwc/supplement.py) we fitted one curve at a time on the development participants for **all 102** sex-specific tests. The same age windows, input weights and survey designs apply. We fixed the isolated-curve penalty at 0.01 and curvature multiplier at 1. We scored each curve and the directional rank in the internal holdout using the same measured participants. We adjusted tests of curved concordance and paired improvement as separate families within sex.

[Seven of the 18 exclusions](../results/supplement.json) subsequently ranked above chance after correction. None showed convincing adjusted **improvement over its directional rank**. New data, a reversed association, sampling noise and real curvature have different implications. This check cannot assign all seven discrepancies to curvature. The frozen panel remains unchanged.

[Next, estimate the joint equations](model.md)
