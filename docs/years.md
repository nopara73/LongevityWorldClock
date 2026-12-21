# How the clock counts years

Imagine a room for every adult age, starting at 18. Each room holds the same number of people of your sex. A lower mortality score predicts a better outcome. If 40% of the people in one room score lower than you, that room adds 0.4 years to your reading. Add up the fractions, then add 18.

**A reading of 45 means those fractions add up to 27.** The 27 can come from many rooms. People of different ages often have similar scores, especially in early adulthood. Nobody needs to find a unique age at which the median equals your score. You supply only the measurements in the [men’s](men.md) or [women’s](women.md) formula.

| Unitless score | Men, years | Women, years |
|---:|---:|---:|
| −0.22 | 18.6 | 18.9 |
| 0.85 | 81.5 | 81.4 |
| 1.00 | 89.5 | 89.7 |
| 1.20 | 100.1 | 100.9 |

These are illustrations within each equation. Male and female scores have separate scales. Biological age here is an experimental position in a reference population. A ten-year difference tells us neither how long someone will live nor what an intervention would accomplish.

## Whose scores count?

We fixed the mortality equations at ages 20–79 before choosing this scale. The descriptive reference includes all three survey partitions and adds the 18- and 19-year-olds from the same surveys. The conversion uses the score distributions without looking at who died. We use examination age in completed years when available and the released interview age otherwise. The boundary groups require the same mortality linkage and at least one candidate measurement. People who turned 20 between their interview and exam were outside the original interview window and the younger check.

| Ages 18–79 | People | All inputs measured | Estimated share of model terms |
|---|---:|---:|---:|
| Men | 32,858 | 0 | 36.7% |
| Women | 35,560 | 2,574 | 28.9% |

For survey participants only, the locked [reconstruction procedure](model.md) estimates missing terms from other measurements. That can compress the spread of scores. The public equations require complete, in-range measurements. Applying the reference to fully measured people assumes that the two distributions are sufficiently comparable. This is particularly uncertain for men.

Divide each examination weight by its mean for the same survey wave and sex in the original 20–79 sample used for scoring. Within each completed age normalize these weights to sum to one. This gives equal weight to each age regardless of how many people were surveyed. It describes a constructed population rather than the age mix of the US.

## What happens above 79?

A final room at 79 would limit the sum to 62 and the clock to 80. We keep adding rooms. We estimate the upward trend in the annual median score from ages 55 through 79, giving each age equal weight. For men this is 0.01853 score units per year (95% interval 0.01657–0.02021), for women 0.01767 (0.01576–0.01944).

To represent age 80, take the people aged 70–79, give each year a tenth of the weight and shift each score from the midpoint of its year to 80 using that slope. From 80 onward, move this entire distribution upward at the same rate. This assumes a constant spread. A nonpositive slope stops the calculation. There is no upper age cap. A person in their 80s may score well below 80. The clock never sees their age.

Let $s$ be the personal score, $F_a(s)$ the weighted fraction with scores strictly below $s$ at age $a$, $b$ the annual slope and $X_{80}$ the shifted distribution. We use the distribution at completed age $a$ throughout $[a,a+1)$ until 80. For later ages the score distribution is $X_{80}+b(a-80)$. Integrating the fraction in the projected rooms gives a simple formula.

```math
\begin{aligned}
A(s) &= 18 + \int_{18}^{\infty} F_a(s)\,\mathrm{d}a \\
     &= 18 + \sum_{a=18}^{79} F_a(s) + \frac{\mathbb E[\max(0,s-X_{80})]}{b}.
\end{aligned}
```

Someone with an age-80 reference score $x$ contributes until the projected score catches up with $s$. That takes $(s-x)/b$ years if $x<s$ and zero otherwise. This explains why the projection can contribute even to a reading below 80. Raising the projection slope shortens that time.

| For a score of 1.00 | Men, years | Women, years |
|---|---:|---:|
| Published trend, ages 55–79 | 89.5 | 89.7 |
| Refit over 50–79 | 89.2 | 91.1 |
| Refit over 65–79 | 88.7 | 89.0 |
| Half the published slope | 107.2 | 109.3 |
| One and a half times the slope | 83.6 | 83.3 |

The last two are stress tests, not confidence limits. At high scores, even precise rankings can correspond to very uncertain numbers of years. These projections have no interpretation as attainable human ages.

## Checks at both ends

| Survey age | Men, median reading | Women, median reading |
|---|---:|---:|
| 18 | 29.3 | 34.5 |
| 19 | 28.6 | 36.8 |
| 20 | 30.6 | 33.8 |
| 80–84 | 77.6 | 80.3 |
| 85–89 | 88.8 | 88.5 |

The floor is 18. The median at age 18 is higher because some people in older age groups have lower scores. Neither sex had complete measurements at ages 18–19. The reference uses these young adults, so this check cannot independently validate the conversion.

We kept exact ages in the 80s out of both the mortality fit and the reference. [NHANES III](https://wwwn.cdc.gov/nchs/data/nhanes3/1a/lab-acc.pdf) supplied ages 80–89 and [1999–2006](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/DEMO_D.htm) supplied ages 80–84. We required individual examination months below each survey’s age cutoff. We excluded privacy groups such as [80 and older from 2007 onward](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/DEMO_E.htm). Survey composition therefore differs between the two older groups.

| Group | People | Deaths | Same-age pairs | C-index (95% CI) |
|---|---:|---:|---:|---:|
| Men 18–19 | 2,301 | 51 | 6,638 | 0.487 (0.341–0.635) |
| Women 18–19 | 2,296 | 26 | 3,725 | 0.630 (0.497–0.746) |
| Men 80–89 | 999 | 956 | 24,561 | 0.589 (0.554–0.623) |
| Women 80–89 | 1,060 | 1,010 | 26,638 | 0.580 (0.556–0.604) |
| Women 80–89 with all inputs measured | 81 | 81 | 366 | 0.514 (0.361–0.664) |

The first four rows allow estimated terms. No man in the older check had the entire panel. The last row is a subset of the fourth. It is too small to establish useful discrimination with fully observed inputs. All comparisons use the [same survival rules](screen.md). Concordance tests ordering. It cannot verify that the year labels are accurate. No independent calibration at 90 or above is available here.

## Reproduce the conversion

The [reference calculation](../lwc/reference.py) uses 2,000 survey bootstrap replicates. Within each survey stratum containing $n$ primary sampling units we draw $n-1$ with replacement and multiply each unit’s original weight by its draw count and $n/(n-1)$, following [Rao, Wu and Yue](https://www150.statcan.gc.ca/n1/en/pub/12-001-x/1992002/article/14486-eng.pdf). Each replicate rebuilds the annual distributions and slope with the mortality equations, reconstruction and wave weight divisors fixed. The [pointwise 95% intervals](../results/reference.json) describe sampling uncertainty in group medians and slopes. They exclude uncertainty in model selection, individual measurement error and the choice of projection.

The [scorer](../lwc/years.py) interpolates the [men’s](../results/years-men.json) or [women’s](../results/years-women.json) table every 0.0005 score units. It returns 18 at the lower end and continues with slope $1/b$ above the final knot. Across the reference and older check the largest absolute difference from the unrounded integral was under 0.027 years. At full precision the conversion preserved all 63,805 internal and later-period comparison pairs. Keep the unitless score for breaking display ties.

[Return to the equations](../README.md)
