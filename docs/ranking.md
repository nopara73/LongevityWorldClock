# Fit a score that ranks mortality risk

We need to learn how much each reading contributes to the score. Our only clue about the right order for two men aged 55 comes from their follow-up. If the first died while the second was still alive, we want the first man’s total to be higher.

Moving the first man’s score from just below the second man’s to just above it changes the credit for that pair from zero to one. While the order stays the same the C-index gives no hint which adjustment helped. To learn from smaller changes we used a penalty that falls smoothly as the first man’s score rises relative to the second’s.

| First man’s score minus second man’s | Credit in C | Fitting penalty |
|---:|---:|---:|
| −1 | 0 | 1.313 |
| 0 | ½ | 0.693 |
| +1 | 1 | 0.313 |

We calculated this penalty as ln(1 + exp(−difference)) and minimized its weighted average across pairs. We also penalized large contributions, sharp bends and reliance on uncertain estimates. We judged the resulting rankings by the actual C-index.

We learned a curve for each test. A change in systolic pressure from 90 to 100 mmHg can have a different effect from a change from 150 to 160. Where we had enough distinct values, we used five points in the training distribution to shape each curve. Beyond the outer points, the fitted contribution can rise or level off as a reading becomes more extreme.

[How the coefficients and penalties were fitted](fitting.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.2#fit/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.2#fit/women)

[Next → Find how few readings keep 95% of the gain over chance](panel.md)
