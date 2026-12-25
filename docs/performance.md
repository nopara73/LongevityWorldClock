# Test the equations on people held out of training

How well would the clock rank people who took every test? We set aside about 30% of participants before screening. For each equation we first counted how many of those people we could score directly. We then included people with incomplete readings, estimating missing terms from other measurements.

| Group | Internal holdout | People | Deaths | Pairs | C (95% interval) |
|---|---|---:|---:|---:|---:|
| Men | Every input measured | 2,418 | 453 | 3,978 | 0.706  (0.645, 0.761) |
| Men | Estimates allowed | 13,449 | 3,612 | 63,619 | 0.644  (0.622, 0.665) |
| Women | Every input measured | 0 | 0 | 0 | Unknown |
| Women | Estimates allowed | 14,013 | 2,701 | 60,264 | 0.612  (0.589, 0.635) |

We could check the exact calculation in **2,418 men and no women**. In particular, no women had both a waist measurement and a blood sedimentation rate in these records. The women’s C-index therefore depends on our estimates. The two rows for men cover different people. Their difference cannot tell us how much accuracy the estimates cost.

Across the internal holdout we estimated 39.4% of the men’s terms and 37.1% of the women’s. We estimated every term for 1,089 men and 18 women who had other qualifying measurements. The calculator won’t do this. It asks for every reading.

On exactly the same pairs as the full panels, the shorter panels kept **94.5% (88.9%–100.0%)** of the full panel’s improvement over chance in men and **94.8% (88.7%–100.7%)** in women when we estimated missing inputs. Both estimates fell just short of 95%. Both intervals include it. The intervals reflect variation among test participants. They leave out uncertainty about which formula a different training sample would produce.

### Smaller panels with complete readings

We could check shorter equations directly. One set came from the search for 90% of the gain, before tuning individual curves. We fitted another using only tests commonly recorded together. For that check we also required every value to lie within the training range. Each row describes a different sample.

| Group | Selection | Inputs | People | Deaths | Pairs | C (95% interval) |
|---|---|---:|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#direct/men) | 90% target | 8 | 3,346 | 851 | 14,442 | 0.680  (0.634, 0.723) |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#direct/women) | 90% target | 12 | 2,224 | 412 | 4,140 | 0.617  (0.528, 0.698) |
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#direct/men) | Common readings | 5 | 6,922 | 1,625 | 22,255 | 0.661  (0.614, 0.705) |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#direct/women) | Common readings | 7 | 6,997 | 1,207 | 17,486 | 0.614  (0.580, 0.646) |

**How much did estimates add to the measured part of the published score?** In men we could check the complete equation. In 2,199 women, we had every reading except sedimentation rate. On those same pairs, we compared the sum of the measured terms with the score after adding the estimated term. A partial sum has no interpretation in years.

| Group | Measured terms | Inputs | People | Pairs | C for the measured part | Change after estimating the rest (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#direct/men) | 17 of 17 | 14 | 2,418 | 3,978 | 0.706  (0.645, 0.761) | 0.000  (0.000, 0.000) |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#direct/women) | 19 of 20 | 16 | 2,199 | 4,030 | 0.621  (0.535, 0.699) | −0.001  (−0.005, +0.003) |

### How much did our sources matter?

A good predictor among people with heart failure might tell us little about someone in good health. We repeated the study without the patient cohorts. We also repeated it without recommendations credited to sources 86–100, keeping every candidate in the inventory. Each comparison uses the same people and pairs for both equations, with estimates allowed. A positive difference favors the full study.

| What we left out | Men | Difference in C (95% CI) | Women | Difference in C (95% CI) |
|---|---:|---:|---:|---:|
| Patient cohorts · internal test | 12,480 | −0.0053  (−0.0123, +0.0016) | 13,580 | −0.0006  (−0.0018, +0.0007) |
| Sources 86–100 · internal test | 13,449 | 0.0000  (0.0000, 0.0000) | 14,013 | +0.0007  (−0.0051, +0.0064) |
| Patient cohorts · later US surveys | 4,798 | −0.0111  (−0.0367, +0.0145) | 5,158 | +0.0008  (−0.0013, +0.0029) |
| Sources 86–100 · later US surveys | 4,798 | 0.0000  (0.0000, 0.0000) | 5,158 | −0.0197  (−0.0315, −0.0080) |

[Compare the input lists, deaths and pairs](sensitivity.md)

| Look closer | Men | Women |
|---|---|---|
| Full panel and straight lines on the same pairs | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#results/men) | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#results/women) |
| All readings measured, including shorter alternatives | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#direct/men) | [Check](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#direct/women) |
| Remove early deaths or change assumptions | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#robust/men) | [Test](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#robust/women) |
| Influence of the study populations and recommendations | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#changes/men) | [Compare](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-25.1#changes/women) |

In the 2015–18 US surveys, the equations scored 0.706  (0.595, 0.797) in men and 0.743  (0.603, 0.847) in women, allowing estimates. Those figures rest on 162 and 81 deaths respectively. We knew results from both test samples when making some study choices. Independent confirmation will require new people measured with the published protocols.

The [checks at ages 18–19 and during pregnancy](interpretation.md) also show why a high clock reading can be misleading.

[Next → Convert the mortality score to years](years.md) · [Technical appendix](reproduce.md)
