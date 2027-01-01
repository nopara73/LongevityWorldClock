# Does the estimate still drift when we reveal real readings?

**We selected method 2, local measurement distributions plus a two-component mixture, for the [next reconstruction](../../../docs/research-rules.md#unified-database).** It reduced the average drift in every group shown below, in both samples and both sexes. It helped least in the highest-scoring women in the audit. Their estimates still rose by 3.19 years on average. “Current” in the tables identifies the reconstruction used as the baseline for this experiment. The published clocks are unchanged.

We hid half the available measurement panels, estimated each person's biological age, then restored the readings. Positive numbers mean the estimate went up. A well-calibrated method would average close to zero in each group and have a slope near 1. We also checked how much of the association between visible and hidden contributions the method recovered before conversion to years. The target for that column is 100%.

## Main comparison · 4,796 men and 5,146 women

Each method picked its own groups using the partial estimates. We then applied the same method to the richer records. Ages 35 to under 45 refer to the partial estimate, regardless of chronological age.

| Sex | Method | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 | Association recovered |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | Current | −1.95 | −2.64 | +10.61 | 1.124 | 30.1% |
| Men | Local + mixture | −1.12 | −1.45 | +5.19 | 1.021 | 68.2% |
| Men | Curve correlations | −0.76 | −0.15 | −0.17 | 1.061 | 111.0% |
| Men | All changes | −0.14 | +0.26 | −12.27 | 0.991 | 169.9% |
| Women | Current | −2.99 | −2.92 | +8.07 | 1.085 | 38.8% |
| Women | Local + mixture | −1.35 | −1.15 | +4.13 | 0.991 | 65.6% |
| Women | Curve correlations | −1.16 | −0.72 | −1.70 | 1.057 | 118.0% |
| Women | All changes | −0.37 | +0.79 | −10.24 | 0.989 | 145.8% |

## Separate audit · 1,535 men and 2,660 women

We checked the local mixture and the curve correlation method against the original reconstruction. The audit includes people who qualified for adjusted empirical pairing with all available readings. They came from earlier survey waves and other studies.

| Sex | Method | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 | Association recovered |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | Current | −2.55 | −3.07 | +7.10 | 1.110 | 40.3% |
| Men | Local + mixture | −1.08 | −1.10 | +2.34 | 1.042 | 66.3% |
| Men | Curve correlations | −1.00 | −1.32 | −1.66 | 1.113 | 109.7% |
| Women | Current | −2.51 | −1.95 | +3.96 | 1.072 | 46.8% |
| Women | Local + mixture | −1.19 | −0.53 | +3.19 | 1.059 | 67.1% |
| Women | Curve correlations | −1.36 | −0.17 | +8.41 | 1.095 | 91.6% |

**The curve correlation result did not hold up.** In the highest tenth, the shift reversed for men and more than doubled for women. The slope below 80 moved farther from 1 in both sexes. Recovering the total association between contributions can hide errors that push in opposite directions.

## What changed for the same people?

Here we keep the groups selected by the original method. The first three numerical columns show each method’s own change. The next holds the richer estimate fixed at the original method’s value as well. The last shows how many people stayed in the highest tenth when we let the method pick its own groups.

### Main comparison

| Sex | Method | Lowest tenth | 35 to under 45 | Highest tenth | Highest tenth with fixed target | Still in highest tenth |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | Current | −1.95 | −2.64 | +10.61 | +10.61 | 480 of 480 |
| Men | Local + mixture | −0.99 | −1.91 | +4.34 | +1.83 | 408 of 480 |
| Men | Curve correlations | −0.87 | −1.05 | −0.56 | −7.32 | 409 of 480 |
| Men | All changes | −0.63 | −0.98 | −10.59 | −20.08 | 385 of 480 |
| Women | Current | −2.99 | −2.92 | +8.07 | +8.07 | 515 of 515 |
| Women | Local + mixture | −1.49 | −1.27 | +4.32 | +3.30 | 453 of 515 |
| Women | Curve correlations | −1.84 | −0.69 | −0.67 | −7.61 | 450 of 515 |
| Women | All changes | −1.06 | +0.12 | −8.31 | −16.10 | 431 of 515 |

### Separate audit

| Sex | Method | Lowest tenth | 35 to under 45 | Highest tenth | Highest tenth with fixed target | Still in highest tenth |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | Current | −2.55 | −3.07 | +7.10 | +7.10 | 154 of 154 |
| Men | Local + mixture | −1.50 | −1.88 | +3.74 | +1.47 | 141 of 154 |
| Men | Curve correlations | −1.89 | −2.04 | +0.39 | −7.15 | 129 of 154 |
| Women | Current | −2.51 | −1.95 | +3.96 | +3.96 | 266 of 266 |
| Women | Local + mixture | −1.39 | −0.88 | +2.70 | +1.27 | 237 of 266 |
| Women | Curve correlations | −1.47 | −0.37 | +6.80 | −9.98 | 209 of 266 |

For the original highest-scoring 266 women in the audit, method 3 raised the partial estimate by 13.94 years on average and the richer estimate by 16.78 years. The difference between the two increases explains why the shift grew from +3.96 to +6.80 even before regrouping. The model can concentrate almost all the probability on one possible profile.

Even with the richer target fixed, method 2 reduced the gap in the highest tenth in both samples and both sexes. The local estimates require visible readings from other people at the same lab or in the same survey wave.

## Would more mixture components help?

We [tested three components in men and five in women](components.md) in the same audit. Both improved the average shift in the lowest tenth. When each version picked its own highest tenth, the shift grew slightly for both sexes.

## How much did individual estimates move?

The first column of errors compares partial estimates to the same richer target. The second averages absolute changes when each method scores both records. The next two show how often the partial estimate’s central 90% range contained the fixed target and its average width in years. The last column compares predicted and measured contributions from the hidden readings alone, in mortality score units.

### Main comparison

| Sex | Method | Fixed target error | Own absolute change | Inside range | Width | Hidden score error |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | Current | 10.64 | 10.64 | 94.6% | 48.5 | 0.01892 |
| Men | Local + mixture | 10.18 | 10.53 | 96.3% | 50.4 | 0.01792 |
| Men | Curve correlations | 10.80 | 11.17 | 90.1% | 41.9 | 0.01847 |
| Men | All changes | 11.85 | 11.87 | 90.3% | 45.5 | 0.01959 |
| Women | Current | 11.87 | 11.87 | 91.6% | 50.5 | 0.01816 |
| Women | Local + mixture | 11.22 | 11.47 | 92.8% | 50.7 | 0.01712 |
| Women | Curve correlations | 11.95 | 12.54 | 88.2% | 44.6 | 0.01777 |
| Women | All changes | 12.66 | 13.11 | 89.0% | 47.7 | 0.01862 |

### Separate audit

| Sex | Method | Fixed target error | Own absolute change | Inside range | Width | Hidden score error |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | Current | 9.81 | 9.81 | 95.6% | 49.8 | 0.01559 |
| Men | Local + mixture | 9.68 | 10.12 | 96.8% | 52.9 | 0.01535 |
| Men | Curve correlations | 10.35 | 10.61 | 92.4% | 44.5 | 0.01518 |
| Women | Current | 10.57 | 10.57 | 95.2% | 58.8 | 0.01335 |
| Women | Local + mixture | 10.44 | 10.78 | 95.7% | 62.4 | 0.01296 |
| Women | Curve correlations | 11.89 | 13.38 | 92.5% | 56.3 | 0.01327 |

The local mixture cut average error against the fixed target by about 0.13 years for both sexes in the audit. Each person's own absolute change was slightly larger on average, and the ranges widened. The evidence is stronger for reducing systematic differences between groups than for improving any one estimate.

## How to read the comparison

We hid half the available panels for each person, rounding down. We kept shared ingredients together and used the [same masks](README.md#how-we-separated-the-two-effects) in all four methods. For each estimate we averaged the ages of the applicable profiles. We used the published curves, coefficients and conversion to years throughout. A person’s chronological age never entered their personal estimate. Every method scored everyone in the assigned comparison. The original masking experiment had already excluded 15 of 9,957 eligible people in the main sample and 12 of 4,207 in the audit who lacked a usable comparison.

We measured bias by the average signed change within groups of partial scores. A low overall average can hide opposite errors at the two ends.

- **How close was the partial estimate?** Everyone had the same target, the current method's estimate with all available readings. We selected method 2 for the separate audit by mean absolute error against this target, giving men and women equal weight. We added method 3 to that audit on request after seeing the main results and the first audit results for men. We kept all settings fixed. This comparison can favor the current method. Even the richer records still have gaps.
- **How much did revealing the readings move the estimate?** Each method scored both versions of each record. A positive change means the person scored older once the hidden panels were available. A method can show little movement simply because it makes the same mistake twice.

The [full results](four-way.csv) cross both targets with two ways of grouping people. Fixed groups keep exactly the people selected by the current partial estimate. Regrouping uses each method's own partial estimate. The shared count shows how many stayed in the group. The slope below 80 gives the gap after disclosure per year of difference before disclosure. A slope of 1 preserves that difference on average.

The difference intervals in the main comparison use paired sampling units within strata and treat the fitted distributions and selected methods as fixed. They omit uncertainty from learning those distributions and choosing a method. The central 90% range runs from the weighted 5th to the 95th percentile across possible profiles. We report how often it contained the richer estimate. Neither estimate gives us the age we would have computed with every input measured.

### What changed in each method?

1. **Current.** Learn the distribution of each measurement by protocol and the relationships between the readings on a normal rank scale. Use [adjusted empirical pairing](README.md) when development participants supplied the missing inputs together.
2. **Local distributions and two kinds of profiles.** A survey wave and source stand in for a lab. Estimate each local distribution from other sampling units’ visible readings. Give it more weight when it differs from compatible development measurements by more than sampling variation would suggest. Allow two overlapping groups of profiles with different means and correlations.
3. **Curve correlations.** Learn how the raw readings and their contributions to the fixed equations vary together. Change the probabilities of entire profiles according to what the visible contributions predict beyond a linear prediction from the normalized readings.
4. **All changes.** Apply the third method's probability update to the second method's profiles.

The [measurement check](four-coverage.csv) uses the real hidden readings. For each visible and hidden pair we centered their score contributions within wave and sex on the same participants. We summed the cross-products and repeated the calculation with predicted contributions in place of the hidden ones. A recovery of 100% matches that sum. Errors can cancel across pairs. We also report individual errors in the sum of the contributions that could actually be revealed.

<details>
<summary>Estimation and reproducibility</summary>

The development sample had 35,086 men and 39,127 women. For each sex we fitted a two-component Gaussian mixture to age-detrended ranks. We initialized equal component probabilities, zero means and 0.65 and 1.35 times the existing covariance. Each of 70 expectation-maximization iterations integrated missing coordinates analytically. For personal use we integrated over the joint distribution of component and age given the readings, starting from empirical development age frequencies. Each of 16 equal-probability slices supplied 128 deterministic profiles. We recomputed derived biomarkers within each profile. A score required every term to apply, including the triglyceride restriction for estimated VLDL.

For local estimates we excluded the sampling unit or family from the local and compatible reference distributions. The local sample contained only readings visible after masking. Both distributions stayed fixed during the reveal. With local and reference empirical CDFs F and G, integrate over the equal mixture of both samples. Let a and b be the integrals of F(1−F)/(n−1) and G(1−G)/(m−1) respectively. Set t to the positive part of the integral of (F−G)² minus a and b. The local weight is (t+b)/(t+a+b). A varying local sample can stand alone without a compatible reference. Where local variation is unavailable we retain the development approach. This experiment needs other people's measurements from the same setting. It does not establish performance at an unseen lab.

For curve correlations we estimated a joint covariance of normalized inputs and fixed contributions from measured development pairs after centering within wave. We used the [existing matrix completion](../../../lwc/reconstruct.py) and centered predictors on their development means. We projected the sum of all missing contributions first on visible ranks, then on ranks and visible contributions together. Let d be the shift in those predictions in units of the first residual standard deviation and v the ratio of second to first residual variance. For a profile with standardized total score x among one person's applicable profiles, the relative weight is exp((x²−(x−d)²/v)/2). We normalized these weights per person. This Gaussian approximation can count nonlinear information the original reconstruction already used. The reciprocal sum of squared probabilities measures how many equally weighted profiles would give the same concentration.

The main comparison used the 2015–18 NHANES waves. The separate audit used people eligible for adjusted pairing before masking. The previous audit used 64 sampled profiles to estimate the association. Here we integrated over all applicable profiles out of 2,048. Both samples had been examined in earlier diagnostics. The primary comparison also informed a preliminary lab and mixture experiment. The development fits excluded both groups. The local estimates used other participants’ visible readings from the same survey or source. Some people informed prior clock research. No individual outcomes entered this comparison.

To reproduce, follow the [input instructions](README.md#reproduce) through the age diagnostic. Use the same private files, a single BLAS thread and the [frozen equations](https://github.com/nopara73/LongevityWorldClock/tree/a5c61370b48dfb4f2d40c0a738a68d49413744fe). Run the [comparison](../four_way.py) with the [alternative estimators](../alternatives.py) in order.

```powershell
python -m studies.reconstruction.four_way $out $private $report main
python -m studies.reconstruction.four_way $out $private $report audit
python -m studies.reconstruction.four_way $out $private $report extra
python -m studies.reconstruction.four_way $out $private $report report
```

</details>
