# Exclude measurements with poor short-term repeatability

**Earlier Step 14 · First pass**

If two people take the same test again a few days later, how much of the difference between them will still be there?

We found 875 people in the development sample who returned for a [second NHANES III exam](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx) after 1 to 48 days. Half came back within 16 days. We compared each person's two readings with the differences between people of the same sex, allowing for age.

We propose excluding a measurement when short-term disagreement accounts for more variation in a single rank than stable differences between people. That makes **50% agreement** the dividing line. We require evidence after adjusting for multiple tests within each sex (q ≤ 0.05). A missing or inconclusive test leaves the measurement eligible.

The rule concerns a single reading. The two visits cannot tell us how much of a change came from the person, the instrument, sample handling or preparation. Mortality and clock scores play no part in this decision.

| Requirement | Men | Women | Both | Either |
|---|---:|---:|---:|---:|
| [13 · Medical direction](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-26.3/research/retained-13.md) | 91 | 94 | 80 | 105 |
| With a comparable repeat | 77 | 78 | 70 | 85 |
| Without a comparable repeat | 14 | 16 | 10 | 20 |
| Excluded at Step 14 | 1 | 0 | 0 | 1 |
| [14 · Short-term repeatability](first-pass-decisions.md) | 90 | 94 | 79 | 105 |

“Either” counts each biomarker once. The two middle coverage rows describe the starting list. Untested biomarkers stay on the list provisionally.

### Painful losses

**[Bicarbonate in men](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#test/114/men)** was the only exclusion. We found an association with survival and no conflicting recommendation. The problem appeared when the same men returned. The group median was 28 mmol/L at the first exam and 28 mmol/L at the second. Within individuals, the median absolute change was 2 mmol/L.

The 371 men with both readings gave us 1,172 comparisons between men of the same completed age. We set aside 179 comparisons with a tie at either visit. In **375 of the remaining 993 comparisons (37.8%)**, the man with the higher first reading had the lower second reading. Each man can appear in several comparisons. The statistical test counts people.

The estimated standard deviation from short-term disagreement was 24.0 percentile points, compared with 15.5 for stable differences. Stable differences accounted for 29.2% of the combined variance. Even after removing the average shift between visits, that share was only 29.3%.

### What came close?

Four biomarkers fell below half in both sexes. Each row uses 371 men and 442 women. A lower agreement estimate means less of the variation persisted. The adjusted p-values (q) come from separate tests in men and women.

| Biomarker | Men | q | Women | q | Exclude in |
|---|---:|---:|---:|---:|---|
| Serum total CO₂ (bicarbonate estimate) | 0.292 | 0.0006693 | 0.366 | 0.1079 | Men |
| Serum sodium | 0.396 | 0.3748 | 0.413 | 0.7574 | Neither |
| Total serum calcium | 0.434 | 1 | 0.425 | 0.9962 | Neither |
| Albumin-adjusted serum calcium | 0.444 | 1 | 0.476 | 1 | Neither |

For [women's bicarbonate](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#test/114/women), the one-sided p-value was 0.00116 before allowing for 93 tests. The adjusted value was 0.108. This leaves the evidence inconclusive. The exploratory difference in agreement between men and women was -0.073 (95% interval -0.210 to 0.064). The two decisions provide little evidence that repeatability differs by sex.

[Serum iron](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#test/127/men) illustrates why the size of the change alone is a poor filter. Men's ranks moved by 21.0 percentile points on average, yet stable differences still accounted for 52.2% of the variation. For [sodium](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.3/#test/111/men), that share was 39.6%.

### How often did two people switch places?

We compared bicarbonate and sodium in the same people. We counted a pair only if both tests put the two people in a strict order at both visits. This removes a different number of ties from the single-test comparisons above.

| Sex | Comparable pairs | Bicarbonate reversed | Sodium reversed |
|---|---:|---:|---:|
| Men | 958 | 358 (37.4%) | 354 (37.0%) |
| Women | 1,409 | 487 (34.6%) | 486 (34.5%) |

The two tests reversed order almost equally often. The proposed rule also cares how far someone moves. In men, the 90th percentile of absolute rank movement was 61.4 points for bicarbonate and 53.6 for sodium. Squaring the changes gives larger movements more influence. If the only concern is how often two people switch places, this comparison gives little reason to treat the two tests differently.

### What would change the result?

- **Measurement scale.** In the original units, bicarbonate would fall out in both sexes (men q = 0.0003981, women q = 0.001817). A rare, large difference can have much more influence in mmol/L. Ranks are primary because we want to know how well a single result orders people.
- **Required agreement.** Varying the same requirement for everyone, the first three exclusions occur at 45.19% for men's bicarbonate, 50.92% for women's bicarbonate and 52.69% for men's sodium. Each calculation uses the full correction for multiple tests.
- **Time between visits.** Men's bicarbonate agreement was 0.253 up to day 16 and 0.320 after that. The corresponding estimates for women were 0.386 and 0.340. The groups contain different people.
- **Who defines the percentiles?** Using all eligible first exams as the reference gave bicarbonate agreement of 0.294 in men and 0.368 in women. The original method uses both readings from the people who returned.

We also resampled people 9,999 times. The resulting 95% intervals for bicarbonate agreement were 0.185 to 0.384 in men and 0.267 to 0.449 in women. The intervals describe individual estimates. The exclusion test also accounts for the number of biomarkers examined.

### Where evidence is missing

Of 185 sex-specific decisions, 155 had a comparable repeat and 30 did not. The [repeat sample](https://wwwn.cdc.gov/nchs/data/nhanes3/3a/LABSE-acc.pdf#page=11) was nonrandom. For bicarbonate, returning men had a median age of 48.3 years, compared with 43.2 among all eligible men. People examined at the same site may also share sources of variation. These estimates may change in another population or under a different protocol.

Repeated grip trials at the same visit cannot measure day-to-day disagreement. A spot urine sample and a first-morning specimen follow different protocols. The second examination files lack the timing field needed to verify the two-hour glucose challenge. These and the remaining gaps are listed below.

| No comparable repeat | Biomarkers retained provisionally |
|---|---|
| Both sexes | Absolute neutrophil count · Erythrocyte sedimentation rate · Frontal QRS axis on ECG · Heart rate–corrected QT interval (Bazett) · Maximum calf circumference · Maximum handgrip strength · Monocyte percentage · Prothrombin time · Serum magnesium · Uncorrected QT interval on resting ECG |
| Men only | Absolute monocyte count · Combined handgrip strength (sum of both hand maxima) · First-morning urine albumin · QRS duration on resting ECG |
| Women only | ECG PR interval (PQ interval) · Intact parathyroid hormone (PTH) · International normalized ratio · Transferrin · Two-hour plasma glucose after a 75 g glucose load · Urine specific gravity |

“Men only” and “Women only” refer to the sex-specific candidates that reached this step.

**105 biomarkers remain** in at least one sex. 90 remain in men, 94 in women and 79 in both. The published [screening and equations](../../README.md) are unchanged by this exploratory result.

[Every decision](first-pass-decisions.md) · [Statistical method](protocol.md) · [Six estimates](table.md) · [Evidence and reproduction](README.md)
