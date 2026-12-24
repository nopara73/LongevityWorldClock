# How much do the data sources matter?

A clock trained in hospitals might pick up signs of acute illness that matter much less in healthy adults. The sources we chose for the recommendation filter can also decide which readings get a chance to compete.

We fitted two alternative clocks for each sex. We repeated selection, tuning and conversion to years for each. We did not choose between them by comparing test scores.

## How many measurements had evidence?

| Analysis | Linked examinations | Recommended use | Dedicated review | Linked data | Mortality signal | Medical agreement |
|---|---:|---:|---:|---:|---:|---:|
| Main study | 111,028 | 382 | 264 | 174 | 97 | 58 |
| Without clinical cohorts | 101,926 | 382 | 264 | 155 | 97 | 58 |
| Without recommendations from sources 86–100 | 111,028 | 320 | 225 | 156 | 87 | 56 |

The first number counts examinations with follow-up. Each subsequent column counts distinct measurements that passed that step in at least one sex. A person could contribute several measurements. Each comparison below requires both equations to rank the very same pairs.

## What each analysis selected

| Analysis | Finalists · men / women | Men · inputs | Women · inputs | Example man · years | Example woman · years |
|---|---:|---:|---:|---:|---:|
| Main study | 45 / 43 | 14 | 17 | 36.42 | 21.63 |
| Without clinical cohorts | 45 / 43 | 13 | 17 | 36.38 | 21.49 |
| Without recommendations from sources 86–100 | 45 / 41 | 14 | 18 | 36.42 | 20.46 |

Each equation uses its own scale and draws inputs from [the same two fictional profiles](examples.md). A difference in reference years can come from the score, the conversion or both.

## Comparisons on the same people

In the internal test, all four intervals for the differences included zero. In later surveys, omitting sources 86–100 raised C in women by 0.0197. 80 deaths determined the order of those pairs. These are exploratory comparisons. The intervals make no adjustment for comparing two alternatives in each sex and sample.

A positive difference favors the main study. Intervals account for paired comparisons and hold the fitted equations fixed. Where no comparison was possible, we show a dash. A comparison with estimates can use other measurements to supply missing terms. The calculator requires every reading.

### Without clinical cohorts

We removed all patient cohorts marked clinical in the [study list](surveys.md), including hospital stays ending at live discharge. Only the remaining populations can contribute to a paired comparison.

| Group and data | People | Deaths | Pairs | Alternative C | Main C | Difference (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Men · internal, estimates allowed | 12,480 | 3,454 | 62,418 | 0.6532  (0.6317, 0.6741) | 0.6478  (0.6253, 0.6697) | −0.0053  (−0.0123, +0.0016) |
| Men · internal, fully measured | 2,418 | 453 | 3,978 | 0.7257  (0.6674, 0.7772) | 0.7064  (0.6447, 0.7614) | −0.0193  (−0.0506, +0.0120) |
| Women · internal, estimates allowed | 13,580 | 2,643 | 60,059 | 0.6128  (0.5899, 0.6353) | 0.6123  (0.5893, 0.6347) | −0.0006  (−0.0018, +0.0007) |
| Women · internal, fully measured | 0 | 0 | 0 | — | — | — |
| Men · later US, estimates allowed | 4,798 | 162 | 5,421 | 0.7175  (0.6086, 0.8059) | 0.7064  (0.5953, 0.7974) | −0.0111  (−0.0367, +0.0145) |
| Men · later US, fully measured | 0 | 0 | 0 | — | — | — |
| Women · later US, estimates allowed | 5,158 | 81 | 2,820 | 0.7425  (0.6013, 0.8465) | 0.7433  (0.6028, 0.8468) | +0.0008  (−0.0013, +0.0029) |
| Women · later US, fully measured | 0 | 0 | 0 | — | — | — |

<details>
<summary>19 measurements that would no longer reach mortality testing</summary>

[Peripheral oxygen saturation](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/12), [Heart rate variability (SDNN)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/13), [Mini-Mental State Examination score](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/884), [Activated partial thromboplastin time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/975), [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1064), [White blood cell count (urine microscopy)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1091), [Cortisol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1096), [Prolactin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1101), [Direct bilirubin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1254), [Transferrin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1454), [Protein/Creatinine Ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1561), [Heart rate variability (RMSSD)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6462), [Heart rate variability (pNN50)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6463), [Heart rate variability (high-frequency power)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6465), [Heart rate variability (low-frequency power)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6466), [Six-minute walk distance (6MWD)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6472), [Resting LF/HF heart-rate variability ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7113), [Percentage weight loss over six months](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7227), [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7234).

</details>

**Men**

- Finalists stayed the same.
- Terms only in the main study — [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/121).
- Inputs only in the main study — Alkaline phosphatase.

**Women**

- Finalists stayed the same.
- Terms stayed the same.
- Inputs stayed the same.

### Without recommendations from sources 86–100

We removed support credited to [this group of sources](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#step-7/added) at Step 7. The inventory stayed the same. A measurement could have another valid use among the other sources. This tests reliance on the cited recommendation and does not repeat a search for alternatives.

| Group and data | People | Deaths | Pairs | Alternative C | Main C | Difference (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Men · internal, estimates allowed | 13,449 | 3,612 | 63,619 | 0.6438  (0.6218, 0.6653) | 0.6438  (0.6218, 0.6653) | 0.0000  (0.0000, 0.0000) |
| Men · internal, fully measured | 2,418 | 453 | 3,978 | 0.7064  (0.6447, 0.7614) | 0.7064  (0.6447, 0.7614) | 0.0000  (0.0000, 0.0000) |
| Women · internal, estimates allowed | 14,013 | 2,701 | 60,264 | 0.6117  (0.5885, 0.6343) | 0.6123  (0.5895, 0.6347) | +0.0007  (−0.0051, +0.0064) |
| Women · internal, fully measured | 0 | 0 | 0 | — | — | — |
| Men · later US, estimates allowed | 4,798 | 162 | 5,421 | 0.7064  (0.5953, 0.7974) | 0.7064  (0.5953, 0.7974) | 0.0000  (0.0000, 0.0000) |
| Men · later US, fully measured | 0 | 0 | 0 | — | — | — |
| Women · later US, estimates allowed | 5,158 | 81 | 2,820 | 0.7631  (0.6242, 0.8620) | 0.7433  (0.6028, 0.8468) | −0.0197  (−0.0315, −0.0080) |
| Women · later US, fully measured | 0 | 0 | 0 | — | — | — |

<details>
<summary>18 measurements that would no longer reach mortality testing</summary>

[Urine concentration (specific gravity)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/142), [Reaction time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/165), [Corrected QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/545), [PQ interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/682), [QRS duration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/690), [QT interval](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/691), [R axis](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/692), [Five-times sit-to-stand completion time (5×STS)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/911), [Glucose, refrigerated serum](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/958), [Serum Total IgE antibody,](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1208), [Cholesterol Ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1226), [Onodera prognostic nutritional index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7152), [Percentage weight loss over six months](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7227), [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7234), [Albumin-adjusted serum calcium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7235), [Change in measured body weight](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7522), [Rate of body weight change](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7523), [Change in body mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7524).

</details>

**Men**

- Finalists stayed the same.
- Terms stayed the same.
- Inputs stayed the same.

**Women**

- Finalists only in the main study — [Glucose, refrigerated serum](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/958), [Cholesterol Ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1226).
- Terms only in the main study — [Glucose, refrigerated serum](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/958).
- Terms only in the alternative — [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1239), [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7414).
- Inputs only in the main study — Serum glucose.
- Inputs only in the alternative — Mean seated diastolic pressure, Spot urine albumin.

The alternative uses pulse pressure, the difference between systolic and diastolic pressure. Both equations already use systolic pressure. That makes diastolic pressure one extra reading, even though it failed as a target on its own.

## Uncertain tails

A test can warn us reliably about one extreme even if we have little information about the other. At [Step 11](direction.md), we kept such readings only when the well-supported direction was a concern in its own right, covered at least half the distribution and agreed with the ordering between the endpoints.

Here we required evidence on **both sides of every fitted turn**. A curve with no turn faced the same rule as before. This check changes the list of finalists only. We didn’t use it to choose or refit the equations.

| Rule | Men | Women | Either sex | Both |
|---|---:|---:|---:|---:|
| Step 11 | 45 | 43 | 58 | 30 |
| Both sides required | 22 | 29 | 38 | 13 |

<details>
<summary>Men · 23 measurements that depended on one side</summary>

| Measurement | Uncertain side | Clear side · pairs | Clear side · C (adjusted interval) | Fitted term |
|---|---|---:|---:|---|
| [Waist circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/20/men) | Low | 44,582 | 0.573  (0.537, 0.608) | Yes |
| [Waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/31/men) | Low | 51,890 | 0.583  (0.550, 0.615) | Yes |
| [Fasting glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/85/men) | Low | 11,798 | 0.597  (0.533, 0.658) | No |
| [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/87/men) | Low | 122,229 | 0.569  (0.536, 0.601) | No |
| [Red cell distribution width](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/106/men) | Low | 122,257 | 0.617  (0.584, 0.650) | Yes |
| [Urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/118/men) | High | 80,666 | 0.567  (0.520, 0.613) | Yes |
| [Aspartate aminotransferase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/120/men) | Low | 23,951 | 0.580  (0.522, 0.635) | No |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/125/men) | Low | 50,370 | 0.585  (0.548, 0.622) | Yes |
| [25-Hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/130/men) | High | 74,831 | 0.566  (0.525, 0.606) | No |
| [Folate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/132/men) | High | 113,506 | 0.549  (0.518, 0.579) | No |
| [C-reactive protein (CRP / hs-CRP)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1125/men) | High | 87,734 | 0.546  (0.521, 0.570) | No |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6628/men) | High | 160,507 | 0.554  (0.531, 0.577) | No |
| [FEV₁/FEV₆ ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6629/men) | High | 45,908 | 0.581  (0.544, 0.616) | No |
| [Relative fat mass (RFM)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6636/men) | Low | 51,890 | 0.583  (0.550, 0.615) | No |
| [Conicity index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6639/men) | Low | 79,353 | 0.578  (0.550, 0.605) | Yes |
| [Relative grip strength per body mass](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/6641/men) | High | 9,199 | 0.611  (0.547, 0.671) | No |
| [Waist-to-thigh circumference ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7048/men) | Low | 87,659 | 0.578  (0.541, 0.614) | No |
| [Weight-adjusted waist index (WWI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7052/men) | Low | 102,480 | 0.582  (0.553, 0.611) | Yes |
| [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7077/men) | Low | 7,332 | 0.596  (0.526, 0.662) | No |
| [Metabolic score for insulin resistance (METS-IR)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7082/men) | Low | 12,195 | 0.609  (0.537, 0.676) | No |
| [Triglyceride–glucose index × BMI (TyG-BMI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7083/men) | Low | 13,039 | 0.612  (0.544, 0.676) | No |
| [Triglyceride–glucose index × waist circumference (TyG-WC)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7084/men) | Low | 16,324 | 0.599  (0.536, 0.660) | No |
| [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7088/men) | Low | 48,551 | 0.548  (0.506, 0.588) | No |

</details>

<details>
<summary>Women · 14 measurements that depended on one side</summary>

| Measurement | Uncertain side | Clear side · pairs | Clear side · C (adjusted interval) | Fitted term |
|---|---|---:|---:|---|
| [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7/women) | Low | 139,537 | 0.550  (0.523, 0.577) | Yes |
| [Waist circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/20/women) | Low | 117,964 | 0.571  (0.536, 0.606) | Yes |
| [Calf circumference](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/30/women) | High | 12,909 | 0.576  (0.519, 0.630) | No |
| [Fasting glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/85/women) | Low | 16,077 | 0.584  (0.531, 0.636) | No |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/94/women) | High | 134,680 | 0.564  (0.534, 0.593) | Yes |
| [Red cell distribution width](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/106/women) | High | 83,254 | 0.558  (0.524, 0.592) | Yes |
| [Folate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/132/women) | High | 108,335 | 0.560  (0.519, 0.600) | No |
| [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/135/women) | Low | 41,608 | 0.584  (0.524, 0.642) | Yes |
| [Glucose, refrigerated serum](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/958/women) | Low | 94,744 | 0.575  (0.545, 0.604) | Yes |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1239/women) | High | 83,905 | 0.549  (0.508, 0.589) | No |
| [Triglyceride–glucose index × BMI (TyG-BMI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7083/women) | Low | 18,839 | 0.578  (0.527, 0.627) | No |
| [Triglyceride–glucose index × waist circumference (TyG-WC)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7084/women) | Low | 19,412 | 0.578  (0.527, 0.628) | No |
| [Triglyceride–glucose index × waist-to-height ratio (TyG-WHtR)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7085/women) | Low | 19,496 | 0.577  (0.528, 0.625) | No |
| [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7414/women) | Low | 110,101 | 0.553  (0.528, 0.578) | No |

</details>

High and low refer to the measurement. The intervals allow for checking multiple splits. A fitted term means the index itself entered the published equation. Its raw ingredients may contribute separately.

[Study populations](cohorts.md) · [Test results](performance.md) · [Reference years](years.md)
