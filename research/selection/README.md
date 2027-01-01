# Biomarker curves before clock fitting

**[Find a biomarker](https://nopara73.github.io/LongevityWorldClock/curves/#guide)** · [All 52 finalists](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept) · [Every decision](decisions.md) · [Methods](methods.md) · [Sources](sources.md)

45 biomarkers qualify for men and 47 for women. [How we combine their curves](../../docs/model.md) · [Equations and calculator](../../README.md)

## Which results can we use?

A score can improve when a measurement moves in a direction we would hesitate to recommend. For instance, the men’s [waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m31) scores better as it rises from 0.50 to 0.58. [NICE](https://www.nice.org.uk/guidance/ng246/chapter/Identifying-and-assessing-overweight-obesity-and-central-adiposity) advises keeping waist circumference below half of height.

**Step 13 · [Exclude conflicts with recommendations](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/conflicts).** Under rule G, direct advice against the change is enough to exclude the curve. A personal preference or a proposed healthy range needs a second finding on the same change. That can be a risk or classification boundary, a threshold for action, a laboratory limit or evidence from an intervention. One source can supply both findings.

**[Each input must also pass](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/combined).** Hold FEV₁ at 3 L and let forced vital capacity fall from 4.5 to 4 L. The ratio rises from 67% to 75% and scores better in both sexes. Losing lung capacity should never improve the score, so we excluded [FEV₁/FVC](https://nopara73.github.io/LongevityWorldClock/curves/#m83).

We ran 183 input checks across 72 sex-specific curves for 40 combined biomarkers. For each participant, we varied one input across its measured range and held the others fixed. One conflict anywhere on the measured curve is enough. This eliminated [another 44 curves](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/inputs). [Explore the checks](decisions.md#one-input-at-a-time).

- **Excluded.** The men’s [suprailiac skinfold](https://nopara73.github.io/LongevityWorldClock/curves/#m447) score improves from 18–19 to 30–31 mm and reaches its minimum at 31.4 mm. [Siim Land](https://podcasts.apple.com/in/podcast/471-ranking-100-health-biomarkers-most-to-least-important/id1294115422?i=1000727632959) prefers less subcutaneous fat in men. [Beachbody’s caliper chart](https://img1.beachbodyimages.com/teambeachbody/image/upload/Teambeachbody/shared_assets/Shop/Gear/Body-Fat-Tester/Safety-Insert/Body-Fat-Tester-Saftey-Insert-us-en-122916.pdf) places the higher reading in its “overfat” band at every male age. This is a consumer classification, and the survey used a slightly different measurement protocol. Women’s skinfold fell out at Step 12.
- **Kept.** Women’s [fasting glucose](https://nopara73.github.io/LongevityWorldClock/curves/#m85) reaches its minimum at 5.07 mmol/L. [Longevity Tools](https://www.longevity-tools.com/biomarker/S-glucose) proposes an upper limit of 4.88. We found no corroborating evidence against that increase.

We checked 205 sex-specific curves. 78 failed the direction check. Among those retained, 40 showed agreement, 24 went against a preference without corroboration and 63 had no applicable direction. The remaining Step 12 result, men’s [prothrombin time](https://nopara73.github.io/LongevityWorldClock/curves/#m1064), had no stable curve to check. **[74 distinct biomarkers remain](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/kept).**

**Step 14 · [Eliminate unreliable measurements](decisions.md#step-14-input-checks).** A previous measurement must predict a repeat better than the population median does. A calculation must pass along with every input. We assessed 74 candidates and separately checked 4 additional inputs. **[52 distinct biomarkers remain](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept).**

### Which combinations remain?

| Combination | Men | Women |
|---|---|---|
| [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/curves/#m7088) | Out at Step 13 | Kept |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/curves/#m7074) | Kept | Out at Step 12 |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/curves/#m6628) | Kept | Kept |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m118) | Kept | Kept |
| [Transferrin saturation](https://nopara73.github.io/LongevityWorldClock/curves/#m129) | Kept | Kept |

## Which formulas count once?

[Estimated VLDL cholesterol](https://nopara73.github.io/LongevityWorldClock/curves/#raw9134) divides [fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/curves/#m97) by five below 400 mg/dL. The cutoff changes who enters the comparison. Dividing by five preserves everyone’s order. We tested the full fasting range once. It fell out at Step 12 in both sexes. [Routine serum triglycerides](https://nopara73.github.io/LongevityWorldClock/curves/#m1235) use a different collection protocol and passed in women.

[FEV₁ quotient](https://nopara73.github.io/LongevityWorldClock/curves/#raw8928) rescales [FEV₁](https://nopara73.github.io/LongevityWorldClock/curves/#m81) by a constant within each sex. [Uncorrected arm muscle area](https://nopara73.github.io/LongevityWorldClock/curves/#raw8893) squares [mid-arm muscle circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m6628) and divides by 4π. Both formulas preserve the order of the original readings. We grouped each with its source at Step 2.

## From data to the pool

A biomarker counts once in the last column if it qualifies in either sex. The same biomarker can fail at different steps in men and women.

| Step | Men | Women | Either sex |
|---|---|---|---|
| 11 · Linked data | 160 | 158 | 160 |
| 12 · Mortality association | 101 | 105 | 115 |
| 13 · No conflict under G | 62 | 65 | 74 |
| 14 · Repeatable, including inputs | 45 | 47 | 52 |

Of 318 sex-specific entries, 294 have fitted scores. Only improvements within measured values count. A capacity such as [grip strength](https://nopara73.github.io/LongevityWorldClock/curves/#m53) stops earning credit at the plateau (45.2 kgf in men and 34.4 kgf in women). The plateau continues beyond the strongest grip. A fitted minimum is not a treatment target.

**[Supplementary hazard ratios and 95% confidence intervals](https://nopara73.github.io/LongevityWorldClock/curves/#hazards).** We attempted all 160 biomarkers entering Step 12. We could estimate 283 of 318 sex-specific curves. The guide gives the reason for each missing estimate. Of the 267 curves we could compare across halves of follow-up, 26 differed after multiple testing. These [comparisons](methods.md#hazard-ratios) play no part in selection.

### Painful losses

- **[Pulse pressure](https://nopara73.github.io/LongevityWorldClock/curves/#m7414).** With systolic pressure fixed at 135 mmHg, raising diastolic pressure from 80 to 85 narrows the gap. Both scores improve.
- **[Albumin-adjusted calcium](https://nopara73.github.io/LongevityWorldClock/curves/#m7235).** At the same total calcium, both scores can improve as albumin rises past the upper reference limit.
- **[Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m32).** At a 100 cm hip circumference, the women’s score improves when waist circumference rises from 70 to 75 cm. The men’s result fell out at Step 12.
- **Blood lipids.** All three [LDL calculations](https://nopara73.github.io/LongevityWorldClock/curves/#m93) and the [total cholesterol to HDL ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m1226) would give better scores for increases that run against direct advice. They fail for both sexes.
- **Women’s resting heart rate.** The score improves from 50 to 62.6 bpm. The first reading accepted a healthy example below 50 bpm alongside a risk association. The [repeat](https://nopara73.github.io/LongevityWorldClock/curves/#m9) questioned whether that example applied without knowing heart rate variability.
- **Men’s white blood cell count.** Two proposed ranges end at 6 thousand cells/µL. The source also reports higher mortality in a band starting at 6. The score improves up to [6.08](https://nopara73.github.io/LongevityWorldClock/curves/#m108). Even this small overlap counts.
- **Repeatability.** 19 biomarkers lacked comparable retests, including [heart rate variability](https://nopara73.github.io/LongevityWorldClock/curves/#m13), [magnesium](https://nopara73.github.io/LongevityWorldClock/curves/#m133) and the [timed chair test](https://nopara73.github.io/LongevityWorldClock/curves/#m911). For [sodium](https://nopara73.github.io/LongevityWorldClock/curves/#m111) and [bicarbonate](https://nopara73.github.io/LongevityWorldClock/curves/#m114) the median did better. [Total calcium](https://nopara73.github.io/LongevityWorldClock/curves/#m115) reduced error by 5.4%, short of statistical significance after correction (q = 0.064).

[All Step 13 conflicts with the evidence for each](decisions.md#step-13-conflicts) · [Every retest](decisions.md#step-14-input-checks)

## Independent repeat

Two independent readings checked what each passage said. We applied the same rule to each set of answers. The first determined selection. The repeat measures consistency among the curves we could check.

| Group | Same interpretation | Same keep or exclude decision |
|---|---|---|
| Men | 98/100 (98.0%) | 100/100 (100.0%) |
| Women | 104/105 (99.0%) | 104/105 (99.0%) |
| Both | 202/205 (98.5%) | 204/205 (99.5%) |

Only women’s resting heart rate changed selection. The interpretations also differed for men’s resting heart rate and a measure of heart rate variability in men. [See both readings](decisions.md#independent-readings).

## Sources

Steps 9 and 13 use the same [101 sources](sources.md). We chose additional sources after seeing the curves. In particular, we sought guidance on suprailiac skinfold after seeing the high minimum in men. These checks are exploratory. Agreement between readings cannot establish that a classification is medically correct.

We checked the recommendations against the 478 accessible measurements. The raw skinfold already qualified. Beachbody’s separate body-fat estimate uses age and leaves at Step 3. [The full inventory counts](sources.md#screening-counts) include it.

Of 242 measurements that reached the data search, 160 had usable individual follow-up. We could not obtain that link for [risk-weighted ApoB](sources.md#risk-weighted-apob) or for 3 [InBody estimates of body fat](sources.md#inbody).

## Screening history

Each arrow compares the [earlier screening](https://github.com/nopara73/LongevityWorldClock/tree/077555dd9c1bdc2cad1f5931d487f561277d74ee/research/selection) with the results after grouping equivalent formulas and checking each ingredient.

| Step | Men | Women | Either sex |
|---|---|---|---|
| 13 | 82 → 62 | 90 → 65 | 100 → 74 |
| 14 | 64 → 45 | 70 → 47 | 76 → 52 |

[Which measurements changed](decisions.md#screening-changes)
