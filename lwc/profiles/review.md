# Measurement review of the pinned study

The [private build](README.md) recovered all 114,394 original examination keys and every released value and weight across the 160 research measurements. The age-reference extension contributed another 6,670 examinations. We checked the 1,998 pinned input files, 326 continuous survey codebooks, the revised NHANES III vitamin D file, nine re-examination files and seven repeat workbooks. The public register contains field names, methods and checksums. Individual readings and small-stratum summaries stay private.

The [inventory](coverage.json) covers 2,058 combinations of study wave and measurement across 40 waves and 263 distinct outputs of the original baseline readers. The private register also includes ingredients, specimen variants, free and complexed PSA, and separately timed measurements. There are 287 quantity keys in the main tables and three additional keys found only in Boston's individual draw series. Several keys represent the same assay under different restrictions. They do not give it extra votes.

| Scope | Values changed on the same person | Withheld | Newly available |
| --- | ---: | ---: | ---: |
| Original ages and 160 research measurements | 290,149 | 130,903 | 5,000 |
| Main tables including reference ages, ingredients and protocol variants | 449,170 | 254,640 | 5,136 |

Counts refer to cells, including changes inherited by formulas. The first row is a subset of the second. The second compares 10,379,813 readings in the original units and calculation paths with 10,130,309 qualified readings. It excludes the separate visit and sensitivity tables. The threshold for counting a numerical difference is a relative and absolute tolerance of 10⁻¹².

* The 2013–14 B12 field recovered 5,131 readings, of which 5,000 fall in the original age range. Five insulin and glucose combinations moved into the defined domain of the beta-cell expression. No missing reading was predicted to obtain these counts.
* Standardizing the measured denominator changed 20,007 spot albumin ratios. Plasma calibration changed 18,296 fasting glucose results. The separate two-hour protocol changed 8,107 results. In NHANES II the extra checks withheld 572 HDL specimens and 59 challenges.
* The revised NHANES III vitamin D series supplied 16,330 matched totals. It lacked a standardized result for 29 previously measured people in this age and eligibility window. There were 32 such cases before restricting to the study window.
* Preserving detection and precision limits withheld 98 PSA percentages and 7,767 troponin readings at or below the reporting floor. In NHANES III alone, 10,714 conventional CRP values were the 2.1 mg/L reporting code. That large loss changes the profile of people with quantifiable CRP. Report censoring explicitly in subsequent research.
* The 2011–12 mixed-instrument cycle contributed 5,016 reported RDW readings with unresolved instrument identity. Their original measurements remain available for audit. No participant was assigned an analyzer from their RDW, age, sex or position in the file.

## How to interpret the comparisons

For each measurement and sex, compare every pair of sources at the same attained ages. At each whole year both distributions receive the smaller of the two tested counts as mass. Within each age every tested participant gets equal weight. Non-overlap stays explicit. The Kolmogorov–Smirnov distance (KS) is the largest gap between the two weighted cumulative proportions, including ties. These are descriptive comparisons of tested people. They cannot identify a measurement effect independently of changes in selection or population.

The [audit](audit.py) produced 5,468 register rows, 142,368 contrasts across four sample definitions and 545 paired summaries. The following examples use women and keep exactly the same people before and after each correction. The uncorrected column already includes any adjustments made by the original reader.

| Measurement | Survey years | KS before | KS after | Interpretation |
| --- | --- | ---: | ---: | --- |
| Fasting plasma glucose | 2003–04 vs 2005–06 | 0.115 | 0.053 | Apply the plasma sequence by analyzer. |
| Ferritin | 2007–08 vs 2009–10 | 0.073 | 0.048 | Use paired laboratory comparisons in the eligible population. |
| Urine albumin ratio | 2005–06 vs 2007–08 | 0.048 | 0.034 | Correct urine creatinine before division. |
| Albumin | 2015–16 vs 2017–18 | 0.308 | 0.183 | The calibrated median on the newer panel is 4.187 g/dL versus 4.2 g/dL. Rounding still matters. |
| LDH | 2015–16 vs 2017–18 | 0.430 | 0.178 | The change of laboratory explains part of the difference. |
| High-sensitivity CRP | 2015–16 vs 2017–18 | 0.050 | 0.107 | The documented paired bridge increases this distance. Retain the bridge within its range. |
| Anion gap | 2015–16 vs 2017–18 | 0.519 | 0.519 | The medians remain 11 and 14. CDC supplies no conversion for these electrolyte inputs. Separate the panels. |
| RDW | 2009–10 vs 2013–14 | 0.381 | 0.381 | The medians remain 12.6% and 13.5%. Keep the analyzer eras apart. |

Shifts in the testing population can be large. In the earlier cycles, recorded fasting duration came primarily from the fasting subsample. The later files include much shorter fasts. We kept the duration requirement and the original sampling design. Infections at admission, dialysis, frailty, geographic sampling and the age ranges invited for particular tests all change who was measured. For example, men admitted in Wuhan had markedly higher LDH than men examined in a US community survey at matching ages. Treating the difference as a laboratory offset would erase clinical differences.

Some shifts remain unresolved even after known adjustments. The older CRELES laboratories have different CRP distributions after accounting for possible reporting floors. NHANES III's two phases differ in LDH and anion gap. Olmsted years show changes in the concentration of creatinine values on a coarse scale. Keep the laboratory, phase or year identifiers separate. Missing site identifiers, small overlaps and changes in precision limit what can be learned from distributions. No source has been shifted to reproduce another source's median.

## What happens when measurements are hidden

The [masked comparison](masked.py) verifies a digest of the original participant order, the ordered 45 male and 48 female measurement keys and both complementary masks. The union contains 53 distinct measurements. The same 16,620 men and 18,792 women retained at least two original groups. A later exclusion never causes a new mask or a switch of sides. Only the original development participants train the reconstruction. The sampling step reuses the original study eligibility solely to replay that population. No outcome, clock coefficient, prediction error or mortality result enters a calibration or pooling decision.

For each target source the two runs use identical participants, visible cells, targets and protocol restrictions. One run uses the original values on that support, the other the corrected values. The [database reconstruction](../../studies/reconstruction/profiles.py) fits one distribution per measurement and sex, giving each measured development participant equal mass. We checked conditional marginal predictions before constraints on whole panels. Each hidden reading contributes 64 equally spaced probability midpoints to its predicted distribution. A regression test checks the batched conditional means and spreads against the original reader. This diagnostic does not evaluate a complete imputed panel or either clock.

| Sex and partition | Original hidden readings | Still quantified | Compared in both runs |
| --- | ---: | ---: | ---: |
| Men, audit | 309,172 | 303,380 | 303,375 |
| Women, audit | 366,467 | 359,894 | 359,890 |
| Men, later surveys | 139,539 | 139,308 | 92,461 |
| Women, later surveys | 170,766 | 170,478 | 119,960 |
| Total | 985,944 | 973,060 | 875,686 |

Of the original targets, 12,884 were withheld during qualification. Another 97,190 had fewer than two compatible measured development examples. These include later urinary albumin, hematocrit, HDL and high-sensitivity CRP protocols. A further 184 had insufficient usable context. The stricter sensitivity keeping the first all-DxH cycle separate supported 813,784 targets, including no later RDW. The common DxH decision follows the equipment records in [CBC_H, CBC_I and CBC_J](README.md#evidence-for-sharing-or-separating-a-measurement).

| Later RDW | Hidden readings | Measured median | Reconstructed distribution median | Median absolute error per person |
| --- | ---: | ---: | ---: | ---: |
| Men, 2015–16 | 2,332 | 13.4% | 13.4% | 0.4 percentage points |
| Men, 2017–18 | 2,232 | 13.5% | 13.4% | 0.5 percentage points |
| Women, 2015–16 | 2,520 | 13.6% | 13.5% | 0.5 percentage points |
| Women, 2017–18 | 2,404 | 13.6% | 13.5% | 0.5 percentage points |

RDW itself has no numerical adjustment. Both runs use the same analyzer restriction. The diagnostic differs from earlier whole-profile simulations and cannot isolate a causal improvement over them. Across all compared targets, weighting each source-specific KS by its tested count gave 0.04580 before and 0.04585 after for men, 0.04724 and 0.04736 for women. Individual results varied. In women in 2017–18 the median absolute error for fasting plasma glucose moved from 7.70 to 6.63 mg/dL, while ferritin moved from 31.10 to 31.58 ng/mL. The purpose is to qualify measurement meaning. The check establishes no overall gain in prediction accuracy.

## Before using these results in a new clock

Reconcile the new protocol-specific identities, eligibility and support against the inventory first. Repeat affected association searches and their complete testing families, curve estimation and scoring, recommendation comparisons and both repeatability correction families where membership or readings change. Reconcile every survivor and ingredient before fitting. Recheck the reconstruction, partial records, age reference, transport and uncertainty studies with the resulting panels and original splits. Both clocks, their equations, age conversion, calculator and frozen results remain on their original inputs pending a separate decision.
