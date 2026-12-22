# Which studies could we use?

A young adult can stand up from a chair five times in a few seconds. What is typical at 25? Does a slower time at 70 predict earlier death? A [Chilean reference study](https://www.revistamedicadechile.cl/index.php/rmedica/article/download/11202/38163/143536) helps with the first question. Two Costa Rican studies followed people after the test and help with the second. The participants never have to be the same across the two questions.

For the survival comparison, though, we need each person’s own reading and follow-up. We never attach one study’s deaths to another study’s measurements. Two people enter a pair only within the same sample, sex and age in years at examination.

[See enrollment and follow-up](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#surveys) · [Trace the chair test through the study](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#test/911)

## From examinations to comparable pairs

**15 samples supplied training records.** Each had its own internal test group. We used two later US waves to check a change of period. The last row has age information only. Counts in the first two columns cover ages 20–79. The remaining columns count people and comparable pairs in the joint training set after eligibility and the test split.

| Sample | Examined | Linked | Men | Pairs | Women | Pairs |
|---|---:|---:|---:|---:|---:|---:|
| NHANES I and NHEFS · 1971–75 | 14,407 | 13,860 | 3,891 | 109,612 | 5,674 | 123,325 |
| NHANES II · 1976–80 | 11,886 | 9,250 | 3,108 | 59,687 | 3,408 | 46,493 |
| NHANES III · 1988–94 | 15,323 | 15,313 | 4,969 | 103,230 | 5,711 | 106,678 |
| Continuous NHANES · 1999–2014 | 38,670 | 38,609 | 13,053 | 42,925 | 14,032 | 32,599 |
| Continuous NHANES · 2015–18 | 10,014 | 9,966 | 0 | 0 | 0 | 0 |
| CRELES, original cohort · 2004–06 | 1,771 | 1,771 | 585 | 6,664 | 677 | 7,586 |
| CRELES, retirement cohort · 2010–11 | 2,788 | 2,788 | 768 | 4,959 | 1,197 | 8,220 |
| Hidaka · 1993 | 1,088 | 1,088 | 317 | 594 | 435 | 545 |
| Nomura · 2014 | 1,475 | 1,475 | 465 | 627 | 569 | 726 |
| NHANES, age profiles · 2021–23 | 5,722 | 0 | 0 | 0 | 0 | 0 |

Some measurements come from a separate subsample. A person can count for one test and be missing for another. An age profile alone cannot supply a survival comparison. We also used published age summaries for [Prostate-specific antigen](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0283040), [Five-times sit-to-stand completion time (5×STS)](https://www.revistamedicadechile.cl/index.php/rmedica/article/download/11202/38163/143536), [Plasma fibrinogen](https://www.ahajournals.org/doi/pdf/10.1161/01.ATV.12.7.780), [Cholesterol, LDL, Measured](https://pure.rug.nl/ws/files/49163914/1_s2.0_S1933287417303331_main.pdf).

## What changed

The [international revision](model-decisions.md#why-the-total-stayed-at-56) added the five-rise test and lost the laboratory frailty index. That left 56 measurements. The [exposure review](behavior-review.md) added blood lead and cadmium. **58 measurements now pass in at least one sex.**

Version v2026-12-21.12 restricted the combination search to nine US survey samples. That decision excluded erythrocyte sedimentation rate. We reopened the search to every eligible sample and repeated the earlier filters. This is an exploratory revision.

The six samples added after v2026-12-21.12 supplied about half the training weight. Most of that came from NHANES I and II. Each percentage below is the share of total pair weight within that sex. A person can appear in several pairs.

| Training data | Men | Pair weight | Women | Pair weight |
|---|---:|---:|---:|---:|
| US · previous samples | 18,022 | 52.7% | 19,743 | 48.3% |
| US · added samples | 6,999 | 41.4% | 9,082 | 45.5% |
| Costa Rica | 1,353 | 5.3% | 1,874 | 5.7% |
| Japan | 782 | 0.6% | 1,004 | 0.5% |

**Grip.** In women, the adjusted p-value for best grip was 0.0566 using US grip data and 0.0032 including Costa Rica. The US test allows more attempts. Having a common unit does not make the procedures identical.

**Five fast chair rises.** Only Costa Rica supplied survival follow-up. In women the C-index was 0.575  (0.523, 0.625). After removing times under three seconds it was 0.578  (0.527, 0.628). The test entered the panel search in women. The selected equation omitted it.

**Sedimentation rate (ESR).** All 4,154 women with training readings came from NHANES I. Only blood albumin (4,007) and systolic pressure (1,211) overlapped directly among the candidates in that search. The formula uses ESR, but we cannot check its joint behavior with most of the other readings. We removed ESR from the fitted panel and from estimation, then refitted the other terms at fixed settings. On test pairs with measured ESR, keeping it changed concordance by +0.002 (95% interval -0.017 to +0.020). Both scores still rely on estimated inputs.

[Trace all men’s candidates](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#joint/men) · [Trace all women’s candidates](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#joint/women)

### Which tests were measured alongside ESR?

NHANES I recorded serum albumin and systolic pressure alongside ESR. We excluded imputed albumin. Each row compares the three single-test rankings on the same internal test pairs. It cannot establish what ESR adds to the full panel.

| Sex | People | Deaths | Pairs | ESR C | Albumin C | Systolic pressure C |
|---|---:|---:|---:|---:|---:|---:|
| Men | 1,157 | 558 | 11,582 | 0.573 | 0.579 | 0.550 |
| Women | 1,702 | 470 | 12,363 | 0.557 | 0.538 | 0.567 |

## How much does each country influence the result?

We kept the study weights within samples. Large surveys with many comparable pairs therefore carry more of the result. We checked the same fitted equations again, giving each country a third of the weight. A small sample can then move the answer a long way.

| Internal test | Country | Pair weight | Pairs | C (95% interval) |
|---|---|---:|---:|---:|
| Men | United States | 95.2% | 58,911 | 0.658  (0.634, 0.682) |
| Men | Costa Rica | 4.3% | 1,934 | 0.603  (0.522, 0.678) |
| Men | Japan | 0.6% | 220 | 0.509  (0.369, 0.648) |
| Women | United States | 94.7% | 56,693 | 0.606  (0.585, 0.627) |
| Women | Costa Rica | 4.6% | 2,385 | 0.704  (0.634, 0.766) |
| Women | Japan | 0.7% | 303 | 0.474  (0.342, 0.609) |

**Men** · C 0.6551 under study weighting and 0.5900 under equal country weighting (standard error 0.027).

**Women** · C 0.6099 under study weighting and 0.5948 under equal country weighting (standard error 0.025).

All rows allow estimates for missing inputs. The samples differ in ages, measured tests, follow-up and participants. These differences can change C. Every country also contributed training data, so this comparison cannot establish performance in a new country.

## Did the additional countries change the fitted equations?

Changing the test weights leaves the fit untouched. Here we changed the training records instead. We kept the selected tests and smoothing settings fixed and refitted the equations using only the 11 US training samples. We rebuilt the correlations and estimates of missing tests in those records too. Each row compares the two fits on the same internal test pairs.

| Sex | Test group | People | Pairs | US fit | Three-country fit | Change in C (95% interval) |
|---|---|---:|---:|---:|---:|---:|
| Men | All | 11,565 | 61,065 | 0.6547 | 0.6551 | +0.0004  (−0.0032, +0.0039) |
| Men | All readings measured | 1,736 | 12,507 | 0.7083 | 0.7076 | −0.0007  (−0.0084, +0.0070) |
| Women | All | 13,468 | 59,381 | 0.6073 | 0.6099 | +0.0025  (−0.0008, +0.0059) |

The intervals include zero. This isolates a change of fit after panel selection. The countries had already influenced which tests we chose. A new selection using only US data could choose a different set.

**Japan illustrates the limit.** Both studies measured HbA1c. That gave us an actual reading for all 315 men in the internal test. HbA1c did not enter the women’s equation. For the 200 women in Hidaka, we estimated every selected term from other information. Neither study could test a complete equation.

We also hid the Costa Rican chair test when estimating missing readings for the three-country fit. That way both fits could use the same information about each person. [Inspect the men’s comparisons](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#robust/men) · [Inspect the women’s comparisons](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#robust/women)

## Comparison with the earlier equations

The [earlier release](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-21.12) restricted fitting to nine US samples. We repeated screening and refitted the equations with all eligible sources. The two studies had participants in common. Each row below uses identical people and pairs across versions. Each equation used its own frozen training estimates where needed.

| Sex | Sample | People | Deaths | Pairs | Earlier C | Current C | Change in C (95% CI) |
|---|---|---:|---:|---:|---:|---:|---:|
| Men | Internal, gaps estimated | 7,736 | 1,898 | 29,111 | 0.6820 | 0.7046 | +0.0226  (−0.0013, +0.0465) |
| Men | Later, gaps estimated | 4,794 | 162 | 5,421 | 0.7161 | 0.7201 | +0.0040  (−0.0250, +0.0329) |
| Men | Internal, both complete | 1,736 | 687 | 12,507 | 0.6766 | 0.7076 | +0.0311  (−0.0116, +0.0738) |
| Women | Internal, gaps estimated | 8,340 | 1,546 | 26,393 | 0.6417 | 0.6496 | +0.0080  (−0.0112, +0.0272) |
| Women | Later, gaps estimated | 5,160 | 81 | 2,821 | 0.7343 | 0.7431 | +0.0088  (−0.0257, +0.0433) |

No woman or participant in the later surveys had every input for both equations. All four intervals in the comparisons with gaps include zero. Several parts of the study changed together, so no single cohort or biomarker explains the differences.

## What the source files allow

### NHANES I and NHEFS · United States, 1971–75

We matched the first examination to the 1992 follow-up by survey ID and checked sex and age. Survey weights differ between the nutrition and detailed examination samples. Sedimentation rate was recorded only here. The field laboratory measured sedimentation once. Its units are mm/h. Agreement with a particular modern assay is unknown. We censored at the last known month alive and checked death months against the registry.

Public CDC files · [Study](https://wwwn.cdc.gov/nchs/nhanes/nhefs/) · [Vital status](https://wwwn.cdc.gov/Nchs/data/nhefs/1992vital.pdf) · [Lab codes](https://wwwn.cdc.gov/Nchs/data/nhanes1/4800.pdf#page=45) · [Lab protocol](https://wwwn.cdc.gov/Nchs/data/nhanes1/manuals/15a71_73.pdf#page=141) · [ESR units](https://pubmed.ncbi.nlm.nih.gov/8426384/)

### NHANES II · United States, 1976–80

The mortality study followed participants aged 30 and over through 1992. We matched all 9,252 IDs and checked age, sex, stratum, sampling unit and weight on three examination tapes. Two records lacked usable dates. Younger adults inform the curves. We used seated pressures, removed flagged imputations and required a morning draw after a recorded 10–16 hour fast for fasting measures. Serum creatinine has substantial nonresponse and incomplete lab quality records.

Public CDC files · [Study](https://wwwn.cdc.gov/nchs/nhanes/nhanes2/Default.aspx) · [Mortality archive](https://ftp.cdc.gov/pub/health_statistics/nchs/datasets/NH2MS/) · [Lab codes](https://wwwn.cdc.gov/nchs/data/nhanes2/5411.pdf) · [Examination](https://wwwn.cdc.gov/nchs/data/nhanes2/5302.pdf) · [Anthropometry](https://wwwn.cdc.gov/nchs/data/nhanes2/5301.pdf)

### NHANES III · United States, 1988–94

The examination ID links laboratory and physical measurements to the public 2019 mortality release. This is the earliest survey in the US reference for years. A phase-specific lab can cover only part of the survey. Single-measurement tests use the applicable subsample weights. The joint model uses examination weights.

Public CDC files · [Study](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/Default.aspx) · [Mortality](https://www.cdc.gov/nchs/linked-data/mortality-files/)

### Continuous NHANES · United States, 1999–2014

Eight two-year survey waves. Each has a separate set of comparisons, even if its field names match the preceding wave. For example, handgrip is available in 2011–14. US public mortality files through 2019 contain some perturbed follow-up times. A field can be absent because a test was unavailable, the participant was ineligible, or the reading did not meet the protocol.

Public CDC files · [Study](https://www.cdc.gov/nchs/nhanes/) · [Mortality](https://www.cdc.gov/nchs/linked-data/mortality-files/)

### Continuous NHANES · United States, 2015–18

These two waves are a later check on the ranking. They also contribute to the US population reference after fitting. Follow-up ends in 2019. Both sets of results have been examined before. Neither is a new confirmation.

Public CDC files · [Study](https://www.cdc.gov/nchs/nhanes/) · [Mortality](https://www.cdc.gov/nchs/linked-data/mortality-files/)

### CRELES, original cohort · Costa Rica, 2004–06

An older-adult cohort. We joined the main form, anthropometry, biomarkers and register by target participant. We used the study’s adjusted assays only where a specimen was recorded. The peak-flow value is the best of three attempts. Grip is the better of two efforts on the dominant hand. The fasting protocol requested 14 hours without an individual duration. We treated health areas as clusters within one stratum. This approximates the sampling design.

Harvard Dataverse guestbook · [Study](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/7AUOAO) · [Mortality file](https://dataverse.harvard.edu/file.xhtml?fileId=11002819)

### CRELES, retirement cohort · Costa Rica, 2010–11

We used target respondents from wave one with their sampling weights and primary sampling units. We matched both CRELES cohorts to the same mortality register. For survivors, follow-up stops at the earlier of loss or the registry cutoff. Spouses have a different sampling frame. We excluded them. CRP was recorded in whole mg/L. A zero does not establish a concentration, so we also tested the ranking with all zeros tied below positive readings.

Harvard Dataverse guestbook · [Study](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/7AUOAO) · [Mortality file](https://dataverse.harvard.edu/file.xhtml?fileId=11002819)

### Hidaka · Japan, 1993

Of 1,182 people in the worksheet, 230 died and 122 had disability recorded while alive. Only a death counted as an event. Follow-up is in years. We checked sex against all three outcome groups. The original authors excluded people with some illnesses. Most samples were nonfasting. We did not treat a single pressure field as the mean of two seated readings. The Japanese cohorts use unit weights and individual sampling units.

Open journal supplement · [Study and S1 data](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0265637)

### Nomura · Japan, 2014

The supplement gives individual days to death or last follow-up. We excluded four rows with conflicting duplicated identifiers, checked the weight and height units against BMI and reversed the log transforms for triglycerides and HbA1c. The paper’s total days differ from the worksheet sum. We used the individual durations, whose mean agrees with the report. Thigh circumference was measured below the gluteal fold. We excluded it from the mid-thigh ratio.

Open journal supplement · [Study and data](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0292287)

### NHANES, age profiles · United States, 2021–23

The DHEA-S assay uses phlebotomy weights. Automated arm pressure and pulse averages require at least two positive cuff readings and use examination weights. We linked both files to demographics by examination ID. No matching public death linkage was available. These records contribute no deaths or pairs.

Public CDC files · [Laboratory methods](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/TST_L.htm) · [Automated measurements](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/BPXO_L.htm)

## Where the search stopped

The latest search recorded 136 result batches across six services. We inspected file structures for 99 journal supplements. The same paper or cohort can appear more than once. Searches cannot establish that a dataset does not exist.

| Catalogue | Records within the service |
|---|---:|
| DataCite | 1,421 |
| Europe PMC | 1,219 |
| Dryad | 1,209 |
| Figshare | 628 |
| Zenodo | 308 |
| Harvard Dataverse | 251 |

- [CURES, India](https://doi.org/10.1371/journal.pone.0197376) gives an age field that agrees with age at follow-up. We couldn’t verify age at the exam for matching.
- [Golestan, Iran](https://doi.org/10.1371/journal.pone.0126779) reports cardiovascular deaths in the available supplement. We need death from any cause.
- The [Kenyan dataset](https://doi.org/10.7910/DVN/SEXUNG) restricts access to anthropometry. The [Hong Kong record](https://doi.org/10.48668/NZET9U) gave a citation. The [Beijing archive](https://doi.org/10.5061/dryad.bq0rm) required sign-in. We could not establish a usable measurement and mortality pair from these records.
- For verbal fluency, older US adults named animals aloud for one minute. A [three-minute spoken task](https://osf.io/sh34n/) without word times and a [typed task](https://osf.io/yc625/) could not supply the corresponding young-adult reading.

[Back to age profiles](surveys.md) · [Search records and file list](../provenance/search-window.json) · [Technical appendix](reproduce.md)
