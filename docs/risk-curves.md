# Estimate uncertainty from missing readings

Two people can both skip ten tests. If one skips ten tests that closely track their other results, we should know more about that person’s score.

### Fill the gaps many ways

For each partial profile we draw 10,000 possible sets of missing readings. We draw related measurements together. We score each set using the same curves, including their U-shaped portions and plateaus.

The standard deviation of those totals is our estimate of uncertainty from missing readings. The more the totals spread out, the less sure we are of the full score.

| Fictional man | Estimated score | Missing-data SD |
| --- | ---: | ---: |
| Maximum grip alone | 0.12303 | 0.03480 |
| First 26 readings | 0.07118 | 0.01209 |
| Complete profile | 0.05724 | 0.00000 |

The last zero means that we know the score exactly. We still don’t know when this person will die.

### Hide readings we actually have

We hid half the available groups of measurements at random. We then compared the estimated contributions of just the hidden readings with the contributions we could calculate from the actual results. Nobody had every reading, so the test can’t tell us how well we recover the entire score.

![How often did the model’s 95% range include the hidden contribution?](assets/step-20.svg)

The nominal 95% range covered **89.3% of 16,620 men and 92.1% of 18,792 women**. Higher uncertainty consistently went with larger errors, but the ranges missed too often. We show the model’s spread directly and make no promise of 95% coverage.

[All masking experiments](../studies/scoring/uncertainty.md) · [How we kept the curves intact](curves.md)

[Next → Test the equations on people held out of training](performance.md)
