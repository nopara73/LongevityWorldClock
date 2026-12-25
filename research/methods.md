# Measuring an association with survival

A person who dies tomorrow and a person who dies in ten years both count as deaths. The time between the measurement and the death carries information. We use that time up to a common limit, so people we know survived that long can contribute too.

## Who contributes

We take one eligible development record per person and biomarker. Each person counts equally. We pool the studies within each sex, using their sampling designs to estimate uncertainty. The [calendar table](follow-up.md) explains which observations qualify at each month. No weights, imputed follow-up times, matching, sample splits within development or separate study effects enter these regressions.

For a common limit of $t$ months, $Y$ is the time to death capped at $t$. People alive at $t$ get $t$. A death recorded in month $t$ also gets $t$ and counts as a death by the cutoff. Someone last seen alive before $t$ has an unknown outcome and is left out.

## Adjusting for age

Take a biomarker $X$ and age at the examination $A$. For each month, rebuild all of the following with the people eligible that month.

1. Use a natural cubic spline of age with knots at the minimum, quartiles and maximum. Merge tied knots. Use the finest age recorded consistently with the exam. A whole-year age stays a whole-year age. No artificial birthdays are assigned.
2. Subtract the fitted average $E[X\mid A]$ from each reading to obtain a deviation $D$ in the original units.
3. Regress $Y$ on the age spline and two terms describing $D$. The curve for $D$ is a [natural cubic spline](https://hbiostat.org/rmsc/genreg.html) with knots at the 0.5th, 50th and 99.5th percentiles. It is linear beyond the outer knots. Its slope moves in only one direction and so can cross zero at most once. We also show the straight line for comparison. Only the two-term curve enters the test.
4. A curve can have a residual relationship with age even when its input has been adjusted. This is why we include age again. Equivalently, project both curve columns and the outcome off the age terms before regression.

The intercept and all age terms belong to this association study. The clock takes no age input.

## Testing the curve

Write $Z$ for the two age-adjusted columns, $u$ for the age-only residuals in months and $h=Z^\top u$. A large association in either direction counts. The joint score is

$$
Q=h^\top V^{-1}h.
$$

To estimate $V$, sum the two score contributions within each sampling unit. Use survey strata within waves. Center sums within strata with $m>1$ units and multiply by $\sqrt{m/(m-1)}$. Retain zero contributions from unsampled domains of the same design. Two-unit strata reduce to one signed difference. Units without a partner contribute their uncentered sum. Add the outer products of these vectors. This accounts for people sampled together who may have similar outcomes. It cannot recover unavailable design information.

Use the largest untransformed $Q$ across all estimable months. We select the first month in the event of a tie. At month 58 for men’s grip, the two entries of $h$ were 604.809 and 237.197. The estimated covariance was

$$
V=\begin{pmatrix}
8562.071&3201.865\\
3201.865&1422.586
\end{pmatrix}.
$$

This gives $Q=43.262$. The [monthly table](grip.md) shows all the competing results.

A month needs residual variation in time lived, separate measurement terms and a nonsingular sampling covariance. A perfect fit gives no residual uncertainty and is also excluded. We set no minimum R², death count or fraction of the original sample. Tiny samples can give erratic results. A high statistic in a sparse month has to compete with the entire search in the shuffled data.

### Shuffling the readings

Our null hypothesis is that the biomarker carries no information about time lived beyond age. A difference between populations can carry that information. We therefore allow exchanges between studies and waves. Age, dates, follow-up, deaths and the sampling design stay with the recipient.

1. For each biomarker and sex, take everyone who could have been followed for at least one full month, before dropping anyone for early loss of contact. Fit the age curve to the biomarker alone. To keep the spread of readings at each age, estimate the local root mean square of the residuals at the age knots. Each person contributes linearly to the two neighboring knots according to distance. Interpolate the resulting scales between knots. Subtract the fitted mean and divide by this scale. A zero-spread residual stays zero.
2. Order people within each sampling unit by age, breaking age ties randomly once. Exchange entire vectors of standardized deviations between units of the same size. Each donor group goes to exactly one recipient group. People without a recorded dependency form units of one. Group size is determined once, before the monthly search. There is no restriction by cohort, wave, hospital, survey stratum or mortality outcome.
3. Restore each recipient’s age-specific scale and mean. The resulting values are artificial readings for a statistical test. They never enter a clinical record or either clock.
4. Use that same assignment across all months. Start each monthly calculation with the eligible people for that month. Refit the age curves, recompute the biomarker knots and both terms, and recalculate the sampling covariance and $Q$. Keep the largest $Q$ for that shuffle. An empty search ranks below any estimable one.
5. Repeat 2,499 times, or enumerate the possible assignments if there are fewer. Include the observed assignment once in both numerator and denominator. Count ties in the upper tail. This accounts for seeing the strongest duration, even though the same participants appear at many durations.

This application of [residual permutation](https://pmc.ncbi.nlm.nih.gov/articles/PMC4010955/) and [whole-block exchange](https://pmc.ncbi.nlm.nih.gov/articles/PMC4644991/) is approximate. Fitting age trends and scales does not guarantee that the remaining deviations have the same distribution. Differences in instruments, the shape of the distribution, household composition, cluster dependence or follow-up can break the assumption. We preserve documented sampling units, including the [public survey design](https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx). We cannot recover links the source does not identify.

Groups of a unique size stay put. When every eligible group is unique, there is no test. Otherwise we use every possible exchange route. Study names never determine whether a test qualifies. If the studies have no group sizes in common, the fitted curve still uses everyone but the shuffle cannot test a difference between those studies. The [exchange table](exchanges.md) shows exactly where this limitation applies.

### Correcting for the other biomarkers

Apply [Benjamini–Hochberg](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) separately in men and women. We retain a measurement at $q\leq0.05$. Unestimable tests count as 1 for this calculation only. Within sex, relative fat mass is a reversible transformation of waist-to-height ratio in the same people. We use the ratio scale once. Both names have their own medical review.

The 5% target concerns the expected share of false discoveries across the list under suitable dependence assumptions. Correlations between biomarkers and imperfect exchangeability limit that interpretation.

### How much variation did the curve explain?

Let $E_0$ be the sum of squared errors for age alone and $E_1$ for age plus the curve. Total R² uses the variation around the overall mean as the denominator, giving $1-E_1/\sum_i(Y_i-\bar Y)^2$. Partial R² is $1-E_1/E_0$. For grip in men this is $1-210252.29/213545.41$, or 1.542%. These describe the people used to fit the curve. Searching for a strong result can exaggerate the apparent fit.

### Reading the two sides

At the selected month, we compare two readings at the same age. We subtract the expected biomarker reading at that age, then evaluate the fitted curve at each difference. The age terms cancel when we subtract the two fitted survival times. For relative fat mass we fit the shared waist-to-height ratio and convert the example readings back using $64+12I_{\rm female}-20/(\mathrm{waist}/\mathrm{height})$.

For a contrast, multiply the difference of the spline basis vectors by the two coefficients. Compute its standard error using their covariance. This uses the same sampling groups and strata, replacing the age-only residuals with the full regression residuals in the sandwich estimate. We multiply the standard error by the square root of the permutation critical value for the maximum $Q$. For men’s grip this multiplier is 5.287.

The approximate 95% intervals allow for searching months and positions on one curve. We use the null distribution to approximate uncertainty around a fitted curve, with the observed age fit and knots held fixed. These intervals do not establish the location of a turn or cover all biomarkers simultaneously. See [how much simulation noise matters](checks.md#precision-of-the-simulation).

### Translating the curve into readings

We use age 60 when it falls within the observed ages and there are at least 20 readings within five years of it, or everyone if the sample is smaller. Otherwise we use the rounded median age within the observed range. We expand the five-year radius to include the nearest 20 observations when needed, using the whole sample if smaller. These choices concern the illustration alone. All eligible ages enter the fitted curve.

We limit examples to the overlap of two ranges. The first runs from the 0.5th to 99.5th percentile of observed readings near the reference age. The second runs between the outer knots of the fitted curve after adding the expected measurement at that age. Each example is a fitted value. Nobody needs to have had exactly that reading.

The comparison grid includes both ends, the age reference, the seven interior divisions of the fitted percentile range, quarter intervals on the illustrated scale and any fitted turn inside the range. We omit points outside the overlap and collapse duplicate display values. For integer scores we use attainable whole points. We show the overall difference, differences on each side of a turn, and differences between neighbors. Small increments show where a curve flattens. A natural cubic with three knots has no exactly flat stretch between its outer knots unless it is constant. We do not impose a plateau threshold.

For each side of a turn, take the two endpoints and an intermediate reading. To keep the middle example close to observed values even when the data have a long tail, take the median of the interior grid percentiles on that side. Use the midpoint when none falls inside. Round to a convenient value inside the interval. The rounding increment is the smallest 1, 2 or 5 times a power of ten at least one sixth of the span. If rounding leaves the interval, keep the original interior reading. A discrete score needs a whole point between the endpoints. For a one-way curve we use the same rule on the entire range.

The question describes the association once when the trend is the same in both sexes. We give the rounded endpoint of a one-way relationship and the location of a turn when it falls inside the illustrated range. We compare each end with the turn, or one end with the other for a one-way relationship. We call the difference uncertain when its approximate interval includes zero. A well-supported difference between endpoints need not hold at every intermediate reading. No test locates an exact peak. The [reader](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#step-13/judgments) shows the separate contrasts and their intervals.

### Medical judgment and reproducibility

We exclude relationships that contradict established medical knowledge or where the desirable direction of change is medically controversial.

We fixed the [inputs and decision rule](review-plan.json) before asking GPT-6.3 Astra (`gpt-6.3-astra`, low reasoning) the following question about each survival association.

Would you generally recommend optimizing this biomarker in the direction suggested by our findings? Judge only the direction of change across the range described. Do not require the exact numerical optimum to be an established target.

Each request included one description and those instructions. The response format required a verdict and a one-sentence explanation for each eligible sex. We sent no p-values, previous opinions or other biomarkers. The two sex-specific curves were estimated separately. When both qualified we showed them together, so one could influence the judgment of the other.

We chose the first run for selection before asking the model. Only **Yes** qualified. The second repeated every request with identical settings and a fresh context. Each request had no tools or conversation history. Neither pass received answers from the other. We kept both [sets of answers](medical.md) and did not seek a deciding vote.

[Exact agreement](agreement.md) counts identical verdicts. Selection agreement also counts a switch between No and Controversial, since both exclude. The denominator is the number of eligible biomarker and sex combinations, so an association seen in both sexes contributes twice. The two answers in a request may be correlated. These descriptive percentages apply to this set of cases.

We knew some of the results when we chose the wording. A model may infer more about treatment than an observational study can establish. Agreement measures repeatability under one prompt and model. No clinician independently validated these answers.

[Back to the worked example](../docs/screen.md) · [Check the calculations](checks.md)
