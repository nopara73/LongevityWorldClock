# Eliminate inaccessible measurements

A biomarker can be an excellent target on paper and practically useless if you can’t get it measured.

How accessible is accessible enough? We settled on routine bloodwork as our benchmark. Could an ordinary person in most countries obtain the exact reading about that easily, at home or through a typical local provider?

A [standard spirometry report](https://www.aarc.org/wp-content/uploads/2026/06/ers-ats-standardization-of-spirometry.pdf#page=13) gives the volume you exhale in the first second ([FEV₁](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/81)) and the total volume ([FVC](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/82)). You can divide one by the other. But how much had you exhaled after six seconds? Neither number tells you, and the report can leave out [FEV₆](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1599). We excluded it and [the ratio that needs it](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6629). A [simple meter](https://www.nhs.uk/tests-and-treatments/peak-flow-test/) supplies [peak flow](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/84).

We applied the same rule to lab results and device exports. We kept calculations when people could obtain every input. A [platelet count](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/107) alone won’t give you [plateletcrit](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1055). You also need the [average platelet volume](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1033), which some labs leave off the report.

Sometimes the number is missing from the display but easy to recover. Some chest straps [export the time between beats](https://support.polar.com/en/rr-data-export). A [browser calculator](https://hrv.expert/tools/hrv-calculator/) can use those intervals to calculate [the ratio of low- to high-frequency power](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/7113). A pulse reading alone can’t.

A dental appointment rarely yields the [site-by-site chart](https://wwwn.cdc.gov/Nchs/data/nhanes3/manuals/dental.pdf#page=199) needed for [mean gum attachment loss](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1771). The [Cooper estimate of VO₂max](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6693) needs a measured course and a timer. Direct VO₂max testing needs a gas analyzer.

We kept close calls when we could identify a practical way to get the result. We excluded [cystatin C](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/117) because we couldn’t establish routine access across countries. These are judgments about typical access. We didn’t survey every country.

[How to obtain each reading](routes.md) · [Close calls and gaps in the evidence](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#step-8/uncertain)

Of 1,649 measurements, **[442 passed](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#step-8/kept)** and [1,207 fell out](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#step-8/lost).

## Painful losses

| Measurement | Why it fell out |
|---|---|
| [Air exhaled in six seconds (FEV₆)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1599) | Some spirometers stop at reporting the total volume. A person can still be exhaling after six seconds. |
| [FEV₁/FEV₆](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6629) | The one-second volume is routinely reported. The six-second denominator is optional. |
| [Mid-expiratory flow (FEF₂₅–₇₅)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1594) | The usual report can omit the flow over the middle half of a breath. Peak flow measures something different. |
| [Apolipoprotein A-I](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1222) | Few labs routinely offer this assay. HDL cholesterol can’t supply the protein concentration. |
| [ApoB divided by ApoA-I](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/2489) | We kept ApoB, but the ratio also needs the less widely available ApoA-I assay. |
| [Mean platelet volume](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1033) | Some labs omit this number from the blood count even when their analyzer measures it. |
| [24-hour mean systolic pressure](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6555) | The cuff has to inflate automatically day and night. We couldn’t establish routine access to that service. |
| [Overnight drop in systolic pressure](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6561) | Bedtime and morning spot checks miss the average pressure during sleep. |
| [Peak cough flow](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6517) | The home test needs a suitable meter and a tightly fitting mask. An ordinary peak flow test uses a different maneuver. |
| [Urinary white blood cells](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1091) | A range such as 0–5 cells per field can’t tell us the count within that range. |
| [Directly measured peak oxygen uptake](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6476) | A treadmill gives the workload. Measuring oxygen uptake requires a calibrated gas analyzer. |
| [Lactate threshold](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/924) | The protocol calls for blood samples at successive exercise intensities. |
| [NT-proBNP](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/675) | Access often depends on an evaluation for heart failure. |
| [Apnea–hypopnea index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/80) | Counting breathing events per hour of sleep requires scored breathing and sleep recordings. |
| [Forced vital capacity after a bronchodilator](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/7279) | A home spirometer covers the basic test. The repeat requires medication, supervision and a timed wait. |
| [Liver stiffness](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1268) | The exact value requires transient elastography. An ordinary ultrasound doesn’t supply it. |
| [IGF-1](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/815) | We couldn’t establish routine access to this growth-factor assay outside endocrine evaluations. |
| [GDF-15](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6893) | The concentration requires a dedicated protein assay that routine panels rarely provide. |
| [Horvath methylation age](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6570) | The estimate requires methylation readings at specific DNA sites. |
| [Gut microbial diversity](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6904) | The Shannon index needs a microbial abundance profile. A routine stool test doesn’t supply one. |
| [Microplastics in blood](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6901) | The lab has to identify polymers and control contamination during collection and analysis. |
| [Pinch strength](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/931) | A standard grip dynamometer can’t isolate finger pinch. The separate gauge is mainly available in hand therapy. |
| [DunedinPACE](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/6582) | A routine blood draw supplies the sample. Reading the DNA methylation pattern requires a specialized assay. |
| [Blood lead](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1512) | Blood lead testing often depends on a recognized exposure risk or access to a specialist laboratory. |
| [Blood cadmium](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/2125) | We couldn’t establish that local providers in most countries routinely offer this trace-metal assay. |
| [Cystatin C](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/117) | Some laboratories offer it. We couldn’t establish routine access in most countries. |
| [High-sensitivity troponin T](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/570) | The requested cardiac assay is mainly available through acute care. Some hospitals use a different assay. |
| [Pulse wave velocity](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/689) | The protocol needs specialized arterial recordings. |
| [Whole-body bone density](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/37) | This result requires a DXA scan. |
| [Mean gum attachment loss](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1771) | A routine dental visit rarely yields measurements at all the specified sites. |
| [White blood cell telomere length](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/1285) | The exact assay requires specialized DNA testing. |
| [Leg press power per kilogram](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.3/#metric/7182) | A standard gym can provide the weight lifted but usually cannot measure the velocity of the lift. |

[Next → Require a recommended use](recognition.md)
