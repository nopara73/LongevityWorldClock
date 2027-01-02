# Combining the mortality curves

Both equations use **calibration, an overlap discount, repeatability optimization and distributed influence**. [Compare the scores](../../docs/model.md) · [Reproduce the scores](reproduce.md)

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

Start with $S_0$ above. The individual benchmark multiplies each contribution by its own agreement between visits, normalized to average one. The [whole-clock fit](../../docs/stability.md) learns one factor $b_i$ per curve, allowing the movements to cancel or reinforce one another.

$$
S = \frac{\sum_i b_i d_i w_i f_i}{\sum_i d_i}.
$$

First find a score benchmark that minimizes the ratio of mean squared change between visits to twice the variance across both visits, while matching or improving the individual benchmark’s development C-index. Keep weights nonnegative with mean one. Keep the denominator over all eligible curves.

Use that score benchmark to initialize the [years fit](../../lwc/year_stability.py). Give all Step 14 terms a chance to enter. For each candidate vector $b$, rebuild the development reference and score each visit separately using the same available tests. Convert each possible profile’s score to years, then average to obtain $Y_{i1}(b)$ and $Y_{i2}(b)$ for person $i$.

$$
R(b)=\sqrt{\operatorname{mean}_i[(Y_{i2}(b)-Y_{i1}(b))^2]},\qquad
B(b)=\operatorname{SD}_i[(Y_{i1}(b)+Y_{i2}(b))/2].
$$

Minimize $R$ while preserving at least the score benchmark’s development C-index and between-person spread $B$. Step 15 lists the [positive terms](finalists.json) of this years fit.

### Distribute influence across biomarkers

For each positive term take the mean absolute gap $G_i$ in its contribution to $S_0$ across every pair of people with a development measurement. Include values calculated from measured inputs. Use the same age-adjusted mortality comparisons as Step 20 to compute the vector of mean signed gaps $L$ and uncentered second moment $M$, including expected missing contributions. Put $b_0=b/\sqrt{b^\top M b}$. [Step 21](../../docs/influence.md) solves

$$
\min_{a\ge0}\sum_i (G_i a_i)^2,\qquad
a^\top M a=1,\quad L^\top a\ge L^\top b_0,\quad
R(\tilde a)\le R(b),\quad B(\tilde a)\ge B(b).
$$

Here $\tilde a$ restores the zeros and normalizes the factors to mean one across all Step 14 terms before rebuilding the age map. These constraints apply during selection. After freezing the weights we rebuild reconstruction and the age reference from the retained inputs. We measure repeatability again with that restricted model. The C-index can change. [Full calculation](../../docs/fitting.md#distributing-influence)

Restore Step 20 zeros and rescale $a$ to mean one over the original panel. Substitute $a_i$ for $b_i$ in the equation above. The [recorded weights](weights.json) distinguish the two factors. A zero factor removes the term. Its inputs leave the model too unless another positive term needs them. See [paired differences and confidence intervals](../../docs/full-results.md) and the full training and fold counts for [men](calibration-men.json) and [women](calibration-women.json).

### Score a partial record

Neither grip curve contributes to the men’s clock. A grip reading cannot change a man’s estimate or its uncertainty. In women, total iron-binding capacity received zero weight on its own, but transferrin saturation still needs it. We keep that reading. A personal score requires enough information to calculate at least one positive term.

We fit [one joint model per sex](../reconstruction/README.md) on underlying measurements. We rank each measurement within its procedure. The model accounts for age and represents the remaining variation with a mixture of three groups for men and five for women. [Development cross-validation](../reconstruction/adjusted/components.md) chose these counts without using mortality outcomes.

For an examination in the research database we know age. For personal scoring, start with development age frequencies. Use the submitted readings to update the probabilities of age and group together. Integrate over them. A visitor never supplies an age.

The local model compares each reading with measurements from other sampling units or families, borrowing information from compatible development measurements. The offline calculator lacks local data. It uses development reference procedures selected by measurement coverage, jointly for related inputs where possible. See the methods arrays in the [men’s](men.json) and [women’s](women.json) files in column order. Differences between labs or populations can bias a result.

For each of 16 equally probable slices, generate 128 joint profiles. Enforce order constraints, keep reported readings fixed and derive all combinations within each profile. Pair missing readings by adjusted empirical rank when the missing set has a usable joint pattern. The standalone model stores anonymous rank permutations for represented gaps and panel groups. If the gap lacks a template, keep the mixture’s joint order. A new combination of missing fields may use this fallback even when an analyst with access to the private files could construct a pattern.

### Uncertainty from missing measurements

Give each compatible profile equal probability. Report the average score, its standard deviation and its central 95% range. Convert each possible score separately to reference years, then give the mean and the middle 90% in years. A complete submission leaves zero spread from missing data. [What we could verify](uncertainty.md)

### Coverage

Of 122,460 research participants, 5,042 men and 2,953 women had no input for their final equation. We excluded them before fitting the reconstruction. We could construct a complete profile for all **114,465** remaining participants.

| Research profiles | Men | Women |
| --- | ---: | ---: |
| Participants | 53,094 | 61,371 |
| At least one complete profile | 53,094 | 61,371 |
| Readings informed every estimate | 53,094 | 61,368 |
| Only age and sex informed some estimates | 0 | 3 |

We give each person with usable profiles equal total weight. A complete profile contains possible values for missing tests. We cannot know what those tests would actually have shown.

[Men by source](people-men.csv) · [Women by source](people-women.csv) · [Men by measurement](grid-men.csv) · [Women by measurement](grid-women.csv) · [Mortality tests](../../docs/performance.md)
