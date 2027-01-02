# Biomarker curves before clock fitting

**[Find a biomarker](https://nopara73.github.io/LongevityWorldClock/curves/#guide)** · [All 56 eligible biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept) · [Every decision](decisions.md) · [Methods](methods.md) · [Sources](sources.md)

**[Step 12 · Acquire repeatability data](decisions.md#step-12-retests)**. We checked 160 biomarkers and 9 additional inputs. We found comparable retests for 103 biomarkers and all their ingredients.

**[Step 13 · Require predictive value for mortality](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/kept)**. We tested the association with survival in each sex. 96 biomarkers passed after correction for multiple testing.


## Which results can we use?

A score can improve when a measurement moves in a direction we would hesitate to recommend. For instance, the men’s [waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m31) scores better as it rises from 0.50 to 0.58. [NICE](https://www.nice.org.uk/guidance/ng246/chapter/Identifying-and-assessing-overweight-obesity-and-central-adiposity) advises keeping waist circumference below half of height.

**Step 14 · [Exclude conflicts with recommendations](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/conflicts).** Under rule G, direct advice against the change is enough to exclude the curve. A personal preference or a proposed healthy range needs a second finding on the same change. That can be a risk or classification boundary, a threshold for action, a laboratory limit or evidence from an intervention. One source can supply both findings.

**[Each input must also pass](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/combined).** Hold FEV₁ at 3 L and let forced vital capacity fall from 4.5 to 4 L. The ratio rises from 67% to 75% and scores better in both sexes. Losing lung capacity should never improve the score, so we excluded [FEV₁/FVC](https://nopara73.github.io/LongevityWorldClock/curves/#m83).

We ran 177 input checks across 70 sex-specific curves for 39 combined biomarkers. For each participant, we varied one input across its measured range and held the others fixed. One conflict anywhere on the measured curve is enough. This eliminated [another 44 curves](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/inputs). [Explore the checks](decisions.md#one-input-at-a-time).

- **Excluded.** The men’s [suprailiac skinfold](https://nopara73.github.io/LongevityWorldClock/curves/#m447) score improves from 18–19 to 30–31 mm and reaches its minimum at 31.4 mm. [Siim Land](https://podcasts.apple.com/in/podcast/471-ranking-100-health-biomarkers-most-to-least-important/id1294115422?i=1000727632959) prefers less subcutaneous fat in men. [Beachbody’s caliper chart](https://img1.beachbodyimages.com/teambeachbody/image/upload/Teambeachbody/shared_assets/Shop/Gear/Body-Fat-Tester/Safety-Insert/Body-Fat-Tester-Saftey-Insert-us-en-122916.pdf) places the higher reading in its “overfat” band at every male age. This is a consumer classification, and the survey used a slightly different measurement protocol. Women’s skinfold fell out at Step 13.
- **Kept.** Women’s [fasting glucose](https://nopara73.github.io/LongevityWorldClock/curves/#m85) reaches its minimum at 5.07 mmol/L. [Longevity Tools](https://www.longevity-tools.com/biomarker/S-glucose) proposes an upper limit of 4.88. We found no corroborating evidence against that increase.

We checked 176 sex-specific curves. 77 failed the direction check. Among those retained, 39 showed agreement, 21 went against a preference without corroboration and 39 had no applicable direction. **[56 distinct biomarkers remain](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept).**

### Which combinations remain?

| Combination | Men | Women |
|---|---|---|
| [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/curves/#m7088) | Out at Step 14 | Kept |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/curves/#m7074) | Kept | Out at Step 13 |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/curves/#m6628) | Kept | Kept |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m118) | Kept | Kept |
| [Transferrin saturation](https://nopara73.github.io/LongevityWorldClock/curves/#m129) | Kept | Kept |

## Which formulas count once?

[Estimated VLDL cholesterol](https://nopara73.github.io/LongevityWorldClock/curves/#raw9134) divides [fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/curves/#m97) by five below 400 mg/dL. The cutoff changes who enters the comparison. Dividing by five preserves everyone’s order. We tested the full fasting range once. It fell out at Step 13 in both sexes. [Routine serum triglycerides](https://nopara73.github.io/LongevityWorldClock/curves/#m1235) use a different collection protocol and passed in women.

[FEV₁ quotient](https://nopara73.github.io/LongevityWorldClock/curves/#raw8928) rescales [FEV₁](https://nopara73.github.io/LongevityWorldClock/curves/#m81) by a constant within each sex. [Uncorrected arm muscle area](https://nopara73.github.io/LongevityWorldClock/curves/#raw8893) squares [mid-arm muscle circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m6628) and divides by 4π. Both formulas preserve the order of the original readings. We grouped each with its source at Step 2.

## From data to the pool

A biomarker counts once in the last column if it qualifies in either sex. The same biomarker can fail at different steps in men and women.

| Step | Men | Women | Either sex |
|---|---|---|---|
| 11 · Linked data | 160 | 158 | 160 |
| 12 · Repeat measurements | 103 | 103 | 103 |
| 13 · Mortality association | 86 | 90 | 96 |
| 14 · No conflict under G | 48 | 51 | 56 |

Of 206 sex-specific entries, 202 have fitted scores. Only improvements within measured values count. A capacity such as [grip strength](https://nopara73.github.io/LongevityWorldClock/curves/#m53) stops earning credit at the plateau (45.2 kgf in men and 34.4 kgf in women). The plateau continues beyond the strongest grip. A fitted minimum is not a treatment target.

**[Supplementary hazard ratios and 95% confidence intervals](https://nopara73.github.io/LongevityWorldClock/curves/#hazards).** We attempted all 103 biomarkers entering Step 13. We could estimate 203 of 206 sex-specific curves. The guide gives the reason for each missing estimate. Of the 202 curves we could compare across halves of follow-up, 26 differed after multiple testing. These [comparisons](methods.md#hazard-ratios) play no part in selection.

### Painful losses

- **[Pulse pressure](https://nopara73.github.io/LongevityWorldClock/curves/#m7414).** With systolic pressure fixed at 135 mmHg, raising diastolic pressure from 80 to 85 narrows the gap. Both scores improve.
- **[Albumin-adjusted calcium](https://nopara73.github.io/LongevityWorldClock/curves/#m7235).** At the same total calcium, both scores can improve as albumin rises past the upper reference limit.
- **[Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m32).** At a 100 cm hip circumference, the women’s score improves when waist circumference rises from 70 to 75 cm. The men’s result fell out at Step 13.
- **Blood lipids.** All three [LDL calculations](https://nopara73.github.io/LongevityWorldClock/curves/#m93) and the [total cholesterol to HDL ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m1226) would give better scores for increases that run against direct advice. They fail for both sexes.
- **Women’s resting heart rate.** The score improves from 50 to 62.6 bpm. The first reading accepted a healthy example below 50 bpm alongside a risk association. The [repeat](https://nopara73.github.io/LongevityWorldClock/curves/#m9) questioned whether that example applied without knowing heart rate variability.
- **Men’s white blood cell count.** Two proposed ranges end at 6 thousand cells/µL. The source also reports higher mortality in a band starting at 6. The score improves up to [6.08](https://nopara73.github.io/LongevityWorldClock/curves/#m108). Even this small overlap counts.
- **Repeatability.** We lacked comparable retests for 57 biomarkers, including [ApoB](https://nopara73.github.io/LongevityWorldClock/curves/#m98) and [heart rate variability](https://nopara73.github.io/LongevityWorldClock/curves/#m13).

[All Step 14 conflicts with the evidence for each](decisions.md#step-14-conflicts) · [Every retest](decisions.md#step-12-retests)

## Independent repeat

Two independent readings checked what each passage said. We applied the same rule to each set of answers. The first determined selection. The repeat measures consistency among the curves we could check.

| Group | Same interpretation | Same keep or exclude decision |
|---|---|---|
| Men | 85/86 (98.8%) | 86/86 (100.0%) |
| Women | 89/90 (98.9%) | 89/90 (98.9%) |
| Both | 174/176 (98.9%) | 175/176 (99.4%) |

Only women’s resting heart rate changed selection. The interpretations also differed for men’s resting heart rate. [See both readings](decisions.md#independent-readings).

## Sources

Steps 9 and 14 use the same [101 sources](sources.md). We chose additional sources after seeing the curves. In particular, we sought guidance on suprailiac skinfold after seeing the high minimum in men. These checks are exploratory. Agreement between readings cannot establish that a classification is medically correct.

We checked the recommendations against the 478 accessible measurements. The raw skinfold already qualified. Beachbody’s separate body-fat estimate uses age and leaves at Step 3. [The full inventory counts](sources.md#screening-counts) include it.

Of 242 measurements that reached the data search, 160 had usable individual follow-up. We could not obtain that link for [risk-weighted ApoB](sources.md#risk-weighted-apob) or for 3 [InBody estimates of body fat](sources.md#inbody).

[Changes by decision](decisions.md#screening-changes)


[Step 15 · Repeatability](https://nopara73.github.io/LongevityWorldClock/curves/#step-15/kept) · [Step 21 · Final biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-21/kept) · [How we distribute influence](../../docs/influence.md)
