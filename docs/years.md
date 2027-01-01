# Convert the mortality score to years

Take a score near the middle of the men’s reference sample, **0.104375**. How many years does it represent?

### Compare him with men at each age

We used 32,968 men and 35,730 women examined in US health surveys. We use their ages to complete their profiles. A personal score never takes age as an input. For each age from 18 through 79, we count the fraction of the reference group with a lower score.

| Reference age | Fraction below his score | Years contributed |
| --- | ---: | ---: |
| 25 | 67.2% | 0.672 |
| 40 | 61.3% | 0.613 |
| 55 | 45.0% | 0.450 |
| 70 | 30.0% | 0.300 |
| 79 | 12.5% | 0.125 |

![What fraction at each age scored below the example?](assets/step-21.svg)

If his score is higher than everyone’s at one age, that age contributes a full year. If it is lower than everyone’s, it contributes nothing. Adding all 62 fractions gives **29.684 years**.

### Continue past the oldest reference age

The public data group many older ages together. Starting at 80, we project the distributions observed in the seventies using the trend in median scores from 55 to 79. This adds 0.785 years for this score. The farther the projection extends, the less certain it becomes.

**18 + 29.684 + 0.785 = 48.5 years.**

### What happens with a partial record?

We convert each possible score to years first. We report the average and the middle 90% of those ages. [Restoring hidden panels](../studies/scoring/uncertainty.md) changed estimates by 9.6 years in men and 11.5 in women on average, ignoring the sign.

These are reference years. They do not estimate years left to live. The reference includes test participants and the conversion has no independent validation. [All annual estimates](reference.md) · [Limits of interpretation](interpretation.md)

[Try the calculator](https://nopara73.github.io/LongevityWorldClock/) · [Men’s equation](men.md) · [Women’s equation](women.md)
