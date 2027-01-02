# Combining the mortality curves

Both equations use **calibration, a redundancy discount and repeatability weights in biological years**. [Compare the scores](../../docs/model.md) · [Reproduce the scores](reproduce.md)

### Put the curves on a common scale

The [curves](../../research/selection/methods.md) cover different lengths of follow-up. We keep each curve intact and learn one multiplier from how well its score differences predict who dies first.

For each sex, start with the Step 14 survivors. Let $f_i$ be the score above the curve’s minimum over measured values, multiplied by 365.25 and divided by its follow-up in months. For each [comparable pair](../../docs/fitting.md#calibration), subtract the other person’s score from the score of the person who died first. Call this difference $D_i$.

For each curve, both people must have a measured result or an exact calculation from measured inputs. They can be missing any other tests. For example, knowing only the maximum grip across both hands qualifies someone for the maximum grip comparison. Combined grip requires the best effort from each hand.

Fit $w_i \ge 0$ separately for each biomarker by minimizing the weighted mean of $\log(1+\exp(-w_i D_i))$ with no intercept. Use all follow-up and give each participant equal starting weight. Adjust the comparison for age. Changing the units of a curve changes its multiplier inversely. The original follow-up period still influences the shape.

### Give overlapping scores less influence

Two identical scores that are uncorrelated with everything else get half a share each. Together they count as one. Less overlap produces a smaller discount.

$$
d_i = \frac{1}{\sum_j r_{ij}^2}, \qquad
S_0 = \frac{\sum_i d_i w_i f_i}{\sum_i d_i}.
$$

Calculate $r_{ij}$ from the curve scores, including $r_{ii}=1$. Calculate the Pearson correlation on people with both measurements after removing age and wave trends in development. For the [14 pairs](../reconstruction/overlap.md) without joint observations, estimate the correlation through shared measurements. Apply the resulting weights to the original scores. A person’s age never enters the score. Higher scores predict earlier death.

### Optimize repeatability

Start with $S_0$ above. The individual benchmark multiplies each contribution by its own agreement between visits, normalized to average one. The [whole-clock fit](../../docs/stability.md) instead learns one factor $b_i$ per curve, allowing the movements to cancel or reinforce one another.

$$
S = \frac{\sum_i b_i d_i w_i f_i}{\sum_i d_i}.
$$

First find a score benchmark that minimizes the ratio of mean squared change between visits to twice the variance across both visits, while matching or improving the individual benchmark’s development C-index. Keep weights nonnegative with mean one. Keep the denominator over all eligible curves.

For each new set of weights, compute a development age map from the research profiles. Score each visit independently using the same available tests. Convert each possible profile separately and average those ages. Call the two ages for participant $j$ $A_j$ and $B_j$. The final [years fit](../../lwc/year_stability.py) minimizes

$$
\sqrt{\frac{1}{n}\sum_j(A_j-B_j)^2}.
$$

Require at least the score benchmark’s achieved mortality C-index on the same development pairs. To preserve variation between people, also require at least its population standard deviation of $(A_j+B_j)/2$ across participants. The [training comparison](../../docs/fitting.md#two-safeguards) excludes the internal test and later surveys from both the fit and the age map. After fixing the weights, rebuild the ordinary age reference using the full eligible sample. Score a single visit without any prior reading.

The [positive terms](finalists.json) give the lists at Step 15. A zero factor removes a direct contribution. The measurement can still help estimate missing readings.

The [recorded weights](weights.json) include calibration, the normalized discount and the stability factor. See [paired differences and confidence intervals](../../docs/full-results.md) and the full training and fold counts for [men](calibration-men.json) and [women](calibration-women.json).

### Score a partial record

If a man reports his strongest grip but omits the other hand, the missing result cannot exceed the one he gave. In each possible profile, calculate combined grip from those same two hands. Apply this principle to every shared reading. Use the full set of coefficients even when only one result is available.

We fit [one joint model per sex](../reconstruction/README.md) on underlying measurements. We rank each measurement within its procedure. The model accounts for age and represents the remaining variation with a mixture of three groups for men and five for women. [Development cross-validation](../reconstruction/adjusted/components.md) chose these counts without using mortality outcomes.

For an examination in the research database we know age. For personal scoring, start with development age frequencies. Use the submitted readings to update the probabilities of age and group together. Integrate over them. A visitor never supplies an age.

The local model compares each reading with measurements from other sampling units or families, borrowing information from compatible development measurements. The offline calculator lacks local data. It uses development reference procedures selected by measurement coverage, jointly for related inputs where possible. See the methods arrays in the [men’s](men.json) and [women’s](women.json) files in column order. Differences between labs or populations can bias a result.

For each of 16 equally probable slices, generate 128 joint profiles. Enforce order constraints, keep reported readings fixed and derive all combinations within each profile. Pair missing readings by adjusted empirical rank when the missing set has a usable joint pattern. The standalone model stores anonymous rank permutations for represented gaps and panel groups. If the gap lacks a template, keep the mixture’s joint order. A new combination of missing fields may use this fallback even when an analyst with access to the private files could construct a pattern.

### Uncertainty from missing measurements

Give each compatible profile equal probability. Report the average score, its standard deviation and its central 95% range. Convert each possible score separately to reference years, then give the mean and the middle 90% in years. A complete submission leaves zero spread from missing data. [What we could verify](uncertainty.md)

### Coverage

We could construct a complete profile for **122,454 of 122,460 people**. Six men had a maximum grip lower than every compatible reading for the weaker hand. We left those profiles incomplete.

| Research profiles | Men | Women |
| --- | ---: | ---: |
| Participants | 58,136 | 64,324 |
| At least one complete profile | 58,130 | 64,324 |
| Readings informed every estimate | 57,461 | 63,462 |
| Only age and sex informed some estimates | 669 | 862 |

We give each person with usable profiles equal total weight. A complete profile contains possible values for missing tests. We cannot know what those tests would actually have shown.

[Men by source](people-men.csv) · [Women by source](people-women.csv) · [Men by measurement](grid-men.csv) · [Women by measurement](grid-women.csv) · [Mortality tests](../../docs/performance.md)
