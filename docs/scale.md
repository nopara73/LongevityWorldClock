# Technical appendix · The reference scale

[Work through the calculation without code](years.md) · [Reproduction](reproduce.md)

## Whose scores count?

The mortality equations draw on [several study populations](cohorts.md) at ages 20–79. For the conversion we kept the [same US survey series](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.12) so the mix of countries would not change with age. The reference includes all partitions of NHANES III and 1999–2018 and adds 18- and 19-year-olds from these surveys. It uses score distributions without looking at who died. We use examination age in completed years when available and the released interview age otherwise. Boundary groups require mortality linkage and at least one candidate. Participants who turned 20 between interview and examination were outside both the original interview window and the younger check.

The [first reference](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.1) used one score per respondent. We now let each respondent contribute **1,024 possible complete profiles**, each with one 1,024th of that person’s weight. We draw missing measurements together using the person’s observed tests and examination age. We preserve actual readings. A complete panel has the same score in all 1,024 profiles.

**We use age to estimate missing tests only when building the population reference.** The calculator requires every reading in the [selected equation](measurements.md). It looks up the resulting score on the fixed scale. It has no age input and never fills in a missing test for a user. When comparing visits over time, recompute both readings with the same release.

Divide each examination weight by its mean for the same survey wave and sex in the original 20–79 sample used for scoring. Within each completed age normalize these weights to sum to one. This gives equal weight to each age regardless of how many people were surveyed. The result describes a constructed population with equal weight per year.

## How we reconstruct the population

We fit separate [survey models](../lwc/reference_draws.py) by sex. In the multi-study development participants we regress each available standardized test on survey wave and a natural cubic age curve with six evenly spaced knots from 20 to 79. We average wave intercepts using the training weights for that test. Outside the observed development ages of a particular test we use its nearest fitted endpoint. This only affects the estimation of missing results. The 18- and 19-year-olds keep their actual measurements and age groups. Every woman in the US reference needed estimated ESR, which was only available in the first US survey in the development sample. Its transport across eras is untested.

Let $O$ denote observed predictors and $M$ missing terms in the equation. We use the [completed age- and wave-adjusted correlation matrix](fitting.md) $R$. Subtract the fitted age mean from each observed predictor and divide by its residual standard deviation to obtain $u_O$. The joint draws use

```math
\begin{aligned}
B &= (R_{OO}+0.05I)^{-1}R_{OM} \\
u_M &\sim \mathcal N\!\left(B^\top u_O,\ R_{MM}-R_{MO}B\right).
\end{aligned}
```

We restore residual scales and age means, then invert the training transformations. Observed measurements enter the nonlinear score directly. The predictor caps used for estimating missing tests do not cap measured terms in the score. For waist divided by thigh, use the measured thigh when it is available. Preserve the identity linking FEV₁, forced vital capacity and their ratio in the men’s simulations. Redraw the missing values together if a simulated term exceeds training support or FEV₁ exceeds total forced capacity.

For respondent $i$ at age $a$ let $w_i$ be the weight normalized within that age. With $D=1{,}024$ and complete profile scores $S_{id}$, the reference fraction below a given score is

```math
\widehat{F}_a(s) = \sum_{i\text{ at }a}\frac{w_i}{D}\sum_{d=1}^{D} \mathbf{1}\{S_{id}<s\}.
```

The draws approximate a distribution. They do not increase the number of independent people. This calculation assumes the development relationships apply when tests are missing. Screening practices, illness or differences between surveys can violate that assumption.

## Projecting from age 80

We regress the annual median of the reference score distributions on age from 55 through 79, weighting each year equally. To represent age 80, take the profiles for people aged 70–79, give each year a tenth of the weight and shift each score from the midpoint of its year to 80 using that slope. From 80 onward, move this entire distribution upward at the same rate. This assumes a constant spread. A nonpositive slope stops the calculation. There is no upper age cap.

Let $s$ be the personal score, $\widehat{F}_a(s)$ the weighted fraction with scores strictly below $s$ at age $a$, $b$ the annual slope and $X_{80}$ the shifted distribution. We use the distribution at completed age $a$ throughout $[a,a+1)$ until 80. For later ages the score distribution is $X_{80}+b(a-80)$. Integrating the fraction in the projected rooms gives a simple formula.

```math
\begin{aligned}
A(s) &= 18 + \int_{18}^{\infty} \widehat{F}_a(s)\,\mathrm{d}a \\
     &= 18 + \sum_{a=18}^{79} \widehat{F}_a(s) + \frac{\mathbb E[\max(0,s-X_{80})]}{b}.
\end{aligned}
```

Someone with an age-80 reference score $x$ contributes until the projected score catches up with $s$. That takes $(s-x)/b$ years if $x<s$ and zero otherwise. This explains why the projection can contribute even to a reading below 80.

## Recovery when observations are hidden

The [masking check](../lwc/reference_checks.py) used people with complete results for the tested terms. We hid sets of tests using the availability patterns of other participants of the same sex and age in development. We hid derived copies too, including related spirometry and glucose readings. We reconstructed the reference on these same internal holdout participants 32 times. Each simulation used 128 draws per person per repetition. The point estimate used one expected score. Basic draws used other measurements alone. The age-informed draws also used the survey participant’s age.

We could check the full panel in men. In women we used the [largest subset measured together](years.md), chosen using development availability alone. This left out erythrocyte sedimentation rate. No woman had all inputs measured together. At each of 100 development score percentiles we summed age-specific fractions below that score and compared them with sums calculated from the known readings. The table gives mean absolute error over thresholds and repetitions. This measures error in a distribution. The clock has no independently observed true biological age.

For the projection check we used the score corresponding to 100 years under point estimation in men. For the partial women’s score there is no published scale, so we used its 99.5th percentile in development. The errors cannot be compared directly across sexes. See the [worked analysis](years.md).

## Reproduce the conversion

The [reference calculation](../lwc/reference.py) uses 2,000 [paired survey bootstrap replicates](../lwc/reference_ci.py). Within each survey stratum containing $n$ primary sampling units we draw $n-1$ with replacement and multiply each unit’s original weight by its draw count and $n/(n-1)$, following [Rao, Wu and Yue](https://www150.statcan.gc.ca/n1/en/pub/12-001-x/1992002/article/14486-eng.pdf). Each replicate rebuilds the annual distributions and slope with the mortality equations, fitted age curves, simulated draws and wave weight divisors fixed. Every profile belonging to a participant gets the same survey multiplier. We use the same resampled people for the point and age-informed estimates. The [pointwise 95% intervals](../results/reference.json) describe sampling uncertainty in group medians and slopes. They exclude uncertainty in model selection, individual measurement error and the choice of projection.

The [scorer](../lwc/years.py) interpolates the [men’s](../results/years-men.json) or [women’s](../results/years-women.json) table every 0.0005 score units. It returns 18 at the lower end and continues with slope $1/b$ above the final knot. The release records the maximum interpolation discrepancy for each sex in the reference analysis. We compare unrounded scores and year values before display rounding. A check on rank preservation tells us nothing about the accuracy of an individual year label.
