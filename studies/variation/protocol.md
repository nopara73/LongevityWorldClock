# Earlier Step 14 · First-pass statistical method

[Current prediction test](step-14.md)

## Exclude measurements with poor short-term repeatability

A single reading is a weak basis for comparing two people if more variation comes from which day we measure them than from who they are. The proposed dividing line gives these two sources equal importance. It is a design choice for a single reading. It is not a clinical cutoff.

**Decision.** Exclude a measurement for one sex only if short-term disagreement exceeds stable differences between people of that sex after allowing for age, with a one-sided Benjamini–Hochberg adjusted $q\le 0.05$. A missing or inconclusive comparison leaves a measurement in the list. Neither outcome establishes stability.

This is an exploratory first pass. We chose the rule, testing family and scale checks after examining descriptive movement and the six estimates, before running the first tests. We then corrected the uncertainty calculation after checking the repeat-exam instructions. We added checks of selection and ordering after seeing the first results. The published screening and clocks use their original inputs.

## People and readings

Start with the [Step 13 results](../../research/retained-13.md). Use every eligible pair in the development portion of the [NHANES III Second Exam](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx), a purpose-designed short-term re-examination. Include the entire documented return period. Use one first and one second measurement from the same person. Match the test, units, averaging rule, collection conditions and available quality flags. Compute a derived measure separately at each visit. A missing input at either visit breaks that pair only.

Use neither the month chosen in the mortality analysis nor the range of ages represented at that month. Mortality and clock scores play no role here. This differs from the movement table, which maps changes onto fitted survival curves. Trials during one visit, changes from a spot to a first-morning specimen, deliberate challenges and estimates imported from another instrument do not count as repeat examinations.

The [repeat sample was nonrandom](https://wwwn.cdc.gov/nchs/data/nhanes3/3a/LABSE-acc.pdf#page=11). The first reading keeps its original eligibility rules. Use each returning person once, with no survey weights, strata or primary sampling units in the test. Compare the age, initial rank and distribution of the survey's race and ethnicity categories among those who returned with the full eligible first-exam group for each measurement and sex. Summarize the category difference by the largest absolute change in any group's share in percentage points. These checks cannot rule out selection bias.

## Comparing a person with themselves and with others

For each measurement and sex, put both sets of readings on **one** percentile scale. Count a tie as half. Using one distribution preserves a systematic change between visits. Ranks limit the influence of extreme values, give the same answer after a strictly increasing change of units and reflect the intended use of a measurement for ranking. Raw differences remain available as a sensitivity check.

Let $A_i$ and $B_i$ be the two ranks, $m_i=(A_i+B_i)/2$ their midpoint and $d_i=(B_i-A_i)/2$ the half-difference. The age at the first exam applies to the pair. Fit the [Step 12 age spline](../../research/methods.md#adjusting-for-age) to the midpoints using the minimum, quartiles and maximum of the paired ages. Merge tied knots. Regress on the intercept and the age terms only.

Let $M$ be the residual sum of squares divided by the residual degrees of freedom, $V$ the sample variance of the half-differences, and $b$ their mean. Estimate the following quantities in squared percentile points.

| Quantity | Estimate | Interpretation |
|---|---|---|
| Stable differences | $S=M-V$ | Variation in the midpoints left after allowing for age and removing the random variation still present in an average of two readings |
| Short-term disagreement | $W=2(V+b^2)$ | Half the mean squared difference between two readings, with the sample variance correction and a penalty for a systematic shift |
| Agreement | $C=S/(S+W)$ | The share attributed to stable differences |

For independent, centered visit errors around a stable personal level, the midpoint contains half the average visit-error variance. So does the half-difference. Subtracting the latter removes that contribution from the midpoint. A common visit shift enters $b$. Day-to-day physiology, measurement error, preparation and any real change during this interval are all part of the disagreement. Correlated errors can make readings look too stable. Estimated $S$ can be negative. Leave it untruncated in the test.

This adapts [Lin’s concordance coefficient](https://pubmed.ncbi.nlm.nih.gov/2720055/) to age-adjusted ranks. With just an intercept it reduces to twice the sample covariance divided by the sum of the sample variances and the squared difference of means. The test of $W>S$ is therefore a test of $C<0.5$. A value of 0.5 means equal contributions, not a 50% probability of ordering a pair correctly. The boundary and the choice of squared differences embody the proposed criterion. The data alone cannot choose a loss function.

## Uncertainty and multiple comparisons

Use $z=\operatorname{atanh}(C)$ and test against $z_0=\operatorname{atanh}(0.5)$. Leave one of the $n$ people out in turn, keeping both visits together. Refit the ranks, age knots and regression in each replicate. Use the jackknife variance $\frac{n-1}{n}\sum_i (z_{-i}-\bar z_{-})^2$, where the bar is the mean of the leave-one-out estimates.

Use the lower tail of a Student $t$ distribution for $(z-z_0)/SE$, with $n-1$ degrees of freedom. The displayed 95% intervals are two-sided, back-transformed and pointwise. They are separate from the one-sided selection tests. If a full fit, required replicate or standard error is undefined, report the test as unavailable. This approximation treats people as independent. Shared sites, staff and households can affect uncertainty. Inference concerns a sample like this one. No probability sample of returning adults was drawn.

Our initial calculation used a stratified jackknife based on primary survey sampling units. The [Second Exam instructions](https://wwwn.cdc.gov/nchs/data/nhanes3/3a/EXAMSE-acc.pdf#page=11) specifically advise against linking the original design variables for this purpose. We withdrew that calculation. It would have excluded only men's bicarbonate. The change affects standard errors, intervals and tests, leaving every agreement estimate intact.

As in [Step 12](../../research/methods.md), adjust the full family within each sex. Count a missing test as $p=1$ for adjustment only. Count waist-to-height ratio and its reversible relative fat mass transformation once and give both names the same result. Thus 91 hypotheses enter the men's adjustment and 93 the women's. Report both names in all counts of biomarkers. The $t$ approximation and dependence assumptions behind the [5% false discovery rate target](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) can fail.

## Checks that do not select measurements

Repeat the analysis on the original scale and on ranks after removing any average shift between visits. Apply the same multiplicity correction separately to each check. Compare descriptive agreement up to and after the median return time for each measurement. Differences can reflect who came back sooner. None of these comparisons can change the primary decision. Summarize estimates on both sides of the boundary, list every exclusion and distinguish missing evidence from a completed test.

For a direct check of ordering, compare all pairs of people of the same sex and completed year of age at the first examination. Count how often the person with the higher numerical reading changes at the second visit. Report ties at either visit separately and use only pairs with a strict order at both visits in the percentage. People recur in many comparisons, so these counts supply no extra independent tests. The ordering concerns the reading itself, with no assumption about which direction is preferable.

We noticed similar reversal frequencies for bicarbonate and sodium. We therefore checked that the same people contributed to both and repeated the comparison on the intersection of the two sets of untied pairs. For each measurement, the 90th percentile of absolute rank movement uses all the individuals with two visits, once per person. These post hoc checks do not affect eligibility.

For the initial finding about bicarbonate, also estimate the difference in agreement between men and women. Use the two independent person-level jackknife variances on the agreement scale, a Welch approximation for degrees of freedom and a two-sided interval and test. This comparison is exploratory and was prompted by the first results.

Two further checks concern bicarbonate. First, express both visits as percentiles of everyone eligible at the first exam, including the people who returned. Separately, repeat the original estimate without age adjustment. Second, draw people with replacement within each sex, keeping visits together. Refit the percentiles, age knots and regression in each of 9,999 samples. Use the 2.5th and 97.5th percentiles for a descriptive interval. This checks the jackknife approximation under the same independence assumption.

## How sensitive is the result to the dividing line?

The reader lets the required agreement vary. At each value, the same correction must apply to all eligible hypotheses. Neither filtering the displayed rows nor searching for one biomarker changes the family.

Let $m$ be the family size, $j$ a position in the sorted list of p-values, and $c$ a possible agreement requirement. Test $i$ first reaches $p_i(c)\leq 0.05 j/m$ at

$$
c_{ij}=\tanh\left[z_i-SE_i\,t^{-1}_{n_i-1}(0.05j/m)\right].
$$

Here the inverse is the Student quantile function. At least $j$ tests must reach this level. Let $b_j$ be the $j$th smallest entry in column $j$. The first requirement that would exclude measurement $i$ is $\min_j \max(c_{ij},b_j)$. Missing tests cannot enter this list, but still count in $m$. Counting equivalent quantities once and recomputing the full correction at every slider position gives the same exclusions. The [checks](../../tests/test_first_pass.py) compare the two calculations.

The displayed “Exclude at” values describe sensitivity to a shared rule. They are neither confidence bounds nor recommended targets.
