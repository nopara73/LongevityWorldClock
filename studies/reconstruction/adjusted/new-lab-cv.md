# Do more components help when we lack local lab data?

**More components recovered more of the association between measurements in both samples. They reduced the average shift in the highest-scoring women by about four months in the main sample and two and a half months in the stricter audit. The remaining shift in that audit was over seven years.**

Suppose someone sends us a set of lab results and we have no other readings from that lab. Can we estimate the missing measurements more accurately by allowing more groups of related profiles in our reconstruction?

We compared two components per sex with the [counts selected by cross-validation](components.md) in development, three for men and five for women. We hid half the available panels for each person and kept the scoring equations fixed. Rows marked “local” show what happened when we could use other participants' visible readings from the same survey wave or source. We used these as proxies for a lab. Procedure information was still available in all versions.

## How much did estimates change when we revealed the readings?

We used the [original reconstruction](four-way.md) to group people by estimated age before restoring the hidden readings. We kept those groups fixed even when a method lost a participant. This differs slightly from defining the tenths again among those we could still score. The first three numerical columns show the average change in years for the same people. A positive number means they scored older when we restored the hidden results. Ideally the change would average zero in each group and the slope of the richer estimate against the partial estimate below 80 would be 1.

### Main sample

| Sex | Components | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | 2, local | −0.99 | −1.91 | +4.34 | 1.010 |
| Men | 2 | −0.70 | −1.38 | +6.98 | 1.040 |
| Men | 3 | −0.44 | −1.16 | +6.49 | 1.034 |
| Women | 2, local | −1.49 | −1.27 | +4.38 | 0.993 |
| Women | 2 | −2.38 | −2.44 | +6.31 | 1.037 |
| Women | 5 | −2.05 | −2.11 | +5.97 | 1.024 |

Both versions could score all 9,942 partial records. Five components lost four women after the reveal. For each of them, estimated VLDL cholesterol was unavailable in all 2,048 possible profiles. We kept the same 4,796 men and 5,142 women in every comparison. One of the four was in the original highest tenth, leaving 514 women there.

### Stricter audit

| Sex | Components | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | 2, local | −1.50 | −1.85 | +4.12 | 1.037 |
| Men | 3, local | −1.02 | −1.54 | +4.12 | 1.026 |
| Men | 2 | −2.79 | −3.52 | +5.75 | 1.047 |
| Men | 3 | −2.46 | −3.35 | +5.74 | 1.038 |
| Women | 2, local | −1.39 | −0.88 | +2.76 | 1.039 |
| Women | 5, local | −1.05 | −0.71 | +2.39 | 1.030 |
| Women | 2 | −3.83 | −2.48 | +7.39 | 1.115 |
| Women | 5 | −3.46 | −2.24 | +7.19 | 1.099 |

In the original highest tenth of women, the average shift fell from +7.39 to +7.19 years. This small change hides a split.

| Readings with a compatible reference distribution | Women | 2 components | 5 components |
| --- | ---: | ---: | ---: |
| At least one | 158 | +5.12 | +4.61 |
| None | 107 | +10.75 | +10.99 |

In the second group, the submitted values counted directly, but neither version could use their ranks to estimate other readings. The two groups come from different settings. We cannot attribute the whole difference to lab compatibility.

Of 4,195 people, 4,173 had comparable results. Both versions lost the same 20 men after we hid reaction time and excluded its only training source. Two components also lost two women after the reveal because estimated VLDL was unavailable. Five components scored both women.

Across the whole audit, 157 men and 1,227 women had no compatible predictors. Among the people we could compare, those numbers were 137 and 1,227. In the main sample only two men lacked compatible predictors.

## How accurate were individual estimates?

We compared each partial estimate against a common target, the original reconstruction with all available readings. We also measured how much each method's own estimate changed on average when we restored readings, ignoring the sign. Both errors are in years. The last two columns show how often the central 90% range contained the common target and its average width in years.

“Association recovered” measures how much of the observed relationship between the visible and hidden contributions to the mortality score we recovered before converting to years. The target is 100%.

### Main sample

| Sex | Components | Association recovered | Error against fixed target | Absolute change on reveal | Inside range | Width |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | 2, local | 68.2% | 10.185 | 10.525 | 96.3% | 50.4 |
| Men | 2 | 54.3% | 10.446 | 10.756 | 96.1% | 52.6 |
| Men | 3 | 58.7% | 10.397 | 10.746 | 96.2% | 52.7 |
| Women | 2, local | 65.6% | 11.215 | 11.469 | 92.8% | 50.7 |
| Women | 2 | 51.2% | 11.788 | 11.859 | 93.4% | 53.7 |
| Women | 5 | 53.3% | 11.684 | 11.790 | 93.3% | 53.8 |

The average reduction in absolute error was 0.049 years in men and 0.104 in women. The paired 95% intervals were 0.008–0.090 and 0.043–0.164 years, respectively, accounting for survey strata and sampling units with the reconstructions held fixed. Including all 5,146 women's partial estimates against the fixed target gave a similar improvement, from 11.795 to 11.693 years.

### Stricter audit

| Sex | Components | Association recovered | Error against fixed target | Absolute change on reveal | Inside range | Width |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Men | 2, local | 66.1% | 9.669 | 10.124 | 97.0% | 53.0 |
| Men | 3, local | 68.7% | 9.642 | 10.142 | 96.9% | 53.2 |
| Men | 2 | 58.0% | 10.331 | 9.984 | 97.4% | 56.3 |
| Men | 3 | 60.0% | 10.302 | 10.032 | 97.2% | 56.5 |
| Women | 2, local | 67.0% | 10.446 | 10.782 | 95.7% | 62.4 |
| Women | 5, local | 70.8% | 10.459 | 10.843 | 95.9% | 62.6 |
| Women | 2 | 40.5% | 11.801 | 9.418 | 96.1% | 66.9 |
| Women | 5 | 44.6% | 11.820 | 9.485 | 96.6% | 67.3 |

In the audit, average absolute error against the fixed target fell by 0.029 years in men and rose by 0.019 years in women. The average absolute change on reveal grew slightly for both sexes. More components improved the association measure more consistently than individual estimates.

<details>
<summary>What if each version picks its own groups?</summary>

### Main sample

| Sex | Components | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | 2 | −0.41 | −1.42 | +7.39 | 1.064 |
| Men | 3 | −0.26 | −0.93 | +6.89 | 1.049 |
| Women | 2 | −1.38 | −2.61 | +6.60 | 1.034 |
| Women | 5 | −0.97 | −2.01 | +5.91 | 1.019 |

### Stricter audit

| Sex | Components | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | 2 | −1.06 | −2.77 | +1.67 | 1.105 |
| Men | 3 | −0.27 | −2.37 | +1.56 | 1.081 |
| Women | 2 | −1.75 | −2.46 | +3.77 | 1.184 |
| Women | 5 | −1.18 | −1.92 | +3.77 | 1.161 |

The two versions shared 256 of the 266 women in their highest tenths. When five components defined that group, it included only 37 women without compatible predictors, compared with 107 in the original group. The same five-component fit gave +7.19 years in the original group and +3.77 years in its own group. That difference comes entirely from changing membership.

</details>

<details>
<summary>What if we also hold the richer estimate fixed?</summary>

Changing the reconstruction can move both sides of the comparison. Here each participant's target stays the same across methods. These tables show the original richer estimate minus each partial estimate in years.

### Main sample

| Sex | Components | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | 2 | −0.35 | −1.04 | +4.65 | 1.000 |
| Men | 3 | +0.14 | −0.64 | +4.16 | 0.988 |
| Women | 2 | −2.41 | −2.38 | +5.35 | 1.022 |
| Women | 5 | −2.01 | −1.99 | +4.86 | 1.005 |

### Stricter audit

| Sex | Components | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | --- | ---: | ---: | ---: | ---: |
| Men | 2 | −2.23 | −3.14 | +6.37 | 1.004 |
| Men | 3 | −1.68 | −2.79 | +6.38 | 0.988 |
| Women | 2 | −4.39 | −4.35 | +11.75 | 1.096 |
| Women | 5 | −3.97 | −4.03 | +11.39 | 1.079 |

</details>

<details>
<summary>Methods and data</summary>

We reused the development fits for the 2015–18 continuous NHANES waves. For the audit we used the [same three exclusions](new-lab.md#what-if-we-also-lose-training-data) in turn. We removed every development record with a matching wave or source before fitting the reconstruction for that block. This removes training data as well as local calibration. Both samples have been used before. The component counts stayed fixed throughout. The richer estimates can still have missing measurements, so these checks measure agreement with a richer record. They cannot establish anyone's true biological age.

Both versions used adjusted empirical pairing, equal participant weights and 16 slices of the conditional distribution of age and component given the visible measurements. Each slice supplied 128 profiles. We calculated combined biomarkers from each profile's underlying readings and averaged the ages of the applicable profiles. The personal estimates used neither the participant’s chronological age nor mortality outcomes. We kept the published scoring curves, weights and conversion unchanged.

Use the private inputs and original panels from the [two-component test](new-lab.md) and the [saved mixture fits](components.md). The [reconstruction code and equations](https://github.com/nopara73/LongevityWorldClock/tree/20ebdfdefa19bec04a6d2df5893d0207bb4009b1) were frozen for this experiment. Run the [comparison](../new_lab.py) with one BLAS thread.

```powershell
python -m studies.reconstruction.new_lab $out $private $report --compare
```

[Group results](new-lab-cv.csv) · [Coverage and errors](new-lab-cv-coverage.csv) · [Training exclusions](new-lab-cv-splits.csv) · [Compatible predictors](new-lab-cv-support.csv)

In the group results, `original_all` freezes the original groups before excluding unscorable records. `original` recomputes those cut points on common records. `two` uses the two-component estimates without local data and `regrouped` lets each method define its own groups. `fixed` keeps the original richer estimate, while `own` reveals the readings under the same method used to estimate the partial record. The error differences use the two-component version without local data as the baseline.

</details>
