# How long could we have followed each person?

Start with the [examinations and mortality records](../docs/surveys.md). Exclude the internal holdout and later validation waves. If entry into a study required surviving beyond the examination, we leave that examination out. Counting the intervening time would guarantee survival by design.

For a comparison at month *t*, first check that the study could have followed this person for *t* months. Use the examination and study dates. The date of death cannot make a participant eligible.

Then check whether the person’s outcome at that month is known. A person who died counts up to death or the cutoff, whichever came first. A person known to be alive at the cutoff contributes the whole time. If contact ended earlier and there is no known death, leave that person out. Discharge alone never counts as follow-up beyond discharge.

## Calendar limits

When individual examination dates are unavailable, a conservative common limit applies to everyone in that recruitment wave. The US [public mortality files](https://www.cdc.gov/nchs/data/datalinkage/2019ndi-linkage-methods-and-analytic-considerations-508.pdf) can perturb follow-up. For NHANES III and continuous NHANES we used the shortest recorded follow-up among nondeaths across development participants in each wave. This approximates potential observation. It can discard usable later months.

| Study | Enrollment | Potential follow-up from measurement |
|---|---|---|
| [NHANES I and NHEFS](https://wwwn.cdc.gov/nchs/nhanes/nhefs/) | 1971–75 | Exam month to the [July 1993 vital-status cutoff](https://wwwn.cdc.gov/Nchs/data/nhefs/1992vital.pdf). A last contact before then can leave the outcome unknown. |
| [NHANES II](https://wwwn.cdc.gov/nchs/nhanes/nhanes2/Default.aspx) | 1976–80 | Exam month through December 1992. |
| [NHANES III](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/Default.aspx) | 1988–94 | Up to 285 months. Public dates are masked. |
| [Continuous NHANES](https://www.cdc.gov/nchs/nhanes/) | 1999–2014 | Up to 226, 201, 177, 154, 130, 105, 81, 58 months in order from 1999–2000 through 2013–14. |
| [CRELES, original cohort](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/7AUOAO) | 2004–06 | Registry end month 725 minus the first interview month. The end month is recorded even for people who died. |
| [CRELES, retirement cohort](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/7AUOAO) | 2010–11 | Same registry rule using each person’s entry month. |
| [Hidaka](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0265637) | 1993 | 146 months. Summer 1993 to October 2005. |
| [Nomura](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0292287) | 2014 | 96 months. Eight years from baseline. |
| [Olmsted County free light chain study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3538473/) | 1995–2003 | Only collection year is known. From the end of that year to the start of June 2009. |
| [Health ABC energy expenditure substudy](https://doi.org/10.1371/journal.pone.0186289) | 1997–2000 | Visit date through December 2004. Remove examinations before follow-up entry, including fallback visits. |
| [Flemish dialysis cohort](https://doi.org/10.1371/journal.pone.0268115) | 2016–18 | 30 months. Minimum follow-up supported by the study schedule. |
| [MUSIC](https://physionet.org/content/music-sudden-cardiac-death/1.0.1/) | 2003–04 | 46 months. End of 2004 to November 2008, allowing for partial months. |
| [Houston Alzheimer’s center](https://doi.org/10.1371/journal.pone.0160671) | 1989–2008 | 1 month. Closing date unclear. Use the shortest recorded follow-up among nondeaths as a conservative proxy. |
| [Shinshu IMPACT-ABI](https://doi.org/10.1371/journal.pone.0177609) | 2005–12 | 28 months. End of 2012 to May 2015, allowing for partial months. |
| [Birmingham chronic kidney disease study](https://doi.org/10.1371/journal.pone.0204239) | 2011–14 | Recorded visit date through 31 January 2017. |
| [Kitano Hospital echocardiography series](https://doi.org/10.1371/journal.pone.0203227) | 2013 | 35 months. End of 2013 to December 2016, allowing for partial months. |
| [MIMIC-IV demonstration cohort](https://physionet.org/content/mimic-iv-demo/2.2/) | 2008–19 | 11 months. Deidentified dates. At least 365 days of coverage after the last discharge. Eleven whole average months fit. |
| [Goiânia Older Adult Project](https://doi.org/10.1371/journal.pone.0240104) | 2008 | 108 months. End of 2008 to start of 2018. |
| [Utano Parkinson’s cohort](https://doi.org/10.1371/journal.pone.0134118) | 2004–2007 | 77 months. Last enrollment window in 2007 to May 2014. |
| [Swiss community-acquired pneumonia trial](https://doi.org/10.1371/journal.pone.0157350) | 2009–2013 | 0 months. The hospital follow-up lasted at most 30 days. No full average month. |
| [Tongji Hospital COVID-19 cohort](https://doi.org/10.1371/journal.pone.0243195) | 2020 | 0 months. No documented common full month from admission. Discharge ends observation. |

The table lists source eligibility before the monthly cutoff. A study can supply linked records at Step 11 without contributing any complete month at Step 12. A value recorded in days uses 365.25 ÷ 12 days per month. A duration recorded in years is multiplied by 12. We retain fractions when available and test whole months.

Differences in recruitment, protocol, access to care and loss to follow-up may affect the pooled results. [Source definitions](../docs/cohorts.md) describe individual examinations. [Step 12](../docs/screen.md) shows how the eligibility calculation works for grip.
