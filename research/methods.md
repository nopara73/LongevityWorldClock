# Measuring an association with survival

A person who dies tomorrow and a person who dies in ten years both count as deaths. The time between the measurement and the death carries information. We use that time up to a common limit, so people we know survived that long can contribute too.

## Who contributes

We take one eligible development record per person and biomarker. Each person counts equally. We pool the studies within each sex, using their sampling designs to estimate uncertainty. The [calendar table](follow-up.md) explains which observations qualify at each month. We use observed follow-up, without matching, survey weights or separate study effects. The clock’s evaluation samples remain outside this analysis.

For a common limit of $t$ months, $Y$ is the time to death capped at $t$. People alive at $t$ get $t$. A death recorded in month $t$ also gets $t$ and counts as a death by the cutoff. Someone last seen alive before $t$ has an unknown outcome and is left out.

## Adjusting for age

Take a biomarker $X$ and age at the examination $A$. For each month, rebuild all of the following with the people eligible that month.

1. Use a natural cubic spline of age with knots at the minimum, quartiles and maximum. Merge tied knots. Use the finest age recorded consistently with the exam. A whole-year age stays a whole-year age. No artificial birthdays are assigned.
2. Use the original measurement $X$ at every age. A reading of 45 kgf goes in at 45 whether a man is 40 or 70.
3. For the test, use two terms describing $X$. A [natural cubic spline](https://hbiostat.org/rmsc/genreg.html) with knots at the 0.5th, 50th and 99.5th percentiles spans a straight line and one bend. These two terms detect a broad trend or a turn. A narrow change can escape this test. We estimate the detailed [shape](#estimating-the-shape) separately.
4. Fit $Y=f(A)+g(X)+\varepsilon$ for time lived $Y$. Project the outcome and both measurement columns off the age terms. Expanding the measurement into curve columns **before** that projection keeps its horizontal scale fixed. The model assumes that the same two readings differ by the same number of months at every age. It cannot detect an effect that reverses with age.

The intercept and all age terms belong to this association study. The clock takes no age input.

## Testing the curve

Write $Z$ for the two age-adjusted columns, $u$ for the age-only residuals in months and $h=Z^\top u$. A positive trend, a negative trend or a peak in survival can count. A trough in survival would give both extremes an advantage over the middle. We exclude that shape. This is an assumption about which relationships to seek.

Scale the span between the outer knots to one. Choose the bend with slope zero at the left and one at the right. For coefficients $w=(a,b)$ the two end slopes are $a$ and $a+b$. A trough requires $a<0$ and $a+b>0$. The score maximizes the squared positive part of a standardized projection over the remaining directions.

$$
Q=\max_{w\ne0,\ a\ge0\ \mathrm{or}\ a+b\le0}\frac{\max(0,w^\top h)^2}{w^\top Vw}.
$$

When $V^{-1}h$ is allowed, the answer is $h^\top V^{-1}h$. Otherwise the best direction has a zero slope at one end. Evaluate both signs of $(0,1)$ and $(-1,1)$ and keep the largest value. The same rule applies to every shuffled dataset.

To estimate $V$, sum the two score contributions within each sampling unit. Use survey strata within waves. Center sums within strata with $m>1$ units and multiply by $\sqrt{m/(m-1)}$. Retain zero contributions from unsampled domains of the same design. Two-unit strata reduce to one signed difference. Units without a partner contribute their uncentered sum. Add the outer products of these vectors. This accounts for people sampled together who may have similar outcomes. It cannot recover unavailable design information.

Use the largest untransformed $Q$ across all estimable months. We select the first month in the event of a tie. At month 58 for men’s grip, the two entries of $h$ were 532.869 and 147.635. The estimated covariance was

$$
V=\begin{pmatrix}
6646.366&1788.841\\
1788.841&740.635
\end{pmatrix}.
$$

This gives $Q=42.791$. The [monthly table](grip.md) shows all the competing results.

We skip months where two of the three measurement knots coincide. A month also needs residual variation in time lived, separate measurement terms and a nonsingular sampling covariance. A perfect fit gives no residual uncertainty and is also excluded. We set no minimum R², death count or fraction of the original sample. Tiny samples can give erratic results. A high statistic in a sparse month has to compete with the entire search in the shuffled data.

### Shuffling the readings

Our null hypothesis is that the biomarker carries no information about time lived beyond age. A difference between populations can carry that information. We therefore allow exchanges between studies and waves. Age, dates, follow-up, deaths and the sampling design stay with the recipient.

1. For each biomarker and sex, take everyone who could have been followed for at least one full month, before dropping anyone for early loss of contact. Fit the age curve to the biomarker alone. To keep the spread of readings at each age, estimate the local root mean square of the residuals at the age knots. Each person contributes linearly to the two neighboring knots according to distance. Interpolate the resulting scales between knots. Subtract the fitted mean and divide by this scale. A zero-spread residual stays zero.
2. Order people within each sampling unit by age, breaking age ties randomly once. Exchange entire vectors of standardized deviations between units of the same size. Each donor group goes to exactly one recipient group. People without a recorded dependency form units of one. Group size is determined once, before the monthly search. There is no restriction by cohort, wave, hospital, survey stratum or mortality outcome.
3. Restore each recipient’s age-specific scale and mean. The resulting values are artificial readings for a statistical test. They never enter a clinical record or either clock.
4. Use that same assignment across all months. Start each monthly calculation with the eligible people for that month. Rebuild the age spline and both terms of the reconstructed measurement, including the knots, and recalculate the sampling covariance and $Q$. Keep the largest $Q$ for that shuffle. An empty search ranks below any estimable one.
5. Repeat 2,499 times, or enumerate the possible assignments if there are fewer. Include the observed assignment once in both numerator and denominator. Count ties in the upper tail. This accounts for seeing the strongest duration, even though the same participants appear at many durations.

This application of [residual permutation](https://pmc.ncbi.nlm.nih.gov/articles/PMC4010955/) and [whole-block exchange](https://pmc.ncbi.nlm.nih.gov/articles/PMC4644991/) is approximate. Fitting age trends and scales does not guarantee that the remaining deviations have the same distribution. Differences in instruments, the shape of the distribution, household composition, cluster dependence or follow-up can break the assumption. We preserve documented sampling units, including the [public survey design](https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx). We cannot recover links the source does not identify.

Groups of a unique size stay put. When every eligible group is unique, there is no test. Otherwise we use every possible exchange route. Study names never determine whether a test qualifies. If the studies have no group sizes in common, the fitted curve still uses everyone but the shuffle cannot test a difference between those studies. The [exchange table](exchanges.md) shows exactly where this limitation applies.

### Correcting for the other biomarkers

Apply [Benjamini–Hochberg](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) separately in men and women. We retain a measurement at $q\leq0.05$. Unestimable tests count as 1 for this calculation only. Within sex, relative fat mass is a reversible transformation of waist-to-height ratio in the same people. We use the ratio scale once. Both names have their own medical review.

The 5% target concerns the expected share of false discoveries across the list under suitable dependence assumptions. Correlations between biomarkers and imperfect exchangeability limit that interpretation.

### Estimating the shape

We fit a more flexible curve for every biomarker with an estimable month, regardless of its p-value. At the selected month we regress months lived on the age spline and a cubic smoothing spline of the measurement $X$. There is a knot at every distinct reading. In the men’s grip example 4,484 measurements give 503 such positions. A knot is a place where the curve can bend. It need not do so.

For numerical stability, subtract one sample median from all readings and divide by the interquartile range, using its standard deviation if the middle half has no spread. Round the scaled readings to eleven decimal places to combine numerical ties. Minimize mean squared error plus $\lambda$ times the integral of the squared second derivative. To choose $\lambda$, fit an unrestricted pilot on four fifths of the sampling groups and predict the other fifth. Rotate the omitted groups, rebuilding the age terms and scale in training each time. Use fewer folds if there are fewer than five groups. Choose the smallest pooled squared prediction error among $10^{-6},10^{-5.5},\ldots,10^4$. The grip penalty was 0.0001.

We then refit at that penalty using all eligible readings. First approximate the pilot by an increasing sequence followed by a decreasing one. The split with the smallest squared error proposes a peak. Fit the cubic with nonnegative derivative coefficients before that split and nonpositive ones after it. Compare its penalized loss with the two monotone fits. We keep the best of those candidates. This search need not find the best possible turning point. The derivative is a quadratic B-spline, so the sign restriction permits at most one turn and allows flat stretches. An extreme reading can mark the end of the observed range without locating a biological optimum.

Only the two-term score determines the month and p-value. The flexible curve and its smoothing choice never enter that search. The [monthly tables](grip.md) report the auxiliary two-term regression for comparison across durations. The worked example and Step 13 use the smooth.

### Scoring uncertain estimates

Suppose two readings predict the same small average loss of time. We know one average precisely. The other could include a much larger loss. The score gives extra weight to that possibility.

For each reading $x$, estimate months lived as $f(A_i)+g(x)$ for every age $A_i$ in the sample at the selected duration $T$. Average those predictions, giving each participant equal weight, and subtract the average from $T$ to get the estimated loss $L(x)$. The same ages enter every average. This can include combinations of age and reading that were rare or absent. A personal age is never required.

Estimate the sampling error $s$ of the full mean using the unrestricted pilot with the selected smoothing penalty. We propagate the joint age fit, sum influences within sampling units and center within survey strata. This describes uncertainty in the estimate of the average.

For scoring, suppose a normal distribution with mean $L$ and standard deviation $s$. Keep only losses between 0 and $T$ and renormalize the probabilities. If the resulting mean and variance are $\mu$ and $V$, the root mean square loss is $\sqrt{\mu^2+V}$. When $s=0$ we use the limit as the uncertainty approaches zero. A larger uncertainty can raise the score even where the estimated loss falls. Close to the upper bound, truncation can also lower it.

We evaluate this rule at 2,049 equally spaced readings between the lowest and highest quantified readings. We try every split of this grid. We fit a nonincreasing sequence on the left and a nondecreasing sequence on the right by least squares, keeping the split with the smallest total error. Either side can be empty. Shape-preserving cubic interpolation connects the resulting scores. We check the derivative on every interval.

**Extrapolation.** Outside the quantified range we can extend the tangent at the boundary. Its sampling variance includes uncertainty in the slope and the level and their covariance. It would be too optimistic to assume the true curve has to follow that line. We add $\tau^2 d^3/3$ to the tangent variance at distance $d$ from the boundary. This is the variance of an integrated Wiener process whose slope changes have variance $\tau^2$ per measurement unit. The added term is zero throughout the quantified range.

We estimate $\tau^2$ separately for each measurement, sex and selected duration by [restricted maximum likelihood](reproduce.md#recreate-the-loss-score). The estimate can be zero. The continuation assumes that variation in slope inside the data remains informative beyond them. That assumption cannot be checked in the unobserved range. The extra variance influences the score through the same bounded calculation. It need not make an extrapolation score worse than the measured edge.

We hold all measured scores fixed when drawing a continuation. We permit another decline outside only if the measured curve reaches its minimum at that edge. No continuation can introduce a second minimum. Extrapolations never determine a reported minimum or a medical comparison.

The [scores and assay limits](rms.md) are descriptive. The normal distribution is a scoring assumption. Neither the score nor its minimum enters the monthly tests, the comparison with recommendations or the calculation of anyone’s biological age. The joint clock fits its terms separately. The score cannot establish a treatment target.

### How much variation did the curve explain?

Let $E_0$ be the sum of squared errors for age alone and $E_1$ for age plus the curve. Total R² uses the variation around the overall mean as the denominator, giving $1-E_1/\sum_i(Y_i-\bar Y)^2$. Partial R² is $1-E_1/E_0$. For grip in men this is $1-206826.56/213545.41$, or 3.146%. These describe the people used to fit the curve. Searching for a strong result can exaggerate the apparent fit.

### Reading the two sides

At the selected month we subtract the two fitted survival times. The age terms cancel because both predictions use the same ages. For relative fat mass we fit the shared waist-to-height ratio and convert the example readings back using $64+12I_{\rm female}-20/(\mathrm{waist}/\mathrm{height})$.

Forcing a curve to be flat can make an estimated difference zero even when there is little evidence about that part of the curve. We estimate uncertainty from the unrestricted pilot. We use the derivative of the joint fit with respect to each participant’s time lived, multiply by the residual and sum within sampling units. We combine units within strata as above. We evaluate this covariance at 33 evenly spaced readings and 33 percentiles over the central 99%, adding the reference and any fitted peak and merging ties.

We simulate 4,999 Gaussian vectors with that covariance. In each draw we keep the largest absolute standardized difference over pairs of grid positions. The 95th percentile gives a multiplier of 3.361 for men’s grip. Between grid positions we interpolate pilot values and their influence vectors. We include both the resulting pilot interval and the constrained estimate in the reported range.

These approximate 95% intervals are conditional on the chosen duration, age adjustment and smoothing penalty. They do not account for selecting those quantities, smoothing bias or testing many biomarkers. The measurement grid itself includes the fitted turn. The intervals describe uncertainty along the curve and cannot certify the location of its best point. The [permutation test](#shuffling-the-readings) separately accounts for the duration search when deciding whether a biomarker passes. See [simulation precision](checks.md#precision-of-the-simulation).

### Translating the curve into readings

We use the central 99% of measurements among everyone included at the selected duration, from the 0.5th to the 99.5th percentile. We restrict the examples further to the lowest and highest quantified readings. Each example is a fitted comparison. Nobody needs to have had exactly that reading. Records with known or possible laboratory reporting codes still inform the fit, but cannot independently support a numerical endpoint. We report the [codes and affected surveys](rms.md#assay-resolution).

The comparison grid includes both ends, the sample median, the seven interior divisions of the fitted percentile range, quarter intervals on the illustrated scale and any fitted turn inside the range. We omit points outside the overlap and collapse duplicate display values. For integer scores we use attainable whole points. We show the overall difference, differences on each side of a turn, and differences between neighbors. Small increments show where a curve flattens.

For each side of a turn, take the two endpoints and an intermediate reading. To keep the middle example close to observed values even when the data have a long tail, take the median of the interior grid percentiles on that side. Use the midpoint when none falls inside. Round to a convenient value inside the interval. The rounding increment is the smallest 1, 2 or 5 times a power of ten at least one sixth of the span. If rounding leaves the interval, keep the original interior reading. A discrete score needs a whole point between the endpoints. For a one-way curve we use the same rule on the entire range.

The review describes an association once when the trend is the same in both sexes. We give the rounded endpoint of a one-way relationship or the location of a turn inside the illustrated range. We compare each end with the turn, or one end with the other for a one-way relationship. We also test each part on either side of the intermediate reading. Only comparisons whose approximate intervals exclude zero appear in the list of supported directions. A difference between endpoints need not hold at every intermediate reading. No test locates an exact peak. The [reader](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#step-13/judgments) shows the separate contrasts and their intervals.

### Medical judgment and reproducibility

We exclude a relationship if any of our 99 sources recommends moving in the opposite direction.

We compared each supported arm with recommendations in the [Step 9 collection](sources.md). The search covered what we could obtain, with gaps in access. We used the population, units and measurement procedure in each passage. For example, a goal for one type of cholesterol cannot be transferred to another. An exact change of scale is different. For each sex we can convert waist-to-height ratio to relative fat mass and back.

Does any of our 99 sources recommend moving in the opposite direction?

We matched the Step 9 measurement advice and relevant additional passages to each biomarker. A recommendation for a specific population counts within its stated scope. We did not assume a diagnosis or medication from a single test. A threshold for diagnosis, a different peak, a warning or a recommendation to measure leaves the direction open. When two arms disagree with each other, one supported conflict is sufficient to exclude the result.

We froze the [inputs and selection rule](review-plan.json) before asking GPT-6.3 Astra (`gpt-6.3-astra`, low reasoning) to compare the passages and curves. The model saw paraphrases, the population, the supported ranges and a description of any uncertain arms. Both sexes appeared together when eligible. Only a specified directional passage can substantiate a conflict. [All cases](medical.md) include the sources and both readings.

We chose the first reading for selection in advance. We repeated each comparison independently with the same inputs, no history and no tools. The [repeat](agreement.md) checks interpretation of the same extracts. It cannot detect a passage missing from both runs. We knew some results when we selected the passages. No clinician independently validated the comparisons.

[Back to the worked example](../docs/screen.md) · [Check the calculations](checks.md)
