# Eliminate measurements that require chronological age

Two people of the same sex bring in identical test results. One is 40. The other is 60. We want the clock to give them the same answer.

[Clinical PhenoAge](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6562) would put them [17.8 years apart](clocks.md). We reviewed 7 clocks trained to predict mortality. Of those, 6 use chronological age to calculate a score. We excluded measurements that would bring age into ours.

A lab can use [creatinine](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/109), [cystatin C](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/117) or both to estimate how well the kidneys filter blood (eGFR). We excluded the [standard CKD-EPI estimates](https://www.niddk.nih.gov/research-funding/research-programs/kidney-clinical-research-epidemiology/laboratory/glomerular-filtration-rate-equations/adults) because their formulas also use chronological age. The blood measurements themselves passed this step. The [Grubb equation for adults](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6706) also passed because it uses cystatin C alone.

Age can even enter before the test begins. UK Biobank uses age to set the [maximum workload on its exercise bike](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/654). Two equally capable riders can finish the prescribed test at different loads. We set that result aside. We also excluded scores whose makers disclosed too little to verify that they work without age.

In the analysis we use age to separate what the biomarker tells us from what age alone predicts. The calculator never asks for age.

Of 2,417 measurements, **[2,316 passed](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#step-3/kept)** and [101 fell out](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#step-3/lost).

## Painful losses

| Measurement | Why it fell out |
|---|---|
| [Klemera–Doubal biological age](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6564) | The implementation we examined combines the estimate from blood tests with the person’s actual age. |
| [WHOOP Age](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6587) | We couldn’t verify that the proprietary calculation works without a birthday. |
| [Oura Sleep Score](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6661) | The published list of inputs didn’t let us rule out an age-dependent calculation. |
| [Muscle mass from a smart scale](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/34) | The scale estimates muscle from impedance. Its documentation didn’t establish that the estimate is independent of age. |
| [FIB-4 liver fibrosis index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6608) | Age multiplies the AST blood test result in the numerator. |
| [FRAX fracture risk](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6613) | Even with a bone scan, the ten-year risk calculation uses age. |
| [FEV₁ as a percentage of predicted](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/1618) | The expected lung volume depends on age. The volume in litres passed. |
| [Full-scale IQ (WAIS-5)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/882) | The test converts raw performance to a score relative to people of the same age. |
| [Blood PhenoAge](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6562) | Age contributes to the score alongside nine blood measurements. |
| [GrimAge](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6574) | The original formula combines DNA methylation estimates with chronological age. |
| [Six-minute walk as a percentage of predicted distance](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6657) | The reference distance depends on age. The measured distance survived this check. |
| [Final exercise bike workload in UK Biobank](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/654) | Age helped determine the workload the rider was assigned. |
| [CKD-EPI kidney filtration from creatinine](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/116) | The equation needs age even when the laboratory has measured creatinine directly. |
| [Annual change in CKD-EPI filtration estimate](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/6922) | Both estimates use age. Subtracting them does not remove its effect. |
| [Time in heart rate zones](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-28.2/#metric/15) | The recorded protocol allowed zones based on an age-predicted maximum. |

[Next → Eliminate measurements of personal history](personal-history.md)
