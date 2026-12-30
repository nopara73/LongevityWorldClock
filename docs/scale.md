# Technical appendix · The reference scale

[Work through the calculation without code](years.md) · [Reproduction](reproduce.md)

## Whose scores count?

The mortality equations draw on [several study populations](cohorts.md) at ages 20–79. For conversion we use one country's survey series to avoid a changing mix of countries across ages. The reference includes all partitions of NHANES III and 1999–2018 and adds 18- and 19-year-olds from these surveys. It uses score distributions without looking at who died. We use examination age in completed years when available and the released interview age otherwise. We require mortality linkage and at least one reading in the corresponding full candidate panel. People who turned 20 between interview and examination enter the 20–79 group when examination months are known. For the older-age check we require an exact examination age below the survey's top-coded category.

A single estimate per person would suppress variation within each age group. We let each respondent contribute **1,024 possible complete profiles**, each with one 1,024th of that person’s weight. We draw missing measurements together using the person’s observed tests and examination age. We preserve actual readings. A complete panel has the same score in all 1,024 profiles.

**We condition on age when drawing missing values for the population reference.** For personal scores we [estimate missing contributions](missing.md) from the measured terms without using age. The calculator looks up that score on the fixed reference scale. When comparing visits over time, recompute both scores with the same release.

Divide each examination weight by its mean for the same survey wave and sex in the 20–79 sample used for scoring. Within each completed age normalize these weights to sum to one. This gives equal weight to each age regardless of how many people were surveyed. The result describes a constructed population with equal weight per year.

## How we reconstruct the population

We fit separate [survey models](../lwc/reference_draws.py) by sex. In development we regress each available standardized test on study wave and a [regularized age curve](fitting.md#conversion-to-years) with six evenly spaced knots from 20 to 79. Wave intercepts are averaged with the training weights for that test. Outside the development age range of a particular test we use its nearest fitted endpoint. The 18- and 19-year-olds keep their actual measurements and age groups. These estimates assume relationships between measurements carry over to surveys that lack a test.

Let $O$ denote observed predictors and $M$ missing terms in the equation. We use the [completed age- and wave-adjusted correlation matrix](fitting.md) $R$. Subtract the fitted age mean from each observed predictor and divide by its residual standard deviation to obtain $u_O$. The joint draws use

```math
\begin{aligned}
B &= (R_{OO}+0.05I)^{-1}R_{OM} \\
u_M &\sim \mathcal N\!\left(B^\top u_O,\ R_{MM}-R_{MO}B\right).
\end{aligned}
```

We restore residual scales and age means, then invert the training transformations. Observed measurements enter the nonlinear score directly. The predictor caps used for estimating missing tests do not cap measured terms in the score. We retain recorded ingredients and recompute shared terms when their inputs are known. For example, an arm circumference in centimetres and a triceps skinfold in millimetres imply an arm muscle circumference of arm circumference minus π times skinfold divided by ten.

For missing values we [enforce shared inputs](../lwc/combined_study.py) where possible. For example, the sum of the best grip in each hand must lie between the stronger grip and twice that grip. When both are missing, drawing the difference first lets the sampler find valid combinations even when very few draws would otherwise qualify. We keep observed values fixed. These checks cannot establish that anyone had the simulated combination.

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

## Sensitivity to the projection

[Compare three choices of starting age](sensitivity.md) for estimating the trend.

## Recovery when observations are hidden

The [masking study](risk-curves.md) tests how well we recover missing contributions from the available measurements. It holds the reference scale fixed. No participant supplied every reading, so it cannot establish the accuracy of a reconstructed age for a fully measured profile. The [comparison model’s recovery analysis](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-29.1/docs/scale.md#recovery-when-observations-are-hidden) used its own measurement set.

## Reproduce the conversion

The [reference calculation](../lwc/combined_study.py) uses 2,000 [paired survey bootstrap replicates](../lwc/reference_ci.py). Within each survey stratum containing $n$ primary sampling units we draw $n-1$ with replacement and multiply each unit’s original weight by its draw count and $n/(n-1)$, following [Rao, Wu and Yue](https://www150.statcan.gc.ca/n1/en/pub/12-001-x/1992002/article/14486-eng.pdf). Each replicate rebuilds the annual distributions and slope with the mortality equations, fitted age curves, simulated draws and wave weight divisors fixed. Every profile belonging to a participant gets the same survey multiplier. We use the same resampled people for the point and age-informed estimates. The [pointwise 95% intervals](years.md) describe sampling uncertainty in group medians and slopes. They exclude uncertainty in model selection, individual measurement error and the choice of projection.

The [scorer](../lwc/years.py) interpolates the [men’s](../studies/scoring/men.json) or [women’s](../studies/scoring/women.json) table every 0.0005 score units. It returns 18 at the lower end and continues with slope $1/b$ above the final knot. The release records the maximum interpolation discrepancy for each sex in the reference analysis. We compare unrounded scores and year values before display rounding. A check on rank preservation tells us nothing about the accuracy of an individual year label.
