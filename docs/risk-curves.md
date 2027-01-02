# Estimate uncertainty from missing readings

Two people can both skip ten tests. If one skips ten tests that closely track their other results, we should know more about that person’s score.

### Fill the gaps many ways

We complete the same record up to 2,048 ways. Each possible version keeps the reported measurements and fills the blanks together. We score every complete version using the same curves.

The standard deviation of those totals is our estimate of uncertainty from missing readings. The more the totals spread out, the less sure we are of the full score.

| Fictional man | Estimated score | Missing-data SD |
| --- | ---: | ---: |
| Urine albumin alone | 0.12150 | 0.05746 |
| Complete profile | 0.05101 | 0.00000 |

The last zero means that we know the score exactly. We still don’t know when this person will die.

### Hide readings we actually have

We hid half the available groups of measurements at random. We then compared the estimated contributions of just the hidden readings with the contributions we could calculate from the actual results. Nobody in these later surveys had every reading, so this test can’t tell us how well we recover the entire score.

![How often did the model’s 95% range include the hidden contribution?](assets/step-22.svg)

The nominal 95% range covered **95.2% of 4,782 men and 93.8% of 5,161 women**. These percentages describe the hidden contributions in the later US surveys. An individual result can move considerably when more tests arrive.

[All masking experiments](../studies/scoring/uncertainty.md) · [How we kept the curves intact](curves.md)

[Next → Test the equations on people held out of training](performance.md)
