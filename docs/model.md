# Compare ways to combine the mortality curves

We have a curve for every biomarker in the clock. Each tells us which readings went with shorter survival. How much work is left for the clock to do?

### Try the simplest possible clock

Look up each reading on its curve. Divide the score by the months of follow-up and multiply by 365.25 to express it in days per year. Then take the average. Every biomarker gets one vote.

That last operation is simple. The numbers we average already account for how the relationship bends, how uncertain it is and where a capacity test stops giving extra credit. A straight average of the original measurements would mix litres, kilograms and blood concentrations.

### Does learning the weights help?

A blood test and a grip test can give the same score difference and still have very different predictive value. We tried learning how much each difference matters, then reducing the influence of measurements that tell us similar things.

The **C-index** is the fraction of comparable pairs ranked correctly, giving ties half credit. Chance scores 0.50. The simple average reached **0.6336 in men and 0.6319 in women**.

![How often did the score rank the pair correctly?](assets/step-16.svg)

Combining the curves with the final weights changed that by **-0.07 percentage points in men and +0.01 in women**. We keep all the bends and plateaus we checked against recommendations in Step 14.

### How the alternatives compared

The first two columns use the internal test. The last two use later US surveys. Within each column every approach faced the same comparisons. Each approach used the same final curves.

| Approach | Men | Women | Men, later | Women, later |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.6336 | 0.6319 | 0.7294 | 0.6772 |
| Average of observed scores only | 0.6269 | 0.6255 | 0.7283 | 0.6554 |
| Root mean square | 0.6237 | 0.6233 | 0.7202 | 0.6483 |
| Overlap discount alone | 0.6340 | 0.6332 | 0.7317 | 0.6897 |
| Calibration alone | 0.6364 | 0.6346 | 0.7275 | 0.6929 |
| Calibration and overlap discount | 0.6355 | 0.6343 | 0.7289 | 0.7005 |
| Individual repeatability weights | 0.6365 | 0.6337 | 0.7275 | 0.6989 |
| Repeatability in years | 0.6331 | 0.6322 | 0.7245 | 0.6887 |
| **Distributed influence** | 0.6329 | 0.6320 | 0.7257 | 0.6863 |

The simple average includes estimated contributions. Dropping missing readings instead gives the second row. We’ve seen these test results while deciding how to combine the curves. The comparison is exploratory and cannot isolate how much any single upstream decision contributed. [Methods and paired comparisons](full-results.md) · [Who was tested](performance.md)

### How many measurements does that take?

A urine sample gives us two readings, albumin and creatinine. Albumin enters the score both on its own and in the albumin-to-creatinine ratio. We measure it once.

| Panel | Curves considered | Curves compared | Input readings |
| --- | ---: | ---: | ---: |
| Men | 48 | 36 | 36 |
| Women | 51 | 43 | 42 |

Each method uses the same final curves and [input readings](measurements.md). The simple average therefore benefits from the same selection as the final clock. In development, 61 men and 0 women had all the direct readings. To compare people, we need a way to handle the blanks.

[Next → Estimate the contributions of missing readings](missing.md)
