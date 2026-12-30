# Combining the mortality curves

The next clock will use **independent calibration followed by a redundancy discount**. The [published clock](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-29.1) remains unchanged.

### Put the curves on a common scale

The [curves](../../research/selection/methods.md) cover different lengths of follow-up. We keep each curve intact and learn one multiplier from how well its score differences predict who dies first.

For each sex, start with the Step 14 finalists. Let $f_i$ be the score above the curve’s minimum over measured values, multiplied by 365.25 and divided by its follow-up in months. For each [comparable pair](../../docs/ranking.md), subtract the other person’s score from the score of the person who died first. Call this difference $D_i$.

Fit $w_i \ge 0$ separately for each biomarker by minimizing the weighted mean of $\log(1+\exp(-w_i D_i))$ with no intercept. Use all usable follow-up and the study’s sampling and age-adjustment weights. Changing the units of a curve changes its multiplier inversely. The original follow-up period still influences the shape.

### Give overlapping scores less influence

Two identical scores that are uncorrelated with everything else get half a share each. Together they count as one. Less overlap produces a smaller discount.

$$
d_i = \frac{1}{\sum_j r_{ij}^2}, \qquad
S = \frac{\sum_i d_i w_i f_i}{\sum_i d_i}.
$$

Calculate $r_{ij}$ from the curve scores, including $r_{ii}=1$. Use sampling-weighted Pearson correlations after removing age and study-wave trends in development. Apply the resulting weights to the original scores. A person’s age never enters $S$. Higher scores predict earlier death.

### What the discount changed

| Internal holdout | People | Calibrated alone | With discount | Change in percentage points (95% CI) |
|---|---:|---:|---:|---:|
| Men | 13,443 | 64.00% | 63.91% | −0.09 (−0.56 to +0.38) |
| Women | 15,006 | 62.56% | 62.87% | +0.31 (−0.03 to +0.65) |

We chose the discount to limit double counting. The paired C-index comparisons leave room for a small gain or loss in either sex. These holdouts informed earlier decisions. We estimated about half the finalist scores from other measurements. Those estimates enter both the calibration and the correlations.

The [recorded weights](weights.json) belong to this panel. Multiply each annualized score by its final coefficient and sum once. Each coefficient already includes the calibration multiplier and the normalized discount.
