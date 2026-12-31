# What happens when several panels are missing together?

Could we recover the relationship between fasting glucose and triglycerides if an entire study had skipped its blood pressure, blood count, glucose and lipid panels?

We hid those panels together, then repeated the experiment with other combinations. Each participant kept the exact same 128 possible values of each underlying measurement under all three methods. Only the pairing changed.

## Results

Among 11,637 women in Continuous NHANES, the measured correlation between fasting glucose and fasting triglycerides was **0.230**. The original profiles gave 0.062. Direct pairing overshot at 0.372. Adjusted pairing gave **0.234**.

We selected **adjusted empirical pairing** for the [next reconstruction](../../../docs/research-rules.md#unified-database). Across 168 tests it had the lowest average correlation error in both sexes. Lower values in the table mean the reconstructed correlations were closer to the measured ones.

| Measurements compared | Sex | Original | Direct pairing | Adjusted pairing |
| --- | --- | ---: | ---: | ---: |
| Across different panels | Men | 0.0524 | 0.0448 | **0.0406** |
| Across different panels | Women | 0.0528 | 0.0569 | **0.0445** |
| Within the same panel | Men | 0.0655 | 0.0578 | **0.0561** |
| Within the same panel | Women | 0.0683 | 0.0654 | **0.0648** |

Among 4,402 estimable cross-panel comparisons, adjusted pairing improved 1,688 and worsened 1,148. The other 1,566 kept their original estimates because no usable joint donor pattern was available. A further 203 comparisons lacked enough information to calculate correlations. The advantage for adjusted pairing persisted with Continuous NHANES left out of the summary.

**A better average can still miss an important relationship.** In the same four-panel test, the correlation between fasting glucose and HbA1c was 0.85. Direct pairing recovered 0.78 and adjusted pairing 0.61. When grip, glucose, vitamins and urine were hidden together, we lacked joint donors and all three methods gave 0.41.

For calculated biomarkers the changes in individual error were small. For example, mean absolute error in women's mid-arm muscle circumference went from 2.508 to 2.511 cm with adjustment. The share of actual values inside its nominal 90% range fell from 83.7% to 82.4%.

[Full comparison](summary.csv) · [By study](studies.csv) · [By panel](panels.csv) · [Each biomarker pair](pairs.csv) · [Calculated measurements](derived.csv) · [Tests by study](tests.csv)

## What we hid

We used 13 overlapping sets of three or four panels. Each panel appeared four times. Each pair of panels appeared together exactly once. In a study that collected only some of the scheduled panels we hid every available one. A participant needed recorded readings or underlying inputs in at least two of those panels to contribute. We kept each study together, including all ten waves of Continuous NHANES.

Across all masks, 49,597 men and 57,690 women had at least two panels we could hide. The data allowed a check of 77 of 78 panel pairs in men and all 66 in women. No man had both grip and reaction time recorded.

## What we compared

We used the [whole-study test](../transfer/README.md) to produce the original profiles. We left the entire study out of model fitting. We hid the selected panels, their inputs and related predictors in the study. Visible readings could still inform a prediction.

The [single-panel experiment](../pairing/README.md) put a person's possible values in the order observed in other people. Doing this separately for each panel and joining them by row number would line up high readings in unrelated tests. Here we used one donor pattern for **all hidden panels together**.

- **Original** keeps the existing reconstruction.
- **Paired** copies the relative ordering from same-sex development participants with all the required inputs measured together. We use each measurement procedure's own ranks.
- **Adjusted** copies the ordering left after accounting for the donor's age and readings outside the hidden panels. We [subtract the predicted value and divide by the conditional standard deviation](../paired.py) on each procedure's normal rank scale. This is the selected method, called `residual` in the tables.

If no usable joint pattern existed we kept the original profiles. The tables identify these cases as `fallback`. We checked that every underlying list stayed identical after sorting. We then recalculated each formula inside each profile. The uncertainty of a ratio can change even if the uncertainty of each input stays the same.

## Reading the tables

We compare correlations on the same people with both results measured and an individual estimate for both. Each person contributes equal total weight. When a formula applies only to some of that person's profiles, those profiles share the weight. The error is the absolute difference between the actual and reconstructed correlations, averaged with the number of matched people per comparison as the weight.

`across` covers measurements from different panels. `within` covers two from one panel while at least one other panel was also hidden. Within-panel results can recur under different masks. `both_terms` includes pairs of eligible biomarkers and `underlying` includes pairs of their underlying measurements. These groups overlap. The summary above uses eligible biomarkers. Counts of matched pairs across tests can include one person many times.

The detailed results count unavailable predictions and estimates informed only by age and sex separately. A correlation also requires variation in both measurements. We suppress study-specific correlations with fewer than ten matched people. Totals retain them where estimable. The tests reuse previously studied data. We have kept the database and personal scoring unchanged. They cannot tell us about measurement pairs that were never observed together.

## Reproduce

Use the [private measurement store and supplementary sources](../README.md#reproduce-the-checks). The [test](../multiple.py) checks all recorded cross-panel counts directly against the source inventory. Only the [aggregate tables](../multiple_report.py) are public.

```powershell
python -m studies.reconstruction.multiple $store $extras $out
python -m studies.reconstruction.multiple_report $out studies/reconstruction/simultaneous
```
