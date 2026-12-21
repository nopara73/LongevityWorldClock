# How the clock counts years

Imagine a room for every adult age, starting at 18. Each room holds the same number of people of your sex. A lower mortality score predicts a better outcome. If 40% of the people in one room score lower than you, that room adds 0.4 years to your reading. Add up the fractions, then add 18.

**A reading of 45 means those fractions add up to 27.** The 27 can come from many rooms. People of different ages often have similar scores, especially in early adulthood. Nobody needs to find a unique age at which the median equals your score. You supply only the measurements in the [men’s](men.md) or [women’s](women.md) formula.

| Unitless score | Men, years | Women, years |
|---:|---:|---:|
| −0.22 | 19.9 | 20.4 |
| 0.85 | 73.6 | 74.6 |
| 1.00 | 79.2 | 81.4 |
| 1.20 | 86.6 | 90.5 |

These are illustrations within each equation. Male and female scores have separate scales. Biological age here is an experimental position in a reference population. A ten-year difference tells us neither how long someone will live nor what an intervention would accomplish.

## Whose scores count?

We fit the mortality equations at ages 20–79. The current curves use the reference method adopted in [v2026-12-21.2](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.2). The descriptive reference includes all three survey partitions and adds the 18- and 19-year-olds from the same surveys. The conversion uses the score distributions without looking at who died. We use examination age in completed years when available and the released interview age otherwise. The boundary groups require the same mortality linkage and at least one candidate measurement. People who turned 20 between their interview and exam were outside the original interview window and the younger check.

| Ages 18–79 | People | All inputs measured | Estimated share of model terms |
|---|---:|---:|---:|
| Men | 32,858 | 0 | 36.7% |
| Women | 35,560 | 2,574 | 28.9% |

### Why one score per survey participant was a problem

Suppose two men took the same blood tests and neither had his grip tested. A single expected grip contribution can make them look nearly identical. If we had measured both men, one might have had a much stronger grip. Giving each man just his expected score can understate the variation in the population. Extreme readings are especially sensitive to this.

The [first reference](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.1) used one score per respondent. We now let each respondent contribute **1,024 possible complete profiles**, each with one 1,024th of that person’s weight. We draw missing measurements together using the person’s observed tests and examination age. We preserve actual readings. A complete panel has the same score in all 1,024 profiles.

**We use age to estimate missing tests only when building the population reference.** The calculator requires all 15 measurements for men or all nine for women. It looks up the resulting score on the fixed scale. It has no age input and never fills in a missing test for a user. When comparing visits over time, recompute both readings with the same release.

Divide each examination weight by its mean for the same survey wave and sex in the original 20–79 sample used for scoring. Within each completed age normalize these weights to sum to one. This gives equal weight to each age regardless of how many people were surveyed. The result describes a constructed population with equal weight per year.

## How we reconstruct the population

We fit two separate [survey models](../lwc/reference_draws.py), one per sex. In the original development participants we regress each available standardized test on survey wave and a natural cubic age curve with six evenly spaced knots from 20 to 79. We average wave intercepts using the training weights for that test. The 18- and 19-year-olds keep their actual measurements and their own age groups. For the missing tests we use the age-20 fitted mean because development starts at 20.

Let $O$ denote observed predictors and $M$ missing terms in the equation. We use the [completed age- and wave-adjusted correlation matrix](model.md) $R$. Subtract the fitted age mean from each observed predictor and divide by its residual standard deviation to obtain $u_O$. The joint draws use

```math
\begin{aligned}
B &= (R_{OO}+0.05I)^{-1}R_{OM} \\
u_M &\sim \mathcal N\!\left(B^\top u_O,\ R_{MM}-R_{MO}B\right).
\end{aligned}
```

We restore residual scales and age means, then invert the training transformations. Observed measurements enter the nonlinear score directly. The predictor caps used for estimating missing tests do not cap measured terms in the score. We keep a single body mass for grip divided by mass and waist divided by the square root of mass. We use a measured thigh circumference for waist divided by thigh when available. We redraw the entire simulated vector when a simulated term would exceed training support or when simulated FEV₁ exceeds measured forced vital capacity.

For respondent $i$ at age $a$ let $w_i$ be the weight normalized within that age. With $D=1{,}024$ and complete profile scores $S_{id}$, the reference fraction below a given score is

```math
\widehat{F}_a(s) = \sum_{i\text{ at }a}\frac{w_i}{D}\sum_{d=1}^{D} \mathbf{1}\{S_{id}<s\}.
```

The draws approximate a distribution. They do not increase the number of independent people. This calculation assumes the development relationships apply when tests are missing. Screening practices, illness or differences between surveys can violate that assumption.

## How much did changing the curves move the readings?

We [replayed the previous version](../results/reference.json) and rebuilt both scales with the revised curves. Each participant kept the same observed measurements. We scored the same people twice, using the matching conversion for each equation. Below, each age from 18 to 79 has the same total weight. The percentiles describe variation in the changes across people.

| Survey scores | Median absolute change | Middle 90% of signed changes | Median change in the previous top 5% |
|---|---:|---:|---:|
| Men | 0.77 y | −2.57 to +2.05 y | −2.67 y |
| Women | 1.50 y | −3.20 to +3.55 y | +0.41 y |

Most study scores use estimates for missing tests. Among 2,574 women with all inputs in range, the median absolute change was 1.48 years. No man had all inputs. For a comparison of the fitted curves and mortality predictions, see the [curve checks](curves.md).

## What if the population reference used one score per person?

This separate sensitivity analysis holds the **current** equation fixed. We invert a hypothetical lookup built from one estimated score per person and apply the age-informed reference to that score. A reading of 18 can represent a range of scores. The [paired estimates](../results/reference.json) use the upper end of flat sections. Each interval below is for the change in years.

| Single estimate | Men, age-informed | Men, change (95% CI) | Women, age-informed | Women, change (95% CI) |
|---:|---:|---:|---:|---:|
| 20 | 21.72 | +1.72 (+1.60 to +1.84) | 20.84 | +0.84 (+0.76 to +0.92) |
| 60 | 58.63 | −1.37 (−1.66 to −1.18) | 58.22 | −1.78 (−2.07 to −1.40) |
| 100 | 89.98 | −10.02 (−12.88 to −9.15) | 91.92 | −8.08 (−9.73 to −5.83) |
| 120 | 105.31 | −14.69 (−19.37 to −13.35) | 108.26 | −11.74 (−14.31 to −8.13) |

Among fixed study scores at ages 18–79, the median absolute difference between these methods was 1.46 years in men and 0.96 in women. A difference in reference years by itself says nothing about a change in health.

## What happens above 79?

A final room at 79 would limit the sum to 62 and the clock to 80. We keep adding rooms. We estimate the upward trend in the annual median profile score from ages 55 through 79, giving each age equal weight. The estimated annual increase in score units is 0.02629 (95% interval 0.02478–0.02777) in men and 0.02220 (95% interval 0.02035–0.02394) in women. A steeper trend reaches a given high score sooner.

To represent age 80, take the profiles for people aged 70–79, give each year a tenth of the weight and shift each score from the midpoint of its year to 80 using that slope. From 80 onward, move this entire distribution upward at the same rate. This assumes a constant spread. A nonpositive slope stops the calculation. There is no upper age cap. A person in their 80s may score well below 80. The clock never sees their age.

Let $s$ be the personal score, $\widehat{F}_a(s)$ the weighted fraction with scores strictly below $s$ at age $a$, $b$ the annual slope and $X_{80}$ the shifted distribution. We use the distribution at completed age $a$ throughout $[a,a+1)$ until 80. For later ages the score distribution is $X_{80}+b(a-80)$. Integrating the fraction in the projected rooms gives a simple formula.

```math
\begin{aligned}
A(s) &= 18 + \int_{18}^{\infty} \widehat{F}_a(s)\,\mathrm{d}a \\
     &= 18 + \sum_{a=18}^{79} \widehat{F}_a(s) + \frac{\mathbb E[\max(0,s-X_{80})]}{b}.
\end{aligned}
```

Someone with an age-80 reference score $x$ contributes until the projected score catches up with $s$. That takes $(s-x)/b$ years if $x<s$ and zero otherwise. This explains why the projection can contribute even to a reading below 80. Raising the projection slope shortens that time.

| For a score of 1.00 | Men, years | Women, years |
|---|---:|---:|
| Published trend, ages 55–79 | 79.2 | 81.4 |
| Refit over 50–79 | 79.5 | 82.0 |
| Refit over 65–79 | 78.2 | 81.0 |
| Half the published slope | 88.0 | 94.0 |
| One and a half times the slope | 76.4 | 77.3 |

The last two rows deliberately vary the slope to test the assumption. At high scores, even precise rankings can correspond to very uncertain numbers of years. These projections have no interpretation as attainable human ages.

## Could we recover a measured reference?

The [masking check](../lwc/reference_checks.py) used people with complete results for the tested terms. We hid sets of tests using the availability patterns of other participants of the same sex and age in development. We hid derived copies too, including related spirometry and glucose readings. We reconstructed the reference on these same internal holdout participants 32 times. Each simulation used 128 draws per person per repetition. The point estimate used one expected score. Basic draws used other measurements alone. The age-informed draws also used the survey participant’s age.

At each of 100 development score percentiles we summed the age-specific fractions below the score. We compared those sums with the ones computed from the same people's known readings. The table gives the mean absolute error over thresholds and repetitions, in years contributed by represented groups. **It measures recovery of a reference distribution. It cannot measure the error in a person's true biological age.**

| Panel | People | Ages represented | Terms hidden | Point estimate | Basic | Age-informed |
|---|---:|---:|---:|---:|---:|---:|
| Men, 11 terms from 12 readings | 1,854 | 60 | 17.9% | 1.009 | 0.628 | 0.564 |
| Men, 13 terms from 13 readings | 280 | 47 | 31.7% | 1.639 | 0.908 | 0.752 |
| Women, all eight terms from nine readings | 764 | 60 | 26.2% | 1.259 | 0.883 | 0.602 |

Only compare methods within a row. The 11-term subset omits grip, relative grip, sleep regularity and cystatin C. The 13-term subset omits cystatin C and CRP. Neither tests the full male score. We held the revised coefficients fixed throughout this check.

The table excludes the projection. When we also refitted the projection, the results were mixed. At the score labeled 100 on the female point-estimate scale, mean absolute error fell from 7.77 to 2.10 years with age-informed draws. Basic draws gave 8.45 years. Only one woman represented each of ages 78 and 79 in the holdout. At the 99.5th development percentile of the 11-term male score, basic draws did best at 7.67 years. The point estimate gave 17.62 and age-informed draws gave 13.33. We have no corresponding test of the complete male equation.

In a separate check we compared projected and observed percentages below the same score thresholds for people in their 80s, matching their survey-weighted age mix. Mean absolute disagreement fell from 2.13 to 1.09 percentage points among 162 men with 11 observed terms and from 4.80 to 1.50 among 81 women with all terms. These are small, selected groups. We added age to the reference after seeing the basic results. These exploratory comparisons reuse the same surveys and require independent validation.

## Checks at both ends

| Survey age | Men, median reading | Women, median reading |
|---|---:|---:|
| 18 | 30.9 | 36.2 |
| 19 | 30.0 | 38.3 |
| 20 | 31.6 | 35.7 |
| 80–84 | 72.6 | 75.1 |
| 85–89 | 80.9 | 83.9 |

The table applies the revised lookup to the revised age-free study scores, one per person. The projection slope instead uses the full set of simulated profiles. The floor is 18. The median at age 18 is higher because some people in older age groups have lower scores. Neither sex had complete measurements at ages 18–19. The reference uses these young adults, so this check cannot independently validate the conversion.

We kept exact ages in the 80s out of both the mortality fit and the reference. [NHANES III](https://wwwn.cdc.gov/nchs/data/nhanes3/1a/lab-acc.pdf) supplied ages 80–89 and [1999–2006](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/DEMO_D.htm) supplied ages 80–84. We required individual examination months below each survey’s age cutoff. We excluded privacy groups such as [80 and older from 2007 onward](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/DEMO_E.htm). Survey composition therefore differs between the two older groups.

| Group | People | Deaths | Same-age pairs | C-index (95% CI) |
|---|---:|---:|---:|---:|
| Men 18–19 | 2,301 | 51 | 6,638 | 0.493 (0.351–0.637) |
| Women 18–19 | 2,296 | 26 | 3,725 | 0.631 (0.500–0.745) |
| Men 80–89 | 999 | 956 | 24,561 | 0.591 (0.557–0.624) |
| Women 80–89 | 1,060 | 1,010 | 26,638 | 0.579 (0.554–0.603) |
| Women 80–89 with all inputs measured | 81 | 81 | 366 | 0.502 (0.342–0.663) |

The first four rows allow estimated terms. No man in the older check had the entire panel. The last row is a subset of the fourth. It is too small to establish useful discrimination with fully observed inputs. All comparisons use the [same survival rules](screen.md). Concordance tests ordering. It cannot verify that the year labels are accurate. No independent calibration at 90 or above is available here.

## Reproduce the conversion

The [reference calculation](../lwc/reference.py) uses 2,000 [paired survey bootstrap replicates](../lwc/reference_ci.py). Within each survey stratum containing $n$ primary sampling units we draw $n-1$ with replacement and multiply each unit’s original weight by its draw count and $n/(n-1)$, following [Rao, Wu and Yue](https://www150.statcan.gc.ca/n1/en/pub/12-001-x/1992002/article/14486-eng.pdf). Each replicate rebuilds the annual distributions and slope with the mortality equations, fitted age curves, simulated draws and wave weight divisors fixed. Every profile belonging to a participant gets the same survey multiplier. We use the same resampled people for the point and age-informed estimates. The [pointwise 95% intervals](../results/reference.json) describe sampling uncertainty in group medians and slopes. They exclude uncertainty in model selection, individual measurement error and the choice of projection.

The [scorer](../lwc/years.py) interpolates the [men’s](../results/years-men.json) or [women’s](../results/years-women.json) table every 0.0005 score units. It returns 18 at the lower end and continues with slope $1/b$ above the final knot. Across the reference and older check the largest absolute difference from the unrounded integral was 0.00062 years in men and 0.01096 in women. At full precision the conversion preserved all 63,805 internal and later-period comparison pairs. The ordering check says nothing about the accuracy of a year label.

[Return to the equations](../README.md)
