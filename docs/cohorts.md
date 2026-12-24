# Who contributed to the study?

A participant can contribute to a study of one biomarker and have no measurement of another. Even with the right reading and follow-up, some people have no peer of the same age and sex in their study to compare with.

The first two numeric columns count examinations at ages 20–79. A link requires both vital status and a follow-up time. The last four columns cover the joint development sample only. The 2015–18 US surveys supplied a later test. For survival ranking we compare people within the same study and wave.

[Examine enrollment and follow-up](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#surveys) · [All studies and their roles](surveys.md#databases) · [Selection and uncertainty](criteria.md)

| Study | Examined | Linked | Men | Pairs | Women | Pairs |
|---|---:|---:|---:|---:|---:|---:|
| NHANES I and NHEFS · 1971–75, 1982–84 | 14,407 | 13,860 | 3,891 | 109,612 | 5,725 | 126,134 |
| NHANES II · 1976–80 | 11,886 | 9,250 | 3,108 | 59,687 | 3,411 | 46,754 |
| NHANES III · 1988–94 | 15,342 | 15,332 | 4,978 | 103,551 | 5,718 | 106,722 |
| Continuous NHANES · 1999–2014 | 38,738 | 38,677 | 13,081 | 42,993 | 14,057 | 32,707 |
| Continuous NHANES · 2015–18 | 10,014 | 9,966 | 0 | 0 | 0 | 0 |
| CRELES, original cohort · 2004–06 | 1,771 | 1,771 | 585 | 6,664 | 677 | 7,586 |
| CRELES, retirement cohort · 2010–11 | 2,788 | 2,788 | 768 | 4,959 | 1,197 | 8,220 |
| Hidaka · 1993 | 1,088 | 1,088 | 317 | 594 | 435 | 545 |
| Nomura · 2014 | 1,475 | 1,475 | 465 | 627 | 569 | 726 |
| Olmsted County free light chain study · 1995–2003 | 7,109 | 7,109 | 1,879 | 6,074 | 0 | 0 |
| Health ABC energy expenditure substudy · 1997–2000 | 298 | 292 | 64 | 77 | 0 | 0 |
| Flemish dialysis cohort · 2016–18 | 84 | 84 | 37 | 8 | 0 | 0 |
| MUSIC · 2003–04 | 919 | 919 | 460 | 1,449 | 155 | 137 |
| Houston Alzheimer’s center · 1989–2008 | 719 | 719 | 0 | 0 | 0 | 0 |
| Shinshu IMPACT-ABI · 2005–12 | 2,578 | 2,578 | 1,333 | 5,609 | 469 | 463 |
| Birmingham chronic kidney disease study · 2011–14 | 408 | 407 | 159 | 70 | 94 | 7 |
| Kitano Hospital echocardiography series · 2013 | 3,557 | 3,556 | 0 | 0 | 0 | 0 |
| MIMIC-IV demonstration cohort · 2008–19 | 84 | 84 | 17 | 1 | 9 | 0 |
| Goiânia Older Adult Project · 2008 | 371 | 318 | 73 | 73 | 133 | 223 |
| Utano Parkinson’s cohort · 2004–2007 | 276 | 276 | 73 | 30 | 116 | 47 |
| Swiss community-acquired pneumonia trial · 2009–2013 | 356 | 356 | 152 | 1 | 0 | 0 |
| Tongji Hospital COVID-19 cohort · 2020 | 126 | 123 | 49 | 9 | 41 | 0 |

## Where the comparisons came from

We scaled the weights within each sample. Large surveys with many same-age pairs can dominate the result. Each percentage below is the share of total training pair weight for that sex. Recruitment through clinics can also change what a high reading means.

| Training sample | Men | Pair weight | Women | Pair weight |
|---|---:|---:|---:|---:|
| NHANES III & 1999–2014 | 18,059 | 49.7% | 19,775 | 47.8% |
| Other US studies | 8,959 | 41.6% | 9,145 | 45.7% |
| Costa Rica | 1,353 | 4.9% | 1,874 | 5.6% |
| Japan | 2,188 | 3.1% | 1,589 | 0.7% |
| Belgium | 37 | 0.0% | 0 | 0.0% |
| United Kingdom | 159 | 0.0% | 94 | 0.0% |
| Switzerland | 152 | 0.0% | 0 | 0.0% |
| China | 49 | 0.0% | 41 | 0.0% |
| Brazil | 73 | 0.0% | 133 | 0.1% |
| Spain | 460 | 0.6% | 155 | 0.1% |

NHANES III and eight continuous cycles through 2014 also supplied the reference for years, along with two later cycles. Other US studies include NHANES I and II.

## Follow-up in clinical cohorts

A sample of patients can tell us which readings distinguish people who already have the same diagnosis. It need not represent people without that diagnosis. We kept the cohorts separate when forming pairs and repeated [the whole analysis without the clinical cohorts](sensitivity.md).

Two inpatient studies, in Switzerland and China, recorded death and length of stay. For people who left hospital alive we stopped at discharge. We made no assumption that they survived beyond that date. Discharge can depend on a patient’s condition, so comparisons inside hospital can differ systematically from longer follow-up.

We used the time from measurement to the last known observation or death, respecting delayed entry. For a hospital measurement taken after admission, the person had to survive to the reading. A test recorded on another day could inform its own analysis without becoming part of an admission panel.

## When a measurement needs two visits

Weight change becomes known at the second weighing. We matched people on their age then and counted only the remaining follow-up. Counting the interval between visits would give everyone credit for surviving long enough to be weighed again.

We used measured weights in [NHEFS](https://wwwn.cdc.gov/Nchs/data/nhefs/1982intv.pdf), Health ABC and the [MIMIC-IV demonstration data](https://physionet.org/content/mimic-iv-demo/2.2/). We calculated [change in kilograms](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7522) as the second reading minus the first. Only NHEFS and MIMIC provided dates precise enough to calculate the [average weekly rate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7523). The intervals between visits varied. An average over a decade can conceal several cycles of weight loss and gain.

For [change in body mass index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7524), NHEFS and Health ABC used one measured height for both weights. In Boston each visit needed a same-day height. We excluded an implausible height and did not guess which units were intended when the two weights suggested a switch between pounds and kilograms.

Only Boston supplied weights [six months apart](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/7227). We used 181–184 days because the hospital shifts dates together for each patient. When more than one qualifying pair existed, we used the first completed pair. A later reading never filled a gap at an earlier visit.

## Linkage and measurement conditions

### What counts as the same age?

We matched age in completed years at the baseline visit. In NHANES III and the 1999–2010 surveys, we used examination age in months when available. A birthday between the interview and the exam can change the match. In the later US surveys, the [public adult age](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DEMO_J.htm#RIDAGEYR) refers to screening, so we could miss that birthday. Everyone aged 80 or more in those files has the same recorded age. We couldn’t make single-year comparisons there. We used ages 20–79 for fitting and checked [younger and older adults](interpretation.md) separately where we knew their ages.

### NHANES I and NHEFS · United States · 1971–75, 1982–84

We matched examinations to the 1992 follow-up by survey ID, age, date and sex. The first examination provides sedimentation rate. For weight change we used the scale again in 1982–84, with age and remaining follow-up measured at that visit. Survey weights differ between examination samples.

The field laboratory measured sedimentation once. Its units are mm/h. Agreement with a particular modern assay is unknown. We censored at the last known month alive and checked death months against the registry.

Public CDC files · [Study](https://wwwn.cdc.gov/nchs/nhanes/nhefs/) · [Vital status](https://wwwn.cdc.gov/Nchs/data/nhefs/1992vital.pdf) · [Repeat weights](https://wwwn.cdc.gov/Nchs/data/nhefs/1982intv.pdf) · [Lab codes](https://wwwn.cdc.gov/Nchs/data/nhanes1/4800.pdf#page=45) · [Lab protocol](https://wwwn.cdc.gov/Nchs/data/nhanes1/manuals/15a71_73.pdf#page=141) · [ESR units](https://pubmed.ncbi.nlm.nih.gov/8426384/) · [Pressure in the eye](https://wwwn.cdc.gov/nchs/data/nhanes1/4161.pdf#page=47)

### NHANES II · United States · 1976–80

The mortality study followed participants aged 30 and over through 1992. We matched all 9,252 IDs and checked age, sex, stratum, sampling unit and weight on three examination tapes. Two records lacked usable dates.

We used seated pressures, removed flagged imputations and required a morning draw after a recorded 10–16 hour fast for fasting measures. Serum creatinine has substantial nonresponse and incomplete lab quality records.

Public CDC files · [Study](https://wwwn.cdc.gov/nchs/nhanes/nhanes2/Default.aspx) · [Mortality archive](https://ftp.cdc.gov/pub/health_statistics/nchs/datasets/NH2MS/) · [Lab codes](https://wwwn.cdc.gov/nchs/data/nhanes2/5411.pdf) · [Examination](https://wwwn.cdc.gov/nchs/data/nhanes2/5302.pdf) · [Anthropometry](https://wwwn.cdc.gov/nchs/data/nhanes2/5301.pdf)

### NHANES III · United States · 1988–94

The examination ID links laboratory and physical measurements to the public 2019 mortality release. This is the earliest survey in the US reference for years.

A phase-specific lab can cover only part of the survey. Single-measurement tests use the applicable subsample weights. The joint model uses examination weights.

Public CDC files · [Study](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/Default.aspx) · [Mortality](https://www.cdc.gov/nchs/linked-data/mortality-files/)

### Continuous NHANES · United States · 1999–2014

Eight two-year survey waves. Each has a separate set of comparisons, even if its field names match the preceding wave. For example, handgrip is available in 2011–14.

US public mortality files through 2019 contain some perturbed follow-up times. A field can be absent because a test was unavailable, the participant was ineligible, or the reading did not meet the protocol.

Public CDC files · [Study](https://www.cdc.gov/nchs/nhanes/) · [Mortality](https://www.cdc.gov/nchs/linked-data/mortality-files/) · [Handgrip protocol](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) · [Lipid methods](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/TRIGLY_J.htm)

### Continuous NHANES · United States · 2015–18

These two waves are a later check on the ranking. They also contribute to the US population reference after fitting.

Follow-up ends in 2019. Both sets of results have been examined before. Neither is a new confirmation.

Public CDC files · [Study](https://www.cdc.gov/nchs/nhanes/) · [Mortality](https://www.cdc.gov/nchs/linked-data/mortality-files/)

### CRELES, original cohort · Costa Rica · 2004–06

An older-adult cohort. We joined the main form, anthropometry, biomarkers and register by target participant. We used the study’s adjusted assays only where a specimen was recorded. The peak-flow value is the best of three attempts.

Grip is the better of two efforts on the dominant hand. The fasting protocol requested 14 hours without an individual duration. We treated health areas as clusters within one stratum. This approximates the sampling design.

Harvard Dataverse guestbook · [Study](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/7AUOAO) · [Mortality file](https://dataverse.harvard.edu/file.xhtml?fileId=11002819)

### CRELES, retirement cohort · Costa Rica · 2010–11

We used target respondents from wave one with their sampling weights and primary sampling units. We matched both CRELES cohorts to the same mortality register. For survivors, follow-up stops at the earlier of loss or the registry cutoff.

Spouses have a different sampling frame. We excluded them. CRP was recorded in whole mg/L. A zero does not establish a concentration, so we also tested the ranking with all zeros tied below positive readings.

Harvard Dataverse guestbook · [Study](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/7AUOAO) · [Mortality file](https://dataverse.harvard.edu/file.xhtml?fileId=11002819)

### Hidaka · Japan · 1993

Of 1,182 people in the worksheet, 230 died and 122 had disability recorded while alive. Only a death counted as an event. Follow-up is in years. We checked sex against all three outcome groups.

The original authors excluded people with some illnesses. Most samples were nonfasting. We did not treat a single pressure field as the mean of two seated readings. The Japanese cohorts use unit weights and individual sampling units.

Open journal supplement · [Study and S1 data](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0265637)

### Nomura · Japan · 2014

The supplement gives individual days to death or last follow-up. We excluded four rows with conflicting duplicated identifiers, checked the weight and height units against BMI and reversed the log transforms for triglycerides and HbA1c.

The paper’s total days differ from the worksheet sum. We used the individual durations, whose mean agrees with the report. Thigh circumference was measured below the gluteal fold. We excluded it from the mid-thigh ratio.

Open journal supplement · [Study and data](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0292287)

### Olmsted County free light chain study · United States · 1995–2003

The public half-sample supplies serum creatinine and time in days to death or last follow-up. Comparisons stay within sampling year.

We left out other Olmsted County files with possible participant overlap. The reporting unit for creatinine was checked against the study documentation.

Public survival package · [Study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3538473/) · [Dictionary](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/flchain.html)

### Health ABC energy expenditure substudy · United States · 1997–2000

We used the rapid 20-metre walk and weight at the visit corresponding to enrolment. The usual-speed walk and the full performance battery stop at Step 4. Year two supplies two grip trials per hand. An earlier valid maximum can supply the single-test comparison when a later trial is missing.

Both people must have entered the substudy before the first death in a pair. We verified times against the same vital status update. For changes in weight and BMI we used years two and three and counted survival from the year-three exam. We used the same recorded height for both weights.

Public study supplement · [Study](https://doi.org/10.1371/journal.pone.0186289) · [Grip protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC3760384/) · [Rapid walking protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC6232847/)

### Flemish dialysis cohort · Belgium · 2016–18

Patients on haemodialysis had a six-minute walk and handgrip testing. The grip reading is the best of three efforts with the arm away from the vascular access. Follow-up is in days.

A zero for someone unable to complete the walk and a penalty for a failed chair test are administrative codes. They are not timed performances.

Public study supplement · [Study](https://doi.org/10.1371/journal.pone.0268115)

### MUSIC · Spain · 2003–04

Eight clinics enrolled heart failure patients. We used resting ECG intervals and derived five-minute heart rate variability from verified sinus recordings. We used the recorded days to death or last observation, censoring at transplant or loss.

These patients were under cardiac care. The recordings cannot establish the performance of an overnight wrist sensor. The separate INCART database tests beat detection and contributes no deaths.

Open PhysioNet release 1.0.1 · [Study](https://physionet.org/content/music-sudden-cardiac-death/1.0.1/) · [Field definitions](https://cinc.org/archives/2024/pdf/CinC2024-355.pdf)

### Houston Alzheimer’s center · United States · 1989–2008

The initial Mini-Mental State Examination score, age at baseline and follow-up in years are linked to vital status. We checked the sex coding against the paper.

These scores come from patients with Alzheimer’s disease. The Houston data do not let us compare the cognitive score with blood markers in the same participants. The Utano study does, in patients with Parkinson’s disease. Neither sample represents adults without these conditions.

Public study supplement · [Study](https://doi.org/10.1371/journal.pone.0160671)

### Shinshu IMPACT-ABI · Japan · 2005–12

We used all-cause mortality and days to death or last follow-up in a cardiology cohort. We checked recorded height and weight against BMI and accepted hemoglobin in g/dL.

We omitted inconsistent units and implausible values. We did not infer laboratory units from a column heading alone.

Public study supplement · [Study](https://doi.org/10.1371/journal.pone.0177609)

### Birmingham chronic kidney disease study · United Kingdom · 2011–14

The serum substudy records C-reactive protein, BMI and days to death or last contact. We verified that the identifiers matched across its two blocks.

We omitted measurements that determined kidney disease eligibility. The worksheet provides BMI without both component readings.

Public study supplement · [Study](https://doi.org/10.1371/journal.pone.0204239)

### Kitano Hospital echocardiography series · Japan · 2013

We checked sex codes against the published subgroup. Vital status and follow-up in years accompany BMI in the full examination series.

Seventeen implausible BMI entries were left blank. Without height and weight, the remaining BMI readings inform individual tests only.

Public study supplement · [Study](https://doi.org/10.1371/journal.pone.0203227)

### MIMIC-IV demonstration cohort · United States · 2008–19

We linked hospital tests and emergency observations to the first admission. Individual tests use the first eligible draw or, for a change, the second qualifying outpatient visit. Observation ends at death or one year after the last discharge.

Joint fitting uses only the admission day. Dates shift together within a person. Six calendar months can span 181–184 days. We required a weight in pounds on both dates and recalculated BMI only from same-day ingredients. The chart does not establish an identical weighing protocol.

Public PhysioNet demonstration files · [Study](https://physionet.org/content/mimic-iv-demo/2.2/) · [Emergency observations](https://physionet.org/content/mimic-iv-ed-demo/2.2/) · [Outpatient measurements](https://mimic.mit.edu/docs/iv/modules/hosp/omr.html) · [Followup](https://physionet.org/content/mimiciv/2.2/)

### Goiânia Older Adult Project · Brazil · 2008

Community recruitment through primary care. The 2018 follow-up records 219 survivors and 145 deaths. Only 142 deaths have a duration in days. We verified the separate days-to-death and days-alive fields and kept 361 complete follow-ups before age restrictions.

There are two stored pairs of seated pressures. The measurement protocol describes three trials. We used the mean of the two stored pairs without assigning a trial number. The published person-time rate does not reconcile with the available durations. Without complete survey design information we weighted participants equally.

Public study supplement, field-restricted import · [Study](https://doi.org/10.1371/journal.pone.0240104) · [Baseline survey](https://pubmed.ncbi.nlm.nih.gov/21109910/) · [Pressure protocol](https://assets-eu.researchsquare.com/files/rs-1314515/v1/56c60d36-9e10-45f9-8eef-228837e5585a.pdf?c=1644247428#page=4)

### Utano Parkinson’s cohort · Japan · 2004–2007

The 313 records match uniquely across three worksheets using eight shared fields across the first two and verifying survival days and outcome in the third. The study recorded 56 deaths. We used individual follow-up to death, transfer or the end of observation in 2014. Of the 276 adults aged 20–79, 234 had both CRP and a 30-point MMSE score.

The mean follow-up in the file is 1,749 days, about four days shorter than in the article. The paper labels albumin in mg/dL, but uses 4.0 as its split. We interpreted these values as g/dL. This unit is inferred. The analysis without clinical cohorts omits this source.

Dryad, sign-in required · [Study](https://doi.org/10.1371/journal.pone.0134118) · [Workbook](https://datadryad.org/dataset/doi%3A10.5061/dryad.63vc5) · [Albumin units](https://medlineplus.gov/ency/article/003480.htm)

### Swiss community-acquired pneumonia trial · Switzerland · 2009–2013

The supplement pairs admission blood counts, sodium and respiratory rate with hospital stay and in-hospital death for 580 people. Of 356 aged 20–79, five died in hospital.

We censored survivors at the recorded stay, which never exceeds 30 days. Fixed 30- and 90-day outcomes do not give the timing of deaths after discharge. Healthier patients may leave hospital earlier.

Public study supplement · [Study](https://doi.org/10.1371/journal.pone.0157350)

### Tongji Hospital COVID-19 cohort · China · 2020

The supplement includes 138 admissions, 25 in-hospital deaths and 135 lengths of stay. We censored survivors at discharge. For ages 20–79 there were 123 usable durations and 18 deaths.

Three people who died had no recorded duration. We omitted those survival comparisons. The outcome describes acute illness, and discharge may depend on recovery.

Public study supplement · [Study](https://doi.org/10.1371/journal.pone.0243195)

### ECG extraction check

The [INCART recordings](https://physionet.org/content/incartdb/1.0.0/) have reference beat labels. We compared our detector to the labels in 450 five-minute segments. It found 99.7% of the reference beats. Of the beats it marked, 99.6% matched a reference label. Only 141 segments passed our quality criteria. This checks beat timing in a different recording environment. It does not verify the mortality results in MUSIC.

### Mayo liver cohort

The [Mayo Clinic series](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html) followed 418 people with primary biliary cholangitis and recorded 161 deaths. We treated liver transplant as the end of observation. We couldn’t rule out overlap with the Olmsted County sample, so these records played no part in selecting or fitting the clock.

We checked how the individual curves that passed Step 10 ranked patients of the same age and sex here. We applied the curves unchanged. The table includes every such curve we could check using albumin, bilirubin, total cholesterol and triglycerides.

| Reading | Sex | People | Deaths | Pairs | C (95% CI) |
|---|---|---:|---:|---:|---:|
| [Total cholesterol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/95/men) | Men | 35 | 21 | 6 | 0.500  (0.051, 0.949) |
| [Total bilirubin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/122/men) | Men | 44 | 24 | 8 | 0.562  (0.059, 0.964) |
| [Albumin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/123/men) | Men | 44 | 24 | 8 | 0.812  (0.229, 0.984) |
| [Albumin](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/123/women) | Women | 374 | 137 | 929 | 0.718  (0.649, 0.778) |
| [Triglycerides (routine serum panel)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-24.2#test/1235/women) | Women | 247 | 92 | 379 | 0.649  (0.549, 0.738) |

Only a few pairs of men could be compared. In women, both intervals were above chance. These intervals treat the curves as fixed, with no correction across these checks. The results concern people with this particular illness and do not validate the complete clock.

[Return to data availability](surveys.md) · [Check the individual comparisons](eligibility.md) · [Sensitivity to study selection](sensitivity.md)
