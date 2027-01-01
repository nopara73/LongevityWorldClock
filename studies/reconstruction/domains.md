# Can we calculate the biomarker for everyone?

**We removed three biomarkers and kept all 122,460 people.** The research panel now has 44 biomarkers for men and 45 for women, 50 distinct biomarkers in all. Lymphocyte percentage had qualified for both sexes. The other two estimates had qualified only for women. The exclusions apply to everyone, including people whose own readings work in all three formulas.

We start with the [verified Step 14 sets](../../research/selection/results.json). Before reconstructing a missing measurement, we ask whether every physiologically possible combination of quantified inputs gives a valid result for the quantity we named. One counterexample rules out the formula. We keep the underlying readings. A missing specimen, an unsuccessful test or a result below a reporting limit supplies no quantified input. An unusual value beyond the training range can still be valid.

## Three losses

**[Lymphocyte percentage](https://nopara73.github.io/LongevityWorldClock/curves/#m1022).** Some labs report it directly. The [Wuhan records](../../lwc/inpatient.py) give the absolute lymphocyte count and total white cell count. Their ratio is undefined when both counts are zero. [White cell counts can fall to zero during treatment](https://sunnybrook.ca/wp-content/uploads/2025/11/PR-60198-Leukemia-Education-Package_ACC.pdf#page=9). All 126 Wuhan participants with both measurements had positive totals. The rule also covers combinations outside this sample.

The absolute count remains valid. When a lab reports a differential, we can multiply the total by the fraction. With no white cells, the absolute lymphocyte count is zero and no percentage is needed. We keep the differential as an input where applicable. It gets no score of its own.

**[Estimated VLDL cholesterol](https://nopara73.github.io/LongevityWorldClock/curves/#m2719).** The Friedewald estimate divides fasting triglycerides by five. [NHANES describes the limitation](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/TRIGLY_L.htm) at high triglycerides. Our [specified procedure](../../lwc/measure.py) requires less than 400 mg/dL. At 500 mg/dL, the arithmetic gives 100 mg/dL but the estimate is outside its domain. We removed it even at 125 mg/dL. The routine serum triglyceride measurement remains eligible for women. Fasting triglycerides remain recorded and gain no new curve.

**[Body adiposity index](https://nopara73.github.io/LongevityWorldClock/curves/#m7088).** We screened it as an [estimate of percentage body fat](https://pubmed.ncbi.nlm.nih.gov/21372804/). At a standing height of 1.20 m and a hip circumference of 160 cm, the formula gives 160 / 1.20¹·⁵ − 18 = **103.7%**. We judged that combination possible because [disproportionately short limbs](https://doi.org/10.1007/s12325-024-03061-y) can reduce standing height while substantial girth remains possible around the pelvis. [Large hip measurements](https://pmc.ncbi.nlm.nih.gov/articles/PMC3970467/) have been documented independently. This is a synthetic stress test. The sources do not document those two readings in one person. No stored profile crossed the percentage limits. The decision depends on requiring a meaningful percentage. As an unbounded numerical index the expression is finite at any positive height.

## What stayed

The [full register](../../research/selection/calculation-domains.csv) lists every distinct Step 2 measurement, its unit and its definition where available. Each row shows the decision and where the measurement left the original screen in each sex. Of 2,461 measurements, 1,687 enter as reported results, 451 have a defined calculation under their protocol, 89 fail and 234 lack a verified calculation across the full domain. The last group stays out. It includes device algorithms, fitted models and estimates whose bounds we could not establish. We checked all 161 measurements with linked data. All 53 finalists have a decision.

Of the 89 failures, 86 had already left. For example, the three calculated LDL estimates have triglyceride limits, HOMA1 beta divides by zero at 3.5 mmol/L and [HOMA2](https://www.rdm.ox.ac.uk/about/our-facilities-and-units/DTU/software/homa/faq) has a restricted glucose range. A [platelet count of zero](https://pmc.ncbi.nlm.nih.gov/articles/PMC12085975/) makes the AST-to-platelet ratio undefined. A [reticulocyte count of zero](https://www.scabb.org/assets/Annual_Meetings/2024_AIMS_ENGAGE/SCABB%20case%20report.pdf) leaves no cells to average. Similarly, a [specimen with no sperm](https://www.hopkinsmedicine.org/health/conditions-and-diseases/azoospermia) yields no motility percentage. We left the earlier exclusions in place and replayed both Step 14 correction families with their original membership.

For the 53 finalists we checked 44 reported results and nine measurements with an explicit calculation in at least one study. A reported result can itself summarize trials or come from an analyzer. We checked the quantity supplied to the study, including the alternate calculations below. A mean needs the required observations and a maximum needs a valid effort. We make no claim about undisclosed instrument software.

| Retained calculation | Why it works with the required measurements |
| --- | --- |
| Urine albumin-to-creatinine ratio | Quantified creatinine in the same urine sample is positive. Zero albumin gives zero. |
| Total iron-binding capacity | Use the reported result, iron plus unbound capacity in NHANES J, or the source's rounded transferrin conversion in KOMPAS. |
| Transferrin saturation | [NHANES](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L40FE_B.htm) reports 100 × serum iron / positive binding capacity. This laboratory ratio can [exceed 100%](https://pubmed.ncbi.nlm.nih.gov/1419825/) when some iron circulates outside transferrin. It measures iron relative to capacity. A value above 100% cannot describe the fraction of occupied binding sites. |
| Absolute lymphocyte count | Use the reported count or multiply white cells by the lymphocyte fraction. Both 0% and 100% work. Preserve source rounding. A zero total fixes the count even without a differential. |
| Corrected mid-arm circumference | The same-arm model subtracts π times the double skinfold thickness from circumference in matching units. The arm must enclose tissue beneath the fold. This judgment depends on the [geometric approximation](https://pubmed.ncbi.nlm.nih.gov/105625/). We found no supported same-arm counterexample. |
| Combined grip | Add the best efforts of the two hands. A low maximum can leave no suitable donor for the missing hand even though the addition is defined. |

These judgments concern quantified readings under the study procedures. For [KOMPAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12748659/) the saturation calculation assumes a positive reported binding capacity after rounding. A transferrin concentration at or below 0.5 / 25.2 g/L would round to zero. We found no evidence of such a quantifiable result under that protocol. A change in the assay or its reporting limit requires another check. The earlier imputation experiment restricted proposed serum iron values to binding capacity when filling a missing reading. We preserved its draws for this comparison, including all measured ratios.

## Rereading the same profiles

We checked all 15,674,880 profiles in the [adjusted database](adjusted/README.md), holding the 128 possibilities per person fixed. We verified the original participant keys, partitions, recorded readings, flags and formulas. We then counted complete profiles using only the retained measurements and their inputs. This isolates the effect of the rule. It does not estimate the performance of a refitted model or change either released clock.

| Coverage | Men before | Men after | Women before | Women after |
| --- | ---: | ---: | ---: | ---: |
| Participants | 58,136 | 58,136 | 64,324 | 64,324 |
| At least one complete profile | 58,130 | 58,130 | 64,077 | 64,324 |
| All 128 profiles complete | 58,130 | 58,130 | 47,762 | 64,324 |
| All 128 complete and informed by readings | 57,461 | 57,461 | 47,762 | 63,462 |

All 114,083 additional complete profiles came from the VLDL restriction. For 224 women the measured triglyceride result ruled it out. For another 23 every reconstructed value was too high. A further 16,315 had a mixture of eligible and ineligible values. Six men still lack a compatible weaker-hand estimate. For 1,531 people some estimates still rely on age and sex alone.

## Reproduce

The [admission check](domains.py) runs before selecting reconstruction inputs. The [profile reader](domain_audit.py) also supplies a filtered view of the earlier database without changing any underlying draw. Use the [private study files](README.md#reproduce-the-checks) and the [adjusted database](adjusted/README.md#reproduce) for the last command. Compare its aggregate output with [the saved counts and IDs](domain-coverage.json).

```powershell
python -m research.selection.domain_review
python -m pytest tests/test_calculation_domains.py
python -m studies.reconstruction.domain_audit $store $extras $out
```

The previous experiments use their original panels for replay. When clock fitting resumes, the changed panel requires fresh calibration, overlap, uncertainty, age references and comparison checks before release.
