# Estimate the risk ranking

> This page describes the [v2026-12-28.2 clock](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-28.2). For the current screening through Step 13, see the [survival study](../research/README.md).

The public model sums one fitted function per term. It can be evaluated with the selected measurements alone. A separate research procedure uses overlapping tests to estimate what could be missing in the survey. Its performance includes information from those auxiliary measurements.

## Which measurements count?

[Input definitions](../lwc/inputs.py) map each derived term to all its ingredients. A urine albumin-to-creatinine ratio costs two readings. Waist, hip and their ratio together cost two. The stronger-hand maximum and the combined sum together require two hand maxima. Repeated trials, sites or wearable minutes contribute to one reported quantity. The budget does not count visits, cost or difficulty.

The [panel comparison](model.md) counts eligible measurements, terms used in the model and the distinct readings they require. At [Step 2](filters.md) we counted different methods for the same target once. We documented the [protocols](assays.md) used for fitting, including the visit mean for blood pressure. We retained separate sampling contexts such as first morning and random urine. The [decision table](eligibility.md) describes which terms entered the search and how we handled deterministic transformations.

After these substitutions each remaining term enters the joint search. The [source audit](cohorts.md) checks the full list against the observed training data and the measurements used within each training split. No US survey membership is required. Every predictor must connect to the other measurements through people with observed readings. For example, we used upper arm circumference to help estimate the correlation between grip strength and thigh circumference in women. No woman in training had both measured. [Reconstruction checks](missing.md) quantify the errors when we hide known correlations.

## Fit two correlation matrices on each training sample

Transform right-skewed positive biomarkers by the natural logarithm as listed in [shapes.py](../lwc/shapes.py). Center and scale using weighted moments after capping only the values used to estimate these moments at the 0.5th and 99.5th percentiles. Preserve uncapped observed values in the mortality curves. For the covariance step use the capped standardized readings.

* The missing-input matrix for the **mortality comparisons** uses residuals from a weighted regression on wave indicators. Age never enters those conditional predictions.
* The grouping matrix additionally removes a natural cubic age trend with six equally spaced knots from 20 to 79. Some measurements were available for only five or six people in a training fold. To stop a flexible age curve from fitting each observation exactly, we penalized the squared deviation of each knot height from their mean with the weight of one average observation for that measurement. Study intercepts were unpenalized. The same rule applies to every term and both sexes. Only training participants learn these trends. The grouping and penalties are applied to the original standardized inputs. The scorer never subtracts the individual’s expected value at their age.

After the mortality equations were frozen, we used the second matrix again to build the [reference distributions](years.md). At that step only, we use the survey respondent’s age when estimating a missing measurement. Neither the mortality comparison nor the complete personal score uses this procedure.

Compute each Pearson correlation on people with both measurements and use Kish effective sample size $n_e=(\sum w)^2/\sum w^2$. Separate available cells can give an indefinite matrix. The [completion procedure](../lwc/reconstruct.py) uses repeated weighted gradient steps with projection onto the positive semidefinite cone. Correlations with data receive weight $n_e/(n_e+100)$. First use zero with weight 0.04 for unavailable cells. For absent pair $(i,j)$ and common observed neighbors $B$, form a regularized target

```math
\widehat r_{ij}=r_{iB}(R_{BB}+0.10I)^{-1}r_{Bj}.
```

Here $R$ comes from the preliminary projection. Clip the target to ±0.995 and repeat projection with target weight 0.20. If no common neighbors exist, the target is zero. At each finalization floor eigenvalues at 0.003 and renormalize the diagonal. This finite numerical scheme can slightly move measured correlations. It assumes shared measurements capture the residual association. A correlation never observed together cannot be uniquely inferred.

The men’s and women’s [hidden-edge](../results/hidden-men.json) [diagnostics](../results/hidden-women.json) hold out known entries in five random partitions and in pairs of domains. They compare completion against a simple positive-semidefinite projection and a zero target. These tests share participants across different edges.

## Use multiple factor analysis to control redundancy

Cluster on $1-|r|$ by complete linkage. Cut at $1-\sqrt{1/2}$. Every pair in a group therefore has squared correlation of at least one half in the completed matrix. Scale columns within group $g$ by $d_g=1/\sqrt{\lambda_{\max}(R_g)}$, the multiple factor analysis (MFA) normalization for standardized columns. Let $D$ contain these multipliers. Diagonalize $DRD=V\Lambda V^\top$ using the age-adjusted matrix, then let $A=DV$.

We use **all** MFA directions to shape the coefficient penalty. The penalization and sparse search are project-specific adaptations. A five-component score could still require dozens of measurements. [Men’s matrix and groups](../results/factors-men.json) · [Women’s matrix and groups](../results/factors-women.json)

## Estimate a separate mortality curve per term

[Step 12](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-28.2/docs/screen.md) asks whether one measurement is associated with survival after accounting for age. Here we fit all contributions together. We estimate how a measurement changes the score given the others. We re-estimate every coefficient. The [uncertainty score](../research/rms.md) describes one biomarker at a time. It supplies neither weights nor age inputs to the clock.

Fit a natural cubic spline on standardized transformed values. Default knots are the weighted 5th, 25th, 50th, 75th and 95th percentiles. Expand tight extremes to the 1st and 99th percentiles if needed. Skip interior knots within 0.15 standardized units of the previous or upper knot. Use a midpoint when no interior knot remains. The interior knot closest to zero is the reference, fixed to zero. This only sets the origin.

The outer derivative in the direction away from the data must be nonnegative. Continue from boundary $b$ with its height plus $a_b\tanh|z-b|$, where $a_b\geq0$. This preserves slope and second derivative at the join. It permits a plateau or increasing contribution in either tail. It prevents a lower score for ever more extreme tail values. Inside the central range a contribution can fall and then rise, but once it rises it cannot fall again.

On each interval the slope of the cubic $f$ is a quadratic. We express this derivative in the Bernstein basis. Its middle coefficient for left knot $k_j$ and interval width $w_j$ is

```math
d_j=f'(k_j)+\tfrac12 w_j f''(k_j).
```

The first and last $d_j$ equal the boundary slopes because the spline has zero curvature at both ends. The slope at each internal knot is a weighted average of the two neighboring coefficients. If the $d_j$ are nonpositive up to a split and nonnegative afterwards, the derivative can cross zero only from below. This also allows one-way curves and flat segments.

Within each training split we first fit all terms with just the endpoint constraints. For each term, pick the split that minimizes the sum of $w_j d_j^2$ over coefficients on the wrong side of zero. Then solve the same joint optimization with the chosen signs enforced. This is a heuristic for locating the split. We do not compare every combination of splits across terms. We [verify](../lwc/eligibility.py) the released coefficients at the knots, at each interior extremum of the derivative and in the tails. A reading that enters several terms can still have a more complicated total effect.

The minimum and maximum in the training sample describe where observations exist. For a valid measurement or derived ratio outside that interval, the public scorer uses the same bounded continuation as the research code and flags the extrapolation. It neither changes the supplied measurements nor fills an absent test. The term can add at most $a_b$ beyond the boundary height. A calculation beyond the observed range comes with no evidence of accuracy at that value.

This safeguard also limits what the clock can learn. A dip entirely below the first knot or above the last one cannot be located by changing the smoothing penalty. A flat tail means the formula stops distinguishing those values. It leaves their actual risks unresolved.

For an absent value in a study record estimate a conditional standard-normal mean and variance with $O$ the available predictors. Use the wave-adjusted correlation matrix $R$.

```math
\begin{aligned}
\mu_j &= R_{jO}(R_{OO}+0.05I)^{-1}z_O\\
\sigma_j^2 &= 1-R_{jO}(R_{OO}+0.05I)^{-1}R_{Oj}.
\end{aligned}
```

When no predictor is available use zero and one. Exclude people missing the entire candidate set from prediction. Integrate **the curve** against this distribution with 13-point Gauss–Hermite quadrature. Observed values are used directly. There is no mortality or age input in this transformation. The public scorer accepts only complete profiles.

## Optimize learning on comparable survival pairs

The individual screen estimates how much time people lived by a common cutoff. The combined equation has a different goal. It ranks the order of deaths over all usable follow-up. Within a sex and study wave, compare a death to everyone still under observation strictly beyond that time and already at risk. Omit tied times. A tied prediction earns half credit.

Use the product of sampling weights normalized within wave. Multiply by $2(1-p_{ij})$, where $p_{ij}$ is the chance that $i$ would die first given their ages and a death in that pair. We estimated it as $\operatorname{logistic}(\eta_i-\eta_j)$ with a wave-stratified proportional hazards model and a flexible curve of examination age. For a reversed order, the multiplier is $2p_{ij}$. Under a calibrated age model the two orders have equal expected weight, $2p_{ij}(1-p_{ij})$. If age alone predicts well after this adjustment, the model has left some age information in the comparison. See the [negative controls](sensitivity.md).

Fit the age model on each training split, then freeze the development estimate before opening either test sample. Never use that model to score a person.

For normalized pair weight $p_{ij}$ with $i$ dying earlier, and expected basis rows $H_i$, solve

```math
\min_{\beta}\ \sum_{ij}p_{ij}\log(1+\exp[-(H_i-H_j)\beta])
+\frac{1}{2}\beta^\top\left[\alpha(M+\rho K)+\frac{U}{4}\right]\beta .
```

This smooth loss approximates the ordering objective. The age-adjusted C-index chooses tuning settings. [The solver](../lwc/fit.py) uses L-BFGS-B with analytic gradients and the two slope bounds per curve.

* $K$ integrates the squared second derivative over each central interval, normalized by the total central span and $d_g^2$.
* $M$ shrinks low-variance MFA directions. For each basis vector let $L_j$ be its weighted linear projection onto the standardized capped reading. With $L$ formed by placing each $L_j$ on its own row and columns, the linear term is $L^\top A^{-\top}\operatorname{diag}(1+0.5/(\lambda+0.2))A^{-1}L$. Add the per-term residual basis covariance plus $0.01I$, divided by $d_g^2$.
* $U$ is a block-diagonal approximation to the conditional covariance of the missing basis values, weighted by each person's mass at either end of a pair. The logistic loss has second derivative bounded by 1/4. This motivates a penalty on uncertain scores. It ignores cross-term conditional covariances, so it is not a guaranteed joint upper bound. Refit with $U=0$ as a sensitivity check.

## Find a small set of readings

Use five deterministic training/validation folds of development participants, conditional on the single-marker screen. Each training fold fits all scales, matrices, groups, knots and coefficients from its own data. Use 35 combinations of amplitude and roughness penalties. Tune by the pair-weighted average of within-fold C. The grid was expanded when initial development fits reached its edge. See the [tuning table](../results/tuning.json).

For each candidate input set, approximate the full fitted score on weighted pair differences through a regularized projection. Start with each term's ingredients and all pairs of singleton ingredients. Keep ten promising sets at each budget, try up to three rounds of swaps and retain the previous best as a competitor. Include every model term the chosen ingredients can support. Refit each chosen subset with the constrained survival loss. This is a heuristic search. No global minimum is established.

Choose the first budget at which $(C_k-0.50)/(C_{\rm full}-0.50)$ reaches 0.95 in development. Re-estimate the panel at that budget on all development participants. Fold menus can differ from the final menu. The same development pool provided the discovery screen, tuning and budget choice, so those estimates are optimistic. Both holdout sets stay outside this search. [Study design](analysis-plan.md) · [Every budget](full-results.md)

The separate common-measurement analysis trains on complete records with a smaller set of candidates chosen for their availability. It selects against its own full panel. Linear comparators use the same selected terms, with separately tuned penalties on raw and transformed scales.

## Let each selected term choose how much to bend

The panel search uses one curvature penalty per sex. A setting that works well overall can miss a change in direction at one end of a single test. Once we have selected the measurements we allow each term its own penalty. We hold the inputs, knots, amplitude penalties and end behavior rules fixed. We designed this check with knowledge of both evaluation samples.

We replace $\rho K$ with a block for each term, $\operatorname{blockdiag}(\rho_j K_j)$. A high $\rho_j$ discourages bending. The [selection procedure](../lwc/curvature.py) uses development participants alone.

1. Keep the chosen inputs fixed. Within each of the five development folds, rebuild the scales, knots, reconstruction, grouping and coefficients from the other four folds. Keep the amplitude $\alpha$ chosen by the [panel search](../results/tuning.json) for that sex.
2. Try the shared roughness penalty for one term, then divide that penalty by 10, 100, 1,000 and 10,000. Keep the other penalties at their respective shared settings. Jointly refit all the coefficients each time, including the related ratios. Test in the omitted fold within sex and survey wave. Use the continuous age adjustment learned in the training folds.
3. For the term being tuned require an actual measurement in **both** people. Other gaps still use the training reconstruction. Use the training outer knots to label low, middle and high. Count values at the knots in the outer groups. Calculate C separately for low versus middle, middle versus middle and high versus middle. Pool the weighted credits and denominators within each comparison across folds. Give the three resulting C-indices equal weight. This deliberately gives the tails more influence than their prevalence. Pairs with two outer values do not select the setting. The overall audit still includes them.
4. Compare each candidate to the one with the highest average. Compute their paired difference $d_{-k}$ leaving out each validation fold in turn, with its predictions already made. Choose the smoothest candidate within one estimated standard error of the best. We use $\sqrt{(K-1)\sum_k(d_{-k}-\bar d)^2/K}$ for $K=5$. If a comparison is represented in fewer than two folds, keep the shared setting. This is a conservative tuning heuristic. Training folds overlap, and the spread is unsuitable as a confidence interval.
5. Apply all chosen penalties together and refit every coefficient on development participants. This single pass can miss interactions between smoothing choices. It gives each term a chance to bend without imposing a trough or a fixed plateau. The 95% budget and full-panel benchmarks remain unchanged. The refit cannot establish a new optimal budget.

The [paired audit](curves.md) compares the equations on identical people and pairs. For a specific tail, only the measurement that defines the two groups must be observed in both people. A separate check requires every input. The public score always requires every input. An endpoint can stay flat if evidence for a turn is weak. Such a plateau is a limitation of the fitted equation and cannot certify a healthy value.

[Next, reproduce and check the held-out results](reproduce.md)
