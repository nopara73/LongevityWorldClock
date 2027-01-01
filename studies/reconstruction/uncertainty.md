# How well do possible profiles predict the uncertainty of a partial score?

This experiment used frozen equations. See the [current mortality tests](../../docs/performance.md) and [missing-panel results](../scoring/uncertainty.md).

We hid about half of each person’s available measurement groups. We then asked how often the middle 95% of possible scores included the contribution we could calculate from the hidden readings. Nobody had the entire panel measured, so we could only check the part we hid.

| Sample | People | Published method | Joint profiles | Change in average range width | Change in mean absolute error |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | 16,594 | 90.1% | 92.5% | +13.9% | −1.6% |
| Women | 18,702 | 92.1% | 92.8% | +1.1% | −3.2% |

The ranges still missed too often, especially when the model was least certain. In the fifth of people with the widest predicted spread, coverage fell to 87.6% in men and 89.9% in women. The average absolute error in that group was about four times as large as in the fifth with the smallest spread.

## How we compared the methods

We reused the [original masking experiment](../scoring/uncertainty.md) and held the [equations](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-31.9/studies/scoring) fixed. Both methods saw the same readings for each person. We kept shared ingredients together and required compatible protocols. This left 26 men and 87 women without a usable split. Three more women had no feasible joint profile.

We fitted the [joint model](joint.py) on development records. For each test participant it used the visible measurements alone, averaging over possible ages and calculating derived biomarkers from the same ingredients in each profile. We added the contributions of the hidden terms before taking the 2.5th and 97.5th percentiles. Each person counted once. For the published method we used 2,048 deterministic integration points to estimate the range. We applied no empirical adjustment.

The [aggregate results](coverage.json) include both test samples, the subsets with intact and reduced measurement groups, and fifths ranked by each method’s predicted standard deviation. The table uses the rows labeled All. The field cov95 gives coverage in percent. These samples have informed earlier comparisons. Real gaps in a person’s records may differ from the ones we simulated.
