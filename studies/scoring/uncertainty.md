# How well did we estimate uncertainty?

We sorted people by the [predicted uncertainty in their score](README.md#uncertainty-from-missing-measurements) and divided them into five equal groups within each sex. Average absolute error rose with each successive group. In the highest fifth it was 3.7 times that of the lowest fifth for men and 3.3 times for women.

The model underestimated how often people would fall outside its ranges. When we hid half the available measurement groups at random, the central 95% range missed 1,777 of 16,620 men and 1,489 of 18,792 women.

![Coverage when hiding half the available groups or one whole category. Hiding all bloodwork produced the lowest coverage in both sexes.](coverage.png)

### What we could check

Nobody had all 45 biomarker terms measured for men or all 48 for women. We compared the predicted contribution of the hidden readings with their actual contribution. Visible readings add the same amount to both. We left already missing readings out of the comparison.

We used the [fixed coefficients](weights.json) and estimated the relationships between measurements on development participants alone. The internal holdout contributed 11,829 men and 13,656 women. Later waves contributed 4,791 men and 5,136 women. These samples informed other comparisons, and real gaps in testing may differ from the ones we simulated.

### How we hid readings

We randomly hid half of each person’s available groups, rounding up. At least one group had to remain visible and one had to be hidden. A single group could include several related readings, so a calculation using a hidden test could not reveal its value.

We grouped the two blood pressures, grip scores, lung tests, hip circumference with body adiposity index, arm and triceps measurements with their derived circumference, fasting and random glucose, white cell and lymphocyte measurements, urine albumin and its ratio, iron and saturation measures, and triglycerides with estimated VLDL. Other readings each formed their own group.

In separate checks we hid all available readings of one type. Each check required at least one reading of that type and one outside it. People could qualify for several checks.

### How we calculated the ranges

We extended the [existing estimator](../../lwc/reconstruct.py) to draw missing readings jointly. For standardized visible readings $z_O$, hidden readings $H$ and development correlation matrix $R$, define $A=(R_{OO}+0.05I)^{-1}R_{OH}$. We drew from a multivariate normal distribution with mean $A^\top z_O$ and covariance $R_{HH}-R_{HO}A$. The model approximates dependence between derived readings and their ingredients. Individual draws can violate exact relationships.

We converted the draws back to measurement units, limited them to the development range and applied the fixed curves and coefficients. We used 10,000 draws per person for random masking and 2,000 for each category check. The central 95% range runs from the 2.5th to the 97.5th percentile, including both endpoints. Flat curves can produce ties.

The [results tables](masking.md) show coverage by sex and sample, a survey-weighted check and errors by predicted uncertainty.
