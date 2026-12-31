# Which possible readings belong together?

Suppose two of your possible fasting glucose readings are 90 and 180 mg/dL, and two of your possible HbA1c readings are 5% and 8%. Which glucose reading goes with 8%? Swapping their partners changes how often you get two high readings together. It leaves both lists intact.

We tested this with the [same whole studies and hidden panels](../transfer/README.md). Each person kept exactly the same 128 possible values of each underlying measurement. We changed only their order within that person. A combination such as urine albumin divided by urine creatinine was recalculated after pairing.

## Fasting glucose and HbA1c

| Study with all glucose tests hidden in women | Women with both tests | Measured correlation | Original | Paired like measured readings | Paired after adjustment |
| --- | ---: | ---: | ---: | ---: | ---: |
| Continuous NHANES | 11,761 | 0.848 | 0.359 | 0.644 | 0.446 |
| NHANES III | 3,721 | 0.853 | 0.462 | 0.772 | 0.610 |

In Continuous NHANES, **78%** of the women in the highest 5% for fasting glucose were also in the highest 5% for HbA1c. At the low end only **21%** overlapped. The original reconstruction put 23% together at the high end and 24% at the low end. Copying the pattern of measured readings gave 53% at the high end and 22% at the low end.

In the reverse test, the new pairing brought the high-end overlap closer to the observed 83%, from 31% to 58%. It also put too many low readings together, 34% against an observed 16%. We used the top and bottom 5% to illustrate the pattern. Neither cutoff entered the reconstruction. Ties share the mass at each boundary.

[Both glucose tests, including the extremes](glucose.csv)

## Across all panels

Lower is better. Each entry is the mean absolute difference between the measured and reconstructed correlations. A measured correlation of 0.85 and a reconstructed one of 0.65 give an error of 0.20. We weight each comparison by the number of people with both readings and an individual estimate.

| Biomarker pairs | Original | Paired | Paired after adjustment |
| --- | ---: | ---: | ---: |
| Men, all panels | 0.0659 | 0.0568 | **0.0527** |
| Women, all panels | 0.0698 | **0.0665** | 0.0677 |
| Men, excluding glucose tests | 0.0619 | 0.0555 | **0.0498** |
| Women, excluding glucose tests | 0.0641 | 0.0653 | **0.0639** |

There were 713 comparisons of two eligible biomarkers by study and sex. Direct pairing brought 313 closer to the measurements, made 375 worse and left 25 unchanged. With adjustment, 381 improved, 307 worsened and 25 stayed the same. A few large improvements can outweigh many small losses. For women's spirometry the average error rose from 0.014 to 0.066 with direct pairing.

**Every underlying measurement retained its individual prediction and uncertainty range.** Calculated biomarkers sometimes lost accuracy. For example, the nominal 90% ranges for women's mid-arm muscle circumference covered 82.5% of the measurements originally, 76.6% with direct pairing and 79.6% after adjustment.

[All panels](summary.csv) · [Each measured pair](pairs.csv) · [Errors in calculated biomarkers](derived.csv)

## How the test works

1. Leave the whole study out of training. Hide a panel, its ingredients and related readings for everyone in that study. Generate the original possible profiles once. Neither pairing method gets to see the hidden results.
2. Find same-sex development participants in the other studies with all the underlying measurements in that panel taken together. Convert each reading to a rank on its own measurement procedure. For example, the five-input glucose panel had 2,376 such women when Continuous NHANES was hidden, and 2,039 when NHANES III was hidden.
3. For **paired**, use the order of those measured readings. For **residual**, first subtract what the model predicts from age and available readings outside the panel and divide by the conditional standard deviation, all on the normal rank scale. This tests whether the measured pairing would count information already used to predict the individual twice.
4. Select 128 joint rows, spreading them evenly over the first input's ranks and varying the positions deterministically by participant. Sort each of the person's possible readings into the corresponding order. Exchange values within the person if necessary to respect constraints, such as the weaker hand never exceeding the stronger hand. Verify the sorted lists are identical to the originals. Recalculate formulas from the new pairs.
5. Compare correlations on the same people as the original test. A single-input panel has nothing to pair. When the other studies have no complete panel, keep the original pairing and mark the donor count as zero. This happened for body measurements when NHANES III was hidden. No other development study had both hip and thigh circumference for the same people.

In the tables, `both_terms` includes pairs of eligible biomarkers, including calculated quantities. `underlying` covers pairs of underlying measurements, including inputs used only in formulas. One pair can appear in both summaries. We suppress individual study estimates with fewer than ten observations and keep them in the totals.

This experiment checks one hidden panel at a time. It cannot establish how to pair separate missing panels with each other. We used previously inspected studies and chose glucose as the example after seeing its error. The saved research database and clocks are unchanged.

### Reproduce the comparison

Use the [same private measurement store and supplementary studies](../README.md#reproduce-the-checks). The [pairing code](../paired.py) operates on one hidden panel. The [test](../paired_check.py) uses the same participant partitions as the whole-study comparison. The [report](../paired_report.py) checks the original pair counts and correlations before writing aggregate tables.

```powershell
python -m studies.reconstruction.paired_check $store $extras $out
python -m studies.reconstruction.paired_report $out studies/reconstruction/pairing
```
