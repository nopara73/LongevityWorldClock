# How the calculation works

## Calibration

For a measured reading x, interpolate the [Step 13 score grid](../research/selection/curves.jsonl) linearly. Keep the endpoint value beyond its outermost grid point. Subtract the lowest fitted score within measured support and multiply by 365.25 divided by the selected follow-up in months. We keep the uncertainty penalty and every capacity plateau. Call the resulting number f.

For each biomarker, use only development pairs where both people have a measured result or a value calculated from measured ingredients. Apply the same rule inside every training fold. People with other missing tests still qualify. We require overlapping follow-up. The shorter interval must end in death before the other interval ends. Set D equal to f for the earlier death minus f for the other person. We fit each nonnegative multiplier w separately by minimizing the weighted average of log(1 + exp(−wD)). There is no intercept.

Within a study wave, each examination weight is divided by the wave average. Multiply both weights and then multiply by twice the modeled probability of the reverse order given age alone. The age model uses a continuous age spline estimated from development records. We use all usable follow-up here. The earlier duration search determined the shape, not which deaths could teach us its multiplier.

## Shared information

On the training sample, remove age and wave trends from the completed scores. Compute weighted correlations r. Each curve’s discount d is one divided by the sum of its squared correlations, including its correlation with itself. Its final coefficient is w × d divided by the sum of the discounts. Multiply that coefficient by the original annualized score. The analysis adjusts for age while learning these constants. Personal scoring uses the constants alone.

## Partial records

Transform each known biomarker to the development scale, using its logarithm where specified, and limit its influence on estimation to the fitted robust range. Direct contributions still use the original reading. Let O and M denote the known and missing positions in the correlation matrix R. With standardized known readings z, the missing part has mean and covariance

$$
B=(R_{OO}+0.05 I)^{-1}R_{OM},\qquad \mu=zB,\qquad V=R_{MM}-R_{MO}B.
$$

The diagonal addition stabilizes the solve for related measurements. Average each missing contribution using 13 normal quadrature points, transforming back and limiting estimated readings to development support. For the spread, jointly draw 10,000 vectors with that mean and covariance. This models relationships between terms, including derived ones. A lone ingredient that completes no term supplies no conditioning information. A simulated pair of terms need not agree exactly on a shared ingredient. See [what we could check](../studies/scoring/uncertainty.md).

## Number of readings

Given the covariance matrix of weighted contributions and their covariances with the total, take the subset unlocked by a proposed collection of readings. Regress the full score on this subset. At each step add the field that maximizes explained variance, breaking ties by field key. Relearn the order, estimation, multipliers, age adjustment and discounts in each development fold. Pool C-indices by comparable-pair weight. The original eligibility decisions and curve shapes stay fixed.

## Conversion to years

We place the score in the survey-weighted distribution for each completed age. Include ages 18–79 from NHANES III and continuous waves through 2018. Fit age trends in development and use them in the reference only. Draw related missing terms together, keeping measurements fixed, enforcing shared formulas where ingredients are available and rejecting incompatible draws. This step uses respondent ages. Individual scoring never does.

Sum the 62 fractions strictly below the score and add 18. From age 80, advance each distribution from ages 70–79 at the fitted median-score slope from ages 55–79. Integrate the projected fraction below the score and average the ten projections. The calculator interpolates the resulting scale at 0.0005 score intervals. Its upper continuation is linear.

[Equations and numerical evidence](../studies/scoring/README.md) · [Reproduce the calculation](../studies/scoring/reproduce.md)
