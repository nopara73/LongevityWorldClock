# Technical appendix · The reference scale

[Work through the calculation without code](years.md) · [Reproduction](reproduce.md)

## Whose scores count?

The mortality equations draw on [several study populations](cohorts.md) at ages 20–79. For conversion we use one country's survey series to avoid a changing mix of countries across ages. The reference includes all partitions of NHANES III and 1999–2018 and adds 18- and 19-year-olds from these surveys. It uses score distributions without looking at who died. We use examination age in completed years when available and the released interview age otherwise. We require mortality linkage and at least one reading in the corresponding full candidate panel. People who turned 20 between interview and examination enter the 20–79 group when examination months are known. For the older-age check we require an exact examination age below the survey's top-coded category.

A single estimate per person would suppress variation within each age group. We let each respondent contribute **1,024 possible complete profiles**, each with one 1,024th of that person’s weight. We draw missing measurements together using the person’s observed tests and examination age. We preserve actual readings. A complete panel has the same score in all 1,024 profiles.

**We condition on age when drawing missing values for the population reference.** The calculator requires every reading in the [selected equation](measurements.md). It looks up the resulting score on the fixed scale. It has no age input and never fills in a missing test for a user. When comparing visits over time, recompute both readings with the same release.

Divide each examination weight by its mean for the same survey wave and sex in the 20–79 sample used for scoring. Within each completed age normalize these weights to sum to one. This gives equal weight to each age regardless of how many people were surveyed. The result describes a constructed population with equal weight per year.

## How we reconstruct the population

We fit separate [survey models](../lwc/reference_draws.py) by sex. In development we regress each available standardized test on study wave and a [regularized age curve](fitting.md#fit-two-correlation-matrices-on-each-training-sample) with six evenly spaced knots from 20 to 79. Wave intercepts are averaged with the training weights for that test. Outside the development age range of a particular test we use its nearest fitted endpoint. The 18- and 19-year-olds keep their actual measurements and age groups. These estimates assume relationships between measurements carry over to surveys that lack a test.

Let $O$ denote observed predictors and $M$ missing terms in the equation. We use the [completed age- and wave-adjusted correlation matrix](fitting.md) $R$. Subtract the fitted age mean from each observed predictor and divide by its residual standard deviation to obtain $u_O$. The joint draws use

```math
\begin{aligned}
B &= (R_{OO}+0.05I)^{-1}R_{OM} \\
u_M &\sim \mathcal N\!\left(B^\top u_O,\ R_{MM}-R_{MO}B\right).
\end{aligned}
```

We restore residual scales and age means, then invert the training transformations. Observed measurements enter the nonlinear score directly. The predictor caps used for estimating missing tests do not cap measured terms in the score. We retain recorded ingredients and recompute shared terms when their inputs are known. For example, an arm circumference in centimetres and a triceps skinfold in millimetres imply an arm muscle circumference of arm circumference minus π times skinfold divided by ten. If both QT and corrected QT appear, their ratio implies a heart rate on that ECG. We check its range independently of the pulse measured at the wrist.

We restrict simulated readings to their training ranges. When one ingredient in a linear combination is known, we intersect the missing ingredient’s range with the interval allowed by that combination. For instance, a large measured arm circumference can require a large triceps skinfold to keep the calculated muscle circumference within its observed range. An ordinary draw can have almost no chance of landing inside the range for a sparsely measured test such as prothrombin time. For each participant we identify the direct reading whose conditional mean lies furthest outside its range in standard deviation units. If there is one, we sample it from the corresponding truncated normal distribution. We shift the other proposals by their conditional regression on that draw, preserving the joint distribution. We do this for only one reading per person. We then check all bounds together, including limits on implied ingredients, and reject conflicting profiles such as a first-second exhalation greater than the full forced volume.

Occasionally a recorded ingredient forces a calculated index outside its training range for **every** allowed value of a missing ingredient. We keep the measured result and the bounds on the missing ingredient. Only the affected index can use its [tapered curve beyond the training range](measurements.md). We count these cases separately in the reference checks.

We simulate equation terms. Some imply a raw ingredient that has no separate term. The checks enforce selected identities and limits. They cannot guarantee that all simulated readings could have occurred together. The [individual measurement audit](measurements.md) lists the readings the calculator requires.

For respondent $i$ at age $a$ let $w_i$ be the weight normalized within that age. With $D=1{,}024$ and complete profile scores $S_{id}$, the reference fraction below a given score is

```math
\widehat{F}_a(s) = \sum_{i\text{ at }a}\frac{w_i}{D}\sum_{d=1}^{D} \mathbf{1}\{S_{id}<s\}.
```

The draws approximate a distribution. They do not increase the number of independent people. This calculation assumes the development relationships apply when tests are missing. Screening practices, illness or differences between surveys can violate that assumption.

## Projecting from age 80

We regress the annual median of the reference score distributions on age from 55 through 79, weighting each year equally. To represent age 80, take the profiles for people aged 70–79, give each year a tenth of the weight and shift each score from the midpoint of its year to 80 using that slope. From 80 onward, move this entire distribution upward at the same rate. This assumes a constant spread. A nonpositive slope stops the calculation. There is no upper age cap.

Let $s$ be the personal score, $\widehat{F}_a(s)$ the weighted fraction with scores strictly below $s$ at age $a$, $b$ the annual slope and $X_{80}$ the shifted distribution. We use the distribution at completed age $a$ throughout $[a,a+1)$ until 80. For later ages the score distribution is $X_{80}+b(a-80)$. Integrating this fraction over the projected ages gives a simple formula.

```math
\begin{aligned}
A(s) &= 18 + \int_{18}^{\infty} \widehat{F}_a(s)\,\mathrm{d}a \\
     &= 18 + \sum_{a=18}^{79} \widehat{F}_a(s) + \frac{\mathbb E[\max(0,s-X_{80})]}{b}.
\end{aligned}
```

Someone with an age-80 reference score $x$ contributes until the projected score catches up with $s$. That takes $(s-x)/b$ years if $x<s$ and zero otherwise. This explains why the projection can contribute even to a reading below 80.

## Recovery when observations are hidden

The [masking check](../lwc/reference_checks.py) used people with complete results for the tested terms. We borrowed patterns of missing readings from development participants of the same sex. We sampled in proportion to survey weight times a Gaussian weight on the age difference with a standard deviation of six years. We hid derived copies too, including related spirometry and glucose readings. We reconstructed the reference on these same internal holdout participants 32 times. Each simulation used 128 draws per person per repetition. The point estimate used one expected score. Basic draws used other measurements alone. The age-informed draws also used the survey participant’s age.

If no one had the full panel, we used the largest subset observed together in US development data, favoring the most common pattern among ties. We kept its fitted coefficients. This check can only address the terms we could observe. See the [worked analysis](years.md).

At each of 100 development score percentiles we summed age-specific fractions below that score and compared them with sums calculated from known readings. We averaged the absolute errors across thresholds and repetitions. This measures error in the population distribution. There is no independently observed true biological age.

Where all ages were covered, we tested the upper end by refitting the slope in each simulation. The probe score corresponded to 100 years on the single-estimate reference for a complete panel, or to the 99.5th development percentile for a subset. We compared projected distributions with measured terms in people examined after 79 using their observed age mix.

## Reproduce the conversion

The [reference calculation](../lwc/reference.py) uses 2,000 [paired survey bootstrap replicates](../lwc/reference_ci.py). Within each survey stratum containing $n$ primary sampling units we draw $n-1$ with replacement and multiply each unit’s original weight by its draw count and $n/(n-1)$, following [Rao, Wu and Yue](https://www150.statcan.gc.ca/n1/en/pub/12-001-x/1992002/article/14486-eng.pdf). Each replicate rebuilds the annual distributions and slope with the mortality equations, fitted age curves, simulated draws and wave weight divisors fixed. Every profile belonging to a participant gets the same survey multiplier. We use the same resampled people for the point and age-informed estimates. The [pointwise 95% intervals](../results/reference.json) describe sampling uncertainty in group medians and slopes. They exclude uncertainty in model selection, individual measurement error and the choice of projection.

The [scorer](../lwc/years.py) interpolates the [men’s](../results/years-men.json) or [women’s](../results/years-women.json) table every 0.0005 score units. It returns 18 at the lower end and continues with slope $1/b$ above the final knot. The release records the maximum interpolation discrepancy for each sex in the reference analysis. We compare unrounded scores and year values before display rounding. A check on rank preservation tells us nothing about the accuracy of an individual year label.
