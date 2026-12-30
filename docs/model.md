# Compare ways to combine the mortality curves

We have a curve for every biomarker that survived [Step 14](repeatability.md). Each tells us which readings went with shorter survival. How much work is left for the clock to do?

### Try the simplest possible clock

Look up each reading on its curve. Divide the score by the months of follow-up and multiply by 365.25 to express it in days per year. Then take the average. Every biomarker gets one vote.

That last operation is simple. The numbers we average already account for how the relationship bends, how uncertain it is and where a capacity test stops giving extra credit. A straight average of the original measurements would mix litres, kilograms and blood concentrations.

### Let a more flexible model start again

Give a second model exactly the same biomarkers. Let it fit all the curves together, changing their shapes to make better predictions. Test both approaches on the same people and the same pairs.

The **C-index** is the fraction of comparable pairs ranked correctly, with half credit for ties. Chance scores 0.50. The simple average reached **0.6385 in men and 0.6232 in women**.

![How often did the score rank the pair correctly?](assets/step-15.svg)

Refitting every curve together gained **1.11 percentage points in men and 1.56 in women**. The paired 95% intervals were 0.20 to 2.01 and 0.60 to 2.52 points respectively.

We decided to keep the curves. Much of the predictive information survives even the simplest combination, and changing a curve could reverse the very relationship we checked against recommendations in Step 13. We can still change how much influence each curve gets.

### How the alternatives compared

The first two columns use the internal test. The last two use later US surveys. Within each column every approach faced the same comparisons. The prior clock used a different panel. The joint refit just above it is the direct test of changing the shapes.

| Approach | Men | Women | Men, later | Women, later |
| --- | ---: | ---: | ---: | ---: |
| Simple average | 0.6385 | 0.6232 | 0.6856 | 0.6917 |
| Average of observed scores only | 0.6330 | 0.6172 | 0.6910 | 0.6958 |
| Root mean square | 0.6271 | 0.6159 | 0.6807 | 0.6731 |
| Average rarity of adverse scores | 0.6393 | 0.6263 | 0.6853 | 0.6942 |
| Overlap discount alone | 0.6370 | 0.6257 | 0.6923 | 0.7072 |
| Calibration alone | 0.6383 | 0.6267 | 0.6881 | 0.7066 |
| **Calibration and overlap discount** | 0.6370 | 0.6287 | 0.6985 | 0.7167 |
| Cox regression | 0.6357 | 0.6268 | 0.6816 | 0.7130 |
| Principal components + Cox | 0.6340 | 0.6268 | 0.6779 | 0.7130 |
| Multiple factor analysis + Cox | 0.6353 | 0.6268 | 0.6746 | 0.7130 |
| Elastic net Cox | 0.6357 | 0.6268 | 0.6815 | 0.7139 |
| Ridge Cox | 0.6341 | 0.6290 | 0.6720 | 0.7165 |
| Lasso Cox | 0.6357 | 0.6267 | 0.6816 | 0.7137 |
| Joint pairwise weights | 0.6359 | 0.6331 | 0.6939 | 0.7234 |
| Jointly refitted curves, same panel | 0.6495 | 0.6388 | 0.6818 | 0.7261 |
| Prior clock, different panel | 0.6535 | 0.6353 | 0.6581 | 0.7820 |

The simple average includes estimated contributions. Dropping missing readings instead gives the second row. We’ve seen these test results while deciding how to combine the curves. The comparison is exploratory and cannot isolate how much any single upstream decision contributed. [Methods and paired comparisons](full-results.md) · [Who was tested](performance.md)

### How many measurements does that take?

A man’s best grip is 50 kgf in one hand and 40 kgf in the other. Two tests give us a maximum of **50 kgf** and a combined grip of **90 kgf**. The maximum also enters the sum. A third test would add nothing to that calculation.

| Panel | Biomarker curves | Distinct readings | Complete development records |
| --- | ---: | ---: | ---: |
| Men | 45 | 43 | 0 |
| Women | 48 | 46 | 0 |

[See every reading](measurements.md). Nobody in development had a complete record. Even a simple average needs a way to handle the blanks.

[Next → Estimate the contributions of missing readings](missing.md)
