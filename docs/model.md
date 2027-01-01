# Compare ways to combine the mortality curves

We have a curve for every biomarker that survived [Step 14](repeatability.md). Each tells us which readings went with shorter survival. How much work is left for the clock to do?

### Try the simplest possible clock

Look up each reading on its curve. Divide the score by the months of follow-up and multiply by 365.25 to express it in days per year. Then take the average. Every biomarker gets one vote.

That last operation is simple. The numbers we average already account for how the relationship bends, how uncertain it is and where a capacity test stops giving extra credit. A straight average of the original measurements would mix litres, kilograms and blood concentrations.

### Does learning the weights help?

A blood test and a grip test can give the same score difference and still have very different predictive value. We tried learning how much each difference matters, then reducing the influence of measurements that tell us similar things.

The **C-index** is the fraction of comparable pairs ranked correctly, giving ties half credit. Chance scores 0.50. The simple average reached **0.6410 in men and 0.6277 in women**.

![How often did the score rank the pair correctly?](assets/step-15.svg)

Learning the weights and discounting overlap changed that by **+0.40 percentage points in men and +0.44 in women**. We keep all the bends and plateaus we checked against recommendations in Step 13.

### How the alternatives compared

The first two columns use the internal test. The last two use later US surveys. Within each column every approach faced the same comparisons. Each approach used the same eligible curves.

| Approach | Men | Women | Men, later | Women, later |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.6410 | 0.6277 | 0.7343 | 0.6696 |
| Average of observed scores only | 0.6324 | 0.6240 | 0.7383 | 0.6524 |
| Root mean square | 0.6331 | 0.6188 | 0.7256 | 0.6438 |
| Overlap discount alone | 0.6438 | 0.6298 | 0.7380 | 0.6792 |
| Calibration alone | 0.6429 | 0.6322 | 0.7310 | 0.6862 |
| **Calibration and overlap discount** | 0.6451 | 0.6322 | 0.7348 | 0.6933 |

The simple average includes estimated contributions. Dropping missing readings instead gives the second row. We’ve seen these test results while deciding how to combine the curves. The comparison is exploratory and cannot isolate how much any single upstream decision contributed. [Methods and paired comparisons](full-results.md) · [Who was tested](performance.md)

### How many measurements does that take?

A man’s best grip is 50 kgf in one hand and 40 kgf in the other. Two tests give us a maximum of **50 kgf** and a combined grip of **90 kgf**. The maximum also enters the sum. A third test would add nothing to that calculation.

| Panel | Biomarker curves | Distinct readings | Complete development records |
| --- | ---: | ---: | ---: |
| Men | 45 | 43 | 0 |
| Women | 47 | 45 | 0 |

[See every reading](measurements.md). Nobody in development had a complete record. Even a simple average needs a way to handle the blanks.

[Next → Estimate the contributions of missing readings](missing.md)
