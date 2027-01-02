# Optimize the clock for repeatability

If two contributions each change by one point, their sum can change by two points or stay exactly the same. The direction of each change matters. That’s why we ask all three questions together.

- How well each biomarker predicts mortality.
- How much information it shares with other biomarkers.
- How much it contributes to the instability of the entire clock.

### Set the mortality requirement

We first weighted each contribution by its own repeatability. In development that score ranked 65.0940% of men’s and 65.0151% of women’s comparable pairs correctly. We required the new weights to do at least as well on the same pairs.

### Keep the sum steady

We scored two visits for 404 men and 470 women. We divided the root mean square change by the standard deviation of scores across both visits. Simply halving every weight would halve both numbers and gain nothing.

We searched for weights that minimized this ratio. A weight could reach zero, as [Step 15](finalists.md) shows. It couldn’t reverse a curve. The resulting development C-indices were **0.650980** and **0.650159**.

![Score movement on held-out repeat visits · SD](assets/step-20.svg)

For a man with a grip of 30 kgf, we multiply the curve score by its calibration, overlap discount and stability weight, then divide by the sum of all discounts.

**15.1877 × 0.032789 × 0.3818 × 0.5350 ÷ 28.8764 = 0.003522.**

[Exact objective and constraints](fitting.md#repeatability) · [Paired tests and timing](full-results.md#repeat-visits)

[Next → Estimate uncertainty from missing readings](risk-curves.md)
