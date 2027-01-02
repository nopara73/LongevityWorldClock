# Compare ways to combine the mortality curves

We have a curve for every biomarker that survived [Step 14](direction.md). Each tells us which readings went with shorter survival. How much work is left for the clock to do?

### Try the simplest possible clock

Look up each reading on its curve. Divide the score by the months of follow-up and multiply by 365.25 to express it in days per year. Then take the average. Every biomarker gets one vote.

That last operation is simple. The numbers we average already account for how the relationship bends, how uncertain it is and where a capacity test stops giving extra credit. A straight average of the original measurements would mix litres, kilograms and blood concentrations.

### Does learning the weights help?

A blood test and a grip test can give the same score difference and still have very different predictive value. We tried learning how much each difference matters, then reducing the influence of measurements that tell us similar things.

The **C-index** is the fraction of comparable pairs ranked correctly, giving ties half credit. Chance scores 0.50. The simple average reached **0.6405 in men and 0.6288 in women**.

![How often did the score rank the pair correctly?](assets/step-16.svg)

Calibrating the curves, discounting overlap and optimizing repeatability changed that by **+0.07 percentage points in men and +0.35 in women**. We keep all the bends and plateaus we checked against recommendations in Step 14.

### How the alternatives compared

The first two columns use the internal test. The last two use later US surveys. Within each column every approach faced the same comparisons. Each approach used the same eligible curves.

| Approach | Men | Women | Men, later | Women, later |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.6405 | 0.6288 | 0.7331 | 0.6749 |
| Average of observed scores only | 0.6315 | 0.6246 | 0.7373 | 0.6580 |
| Root mean square | 0.6327 | 0.6197 | 0.7248 | 0.6473 |
| Overlap discount alone | 0.6429 | 0.6309 | 0.7366 | 0.6873 |
| Calibration alone | 0.6424 | 0.6328 | 0.7300 | 0.6910 |
| Calibration and overlap discount | 0.6442 | 0.6329 | 0.7332 | 0.6997 |
| Individual repeatability weights | 0.6443 | 0.6320 | 0.7311 | 0.6971 |
| Repeatability of mortality scores | 0.6438 | 0.6314 | 0.7260 | 0.6918 |
| **Repeatability in years** | 0.6412 | 0.6323 | 0.7221 | 0.6893 |

The simple average includes estimated contributions. Dropping missing readings instead gives the second row. We’ve seen these test results while deciding how to combine the curves. The comparison is exploratory and cannot isolate how much any single upstream decision contributed. [Methods and paired comparisons](full-results.md) · [Who was tested](performance.md)

### How many measurements does that take?

A urine sample gives us two readings, albumin and creatinine. Albumin enters the score both on its own and in the albumin-to-creatinine ratio. We measure it once.

| Panel | Eligible curves | Nonzero terms | Direct readings | All available inputs |
| --- | ---: | ---: | ---: | ---: |
| Men | 48 | 36 | 36 | 46 |
| Women | 51 | 43 | 42 | 49 |

The simple average uses every Step 14 curve. The final clocks give some of them zero weight. [See which readings contribute directly and which only help fill gaps](measurements.md). In development, 61 men and 0 women had all the direct readings. We need a way to handle the blanks for everyone else.

[Next → Estimate the contributions of missing readings](missing.md)
