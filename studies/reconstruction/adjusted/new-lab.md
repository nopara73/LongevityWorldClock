# What if we have just one person's lab results?

**In the highest-scoring tenth, about half the improvement survived without local comparison readings.** The result depended on whether we had compatible measurements from elsewhere.

We also tested [whether more components help without local data](new-lab-cv.md).

We hid half the available measurement panels, estimated each person's biological age and then revealed the hidden readings. We compared the original reconstruction with [method 2](four-way.md) twice. Once we let it use other people's visible readings from the same survey wave or source to learn how measurements were distributed there. Then we took those local readings away. We still knew which procedures were compatible. Survey waves and sources stand in for labs because we lack consistent lab identifiers.

## What changed for the same people?

We could score all 4,796 men and 5,146 women in the 2015–18 US National Health and Nutrition Examination Survey. Neither wave contributed to training. We used the same fitted two-component mixture in both versions of method 2.

We grouped people by their original partial estimate. The first three numerical columns show how many years each method added on average when we revealed the measurements. Negative values mean the estimate fell. Ideally each group would average zero. The slope compares the richer estimate with the partial estimate below 80. Ideally it would be 1.

| Sex | Method | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | Original | −1.95 | −2.64 | +10.61 | 1.124 |
| Men | With local readings | −0.99 | −1.91 | +4.34 | 1.010 |
| Men | Without local readings | −0.70 | −1.38 | +6.98 | 1.040 |
| Women | Original | −2.99 | −2.92 | +8.07 | 1.085 |
| Women | With local readings | −1.49 | −1.27 | +4.32 | 0.993 |
| Women | Without local readings | −2.38 | −2.44 | +6.21 | 1.037 |

For men in the highest tenth, local readings reduced the shift from +10.61 to +4.34 years. Without them it still fell to +6.98. For men with estimates below 45 in the two groups shown, removing local readings actually brought the average closer to zero.

## How accurate were individual estimates?

The richer estimate can change when the method changes. We therefore measured both the mean absolute error against a fixed target (the original method with all available readings) and the mean absolute change when each method revealed the readings itself. Both are in years. Even the richer records can be incomplete.

For each partial estimate we checked how often the central 90% range included the fixed target and how wide it was on average in years. Before conversion to years, we also checked how much of the measured association between visible and hidden score contributions we recovered. The target is 100%.

| Sex | Method | Association recovered | Error against fixed target | Absolute change on reveal | Inside range | Width |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | Original | 30.1% | 10.641 | 10.641 | 94.6% | 48.5 |
| Men | With local readings | 68.2% | 10.185 | 10.525 | 96.3% | 50.4 |
| Men | Without local readings | 54.3% | 10.446 | 10.756 | 96.1% | 52.6 |
| Women | Original | 38.8% | 11.874 | 11.874 | 91.6% | 50.5 |
| Women | With local readings | 65.6% | 11.220 | 11.473 | 92.8% | 50.7 |
| Women | Without local readings | 51.3% | 11.795 | 11.868 | 93.5% | 53.7 |

## What if we also lose training data?

The separate audit included 4,195 people from settings also represented in development. For the version without local readings we removed everyone from the relevant waves and sources before fitting the reconstruction. That changed both the training sample and the availability of local comparisons.

All methods could score 1,515 men and 2,658 women before and after the reveal. We used those same 4,173 people throughout the tables below.

| Sex | Method | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | Original | −2.61 | −3.04 | +7.43 | 1.116 |
| Men | With local readings | −1.54 | −1.85 | +4.27 | 1.037 |
| Men | Without local readings | −2.81 | −3.52 | +5.79 | 1.047 |
| Women | Original | −2.51 | −1.95 | +3.96 | 1.072 |
| Women | With local readings | −1.39 | −0.88 | +2.70 | 1.039 |
| Women | Without local readings | −3.83 | −2.48 | +7.34 | 1.115 |

| Sex | Method | Association recovered | Error against fixed target | Absolute change on reveal | Inside range | Width |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | Original | 40.8% | 9.803 | 9.803 | 95.6% | 49.9 |
| Men | With local readings | 66.1% | 9.669 | 10.124 | 97.0% | 53.0 |
| Men | Without local readings | 58.0% | 10.331 | 9.984 | 97.4% | 56.3 |
| Women | Original | 46.7% | 10.578 | 10.578 | 95.2% | 58.8 |
| Women | With local readings | 67.0% | 10.446 | 10.782 | 95.7% | 62.4 |
| Women | Without local readings | 40.5% | 11.801 | 9.418 | 96.1% | 66.9 |

For **137 men and 1,227 women**, none of the visible readings had a compatible reference distribution in the remaining training data. Their readings still counted directly, but the model couldn't use their ranks to predict other measurements. Only two people had that problem in the main sample.

This matters when interpreting small changes. Among women in the audit, the average absolute change fell from 10.78 to 9.42 years without local data, even as the error against the same fixed target rose from 10.45 to 11.80 years.

We lost 22 comparisons. For 20 men we hid visual reaction time and removed its only training source, NHANES III. For two women, after revealing the measurements, none of the 2,048 possible profiles met the fasting triglyceride requirement for estimated VLDL cholesterol (below 400 mg/dL).

<details>
<summary>What if each method picks its own groups?</summary>

The highest tenth can contain different people under different methods. In the audit, for example, the men's shift without local readings falls from +5.79 to +1.67 years just by changing who qualifies for that group.

### Main sample

| Sex | Method | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | Original | −1.95 | −2.64 | +10.61 | 1.124 |
| Men | With local readings | −1.12 | −1.45 | +5.19 | 1.021 |
| Men | Without local readings | −0.41 | −1.42 | +7.39 | 1.064 |
| Women | Original | −2.99 | −2.92 | +8.07 | 1.085 |
| Women | With local readings | −1.35 | −1.15 | +4.13 | 0.991 |
| Women | Without local readings | −1.38 | −2.61 | +6.49 | 1.034 |

### Separate audit

| Sex | Method | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | Original | −2.61 | −3.04 | +7.43 | 1.116 |
| Men | With local readings | −1.00 | −1.07 | +2.90 | 1.047 |
| Men | Without local readings | −1.06 | −2.77 | +1.67 | 1.105 |
| Women | Original | −2.51 | −1.95 | +3.96 | 1.072 |
| Women | With local readings | −1.19 | −0.53 | +3.22 | 1.059 |
| Women | Without local readings | −1.75 | −2.46 | +3.77 | 1.184 |

</details>

<details>
<summary>How to reproduce the comparison</summary>

Use the same private inputs, saved fits, masks and frozen scoring equations as the [four-way comparison](four-way.md). The [test](../new_lab.py) reuses both original estimates and applies method 2 without local recalibration. It integrates over age and mixture component given the visible readings, with 16 probability slices and 128 joint profiles per slice. It recomputes derived quantities within each profile and converts each applicable score to years before averaging. Personal estimates use no chronological age.

For the audit we held out three blocks in turn, continuous NHANES G and H together, NHANES III, and the remaining sources together. Within each sex we excluded all development records sharing a wave or source with the block and refitted the reconstruction using the remainder. All methods used the same fixed mortality curves, coefficients and conversion to years. Association recovery divides the sum of within-wave centered cross-products of visible and estimated hidden contributions by the corresponding sum using measured hidden contributions.

Both samples have been used in earlier comparisons. These descriptive checks measure sensitivity to missing data. They cannot establish true biological age or performance in an independent sample of athletes.

```powershell
python -m studies.reconstruction.new_lab $out $private $report
```

[All groups and targets](new-lab.csv) · [Coverage and associations](new-lab-coverage.csv) · [Training and test counts](new-lab-splits.csv) · [Compatible predictors](new-lab-support.csv)

</details>
