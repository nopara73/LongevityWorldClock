# Why do real readings move the estimate farther?

We hid hemoglobin for 2,239 men. The model predicted an average of 14.86 g/dL. The actual average was also 14.86.

That agreement hides two mistakes. Among men whose partial age estimate was 35 to under 45, the model expected too much variation. Among men in the highest tenth of partial estimates, it expected too little.

| Partial estimate | Men | Predicted mean | Actual mean | Predicted standard deviation | Actual standard deviation |
| --- | ---: | ---: | ---: | ---: | ---: |
| 35 to under 45 | 355 | 15.13 | 15.29 | 1.20 | 0.95 |
| Highest tenth | 207 | 14.29 | 13.82 | 1.46 | 2.03 |

All values are in g/dL. The predicted distribution gives each man equal weight across his applicable profiles. Both low and high hemoglobin add to the mortality score. Getting the average right can still give the wrong score.

## How widespread is this?

We compared the real readings with their predicted distributions for 4,796 men and 5,146 women from the 2015–18 NHANES waves. We grouped people by their estimated biological age **before** revealing the hidden panels. For this comparison, each measurement and all its ingredients had to have a matching protocol in the training data.

| Group | Men | Women |
| --- | ---: | ---: |
| Lowest tenth, measurements scoring better than expected on average | 20 of 24 | 27 of 30 |
| Highest tenth, measurements scoring worse than expected on average | 24 of 24 | 26 of 30 |

These counts refer to [biomarker terms](distributions.csv), including calculations that can share inputs. They are descriptive. The number of people with each reading differs. The [sum of contributions](score-gaps.csv) in the lowest tenth was 11% below prediction for men and 17% below for women. In the highest tenth it was 45% above for men and 22% above for women. These percentages describe score contributions, not changes in mortality rates.

## Where does the difference enter?

We averaged the mortality scores of each person's possible profiles before and after restoring the readings. A gap of 0.10 between partial scores corresponded on average to a gap of 0.1205 after the reveal for men and 0.1127 for women. The gap widened by **20.5% in men and 12.7% in women** before we even converted scores to years.

To see where the widening came from, we subtracted each hidden term's predicted contribution from its measured contribution. We assigned the remaining change to updated estimates of terms still missing. The [slopes for all terms](attribution.csv) add up because each comparison uses the same people and the same starting scores.

| Share of the widening | Men | Women |
| --- | ---: | ---: |
| Blood count | 27% | 31% |
| Blood chemistry | 25% | 30% |
| Urine tests | 16% | 18% |
| Other restored terms, net | 23% | 14% |
| Updated estimates of terms still missing | 9% | 7% |

Test availability matters. Grip and spirometry had no readings to restore in these waves. The urine methods lacked a direct match in training. Their contribution includes any effect of that mismatch. Restricting the analysis to partial estimates below 80 left blood count and chemistry responsible for 65% of the widening in men and 64% in women. Urine contributed little in that range.

## What does the model miss?

For every pair of tests with one visible and one hidden, we checked how their contributions to the score varied together. We centered each pair on its own averages within each wave and sex. We summed the resulting cross-products and repeated the calculation with the hidden contributions estimated. The ratio measures how much of the observed association the model reproduced. It gives more influence to frequent pairs and terms with larger contributions.

| Share of observed association recovered | Men | Women |
| --- | ---: | ---: |
| All pairs | 30% (26–34%) | 39% (32–46%) |
| Both protocols available in training | 32% (26–39%) | 45% (38–52%) |
| Same pairs, giving the reconstruction the actual exam age | 30% (25–36%) | 44% (37–51%) |
| Separate audit group with adjusted pairing on the richer record | 40% | 47% |

The [intervals](dependence.csv) are pointwise 95% survey jackknife estimates. Within each of 30 strata we omitted each sampling unit in turn and doubled its partner. Each participant had equal weight in the main calculation. The age check used examination age only to predict hidden readings. The audit used the [64 sampled profiles per person](README.md#what-if-the-model-supplies-the-missing-readings) and is descriptive.

The reconstruction learns relationships between normalized readings. At a given age with the same inputs available, the underlying Gaussian model shifts its predictions as those readings change but uses the same residual covariance. Transforming back to lab units and enforcing constraints can still change the spread.

For visible readings that entered the model directly, we separated each score curve into the straight line that best fit its normalized input in each pair and the part left over. The model recovered 48% of the association for the straight-line part in men and 64% in women. For the rest, it recovered just 24% and 27%. This helps explain how the model can miss clusters of unusual readings. It doesn't prove a single cause or establish a correction for anyone's age.

[Calculation](../gaps.py) · [Reproduction instructions](README.md#reproduce)
