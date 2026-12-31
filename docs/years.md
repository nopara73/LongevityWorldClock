# Convert the mortality score to years

Take a score near the middle of the men’s reference sample, **0.116770**. How many years does it represent?

### Compare him with men at each age

We used 32,868 men and 35,580 women examined in US health surveys. For each age from 18 through 79, we count the fraction of the reference group with a lower score.

| Reference age | Fraction below his score | Years contributed |
| --- | ---: | ---: |
| 25 | 68.5% | 0.685 |
| 40 | 69.3% | 0.693 |
| 55 | 53.1% | 0.531 |
| 70 | 37.2% | 0.372 |
| 79 | 15.2% | 0.152 |

![What fraction at each age scored below the example?](assets/step-21.svg)

If his score is higher than everyone’s at one age, that age contributes a full year. If it is lower than everyone’s, it contributes nothing. Adding all 62 fractions gives **33.592 years**.

### Continue past the oldest reference age

The public data group many older ages together. Starting at 80, we project the distributions observed in the seventies using the trend in median scores from 55 to 79. This adds 1.076 years for this score. The farther the projection extends, the less certain it becomes.

**18 + 33.592 + 1.076 = 52.7 years.**

### Whose age enters the calculation?

Age helps us estimate missing readings for the reference population. Each survey participant represents 1,024 possible profiles. A visitor’s own score uses measurements alone. Two people of the same sex with the same readings receive the same result at any adult age.

These are reference years. They do not estimate years left to live. The reference includes test participants and the conversion has no independent validation. [All annual estimates](reference.md) · [Limits of interpretation](interpretation.md)

[Try the calculator](https://nopara73.github.io/LongevityWorldClock/) · [Men’s equation](men.md) · [Women’s equation](women.md)
