# Acquire age and mortality data

Of the 255 biomarkers remaining, which ones actually predict mortality?

To answer this question, we need individual records containing five things.

- The biomarker measurement.
- Age at measurement.
- Sex.
- Duration of follow-up.
- Whether the person died during follow-up.

Our [databases](#databases) contained **111,028 examinations linked to mortality follow-up**. For 20 biomarkers, including [five rapid chair rises](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/911) and [short-term heart rate variability](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/6462), every linked record came from outside the US National Health and Nutrition Examination Survey (NHANES).

Data availability was particularly limiting for physical and cognitive performance. The [Cooper Center study](https://www.bmj.com/content/337/bmj.a439), for example, reported on 8,762 men. Its published summaries don’t tell us each man’s [maximum leg press](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/52) and how long he was followed.

We checked for linked records separately in men and women [aged 20–79 at baseline](cohorts.md#what-counts-as-the-same-age). We kept a measurement even if only a handful of people had it. The mortality test comes next.

| At this step | Men | Women | Either sex | Dropped from either-sex total |
|---|---:|---:|---:|---:|
| [Data](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#step-11) | [170](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#step-11/kept?sex=men) | [168](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#step-11/kept?sex=women) | [170](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#step-11/kept) | [85](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#step-11/lost) |

[Enrollment, follow-up and clinical cohorts](cohorts.md) · [Participants by study](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.5#surveys) · [Other datasets we checked](data-search.md)

## Painful losses

| Measurement | Why it fell out |
|---|---|
| [Bench press maximum](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/6478) | The Aerobics Center study reported grouped results. Individual loads and follow-up require research approval. |
| [Time in the glucose target range](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/89) | CGMacros has continuous readings without mortality follow-up. A single blood draw can’t supply time in range. |
| [24-hour mean systolic pressure](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/6555) | We couldn’t obtain a linked ambulatory series. Clinic measurements miss sleep and much of the day. |
| [Home systolic pressure](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/6553) | The available measurements came from examination rooms. We needed a series taken at home. |
| [Calculated remnant cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/2655) | We needed directly measured LDL. Substituting the available calculated LDL would have reproduced a triglyceride-based estimate. |
| [Montreal Cognitive Assessment](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/885) | The records with this score lacked survival times. The linked Houston study used a different cognitive test. |
| [Chair stands in 30 seconds](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/6676) | We had follow-up for the time to complete five stands. That doesn’t tell us how many a person completed in 30 seconds. |
| [Neck circumference](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/22) | The US Army survey measured neck size but supplied no linked survival times. |
| [Prolactin](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/1101) (women) | Only men had a linked result. Their readings still had to qualify for the survival analysis. |
| [Cooper 12-minute run distance](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/39) | We couldn’t obtain individual follow-up linked to the distances. |
| [Single-leg balance time](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/934) | A ten-second pass or fail cannot distinguish a 15-second stand from a 50-second one. |
| [Leg press maximum](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/52) | The Cooper Center records require research approval. We couldn’t get individual loads together with follow-up. |
| [Back squat maximum](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/6688) | We found lifting results and a mortality study using a different leg exercise. Neither supplied the required link. |
| [Vertical jump height](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/948) | The Norwegian performance study reported jump heights without usable individual mortality follow-up. |
| [Trail Making Test B](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/6458) | The records we found for alternating numbers and letters lacked matching survival times. |
| [One-minute heart rate recovery](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/17) | The US treadmill test measured the drop about 50 seconds after a submaximal stage. That cannot supply a drop from peak at 60 seconds. |
| [Chest circumference](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#metric/23) | The Union Army examinations recorded chest girth at rest. We couldn’t obtain the individual records with follow-up. |

**[170 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-26.1/#step-11/kept) remain.**

[Next → Require predictive value for mortality](screen.md)

## Databases

| Study | Country | Examination years | Use |
|---|---|---|---|
| [NHANES I and NHEFS](https://wwwn.cdc.gov/nchs/nhanes/nhefs/) | United States | 1971–75 | Development and internal test |
| [NHANES II](https://wwwn.cdc.gov/nchs/nhanes/nhanes2/Default.aspx) | United States | 1976–80 | Development and internal test |
| [NHANES III](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/Default.aspx) | United States | 1988–94 | Development, internal test and US reference |
| [Continuous NHANES](https://www.cdc.gov/nchs/nhanes/) | United States | 1999–2014 | Development, internal test and US reference |
| [Continuous NHANES](https://www.cdc.gov/nchs/nhanes/) | United States | 2015–18 | Later validation and US reference |
| [CRELES, original cohort](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/7AUOAO) | Costa Rica | 2004–06 | Development and internal test |
| [CRELES, retirement cohort](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/7AUOAO) | Costa Rica | 2010–11 | Development and internal test |
| [Hidaka](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0265637) | Japan | 1993 | Development and internal test |
| [Nomura](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0292287) | Japan | 2014 | Development and internal test |
| [Olmsted County free light chain study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3538473/) | United States | 1995–2003 | Development and internal test |
| [Health ABC energy expenditure substudy](https://doi.org/10.1371/journal.pone.0186289) | United States | 1997–2000 | Development and internal test |
| [Flemish dialysis cohort](https://doi.org/10.1371/journal.pone.0268115) | Belgium | 2016–18 | Development and internal test · clinical |
| [MUSIC](https://physionet.org/content/music-sudden-cardiac-death/1.0.1/) | Spain | 2003–04 | Development and internal test · clinical |
| [Houston Alzheimer’s center](https://doi.org/10.1371/journal.pone.0160671) | United States | 1989–2008 | Development and internal test · clinical |
| [Shinshu IMPACT-ABI](https://doi.org/10.1371/journal.pone.0177609) | Japan | 2005–12 | Development and internal test · clinical |
| [Birmingham chronic kidney disease study](https://doi.org/10.1371/journal.pone.0204239) | United Kingdom | 2011–14 | Development and internal test · clinical |
| [Kitano Hospital echocardiography series](https://doi.org/10.1371/journal.pone.0203227) | Japan | 2013 | Development and internal test · clinical |
| [MIMIC-IV demonstration cohort](https://physionet.org/content/mimic-iv-demo/2.2/) | United States | 2008–19 | Development and internal test · clinical |
| [Goiânia Older Adult Project](https://doi.org/10.1371/journal.pone.0240104) | Brazil | 2008 | Development and internal test |
| [Utano Parkinson’s cohort](https://doi.org/10.1371/journal.pone.0134118) | Japan | 2004–2007 | Development and internal test · clinical |
| [Swiss community-acquired pneumonia trial](https://doi.org/10.1371/journal.pone.0157350) | Switzerland | 2009–2013 | Development and internal test · clinical |
| [Tongji Hospital COVID-19 cohort](https://doi.org/10.1371/journal.pone.0243195) | China | 2020 | Development and internal test · clinical |

### Separate checks

| Study | Country | Period | Use |
|---|---|---|---|
| [INCART](https://physionet.org/content/incartdb/1.0.0/) | Russia | 2008 release | ECG method check only |
| [Mayo primary biliary cholangitis](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html) | United States | 1974–84 | Separate survival check only |
