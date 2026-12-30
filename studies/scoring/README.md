# Combining the mortality curves

Both equations use **independent calibration followed by a redundancy discount**. [Compare the 16 approaches](../../docs/model.md) · [Reproduce the scores](reproduce.md)

### Put the curves on a common scale

The [curves](../../research/selection/methods.md) cover different lengths of follow-up. We keep each curve intact and learn one multiplier from how well its score differences predict who dies first.

For each sex, start with the Step 14 finalists. Let $f_i$ be the score above the curve’s minimum over measured values, multiplied by 365.25 and divided by its follow-up in months. For each [comparable pair](../../docs/fitting.md#calibration), subtract the other person’s score from the score of the person who died first. Call this difference $D_i$.

For each curve, both people must have a measured result or an exact calculation from measured inputs. They can be missing any other tests. For example, knowing only the maximum grip across both hands qualifies someone for the maximum grip comparison. Combined grip requires the best effort from each hand.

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
| Men | 13,443 | 63.83% | 63.70% | −0.13 (−0.60 to +0.34) |
| Women | 15,006 | 62.67% | 62.87% | +0.20 (−0.17 to +0.56) |

We chose the discount to limit double counting. These holdouts informed earlier decisions. We estimated about half the finalist scores from other measurements. Those estimates enter the correlations and can make tests appear more alike. Only measured scores enter the calibration of each curve.

The [recorded weights](weights.json) belong to this panel. Multiply each annualized score by its final coefficient and sum once. Each coefficient already includes the calibration multiplier and the normalized discount.

### Score a partial record

If you skip a grip test, we still want to estimate the score you would have received had you taken it. We keep the same curves, calibration multipliers and redundancy discounts for everyone using that panel.

Let $O$ be the available measurements and $a_i$ the recorded final coefficient. Our estimate is the average full score across plausible completions of your record.

$$
\widehat S(O) = \mathbb E[S \mid O] = \sum_i a_i\,\mathbb E[f_i \mid O].
$$

Use the actual score wherever the reading is known or can be calculated exactly. For each missing term, use the other measurements to estimate a distribution of possible readings and average their scores. On a U-shaped curve, averaging the readings first could put you near the minimum even when the plausible readings on either side score poorly.

Learn these relationships separately by sex in the development sample. Keep chronological age and survival outcomes out of the estimate. With every input present, the calculation gives the ordinary full score.

### Uncertainty from missing measurements

How much could your score change if you took the missing tests? We use the spread of the same full scores we averaged above.

$$
u(O) = \sqrt{\operatorname{Var}(S \mid O)}.
$$

Draw the missing readings together. For example, a man with a strong grip on one side is also likely to have a high combined grip score. Varying those scores independently would miss part of the uncertainty in their sum.

We use this standard deviation directly, without an empirical correction. It reaches zero when every input is known. Uncertainty about how long someone will live remains.

We [hid roughly half the available measurement groups](uncertainty.md) in 16,620 men and 18,792 women. Larger estimates of uncertainty consistently flagged larger errors. The model’s central 95% range contained the hidden contribution **89.3% of the time in men and 92.1% in women**. Nobody had the entire panel measured, so we could check only the contributions we hid.
