# Mortality prediction with masked panels · archived experiment

This experiment used frozen equations. See the [current mortality tests](../../docs/performance.md) and [missing-panel results](../scoring/uncertainty.md).

**Neither method won consistently.** Among 38,332 test participants the largest difference was 0.64 percentage points. All four paired intervals included zero. These comparisons leave room for small advantages in either direction.

We compared both scores on the same people with the same available readings. For each comparable pair, a higher score for the person who died first earns one point. A tied score earns half a point. The C-index averages those points after adjusting for age. A C-index of 0.64 means about 64% correct. Chance gives 0.50.

| Test | People | Deaths | Published C (95% CI) | New C (95% CI) | Change in points (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Internal · men | 13,438 | 3,606 | 0.6385 (0.6261–0.6508) | 0.6340 (0.6209–0.6468) | -0.46 (-0.93 to +0.01) |
| Internal · women | 14,950 | 2,893 | 0.6281 (0.6145–0.6415) | 0.6293 (0.6155–0.6430) | +0.12 (-0.42 to +0.66) |
| Later · men | 4,792 | 162 | 0.7173 (0.6626–0.7663) | 0.7237 (0.6696–0.7719) | +0.64 (-0.49 to +1.77) |
| Later · women | 5,152 | 81 | 0.6742 (0.5734–0.7611) | 0.6756 (0.5737–0.7633) | +0.15 (-0.79 to +1.09) |

Here “Published” means the published equation evaluated on the same inputs and with the same age adjustment as the new score. The change is in percentage points. The paired 95% confidence interval accounts for both methods predicting the same deaths. The later test used the 2015–18 US surveys, with shorter follow-up and far fewer deaths. Both samples have informed research decisions.

## What happens when readings go missing?

Hiding three quarters of the available groups cost the new score 4.6 points in men and 4.8 in women internally. The greatest loss came in the later women’s sample, where the new score fell 6.7 points and the published method fell 5.9. Only 81 deaths were recorded in that entire later sample.

In a subset of 34,570 people we hid roughly a quarter, half and three quarters of each person’s available measurement groups. We hid related tests together and used the same people at every level. “None” uses everything available at the visit. Nobody supplied every input.

| Test | People | Score | None | 25% | 50% | 75% | Change at 75% (points, 95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Internal · men | 11,703 | Published | 0.6421 | 0.6333 | 0.6163 | 0.5923 | -4.99 (-6.11 to -3.86) |
| Internal · men | 11,703 | New | 0.6367 | 0.6297 | 0.6139 | 0.5903 | -4.64 (-5.83 to -3.45) |
| Internal · women | 13,355 | Published | 0.6292 | 0.6178 | 0.6052 | 0.5791 | -5.01 (-6.32 to -3.69) |
| Internal · women | 13,355 | New | 0.6297 | 0.6188 | 0.6051 | 0.5813 | -4.84 (-6.18 to -3.49) |
| Later · men | 4,574 | Published | 0.7273 | 0.7122 | 0.7054 | 0.6820 | -4.53 (-7.56 to -1.49) |
| Later · men | 4,574 | New | 0.7283 | 0.7124 | 0.7152 | 0.6849 | -4.34 (-7.98 to -0.69) |
| Later · women | 4,938 | Published | 0.6893 | 0.6855 | 0.6773 | 0.6303 | -5.90 (-11.19 to -0.61) |
| Later · women | 4,938 | New | 0.6887 | 0.6864 | 0.6672 | 0.6214 | -6.73 (-11.28 to -2.19) |

<details>
<summary>Differences between methods at each level of missing information</summary>

Each entry gives the new C-index minus the published method’s C-index in percentage points, with a paired 95% interval.

| Test | None | 25% | 50% | 75% |
| --- | ---: | ---: | ---: | ---: |
| Internal · men | -0.55 (-1.02 to -0.07) | -0.35 (-0.85 to +0.14) | -0.24 (-0.77 to +0.29) | -0.20 (-0.75 to +0.35) |
| Internal · women | +0.05 (-0.50 to +0.60) | +0.10 (-0.46 to +0.66) | -0.01 (-0.55 to +0.54) | +0.22 (-0.37 to +0.81) |
| Later · men | +0.10 (-1.06 to +1.26) | +0.02 (-1.64 to +1.67) | +0.98 (-0.51 to +2.47) | +0.29 (-1.11 to +1.69) |
| Later · women | -0.06 (-1.01 to +0.90) | +0.09 (-1.45 to +1.62) | -1.01 (-2.39 to +0.38) | -0.89 (-2.95 to +1.17) |

</details>

## What changed in the calculation?

We kept all 45 mortality curves for men and 48 for women. We calibrated their multipliers on measured pairs in 31,470 men and 35,136 women. We [measured overlap](overlap.md) where possible and estimated the 14 missing correlations. We reconstructed missing readings using [joint profiles](uncertainty.md), calculated every combination within each profile and averaged the scores. Age entered the comparison of outcomes and stayed out of the personal score.

Some tests used procedures with no compatible training records. We set those readings aside for both methods. For each term the joint model could not reconstruct under the required protocol, we used its average development contribution. Everyone missing that procedure received the same value. This limits what the comparison can tell us about a fully measured panel.

| Test | Measured | Ghost estimate | Common value | Removed readings | Restored readings |
| --- | ---: | ---: | ---: | ---: | ---: |
| Internal · men | 50.5% | 7.3% | 42.2% | 5,797 | 716 |
| Internal · women | 50.1% | 9.9% | 40.1% | 6,575 | 0 |
| Later · men | 42.9% | 9.5% | 47.6% | 47,038 | 0 |
| Later · women | 48.6% | 13.1% | 38.3% | 50,683 | 0 |

The percentages count terms across compared participants. Common values covered 38–48% of those terms. For the original test groups, the last two columns count recorded results that lost or gained eligibility under the protocol checks. Some existing values also needed correction.

<details>
<summary>Separate the effects of evaluation, inputs, reconstruction and weights</summary>

| Test | Published | Equal weights | Matched people | Matched inputs | Same fallback | Ghosts | New weights |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Internal · men | 0.6370 | 0.6387 | 0.6388 | 0.6385 | 0.6362 | 0.6343 | 0.6340 |
| Internal · women | 0.6287 | 0.6286 | 0.6283 | 0.6281 | 0.6269 | 0.6301 | 0.6293 |
| Later · men | 0.6985 | 0.7259 | 0.7259 | 0.7173 | 0.7232 | 0.7244 | 0.7237 |
| Later · women | 0.7167 | 0.6898 | 0.6898 | 0.6742 | 0.6813 | 0.6838 | 0.6756 |

Read across each row. The first column reproduces the [published results](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-31.11/docs/performance.md). We then gave participants equal weight and refitted the continuous age adjustment in development. Next we restricted the test to people both methods could score, then used the same protocol-checked measurements. In “Same fallback” we gave the published method the same common values for unsupported terms. We then estimated the remaining gaps with ghosts, keeping the published weights. The last column applies the new multipliers and overlap discounts. Each column keeps the changes to its left.

With the same fallback and the same weights, switching to ghosts changed the C-index by −0.19 to +0.32 percentage points across the four samples. Changing the weights then cost 0.81 points in the later women’s sample (paired 95% interval for the change −1.39 to −0.24). These extra comparisons were exploratory and had no correction for multiple testing.

The same-support check keeps pairs with identical sets of supported terms. All common contributions cancel within such pairs. A C-index close to 0.50 for age alone indicates little remaining ranking advantage from age under this adjustment.

| Test | Pairs | Same support | Age alone | Same support change (points, 95% CI) |
| --- | ---: | ---: | ---: | ---: |
| Internal · men | 3,567,827 | 2,800,383 | 0.4906 | -0.27 (-0.73 to +0.19) |
| Internal · women | 3,734,468 | 2,917,685 | 0.4891 | +0.22 (-0.38 to +0.82) |
| Later · men | 343,286 | 343,286 | 0.4989 | +0.64 (-0.49 to +1.77) |
| Later · women | 187,958 | 187,958 | 0.4920 | +0.15 (-0.79 to +1.09) |

</details>

<details>
<summary>Who was included and how uncertainty was calculated</summary>

| Test | Original | No usable term | No feasible profiles | Compared | Four or more groups | All masks |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Internal · men | 13,443 | 0 | 5 | 13,438 | 11,707 | 11,703 |
| Internal · women | 15,006 | 1 | 55 | 14,950 | 13,427 | 13,355 |
| Later · men | 4,795 | 3 | 0 | 4,792 | 4,574 | 4,574 |
| Later · women | 5,158 | 6 | 0 | 5,152 | 4,938 | 4,938 |

Of 38,402 original test participants, ten had no usable term and 60 had no feasible reconstruction. For the masking test we required at least four available groups so we could remove three quarters and still score a person. We used one randomly ordered sequence of groups per person. The masking comparison used 34,570 people with estimates at all four levels, so its starting C-indices differ from the first table.

Comparisons stayed within sex and study wave. Follow-up had to overlap and the earlier observed endpoint had to be a death. Both methods used the same age adjustment learned in development. Intervals account for repeated use of each person, sampling clusters and strata. They condition on the masks and the fitted models and omit uncertainty from model selection. These comparisons are exploratory.

</details>

[Complete estimates, calibration counts and exclusions](validation.json) · [Analysis code](validation.py) · [Reconstruction inputs](README.md#reproduce-the-checks)

To reproduce the comparison, use the study environment, linked follow-up and verified store from the reconstruction instructions.

```powershell
python -m studies.reconstruction.validation $store $extras "$out/validation.json"
```
