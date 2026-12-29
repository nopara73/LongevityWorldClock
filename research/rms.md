# How uncertainty changes the score

The survival curve estimates an average. To score a reading, we also account for how precisely we know that average. A low score can reflect a small estimated loss, a precise estimate or both.

Open a measurement to explore the two curves separately. The tables cover 298 sex-specific results, including 2 relative fat mass entries that share a fit with waist-to-height ratio. For the other 22, we had [no estimable duration](decisions.md). Passing the mortality test was never a condition for drawing a curve.

After accounting for uncertainty, we removed extra turns in 110 of the 298 scores (largest adjustment above one billionth of a month). The score can decline and rise once. Either side can be flat or absent.

The minimum is the lowest score between the smallest and largest quantified readings. An **edge** marks one of those limits. Close scores need not represent distinguishable survival times. The units are months on a scoring scale, so scores for different follow-up durations cannot be compared directly.

[Calculation](methods.md#scoring-uncertain-estimates) · [Men](#men) · [Women](#women) · [Assay resolution](#assay-resolution) · [Step 12](../docs/screen.md)

## What happens at the low end?

These counts include all ages in each fitted sample. We took the first percentile of the quantified readings and counted everyone at or below it, including ties. Deaths are those recorded by the selected month. The counts describe the data at the boundary. They do not compare people of the same age.

| Measurement | Sex | Months | Quantified | Lowest 1% through | People | Deaths |
|---|---|---:|---:|---:|---:|---:|
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | Men | 154 | 7,054 | 0.2 mg/L | 173 | 10 |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/women) | Women | 175 | 6,976 | 0.2 mg/L | 86 | 6 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/106/men) | Men | 130 | 12,037 | 11.4 % | 169 | 6 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/106/women) | Women | 130 | 13,370 | 11.35 % | 137 | 2 |

## Five examples

Each panel shows a close-up. We average over the same people’s ages at every reading. The score of a given reading is the same at every age within each sex.

![Scores for five biomarkers in men and women](figures/rms.png)

A minimum can fall between two attainable readings. An asterisk marks a test scored in whole numbers. Relative fat mass is shown on the waist-to-height ratio scale used for fitting.

### What happens beyond the last measurement?

Extending the last slope assumes the curve never bends again. We estimate how much the slope varies in the data. We use that estimate to add uncertainty with distance outside the measured range.

These examples use men’s data. For each biomarker the first row is the lowest quantified value. The next rows are extrapolations. The final column includes the extra uncertainty and the restriction to one minimum.

| Reading | Evidence | Months lost on the fitted line | Sampling error | Extra uncertainty | Score |
|---|---|---:|---:|---:|---:|
| RDW 10.7% | Measured edge | 4.735 | 0.624 | 0 | 4.776 |
| RDW 10% | Extrapolation | 4.125 | 0.891 | 2.0888 | 4.787 |
| RDW 8% | Extrapolation | 2.380 | 1.699 | 15.823 | 16.900 |
| RDW 1% | Extrapolation | -3.727 | 4.601 | 107.75 | 67.612 |
| CRP 0.2 mg/L | Measured edge | 8.900 | 0.333 | 0 | 8.906 |
| CRP 0.1 mg/L | Extrapolation | 8.746 | 0.341 | 0.0047882 | 8.753 |
| CRP 0.001 mg/L | Extrapolation | 8.594 | 0.348 | 0.013442 | 8.601 |

The two errors are in months. We add their variances before scoring. A small extrapolation can still score well. The fitted line and its uncertainty both depend on assumptions outside the data. We exclude these extensions from the minima below and from the check against recommendations.

![Measured and extrapolated loss scores for RDW, CRP and grip](figures/extensions.png)

The extrapolation model reached its [zero-noise limit](reproduce.md#recreate-the-loss-score) for [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7234/men) (men), [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7234/women) (women), [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1064/men) (men), [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1064/women) (women), [Resting heart rate variability over five minutes (RMSSD)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6462/women) (women). These extensions are especially uncertain. The limit says nothing about the accuracy of the laboratory test.

## Men

| Measurement | Months | Quantified range | Unit | Minimum at | Score |
|---|---:|---|---|---|---:|
| [A Body Shape Index (ABSI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6638/men) | 81 | 0.065113 to 0.16898 | m^(11/6)·kg^(−2/3) | 0.065113 (lower edge) | 1.8761 |
| [Absolute eosinophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/971/men) | 3 | 0 to 8.4 | 10³/µL | 0.73008 | 0.00070416 |
| [Absolute lymphocyte count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/972/men) | 58 | 0.4 to 89.7 | 10³/µL | 9.3823 | 0.59579 |
| [Absolute monocyte count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/973/men) | 154 | 0 to 4.4 | 10³/µL | 0.55215 | 12.298 |
| [Absolute neutrophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/974/men) | 130 | 0.33 to 17.9 | 10³/µL | 3.1096 | 7.5288 |
| [Activated partial thromboplastin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/975/men) | 1 | 23.2 to 71.7 | sec | 30.991 | 0.022564 |
| [Alanine aminotransferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/119/men) | 201 | 1 to 1163 | U/L | 27.667 | 19.65 |
| [Albumin-adjusted serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7235/men) | 201 | 6.86 to 12.02 | mg/dL | 8.926 | 20.624 |
| [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/121/men) | 105 | 14 to 1378 | U/L | 14 (lower edge) | 1.3032 |
| [Animals named in one minute](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/866/men)\* | 81 | 3 to 40 | correct words | 31.202 | 1.1821 |
| [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/98/men) | 106 | 31 to 253 | mg/dL | 150.24 | 3.6569 |
| [Aspartate aminotransferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/120/men) | 285 | 6 to 381 | U/L | 25.409 | 43.98 |
| [AST-to-ALT ratio (De Ritis ratio)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7075/men) | 130 | 0.24324 to 23 | ratio | 0.24324 (lower edge) | 4.4758 |
| [AST-to-platelet ratio index (APRI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6610/men) | 130 | 0.048701 to 17.875 | index | 0.31853 | 7.9351 |
| [Blood creatine kinase activity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/792/men) | 14 | 18 to 3566 | IU/L | 166.99 | 0.0087507 |
| [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/110/men) | 177 | 2 to 98 | mg/dL | 16.766 | 15.038 |
| [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7088/men) | 285 | 12.755 to 51.992 | % | 26.3 | 43.974 |
| [Body mass index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/27/men) | 174 | 12.976 to 70.194 | kg/m² | 27.141 | 16.913 |
| [Body weight](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/19/men) | 154 | 30.84 to 241.8 | kg | 91.203 | 13.492 |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | 154 | 0.2 to 198 | mg/L | 0.2 (lower edge) | 8.9061 |
| [Calculated free testosterone (Vermeulen)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6888/men) | 58 | 0.63819 to 767.18 | pmol/L | 767.18 (upper edge) | 0.43936 |
| [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/93/men) | 81 | 11 to 324.2 | mg/dL | 233.36 | 2.2671 |
| [Calculated LDL cholesterol (Martin–Hopkins)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1229/men) | 81 | 10 to 337 | mg/dL | 231.62 | 2.2898 |
| [Calculated LDL cholesterol (Sampson, NIH equation 2)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1230/men) | 107 | 8.616 to 307.71 | mg/dL | 228.12 | 4.7666 |
| [CERAD delayed word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/867/men)\* | 58 | 0 to 10 | words | 10 (upper edge) | 0.729 |
| [CERAD immediate word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/868/men)\* | 58 | 0 to 30 | words | 28.535 | 1.3901 |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7074/men) | 58 | 21.1 to 169.6 | kgf | 100.14 | 0.4812 |
| [Conicity index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6639/men) | 96 | 0.99146 to 2.6799 | index | 0.99146 (lower edge) | 3.1163 |
| [Diastolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/8/men) | 200 | 24.667 to 136 | mmHg | 77.778 | 22.435 |
| [Directly measured LDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1224/men) | 76 | 27 to 206 | mg/dL | 146.3 | 0.69725 |
| [ECG PR interval (PQ interval)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/682/men) | 285 | 24 to 421 | ms | 168.42 | 70.876 |
| [Eosinophil percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/994/men) | 41 | 0 to 48 | percent | 6.8203 | 0.50542 |
| [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/135/men) | 188 | 1 to 66 | mm/h | 1 (lower edge) | 27.014 |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/139/men) | 21 | 4.04 to 88.7 | pg/mL | 22.559 | 0.024105 |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/951/men) | 285 | 2.53 to 175.77 | µIU/mL | 2.53 (lower edge) | 44.919 |
| [Fasting plasma glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/85/men) | 130 | 45.7 to 587.3 | mg/dL | 102.82 | 7.8507 |
| [Fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/97/men) | 3 | 14 to 3780 | mg/dL | 659.44 | 0.0024588 |
| [Fat-free mass index from relative fat mass (RFM)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/36/men) | 154 | 12.373 to 36.498 | kg/m² | 19.511 | 11.109 |
| [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7077/men) | 154 | 1.0178 to 99.993 | points | 59.591 | 8.9634 |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/126/men) | 201 | 3 to 3234 | ng/mL | 220.71 | 22.312 |
| [FEV₁/FVC ratio at baseline](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/83/men) | 285 | 0.25187 to 0.9997 | ratio | 0.81786 | 42.346 |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1275/men) | 105 | 0.3 to 2028 | mg/L | 0.3 (lower edge) | 3.7452 |
| [First-morning urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1276/men) | 10 | 0.81633 to 8817.4 | mg/g | 0.81633 (lower edge) | 0.013746 |
| [Forced expiratory volume in one second (FEV₁, best baseline value)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/81/men) | 285 | 0.584 to 6.407 | L | 6.407 (upper edge) | 23.027 |
| [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/82/men) | 285 | 1.097 to 7.748 | L | 7.748 (upper edge) | 28.898 |
| [Free thyroxine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/137/men) | 105 | 0.2 to 2.45 | ng/dL | 0.22856 | 3.5562 |
| [Free triiodothyronine (T3)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1113/men) | 44 | 1.8 to 5.2 | pg/mL | 3.1613 | 0.50734 |
| [Frontal QRS axis on ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/692/men) | 194 | −179 to 177 | degrees | 37.59 | 28.426 |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/125/men) | 105 | 5 to 2274 | U/L | 5 (lower edge) | 3.9272 |
| [Geriatric Nutritional Risk Index (Lorentz reference weight)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7482/men) | 154 | 55.101 to 128.85 | points | 128.85 (upper edge) | 9.5911 |
| [Geriatric Nutritional Risk Index with BMI 22 as reference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7569/men) | 154 | 55.101 to 129.71 | points | 129.71 (upper edge) | 9.0441 |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/94/men) | 154 | 12 to 164 | mg/dL | 45.695 | 13.065 |
| [Heart rate variability (high-frequency power)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6465/men) | 17 | 0.61521 to 1363.6 | ms² | 200.94 | 0.1537 |
| [Heart rate variability (low-frequency power)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6466/men) | 46 | 1.551 to 2201.5 | ms² | 1389.4 | 1.1434 |
| [Heart rate–corrected QT interval (Bazett)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/545/men) | 214 | 324.85 to 506.7 | ms | 324.85 (lower edge) | 14.043 |
| [Hematocrit](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/101/men) | 130 | 19 to 68 | % | 43.452 | 8.9004 |
| [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/100/men) | 130 | 4.5 to 22.4 | g/dL | 14.77 | 8.974 |
| [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/87/men) | 154 | 3.2 to 18 | % | 5.3391 | 12.063 |
| [Hip circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/21/men) | 285 | 68.5 to 168.1 | cm | 100.55 | 39.678 |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6603/men) | 285 | 0.39667 to 119.42 | index | 0.39667 (lower edge) | 44.446 |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1099/men) | 45 | 9 to 1491 | pg/mL | 9 (lower edge) | 0.58592 |
| [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7234/men) | 7 | 0.9 to 2.6 | ratio | 1.0262 | 0.1157 |
| [Lipid accumulation product (LAP)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7079/men) | 154 | 0.21338 to 1939.2 | cm·mmol/L | 30.51 | 13.847 |
| [Lymphocyte percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1022/men) | 105 | 2.9 to 89.7 | percent | 32.187 | 3.9452 |
| [Maximum calf circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/30/men) | 154 | 21.8 to 61.2 | cm | 40.442 | 11.324 |
| [Maximum handgrip strength](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/53/men) | 58 | 5 to 85.8 | kgf | 55.303 | 0.59636 |
| [Mean corpuscular hemoglobin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/104/men) | 177 | 17.084 to 46.296 | pg | 31.12 | 18.191 |
| [Mean corpuscular hemoglobin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/105/men) | 177 | 26.739 to 44.578 | g/dL | 34.953 | 18.282 |
| [Mean corpuscular volume](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/103/men) | 177 | 60.056 to 145.06 | fL | 90.19 | 17.934 |
| [Metabolic score for insulin resistance (METS-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7082/men) | 154 | 19.076 to 104.64 | index | 43.518 | 10.837 |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6628/men) | 154 | 12.332 to 43.773 | cm | 30.709 | 12.78 |
| [Mid-thigh circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/29/men) | 154 | 26 to 91.7 | cm | 51.985 | 9.881 |
| [Mid-upper arm circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/28/men) | 154 | 18.3 to 57 | cm | 34.06 | 13.118 |
| [Mini-Mental State Examination score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/884/men)\* | 19 | 15 to 30 | points | 20.544 | 0.034328 |
| [Monocyte percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1040/men) | 149 | 0 to 31.3 | percent | 8.1612 | 10.993 |
| [Non-HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/96/men) | 154 | 24 to 685 | mg/dL | 164.72 | 12.83 |
| [Onodera prognostic nutritional index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7152/men) | 105 | 22.25 to 492.5 | points | 54.626 | 4.2532 |
| [Oral temperature](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/10/men) | 56 | 33.333 to 38.111 | °C | 36.564 | 2.5907 |
| [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/84/men) | 130 | 53.16 to 987.78 | L/min | 987.78 (upper edge) | 4.2981 |
| [Platelet count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/107/men) | 201 | 11 to 648 | 1000 cells/uL | 268.23 | 18.723 |
| [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1064/men) | 5 | 9.7 to 27.8 | sec | 11.026 | 0.085056 |
| [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/690/men) | 46 | 59 to 211 | ms | 88.613 | 1.0502 |
| [Random blood glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/958/men) | 130 | 38 to 561 | mg/dL | 98.012 | 8.2214 |
| [Red blood cell count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/102/men) | 130 | 2.14 to 7.98 | million cells/uL | 5.0657 | 8.4783 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/106/men) | 130 | 10.7 to 30.5 | % | 10.7 (lower edge) | 4.7762 |
| [Relative fat mass from waist and height (RFM)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6636/men) | 172 | 0.35354 to 1.011 | ratio | 0.59207 | 14.001 |
| [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7414/men) | 154 | 12 to 162.67 | mmHg | 44.37 | 13.284 |
| [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/9/men) | 130 | 34 to 220 | beats/min | 34 (lower edge) | 3.7163 |
| [Resting heart rate variability over five minutes (pNN50)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6463/men) | 17 | 0 to 63.806 | % of successive pairs | 38.819 | 0.13628 |
| [Resting heart rate variability over five minutes (RMSSD)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6462/men) | 17 | 1.9474 to 91.678 | ms | 54.392 | 0.22087 |
| [Resting heart rate variability over five minutes (SDNN)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/13/men) | 16 | 3.9714 to 113.52 | ms | 73.831 | 0.20283 |
| [Resting LF/HF heart-rate variability ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7113/men) | 4 | 0.15342 to 35.512 | ratio | 5.4365 | 0.0029795 |
| [Right-eye intraocular pressure](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/154/men) | 17 | 7 to 69.667 | mmHg | 63.822 | 0.01572 |
| [Serum albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/123/men) | 105 | 0.9 to 6.1 | g/dL | 4.3684 | 5.3089 |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/847/men) | 177 | 0.03 to 4.302 | nmol/L | 0.59112 | 13.59 |
| [Serum chloride](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/113/men) | 154 | 76.2 to 118.4 | mmol/L | 103.85 | 10.953 |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/109/men) | 105 | 0.1 to 17.392 | mg/dL | 1.0541 | 5.1069 |
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/132/men) | 130 | 0.0067219 to 460 | nmol/L | 71.656 | 6.8424 |
| [Serum iron](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/127/men) | 130 | 4 to 396 | µg/dL | 125.16 | 9.3106 |
| [Serum lactate dehydrogenase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/965/men) | 105 | 4 to 1539 | U/L | 66.209 | 4.1974 |
| [Serum magnesium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/133/men) | 226 | 1.1909 to 3.5121 | mg/dL | 3.5121 (upper edge) | 21.556 |
| [Serum phosphorus](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/850/men) | 177 | 1.5 to 10.5 | mg/dL | 3.2578 | 17.684 |
| [Serum potassium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/112/men) | 46 | 2.51 to 6.5 | mmol/L | 4.0062 | 0.76944 |
| [Serum sodium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/111/men) | 130 | 107 to 158.5 | mmol/L | 139.87 | 7.9746 |
| [Serum total CO₂ (bicarbonate estimate)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/114/men) | 81 | 12 to 53 | mmol/L | 25.613 | 2.7446 |
| [Serum triglycerides without a fasting requirement](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1235/men) | 3 | 9 to 5210 | mg/dL | 847.05 | 0.0014861 |
| [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/864/men) | 201 | 1.1 to 14.5 | mg/dL | 5.9549 | 21.632 |
| [Sex hormone-binding globulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1104/men) | 58 | 6.9 to 196.5 | nmol/L | 6.9 (lower edge) | 0.58181 |
| [Simple reaction time variability](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7479/men) | 285 | 11.94 to 176.25 | ms | 11.94 (lower edge) | 12.915 |
| [Simple visual reaction time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/165/men) | 285 | 158.49 to 660.06 | ms | 158.49 (lower edge) | 11.982 |
| [Six-minute walk distance (6MWD)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6472/men) | 30 | 93 to 800 | m | 599.43 | 1.3549 |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1239/men) | 130 | 0.3 to 16920 | mg/L | 0.3 (lower edge) | 6.9359 |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/men) | 105 | 0.17966 to 16636 | mg/g | 0.17966 (lower edge) | 3.9516 |
| [Suprailiac skinfold](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/447/men) | 178 | 2.8 to 47.8 | mm | 32.331 | 14.747 |
| [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7/men) | 154 | 76.667 to 254.67 | mmHg | 119.17 | 12.814 |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/men) | 10 | 0.003 to 382 | mIU/L | 1.1221 | 0.037284 |
| [Time for five rapid chair rises (5×STS)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/911/men) | 165 | 3.06 to 27.97 | s | 3.06 (lower edge) | 16.412 |
| [Timed urine creatinine clearance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6705/men) | 75 | 2.6806 to 1205.6 | mL/min | 704.57 | 1.2363 |
| [Total 25-hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/130/men) | 130 | 6.31 to 239.1 | nmol/L | 63.825 | 6.696 |
| [Total bilirubin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/122/men) | 201 | 0 to 4.4 | mg/dL | 0.77129 | 20.784 |
| [Total blood homocysteine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/960/men) | 154 | 3.01 to 113.6 | µmol/L | 8.5719 | 9.1449 |
| [Total cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/95/men) | 130 | 56 to 704 | mg/dL | 218.32 | 9.8655 |
| [Total iron-binding capacity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/128/men) | 177 | 102 to 866 | µg/dL | 329.56 | 20.065 |
| [Total prostate-specific antigen (PSA)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/506/men) | 201 | 0.2 to 52.4 | ng/mL | 4.5075 | 19.08 |
| [Total serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/115/men) | 105 | 6.6 to 12.7 | mg/dL | 9.2539 | 4.6303 |
| [Total serum IgE](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1208/men) | 78 | 2.03 to 16148 | kU/L | 5749.3 | 1.9305 |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/124/men) | 105 | 4.6 to 11 | g/dL | 7.1531 | 5.4699 |
| [Total testosterone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/138/men) | 61 | 3.68 to 2544 | ng/dL | 2544 (upper edge) | 0.082675 |
| [Total-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1226/men) | 178 | 1.3111 to 22.25 | Ratio | 5.186 | 16.879 |
| [Transferrin saturation](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/129/men) | 154 | 0.93458 to 100 | % | 33.247 | 14.553 |
| [Triceps skinfold thickness](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/474/men) | 130 | 2 to 55 | mm | 14.758 | 9.0359 |
| [Triglyceride-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7080/men) | 285 | 0.31683 to 85.583 | ratio | 0.31683 (lower edge) | 47.333 |
| [Triglyceride–glucose index (TyG)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6626/men) | 154 | 6.8622 to 13.405 | index | 8.8013 | 12.394 |
| [Triglyceride–glucose index × BMI (TyG-BMI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7083/men) | 154 | 124.11 to 595.9 | index | 239.98 | 10.978 |
| [Triglyceride–glucose index × waist circumference (TyG-WC)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7084/men) | 154 | 467.47 to 1581.3 | index | 896.05 | 10.109 |
| [Triglyceride–glucose index × waist-to-height ratio (TyG-WHtR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7085/men) | 154 | 2.8494 to 9.3903 | index | 5.0915 | 9.8562 |
| [Two-hour plasma glucose after a 75 g glucose load](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/966/men) | 154 | 26 to 632.1 | mg/dL | 26 (lower edge) | 11.887 |
| [Uncorrected QT interval on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/691/men) | 218 | 309 to 540 | ms | 421.45 | 38.587 |
| [Urine specific gravity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/142/men) | 116 | 1.001 to 1.2 | ratio | 1.0237 | 5.6599 |
| [Visceral adiposity index (VAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6640/men) | 285 | 0.20424 to 51.529 | index | 0.20424 (lower edge) | 46.147 |
| [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/131/men) | 161 | 34 to 99999 | pg/mL | 34 (lower edge) | 12.119 |
| [VLDL cholesterol estimated from fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/2719/men) | 107 | 2.8 to 79.8 | mg/dL | 37.916 | 6.5405 |
| [Waist circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/20/men) | 172 | 58.9 to 173.4 | cm | 105.02 | 13.827 |
| [Waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/31/men) | 172 | 0.35354 to 1.011 | ratio | 0.59207 | 14.001 |
| [Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/32/men) | 285 | 0.69669 to 1.5176 | ratio | 0.97847 | 45.213 |
| [Waist-to-thigh circumference ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7048/men) | 177 | 1.019 to 3.6769 | ratio | 1.8548 | 15.211 |
| [Weight-adjusted waist index (WWI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7052/men) | 96 | 8.2388 to 22.05 | cm/√kg | 10.39 | 3.8698 |
| [White blood cell count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/108/men) | 154 | 2.1 to 99.99 | 1000 cells/uL | 5.8282 | 13.454 |

## Women

| Measurement | Months | Quantified range | Unit | Minimum at | Score |
|---|---:|---|---|---|---:|
| [A Body Shape Index (ABSI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6638/women) | 130 | 0.039754 to 0.11641 | m^(11/6)·kg^(−2/3) | 0.070671 | 4.078 |
| [Absolute eosinophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/971/women) | 154 | 0 to 3.9 | 10³/µL | 0.17329 | 6.6 |
| [Absolute lymphocyte count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/972/women) | 58 | 0.288 to 69.825 | 10³/µL | 6.5694 | 0.68361 |
| [Absolute monocyte count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/973/women) | 201 | 0 to 2.7 | 10³/µL | 0 (lower edge) | 8.0852 |
| [Absolute neutrophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/974/women) | 105 | 0.2 to 17.5 | 10³/µL | 3.0974 | 2.2638 |
| [Activated partial thromboplastin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/975/women) | 11 | 21.3 to 150 | sec | 92.06 | 0.57747 |
| [Alanine aminotransferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/119/women) | 130 | 3 to 890 | U/L | 21.624 | 3.7232 |
| [Albumin-adjusted serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7235/women) | 226 | 6.84 to 13.74 | mg/dL | 8.656 | 18.566 |
| [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/121/women) | 177 | 12 to 721 | U/L | 12 (lower edge) | 5.8 |
| [Animals named in one minute](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/866/women)\* | 58 | 1 to 36 | correct words | 30.446 | 0.38133 |
| [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/98/women) | 58 | 20 to 260 | mg/dL | 20 (lower edge) | 0.36503 |
| [Aspartate aminotransferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/120/women) | 130 | 6 to 1034 | U/L | 25.576 | 4.1605 |
| [AST-to-ALT ratio (De Ritis ratio)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7075/women) | 130 | 0.22021 to 6.5 | ratio | 1.0144 | 4.1252 |
| [AST-to-platelet ratio index (APRI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6610/women) | 130 | 0.035294 to 10 | index | 0.26398 | 3.8133 |
| [Blood creatine kinase activity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/792/women) | 58 | 6 to 1872 | IU/L | 372.28 | 0.05827 |
| [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/110/women) | 154 | 0.8 to 89 | mg/dL | 15.529 | 5.1924 |
| [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7088/women) | 167 | 15.638 to 71.275 | % | 35.579 | 10.105 |
| [Body mass index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/27/women) | 167 | 11.711 to 72.314 | kg/m² | 24.317 | 9.0406 |
| [Body weight](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/19/women) | 168 | 27.805 to 191.1 | kg | 61.134 | 9.7489 |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/women) | 175 | 0.2 to 296 | mg/L | 0.2 (lower edge) | 9.6168 |
| [Calculated free testosterone (Vermeulen)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6888/women) | 11 | 0.49847 to 212.74 | pmol/L | 42.989 | 0.012572 |
| [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/93/women) | 156 | 20.4 to 348.29 | mg/dL | 232.38 | 6.0813 |
| [Calculated LDL cholesterol (Martin–Hopkins)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1229/women) | 8 | 19 to 377 | mg/dL | 207.96 | 0.0024992 |
| [Calculated LDL cholesterol (Sampson, NIH equation 2)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1230/women) | 156 | 26.8 to 344.56 | mg/dL | 235.95 | 5.7506 |
| [CERAD delayed word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/867/women)\* | 56 | 0 to 10 | words | 8.8477 | 1.0949 |
| [CERAD immediate word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/868/women)\* | 58 | 0 to 30 | words | 30 (upper edge) | 0.58717 |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7074/women) | 32 | 14.8 to 102.4 | kgf | 63.861 | 0.039833 |
| [Conicity index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6639/women) | 96 | 0.57853 to 2.1332 | index | 1.1858 | 1.8471 |
| [Diastolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/8/women) | 185 | 23 to 154 | mmHg | 80.568 | 11.881 |
| [Directly measured LDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1224/women) | 51 | 53 to 228 | mg/dL | 55.82 | 0.061891 |
| [ECG PR interval (PQ interval)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/682/women) | 196 | 26 to 375 | ms | 159.09 | 18.584 |
| [Eosinophil percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/994/women) | 154 | 0 to 37.3 | percent | 2.4587 | 6.4992 |
| [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/135/women) | 219 | 1 to 72 | mm/h | 14.521 | 21.178 |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/139/women) | 14 | 3.06 to 1220 | pg/mL | 161.12 | 0.02863 |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/951/women) | 285 | 2.58 to 109.02 | µIU/mL | 2.58 (lower edge) | 27.661 |
| [Fasting plasma glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/85/women) | 285 | 42.4 to 417.9 | mg/dL | 42.4 (lower edge) | 19.267 |
| [Fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/97/women) | 285 | 27 to 2265 | mg/dL | 27 (lower edge) | 26.401 |
| [Fat-free mass index from relative fat mass (RFM)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/36/women) | 175 | 9.4861 to 31.417 | kg/m² | 14.819 | 9.3842 |
| [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7077/women) | 285 | 0.95106 to 99.955 | points | 33.002 | 23.485 |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/126/women) | 154 | 1 to 2011 | ng/mL | 1 (lower edge) | 5.7945 |
| [FEV₁/FVC ratio at baseline](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/83/women) | 285 | 0.25278 to 1 | ratio | 0.79532 | 30.093 |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1275/women) | 30 | 0.3 to 1991 | mg/L | 940.24 | 0.025216 |
| [First-morning urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1276/women) | 30 | 0.63492 to 7374.1 | mg/g | 565.88 | 0.025658 |
| [Forced expiratory volume in one second (FEV₁, best baseline value)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/81/women) | 130 | 0.318 to 4.832 | L | 2.7778 | 2.3453 |
| [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/82/women) | 275 | 0.549 to 5.496 | L | 5.496 (upper edge) | 20.806 |
| [Free thyroxine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/137/women) | 3 | 0.1 to 4.7 | ng/dL | 0.1 (lower edge) | 0.0002814 |
| [Free triiodothyronine (T3)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1113/women) | 10 | 1.8 to 28.84 | pg/mL | 3.7805 | 0.0068916 |
| [Frontal QRS axis on ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/692/women) | 173 | −179 to 180 | degrees | 43.447 | 12.522 |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/125/women) | 154 | 3 to 1154 | U/L | 3 (lower edge) | 5.3547 |
| [Geriatric Nutritional Risk Index (Lorentz reference weight)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7482/women) | 154 | 74.458 to 125.08 | points | 110.33 | 5.7119 |
| [Geriatric Nutritional Risk Index with BMI 22 as reference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7569/women) | 154 | 74.458 to 125.08 | points | 110.25 | 5.6608 |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/94/women) | 174 | 8 to 191 | mg/dL | 64.83 | 9.5025 |
| [Heart rate variability (high-frequency power)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6465/women) | 46 | 1.0803 to 2926.8 | ms² | 503.93 | 2.24 |
| [Heart rate variability (low-frequency power)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6466/women) | 46 | 1.1308 to 1290.3 | ms² | 821.37 | 2.4246 |
| [Heart rate–corrected QT interval (Bazett)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/545/women) | 251 | 355.93 to 504.26 | ms | 355.93 (lower edge) | 34.17 |
| [Hematocrit](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/101/women) | 130 | 16.3 to 63 | % | 39.924 | 4.7713 |
| [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/100/women) | 130 | 4.95 to 20.4 | g/dL | 13.874 | 4.6012 |
| [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/87/women) | 285 | 3.3 to 16.1 | % | 4.6688 | 29.825 |
| [Hip circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/21/women) | 167 | 70 to 174.7 | cm | 104.61 | 10.121 |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6603/women) | 285 | 0.45323 to 43.56 | index | 0.45323 (lower edge) | 28.171 |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1099/women) | 154 | 9 to 359 | pg/mL | 25.748 | 5.3944 |
| [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7234/women) | 1 | 0.8 to 8 | ratio | 1.0074 | 0.0077623 |
| [Lipid accumulation product (LAP)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7079/women) | 285 | 1.7635 to 1623.8 | cm·mmol/L | 1.7635 (lower edge) | 26.681 |
| [Lymphocyte percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1022/women) | 130 | 5 to 95 | percent | 33.169 | 4.3042 |
| [Maximum calf circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/30/women) | 154 | 18 to 70.5 | cm | 44.788 | 6.9641 |
| [Maximum handgrip strength](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/53/women) | 30 | 5 to 52.4 | kgf | 42.402 | 0.038858 |
| [Mean corpuscular hemoglobin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/104/women) | 219 | 13.636 to 44.068 | pg | 29.149 | 19.768 |
| [Mean corpuscular hemoglobin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/105/women) | 172 | 23.81 to 52.258 | g/dL | 34.783 | 10.222 |
| [Mean corpuscular volume](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/103/women) | 105 | 52.617 to 139.66 | fL | 89.935 | 2.9568 |
| [Metabolic score for insulin resistance (METS-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7082/women) | 130 | 14.435 to 108.37 | index | 39.432 | 3.6659 |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6628/women) | 226 | 9.7473 to 54.005 | cm | 23.211 | 21.469 |
| [Mid-thigh circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/29/women) | 154 | 27.5 to 100 | cm | 52.174 | 5.7766 |
| [Mid-upper arm circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/28/women) | 154 | 15.5 to 67.2 | cm | 32.717 | 7.8065 |
| [Mini-Mental State Examination score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/884/women)\* | 74 | 18 to 30 | points | 30 (upper edge) | 3.8539 |
| [Monocyte percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1040/women) | 105 | 0 to 26.3 | percent | 7.8335 | 2.683 |
| [Non-HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/96/women) | 102 | 28 to 596 | mg/dL | 177.49 | 2.7661 |
| [Onodera prognostic nutritional index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7152/women) | 130 | 20 to 395.12 | points | 54.985 | 4.0386 |
| [Oral temperature](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/10/women) | 41 | 30.889 to 38.444 | °C | 35.678 | 0.053781 |
| [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/84/women) | 105 | 37.56 to 693 | L/min | 534.9 | 1.9838 |
| [Platelet count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/107/women) | 105 | 4 to 999.9 | 1000 cells/uL | 216.99 | 2.6957 |
| [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1064/women) | 1 | 9 to 90.6 | sec | 11.032 | 0.0069178 |
| [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/690/women) | 160 | 62 to 189 | ms | 88.603 | 10.807 |
| [Random blood glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/958/women) | 285 | 52 to 500 | mg/dL | 88.531 | 30.04 |
| [Red blood cell count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/102/women) | 130 | 1.69 to 6.7 | million cells/uL | 4.3858 | 4.9833 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/106/women) | 130 | 10.5 to 31.6 | % | 10.5 (lower edge) | 3.1163 |
| [Relative fat mass from waist and height (RFM)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6636/women) | 177 | 0.325 to 1.0025 | ratio | 0.56086 | 10.158 |
| [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7414/women) | 154 | 12 to 175 | mmHg | 44.473 | 7.809 |
| [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/9/women) | 157 | 33 to 152 | beats/min | 33 (lower edge) | 3.3118 |
| [Resting heart rate variability over five minutes (pNN50)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6463/women) | 10 | 0 to 62.428 | % of successive pairs | 0 (lower edge) | 0.40956 |
| [Resting heart rate variability over five minutes (RMSSD)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6462/women) | 4 | 2.2804 to 104.18 | ms | 2.2804 (lower edge) | 0.004816 |
| [Resting heart rate variability over five minutes (SDNN)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/13/women) | 46 | 8.4388 to 88.933 | ms | 86.025 to 86.064 | 2.2038 |
| [Resting LF/HF heart-rate variability ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7113/women) | 30 | 0.2696 to 12.169 | ratio | 3.5758 | 0.76099 |
| [Right-eye intraocular pressure](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/154/women) | 241 | 6 to 64 | mmHg | 6 (lower edge) | 28.33 |
| [Serum albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/123/women) | 154 | 2.2 to 5.7 | g/dL | 5.7 (upper edge) | 5.0848 |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/847/women) | 177 | 0.03 to 5.612 | nmol/L | 0.03 (lower edge) | 6.5058 |
| [Serum chloride](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/113/women) | 130 | 86.1 to 121.6 | mmol/L | 104.54 | 4.1769 |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/109/women) | 105 | 0.296 to 12.1 | mg/dL | 0.75711 | 2.9099 |
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/132/women) | 154 | 0.00054453 to 837.03 | nmol/L | 87.055 | 4.3891 |
| [Serum follicle-stimulating hormone (FSH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/848/women) | 285 | 0.2 to 170 | IU/L | 0.2 (lower edge) | 18.782 |
| [Serum iron](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/127/women) | 130 | 3 to 387 | µg/dL | 111.38 | 4.3067 |
| [Serum lactate dehydrogenase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/965/women) | 154 | 29 to 902 | U/L | 29 (lower edge) | 3.0718 |
| [Serum luteinizing hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1098/women) | 38 | 0.1 to 131.9 | mIU/mL | 91.742 | 0.019862 |
| [Serum magnesium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/133/women) | 220 | 0.9965 to 3.4999 | mg/dL | 2.2421 | 21.382 |
| [Serum phosphorus](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/850/women) | 130 | 1.4 to 7.6 | mg/dL | 3.4768 | 4.6833 |
| [Serum potassium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/112/women) | 130 | 2.5 to 6.94 | mmol/L | 4.0154 | 4.3188 |
| [Serum sodium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/111/women) | 285 | 123.4 to 154.8 | mmol/L | 142.84 | 31.58 |
| [Serum total CO₂ (bicarbonate estimate)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/114/women) | 285 | 12 to 44 | mmol/L | 28.938 | 32.576 |
| [Serum triglycerides without a fasting requirement](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1235/women) | 285 | 3 to 2740 | mg/dL | 3 (lower edge) | 26.532 |
| [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/864/women) | 216 | 0.2 to 13 | mg/dL | 2.875 | 16.881 |
| [Sex hormone-binding globulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1104/women) | 9 | 9.87 to 758.8 | nmol/L | 189.79 | 0.0019339 |
| [Simple reaction time variability](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7479/women) | 285 | 12.815 to 157.51 | ms | 12.815 (lower edge) | 10.415 |
| [Simple visual reaction time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/165/women) | 198 | 163.4 to 619.64 | ms | 163.4 (lower edge) | 4.9812 |
| [Six-minute walk distance (6MWD)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6472/women) | 16 | 96 to 480 | m | 115.88 | 0.56282 |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1239/women) | 201 | 0.3 to 15700 | mg/L | 0.3 (lower edge) | 11.715 |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/women) | 177 | 0.19387 to 17348 | mg/g | 0.19387 (lower edge) | 7.4904 |
| [Suprailiac skinfold](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/447/women) | 104 | 3 to 49.4 | mm | 28.579 | 2.6906 |
| [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7/women) | 185 | 58 to 300 | mmHg | 118.38 | 11.628 |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/women) | 38 | 0.002 to 366 | mIU/L | 0.002 (lower edge) | 0.25827 |
| [Time for five rapid chair rises (5×STS)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/911/women) | 110 | 1.45 to 30 | s | 1.45 (lower edge) | 2.2001 |
| [Timed urine creatinine clearance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6705/women) | 91 | 0.13309 to 1195 | mL/min | 94.646 | 0.93071 |
| [Total 25-hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/130/women) | 154 | 8.7 to 400.1 | nmol/L | 95.465 | 4.9951 |
| [Total bilirubin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/122/women) | 177 | 0 to 7.1 | mg/dL | 0.75229 | 9.4139 |
| [Total blood homocysteine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/960/women) | 154 | 1.65 to 156.3 | µmol/L | 7.7665 | 4.913 |
| [Total cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/95/women) | 103 | 76 to 828 | mg/dL | 252.62 | 2.9477 |
| [Total iron-binding capacity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/128/women) | 154 | 101 to 790 | µg/dL | 378.55 | 7.1354 |
| [Total serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/115/women) | 105 | 6.6 to 13.9 | mg/dL | 9.4516 | 2.8433 |
| [Total serum IgE](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1208/women) | 154 | 2.01 to 8347 | kU/L | 2.01 (lower edge) | 6.0988 |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/124/women) | 130 | 3.4 to 13.3 | g/dL | 6.9626 | 4.9209 |
| [Total testosterone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/138/women) | 81 | 0.74 to 379.13 | ng/dL | 0.74 (lower edge) | 0.60702 |
| [Total-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1226/women) | 130 | 1.2267 to 25.556 | Ratio | 3.757 | 5.1281 |
| [Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1454/women) | 10 | 105 to 395 | mg/dL | 342.32 | 1.6085 |
| [Transferrin saturation](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/129/women) | 154 | 0.54152 to 96.992 | % | 32.095 | 6.9443 |
| [Triceps skinfold thickness](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/474/women) | 177 | 3 to 65 | mm | 26.522 | 11.045 |
| [Triglyceride-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7080/women) | 285 | 0.29197 to 49.286 | ratio | 0.29197 (lower edge) | 28.505 |
| [Triglyceride–glucose index (TyG)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6626/women) | 285 | 6.9934 to 12.441 | index | 6.9934 (lower edge) | 23.382 |
| [Triglyceride–glucose index × BMI (TyG-BMI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7083/women) | 130 | 109.69 to 588.24 | index | 225.82 | 3.7108 |
| [Triglyceride–glucose index × waist circumference (TyG-WC)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7084/women) | 285 | 457.37 to 1605.2 | index | 457.37 (lower edge) | 22.643 |
| [Triglyceride–glucose index × waist-to-height ratio (TyG-WHtR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7085/women) | 226 | 2.716 to 9.5435 | index | 3.9161 | 15.173 |
| [Two-hour plasma glucose after a 75 g glucose load](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/966/women) | 285 | 33.7 to 590.3 | mg/dL | 142.14 | 41.706 |
| [Uncorrected QT interval on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/691/women) | 162 | 254 to 540 | ms | 430.38 | 9.7324 |
| [Urine specific gravity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/142/women) | 8 | 1.001 to 1.045 | ratio | 1.0216 | 0.0064046 |
| [Visceral adiposity index (VAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6640/women) | 285 | 0.23617 to 46.343 | index | 0.23617 (lower edge) | 26.891 |
| [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/131/women) | 16 | 33 to 2.0181e+05 | pg/mL | 33 (lower edge) | 0.019369 |
| [VLDL cholesterol estimated from fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/2719/women) | 285 | 5.4 to 79 | mg/dL | 5.4 (lower edge) | 26.155 |
| [Waist circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/20/women) | 285 | 58 to 157.8 | cm | 80.367 | 30.918 |
| [Waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/31/women) | 177 | 0.325 to 1.0025 | ratio | 0.56086 | 10.158 |
| [Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/32/women) | 285 | 0.55356 to 1.2903 | ratio | 0.55356 (lower edge) | 20.04 |
| [Waist-to-thigh circumference ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7048/women) | 201 | 1.0695 to 3.1724 | ratio | 1.0695 (lower edge) | 8.4184 |
| [Weight-adjusted waist index (WWI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/7052/women) | 130 | 5.9253 to 15.579 | cm/√kg | 9.7197 | 4.3235 |
| [White blood cell count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/108/women) | 168 | 2.1 to 71.35 | 1000 cells/uL | 5.0756 | 8.6071 |

## Assay resolution

Laboratories sometimes assign the same number to everyone below the detection limit. For example, NHANES III recorded C-reactive protein below 3 mg/L as 2.1 mg/L. We kept these records in the association test. They cannot establish a precise minimum below the limit.

For numerical examples we require a range supported by quantified readings. Where laboratories differ, another assay may distinguish readings within that range. Possible codes include pronounced clusters near an assay floor. These are precautions, not confirmed lab substitutions. A computed measure can have more than one flagged ingredient. The counts below can therefore overlap.

| Measurement | Sex | Input | Study | Recorded value | Records | Basis |
|---|---|---|---|---:|---:|---|
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | Men | C-reactive protein | III | 2.1 mg/L | 3,433 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=84) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | Men | C-reactive protein | A | 0.1 mg/L | 29 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB11.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | Men | C-reactive protein | B | 0.1 mg/L | 42 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L11_B.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | Men | C-reactive protein | C | 0.1 mg/L | 22 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L11_C.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | Men | C-reactive protein | D | 0.1 mg/L | 28 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/CRP_D.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | Men | C-reactive protein | CRELES 2005 (HSJD) | 2.98 mg/L | 52 | [Possible](https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Codebook_w1.pdf#page=271) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | Men | C-reactive protein | CRELES 2005 (HSJD) | 3.08 mg/L | 45 | [Possible](https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Codebook_w1.pdf#page=271) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/men) | Men | C-reactive protein | CRELES 2005 (HSJD) | 3.2 mg/L | 12 | [Possible](https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Codebook_w1.pdf#page=271) |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/139/men) | Men | Estradiol | H | 2.117 pg/mL | 5 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/TST_H.htm) |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/951/men) | Men | Fasting insulin | III | 1.76 µIU/mL | 8 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=95) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/126/men) | Men | Ferritin | A | 3 ng/mL | 4 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB06.htm) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/126/men) | Men | Ferritin | B | 3 ng/mL | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L06_B.htm) |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6603/men) | Men | Fasting insulin | III | 1.76 µIU/mL | 7 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=95) |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1099/men) | Men | Parathyroid hormone | D | 6.36 pg/mL | 1 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/PTH_D.htm) |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/847/men) | Men | Serum C-peptide | III | 0.021 nmol/L | 10 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=94) |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/847/men) | Men | Serum C-peptide | C | 0.021 nmol/L | 2 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L10AM_C.htm) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1239/men) | Men | Spot urine albumin concentration | III | 0.4 mg/L | 106 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1239/men) | Men | Spot urine albumin concentration | B | 0.2 mg/L | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L16_B.htm) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1239/men) | Men | Spot urine albumin concentration | C | 0.2 mg/L | 1 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L16_C.htm) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1239/men) | Men | Spot urine albumin concentration | D | 0.21 mg/L | 2 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/ALB_CR_D.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/men) | Men | Spot urine albumin concentration | III | 0.4 mg/L | 106 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/men) | Men | Spot urine albumin concentration | B | 0.2 mg/L | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L16_B.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/men) | Men | Spot urine albumin concentration | C | 0.2 mg/L | 1 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L16_C.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/men) | Men | Spot urine albumin concentration | D | 0.21 mg/L | 2 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/ALB_CR_D.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/men) | Men | Spot urine albumin concentration | F | 0.21 mg/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ALB_CR_F.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/men) | Men | urine creatinine | III | 7.9 mg/dL | 7 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/men) | Men | Thyroid-stimulating hormone | III | 0 mIU/L | 5 | [Possible](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=131) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/men) | Men | Thyroid-stimulating hormone | B | 0.04 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L40T4_B.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/men) | Men | Thyroid-stimulating hormone | F | 0.035 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/THYROD_F.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/men) | Men | Thyroid-stimulating hormone | G | 0.035 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/THYROD_G.htm) |
| [Total prostate-specific antigen (PSA)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/506/men) | Men | Prostate-specific antigen | B | 0.1 ng/mL | 8 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L11PSA_B.htm) |
| [Total serum IgE](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1208/men) | Men | Serum Total IgE antibody | D | 1.41 kU/L | 22 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AL_IGE_D.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/women) | Women | C-reactive protein | III | 2.1 mg/L | 3,181 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=84) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/women) | Women | C-reactive protein | A | 0.1 mg/L | 37 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB11.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/women) | Women | C-reactive protein | B | 0.1 mg/L | 32 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L11_B.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/women) | Women | C-reactive protein | C | 0.1 mg/L | 27 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L11_C.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/women) | Women | C-reactive protein | CRELES 2005 (HSJD) | 3.08 mg/L | 30 | [Possible](https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Codebook_w1.pdf#page=271) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1125/women) | Women | C-reactive protein | CRELES 2005 (HSJD) | 3.2 mg/L | 8 | [Possible](https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Codebook_w1.pdf#page=271) |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/139/women) | Women | Estradiol | H | 2.117 pg/mL | 203 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/TST_H.htm) |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/951/women) | Women | Fasting insulin | III | 1.76 µIU/mL | 2 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=95) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/126/women) | Women | Ferritin | III | 2 ng/mL | 6 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=78) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/126/women) | Women | Ferritin | A | 3 ng/mL | 66 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB06.htm) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/126/women) | Women | Ferritin | B | 3 ng/mL | 65 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L06_B.htm) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/126/women) | Women | Ferritin | C | 2 ng/mL | 2 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L06TFR_C.htm) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/126/women) | Women | Ferritin | D | 2 ng/mL | 3 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/FERTIN_D.htm) |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1275/women) | Women | First-morning urine albumin | F | 0.21 mg/L | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ALB_CR_F.htm) |
| [First-morning urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1276/women) | Women | First-morning urine albumin | F | 0.21 mg/L | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ALB_CR_F.htm) |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/125/women) | Women | Gamma-glutamyl transferase | A | 3 U/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB18.htm) |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/125/women) | Women | Gamma-glutamyl transferase | C | 3 U/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L40_C.htm) |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/125/women) | Women | Gamma-glutamyl transferase | D | 4 U/L | 1 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/BIOPRO_D.htm) |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/6603/women) | Women | Fasting insulin | III | 1.76 µIU/mL | 2 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=95) |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1099/women) | Women | Parathyroid hormone | C | 6 pg/mL | 5 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L11_C.htm) |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1099/women) | Women | Parathyroid hormone | D | 6.36 pg/mL | 4 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/PTH_D.htm) |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/847/women) | Women | Serum C-peptide | III | 0.021 nmol/L | 1 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=94) |
| [Serum follicle-stimulating hormone (FSH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/848/women) | Women | Serum FSH | III | 0.1 IU/L | 4 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=84) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1239/women) | Women | Spot urine albumin concentration | III | 0.4 mg/L | 104 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1239/women) | Women | Spot urine albumin concentration | B | 0.2 mg/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L16_B.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/women) | Women | Spot urine albumin concentration | III | 0.4 mg/L | 104 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/women) | Women | Spot urine albumin concentration | B | 0.2 mg/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L16_B.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/118/women) | Women | urine creatinine | III | 7.9 mg/dL | 35 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/women) | Women | Thyroid-stimulating hormone | III | 0 mIU/L | 33 | [Possible](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=131) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/women) | Women | Thyroid-stimulating hormone | A | 0.01 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB18T4.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/women) | Women | Thyroid-stimulating hormone | B | 0.04 mIU/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L40T4_B.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/women) | Women | Thyroid-stimulating hormone | F | 0.035 mIU/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/THYROD_F.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/136/women) | Women | Thyroid-stimulating hormone | G | 0.035 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/THYROD_G.htm) |
| [Total serum IgE](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.3#test/1208/women) | Women | Serum Total IgE antibody | D | 1.41 kU/L | 37 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AL_IGE_D.htm) |
