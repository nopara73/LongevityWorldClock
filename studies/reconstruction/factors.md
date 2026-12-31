# Can common factors recover an unmeasured relationship?

People who have higher hemoglobin tend to have higher hematocrit. Can we recover that relationship if we never see the two measurements together?

We used the [hidden-pair test](results.md#hiding-the-relationship-itself) with the same participants, age adjustment, measurement protocols, input formulas, fixed curves and development splits. Every fit excludes all joint observations of the target inputs. People in the audit sample supply the measured correlations for evaluation.

| Method | How it estimates the correlations |
| --- | --- |
| Reference | Uses the links each measurement has to other readings that both groups share. |
| Factor analysis | Represents each reading as a combination of common factors plus its own independent variation. Two readings correlate to the extent they share factors. |
| Factors for gaps | Uses the factor estimate for missing correlations. Keeps the measured correlations as inputs to the same matrix adjustment used by the reference. |

The error is the absolute difference between measured and estimated correlation, averaged across comparisons in proportion to the number of paired measurements. We also count each distinct biomarker pair once as a separate check. We repeat both calculations after applying the existing biomarker curves to the readings.

## Decision

We kept the reference method. It gave the lowest mean absolute error across 966 distinct pairs in men and 1,110 in women. Giving each pair equal weight led to the same choice.

| Correlations tested | Sex | Reference | Factor analysis | Factors for gaps |
| --- | --- | ---: | ---: | ---: |
| Readings | Men | 0.0825 | 0.1115 | 0.1111 |
| Readings | Women | 0.0846 | 0.1046 | 0.1013 |
| Curve contributions | Men | 0.1089 | 0.1118 | 0.1114 |
| Curve contributions | Women | 0.0951 | 0.1019 | 0.1002 |

These tests deliberately removed joint measurements. They quantify how well the methods recover missing relationships. Their effect on individual mortality scores remains untested.

## Isolating one missing pair

We also removed one specific pairing at a time while leaving the other measurements available. These examples were selected for their large errors in the original experiment. They show where the models differ. Only the full test can tell us how often that happens.

| Measurements | Sex | Measured | Reference | Factor analysis | Factors for gaps |
| --- | --- | ---: | ---: | ---: | ---: |
| Hemoglobin and hematocrit | Men | 0.925 | 0.518 | 0.503 | 0.513 |
| | Women | 0.932 | 0.522 | 0.677 | 0.667 |
| HbA1c and random glucose | Men | 0.762 | 0.248 | 0.343 | 0.341 |
| | Women | 0.786 | 0.594 | 0.508 | 0.498 |
| Arm circumference and triceps skinfold | Men | 0.636 | 0.389 | 0.349 | 0.346 |
| | Women | 0.781 | 0.403 | 0.467 | 0.469 |
| Systolic and diastolic pressure | Men | 0.524 | 0.255 | 0.325 | 0.316 |

These are averages of correlations across sources. Averages can hide errors in opposite directions. The overall comparison takes absolute errors within each source first.

## Fitting the factors

The [solver](factors.py) fits a loading vector for each protocol-qualified input. It minimizes the sum of squared differences between known off-diagonal correlations on the latent rank scale and the corresponding dot products. Each term is weighted by the number of paired development readings. Each vector has length at most one, leaving nonnegative residual variance. We use a spectral starting point and up to 300 L-BFGS iterations.

Within each connected group we split the remaining measured correlations into three folds. We hide both orientations together, skip validation links that become disconnected, and choose the factor count with the lowest pair-count-weighted absolute error on that scale. The candidates are powers of two below the number of inputs. Ties and groups with too little information to compare ranks use the smallest model.

A good fit to existing correlations can leave many solutions for unseen pairs. We therefore also repeat the isolated examples and grip projections with a smaller candidate set. For *p* inputs and *k* factors, the number of free loadings after rotation is *pk* − *k*(*k* − 1)/2. We limit this to the number of observed off-diagonal pairs left in the smallest training fold. We retain a one-factor fallback in small groups. This check cannot guarantee a unique solution.

## Grip projections

We use the training ages of participants with measured grip in continuous NHANES and 2,048 deterministic integration points per age. We calculate each combination from its inputs. We keep separate procedures for other measurements and only examine protocols connected through shared readings. Of the original 24 missing pairings, 21 permit an indirect estimate. Two reaction-time pairs and one hip circumference pair lack compatible development data in these waves. The projections show how sensitive estimates are to the model. The data do not reveal which estimate is closer.

## Reproduction

After the [reference checks](README.md#reproduce-the-checks), use a separate private directory for `$trial`. The last command checks that the reference reproduces the prior results and that the methods use the same evaluation rows. It writes the overall comparison, isolated examples and grip projections to `comparison.md` in that directory.

```powershell
python -m studies.reconstruction.factors $store $extras $trial 1
python -m studies.reconstruction.factors $store $extras $trial 2
python -m studies.reconstruction.factors $store $extras $trial 0
python -m studies.reconstruction.factors $store $extras $trial 1 --limited
python -m studies.reconstruction.factors $store $extras $trial 2 --limited
python -m studies.reconstruction.factor_summary $trial $out
```
