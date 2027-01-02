# Convert the mortality score to years

Take a score near the middle of the men’s reference sample, **0.104461**. How many years does it represent?

### Compare him with men at each age

We used 32,968 men and 35,730 women examined in US health surveys. We use their ages to complete their profiles. A personal score never takes age as an input. For each age from 18 through 79, we count the fraction of the reference group with a lower score.

| Reference age | Fraction below his score | Years contributed |
| --- | ---: | ---: |
| 25 | 70.4% | 0.704 |
| 40 | 63.7% | 0.637 |
| 55 | 43.7% | 0.437 |
| 70 | 26.8% | 0.268 |
| 79 | 11.2% | 0.112 |

![What fraction at each age scored below the example?](assets/step-24.svg)

If his score is higher than everyone’s at one age, that age contributes a full year. If it is lower than everyone’s, it contributes nothing. Adding all 62 fractions gives **29.752 years**.

### Continue past the oldest reference age

The public data group many older ages together. Starting at 80, we project the distributions observed in the seventies using the trend in median scores from 55 to 79. This adds 0.632 years for this score. The farther the projection extends, the less certain it becomes.

**18 + 29.752 + 0.632 = 48.4 years.**

### What happens with a partial record?

We convert each possible score to years first. We report the average and the middle 90% of those ages. [Restoring hidden panels](../studies/scoring/uncertainty.md) changed estimates by 9.9 years in men and 11.8 in women on average, ignoring the sign.

These are reference years. They do not estimate years left to live. The reference includes test participants and the conversion has no independent validation. [All annual estimates](reference.md) · [Limits of interpretation](interpretation.md)

[Try the calculator](https://nopara73.github.io/LongevityWorldClock/) · [Men’s equation](men.md) · [Women’s equation](women.md)
