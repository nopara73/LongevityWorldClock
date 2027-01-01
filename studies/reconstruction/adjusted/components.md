# Would more groups of profiles reduce the bias?

**The improvement held at the younger end. At the older end it depended on who we compared.** We kept method 2 and varied the number of components in its mixture. Two components per sex remain the working choice. The cross-validated alternative of three for men and five for women remains under consideration.

We tested those choices on the same 1,535 men and 2,660 women in the [separate audit](four-way.md). Both versions scored everyone. The published clocks are unchanged.

This comparison uses other people's visible readings from the same setting. We also tested [both versions without those readings](new-lab-cv.md).

## What happened to the same people?

We kept the original groups from the four-way comparison. Each version estimated age with the available panels, then again after we revealed the hidden ones. Positive numbers mean that restoring real readings made people score older on average. Ideally the change would be zero and the slope below 80 would be 1.

| Sex | Components | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | 2 | −1.50 | −1.88 | +3.74 | 1.030 |
| Men | 3 | −1.02 | −1.57 | +3.74 | 1.019 |
| Women | 2 | −1.39 | −0.88 | +2.70 | 1.039 |
| Women | 5 | −1.05 | −0.71 | +2.33 | 1.031 |

The oldest tenth of men barely changed. The average shift fell by 0.37 years in the oldest tenth of women. For estimates from 35 to under 45 it moved closer to zero for both sexes.

### Did changing the richer estimate explain this?

We held the groups and the original richer estimates fixed. The gap in the youngest tenth went from −0.53 to +0.10 years in men and from −0.98 to −0.47 in women. In the highest tenth it went from +1.47 to +1.43 in men and from +1.27 to +0.69 in women. This confirms the smaller gaps at the younger end even with a common target.

The slope below 80 was less convincing. With that same fixed target it moved farther from 1, from 0.970 to 0.957 in men and from 0.967 to 0.939 in women. Both sides of the original comparison depend on the reconstruction.

## What if we let each version pick its own groups?

| Sex | Components | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | 2 | −1.08 | −1.10 | +2.34 | 1.042 |
| Men | 3 | −0.22 | −0.69 | +2.78 | 1.029 |
| Women | 2 | −1.19 | −0.53 | +3.19 | 1.059 |
| Women | 5 | −0.47 | −0.47 | +3.27 | 1.040 |

The larger mixtures reduced the average shift in the lowest tenth again. In the highest tenth the shift grew in both sexes. The two versions shared 147 of 154 men and 248 of 266 women in that group.

<details>
<summary>Keep the groups from the two-component version instead</summary>

| Sex | Components | Lowest tenth | 35 to under 45 | Highest tenth | Slope below 80 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | 2 | −1.08 | −1.10 | +2.34 | 1.042 |
| Men | 3 | −0.59 | −0.81 | +2.50 | 1.025 |
| Women | 2 | −1.19 | −0.53 | +3.19 | 1.059 |
| Women | 5 | −0.91 | −0.46 | +2.99 | 1.052 |

</details>

## How accurate were the individual estimates?

| Sex | Components | Association recovered | Error against fixed target | Absolute change on reveal | Inside range | Width |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | 2 | 66.3% | 9.676 | 10.116 | 96.8% | 52.9 |
| Men | 3 | 68.8% | 9.646 | 10.131 | 96.7% | 53.0 |
| Women | 2 | 67.1% | 10.442 | 10.779 | 95.7% | 62.4 |
| Women | 5 | 70.8% | 10.457 | 10.841 | 95.9% | 62.6 |

Association recovered measures how much of the observed relationship between visible and hidden contributions to the mortality score the reconstruction captured. It improved in both sexes. Direct errors in the hidden contributions also fell slightly.

Against the original richer estimate, average absolute error fell by 0.030 years in men and rose by 0.015 in women. Using each version's own richer result, the average absolute movement grew slightly in both sexes. The last two columns show how often the central 90% range contained the fixed target and the average width in years.

## What we tested

The [chosen reconstruction](four-way.md) estimates local measurement distributions and allows two overlapping groups of profiles per sex. We varied only the number of groups in that mixture. Both versions used the same procedures, eligible readings, panel masks, donor pairing, local pooling, integration over age and 2,048 possible profiles per record. We kept the mortality equations and age lookup fixed. Neither version used weights based on curve contributions.

The [audit code](../components.py) reuses the two-component estimates from the four-way comparison. It checks the local pooling weights against that run before saving each result. A survey wave and source stand in for a lab. The comparison still relies on visible readings from other sampling units. It cannot establish how the method performs at a new lab.

The audit participants were outside reconstruction training. The same records had already been used for other checks, including the four-way comparison. Neither version has access to a fully observed target. The [full results](components.csv) include each version’s own estimate after the reveal and a common target from the original reconstruction with all available readings. The [coverage table](component-coverage.csv) includes unscorable cases and direct errors in the contributions of hidden measurements.

<details>
<summary>How the component counts were chosen and reproduced</summary>

We used counts chosen in a separate development experiment. The choice used three folds by sex. Families or sampling units stayed together within wave. The experiment hid panels once and predicted the hidden measurements from the visible ones. It used conditional log density per hidden normalized reading, integrating over development ages and components. It did not optimize age bias.

The development experiment reported 329,435 hidden readings in 29,136 men and 398,031 in 33,822 women. It evaluated one through four components in men and one through six in women. The audit used the selected counts of three and five without repeating the search or adjusting them to the audit results.

We fitted each challenger on all development participants of that sex with usable inputs. The [mixture fit](../alternatives.py) starts with equal probabilities, zero means and covariance multipliers spaced evenly from 0.65 through 1.35. After 70 iterations the probabilities matched the development experiment to five decimal places.

- Men had probabilities of 0.42498, 0.39566 and 0.17936.
- Women had probabilities of 0.22300, 0.30606, 0.22917, 0.08841 and 0.15335.

Use the private inputs and saved baseline and two-component results from the [four-way comparison](four-way.md#how-to-read-the-comparison). Run the following command with one BLAS thread to fit the challengers and reproduce the audit.

```powershell
python -m studies.reconstruction.components $out $private $report
```

</details>
