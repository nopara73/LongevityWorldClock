# How uncertainty changes the score

The survival curve estimates an average. To score a reading, we also account for how precisely we know that average. A low score can reflect a small estimated loss, a precise estimate or both.

Open a measurement to explore the two curves separately. The tables cover 304 sex-specific results, including 2 relative fat mass entries that share a fit with waist-to-height ratio. For the other 16, we had [no estimable duration](decisions.md). Passing the mortality test was never a condition for drawing a curve.

After accounting for uncertainty, we removed extra turns in 74 of the 304 scores at the reference ages below (largest adjustment above one billionth of a month). The score can decline and rise once. Either side can be flat or absent.

The minimum is the lowest score in the displayed range. An **edge** means the data stop there. Close scores need not represent distinguishable survival times. The units are months on a scoring scale, so scores for different follow-up durations cannot be compared directly.

[Calculation](methods.md#scoring-uncertain-estimates) · [Men](#men) · [Women](#women) · [Assay resolution](#assay-resolution) · [Step 12](../docs/screen.md)

## What happens at the low end?

These counts include all ages in each fitted sample. We took the first percentile of the quantified readings and counted everyone at or below it, including ties. Deaths are those recorded by the selected month. The counts describe the data at the boundary. They do not compare people of the same age.

| Measurement | Sex | Months | Quantified | Lowest 1% through | People | Deaths |
|---|---|---:|---:|---:|---:|---:|
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | Men | 154 | 7,054 | 0.2 mg/L | 173 | 10 |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/women) | Women | 285 | 2,206 | 3 mg/L | 193 | 49 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/106/men) | Men | 177 | 8,887 | 11.4 % | 99 | 3 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/106/women) | Women | 130 | 13,370 | 11.35 % | 137 | 2 |

## Five examples at age 40

These curves use the fitted range of deviations from the age average, bounded by quantified readings across the sample. The figures below the graph use a narrower, local range around the age shown in each row. The reference age matters because the same reading can be unusual at one age and typical at another.

![Scores for five biomarkers in men and women at age 40](figures/rms.png)

A minimum can fall between two attainable readings. An asterisk marks a test scored in whole numbers. Relative fat mass is shown on the waist-to-height ratio scale used for fitting.

### Why the lowest score can move

At an RDW of 11.2%, the survival curve for men aged 40 predicts **183.0 months lived out of 177**. That is impossible. The regression can overshoot because it has no upper bound on time lived.

For scoring, we keep only plausible losses, from zero to the length of follow-up. The standard error shows how uncertain the fitted mean is. A larger error can leave more room for loss even at a favorable reading.

| Reading | Follow-up, months | Fitted months lived | Standard error, months | Bounded score |
|---|---:|---:|---:|---:|
| RDW 11.20% | 177 | 183.00 | 1.41 | 0.420 |
| RDW 11.64% | 177 | 179.75 | 0.85 | 0.314 |
| RDW 12.00% | 177 | 177.21 | 0.63 | 0.553 |
| CRP 0.20 mg/L | 154 | 155.87 | 0.48 | 0.154 |
| CRP 0.30 mg/L | 154 | 155.61 | 0.46 | 0.163 |

The lowest RDW score occurs near **11.64%**. The CRP score reaches its minimum at **0.2 mg/L**, the lowest quantified reading. Neither comparison establishes that the minimum is healthier than nearby readings.

## Men

| Measurement | Age | Range shown | Unit | Minimum at | Score |
|---|---:|---|---|---|---:|
| [A Body Shape Index (ABSI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6638/men) | 60 | 0.073882 to 0.093702 | m^(11/6)·kg^(−2/3) | 0.073882 (lower edge) | 1.8602 |
| [Absolute basophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/967/men) | 60 | 0 to 0.2112 | 10³/µL | 0.068056 | 16.326 |
| [Absolute eosinophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/971/men) | 60 | 0 to 1.1133 | 10³/µL | 0.96109 | 0.0014325 |
| [Absolute lymphocyte count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/972/men) | 60 | 0.72136 to 4.6213 | 10³/µL | 4.6213 (upper edge) | 1.4237 |
| [Absolute monocyte count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/973/men) | 60 | 0.06179 to 1.2929 | 10³/µL | 0.51983 | 14.416 |
| [Absolute neutrophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/974/men) | 60 | 1.2366 to 10.429 | 10³/µL | 3.0929 | 8.9999 |
| [Activated partial thromboplastin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/975/men) | 61 | 23.504 to 66.066 | sec | 30.295 | 0.0323 |
| [Alanine aminotransferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/119/men) | 60 | 5 to 117.12 | U/L | 34.541 | 26.382 |
| [Albumin-adjusted serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7235/men) | 60 | 8.1157 to 10.344 | mg/dL | 8.3561 | 27.922 |
| [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/121/men) | 60 | 34.821 to 190.96 | U/L | 34.821 (lower edge) | 3.1728 |
| [Animals named in one minute](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/866/men)\* | 60 | 4 to 34.082 | correct words | 22.987 | 0.83701 |
| [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/98/men) | 60 | 56.221 to 185.18 | mg/dL | 155.55 | 4.4309 |
| [Aspartate aminotransferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/120/men) | 60 | 10 to 126.2 | U/L | 26.801 | 68.142 |
| [AST-to-ALT ratio (De Ritis ratio)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7075/men) | 60 | 0.46777 to 3.4155 | ratio | 0.46777 (lower edge) | 10.47 |
| [AST-to-platelet ratio index (APRI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6610/men) | 60 | 0.089432 to 1.8021 | index | 0.32526 | 9.1152 |
| [Blood creatine kinase activity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/792/men) | 60 | 34 to 744.75 | IU/L | 532.83 | 0.039399 |
| [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/110/men) | 60 | 5.4708 to 39.538 | mg/dL | 13.821 | 19.171 |
| [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7088/men) | 60 | 17.317 to 40.336 | % | 26.368 | 66.654 |
| [Body mass index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/27/men) | 60 | 17.637 to 44.029 | kg/m² | 29.564 | 21.377 |
| [Body weight](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/19/men) | 60 | 48.992 to 136.42 | kg | 92.769 | 22.543 |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | 60 | 0.2 to 54.983 | mg/L | 0.2 (lower edge) | 6.9413 |
| [Calculated free testosterone (Vermeulen)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6888/men) | 60 | 63.117 to 530.29 | pmol/L | 530.29 (upper edge) | 0.77266 |
| [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/93/men) | 60 | 47.305 to 238.38 | mg/dL | 236.51 | 2.5303 |
| [Calculated LDL cholesterol (Martin–Hopkins)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1229/men) | 60 | 53.799 to 236.97 | mg/dL | 229.16 | 2.2558 |
| [Calculated LDL cholesterol (Sampson, NIH equation 2)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1230/men) | 60 | 54.159 to 240.96 | mg/dL | 229.93 | 5.1737 |
| [CERAD delayed word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/867/men)\* | 60 | 0.54037 to 10 | words | 10 (upper edge) | 0.38712 |
| [CERAD immediate word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/868/men)\* | 60 | 3.92 to 27 | words | 26.941 | 0.66263 |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7074/men) | 60 | 38.146 to 126.27 | kgf | 97.612 | 0.55416 |
| [Conicity index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6639/men) | 60 | 1.1525 to 1.5413 | index | 1.356 | 18.817 |
| [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7483/men)\* | 60 | 0 to 4.121 | points | 0 (lower edge) | 2.9017 |
| [Diastolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/8/men) | 60 | 50.115 to 114.67 | mmHg | 79.13 | 31.18 |
| [Directly measured LDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1224/men) | 60 | 64.785 to 189.07 | mg/dL | 142.05 | 0.68139 |
| [ECG PR interval (PQ interval)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/682/men) | 60 | 110.21 to 253.62 | ms | 169.63 | 68.92 |
| [Eosinophil percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/994/men) | 60 | 0 to 14.937 | percent | 6.8268 | 0.73666 |
| [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/135/men) | 60 | 1 to 48.621 | mm/h | 1 (lower edge) | 28.068 |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/139/men) | 60 | 7.5252 to 61.177 | pg/mL | 23.111 | 0.065344 |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/951/men) | 60 | 3.2487 to 46.2 | µIU/mL | 3.2487 (lower edge) | 67.343 |
| [Fasting plasma glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/85/men) | 60 | 78.204 to 317.47 | mg/dL | 103.44 | 9.0055 |
| [Fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/97/men) | 60 | 35.41 to 828.08 | mg/dL | 828.08 (upper edge) | 0.0043783 |
| [Fat-free mass index from relative fat mass (RFM)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/36/men) | 60 | 14.578 to 27.437 | kg/m² | 19.399 | 12.722 |
| [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7077/men) | 60 | 7.8625 to 99.707 | points | 63.15 | 12.079 |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/126/men) | 60 | 15.971 to 1063.4 | ng/mL | 243.56 | 28.304 |
| [FEV₁/FVC ratio at baseline](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/83/men) | 60 | 0.3837 to 0.89413 | ratio | 0.80359 | 62.014 |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1275/men) | 60 | 0.803 to 447.88 | mg/L | 0.803 (lower edge) | 5.4514 |
| [First-morning urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1276/men) | 60 | 0.95127 to 492.91 | mg/g | 0.95127 (lower edge) | 5.4402 |
| [Forced expiratory volume in one second (FEV₁, best baseline value)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/81/men) | 60 | 1.0495 to 4.5616 | L | 4.4434 | 39.464 |
| [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/82/men) | 60 | 2.0111 to 6.1151 | L | 6.1151 (upper edge) | 47.417 |
| [Free thyroxine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/137/men) | 60 | 0.5 to 1.2108 | ng/dL | 0.5 (lower edge) | 4.9562 |
| [Free triiodothyronine (T3)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1113/men) | 60 | 2.4 to 4.0861 | pg/mL | 3.0342 | 1.0099 |
| [Frontal QRS axis on ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/692/men) | 60 | −123.42 to 140.11 | degrees | 37.816 | 29.042 |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/125/men) | 60 | 9.9 to 349.81 | U/L | 9.9 (lower edge) | 4.9765 |
| [Geriatric Nutritional Risk Index (Lorentz reference weight)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7482/men) | 60 | 88.426 to 119.13 | points | 119.13 (upper edge) | 15.004 |
| [Geriatric Nutritional Risk Index with BMI 22 as reference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7569/men) | 60 | 88.609 to 119.13 | points | 119.13 (upper edge) | 15.104 |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/94/men) | 60 | 21.608 to 100.42 | mg/dL | 45.968 | 14.547 |
| [Heart rate variability (high-frequency power)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6465/men) | 60 | 4.1763 to 374.16 | ms² | 369.93 | 0.22522 |
| [Heart rate variability (low-frequency power)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6466/men) | 60 | 7.0033 to 1950.3 | ms² | 717.53 | 1.7438 |
| [Heart rate–corrected QT interval (Bazett)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/545/men) | 60 | 374.76 to 499.08 | ms | 374.76 (lower edge) | 21.069 |
| [Hematocrit](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/101/men) | 60 | 34.041 to 53.657 | % | 44.73 | 10.827 |
| [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/100/men) | 60 | 11.255 to 18.3 | g/dL | 15.817 | 10.882 |
| [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/87/men) | 60 | 4.3836 to 12.066 | % | 5.3551 | 12.665 |
| [Hip circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/21/men) | 60 | 80.836 to 133.82 | cm | 101.35 | 63.941 |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6603/men) | 60 | 0.85454 to 22.333 | index | 0.85454 (lower edge) | 66.278 |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1099/men) | 60 | 12.69 to 169.8 | pg/mL | 12.69 (lower edge) | 0.98319 |
| [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7234/men) | 62 | 0.9 to 2.3709 | ratio | 0.95386 | 0.039827 |
| [Lipid accumulation product (LAP)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7079/men) | 60 | 8.3754 to 340.58 | cm·mmol/L | 74.1 | 13.985 |
| [Lymphocyte percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1022/men) | 60 | 10.538 to 56.346 | percent | 35.579 | 5.5868 |
| [Maximum calf circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/30/men) | 60 | 29.314 to 49.515 | cm | 41.12 | 11.582 |
| [Maximum handgrip strength](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/53/men) | 60 | 17.764 to 64.238 | kgf | 50.521 | 0.60837 |
| [Mean corpuscular hemoglobin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/104/men) | 60 | 23.282 to 37.125 | pg | 31.076 | 22.835 |
| [Mean corpuscular hemoglobin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/105/men) | 60 | 30.9 to 37.134 | g/dL | 34.864 | 22.581 |
| [Mean corpuscular volume](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/103/men) | 60 | 72.892 to 108.68 | fL | 90.351 | 22.346 |
| [Metabolic score for insulin resistance (METS-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7082/men) | 60 | 24.487 to 72.318 | index | 45.06 | 13.453 |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6628/men) | 60 | 21.05 to 35.89 | cm | 32.299 | 15.285 |
| [Mid-thigh circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/29/men) | 60 | 38.374 to 69.36 | cm | 54.029 | 12.698 |
| [Mid-upper arm circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/28/men) | 60 | 23.46 to 44.469 | cm | 35.023 | 16.033 |
| [Mini-Mental State Examination score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/884/men)\* | 68 | 15.361 to 29.324 | points | 15.361 (lower edge) | 0.18024 |
| [Monocyte percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1040/men) | 60 | 1 to 15.43 | percent | 8.0006 | 13.068 |
| [Non-HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/96/men) | 60 | 74.407 to 300 | mg/dL | 162.18 | 19.211 |
| [Occiput-to-wall distance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7205/men) | 60 | 0 to 8.4735 | cm | 0 (lower edge) | 6.3368 |
| [Onodera prognostic nutritional index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7152/men) | 60 | 39.824 to 68.673 | points | 56.362 | 5.1415 |
| [Oral temperature](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/10/men) | 60 | 35.776 to 37.442 | °C | 36.59 | 2.8927 |
| [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/84/men) | 60 | 140.34 to 762.31 | L/min | 762.31 (upper edge) | 3.1761 |
| [Platelet count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/107/men) | 60 | 107.04 to 483.26 | 1000 cells/uL | 265.2 | 25.087 |
| [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1064/men) | 62 | 9.73 to 25.393 | sec | 10.206 | 0.10516 |
| [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/690/men) | 60 | 74.687 to 170 | ms | 86.384 | 1.0532 |
| [Random blood glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/958/men) | 60 | 68.012 to 334.86 | mg/dL | 101.76 | 8.5074 |
| [Red blood cell count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/102/men) | 60 | 3.5829 to 6.1215 | million cells/uL | 5.089 | 10.399 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/106/men) | 60 | 11.511 to 17.595 | % | 11.511 (lower edge) | 9.5319 |
| [Relative fat mass from waist and height (RFM)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6636/men) | 60 | 0.43368 to 0.81922 | ratio | 0.59088 | 17.273 |
| [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7414/men) | 60 | 22.702 to 104.45 | mmHg | 46.362 | 15.535 |
| [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/9/men) | 60 | 47.821 to 116.96 | beats/min | 47.821 (lower edge) | 7.0105 |
| [Resting heart rate variability over five minutes (pNN50)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6463/men) | 60 | 0 to 37.968 | % of successive pairs | 37.243 | 0.25113 |
| [Resting heart rate variability over five minutes (RMSSD)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6462/men) | 60 | 4.5258 to 65.842 | ms | 46.835 | 0.25657 |
| [Resting heart rate variability over five minutes (SDNN)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/13/men) | 60 | 9.1704 to 75.916 | ms | 66.808 | 0.18318 |
| [Resting LF/HF heart-rate variability ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7113/men) | 60 | 0.22501 to 11.669 | ratio | 10.738 | 0.01394 |
| [Right-eye intraocular pressure](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/154/men) | 60 | 7.9986 to 28.851 | mmHg | 28.851 (upper edge) | 0.082504 |
| [Serum albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/123/men) | 60 | 3.2952 to 5.2 | g/dL | 4.5125 | 6.3973 |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/847/men) | 60 | 0.14306 to 2.5942 | nmol/L | 0.90416 | 17.134 |
| [Serum chloride](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/113/men) | 60 | 93.913 to 111.24 | mmol/L | 103.76 | 13.055 |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/109/men) | 60 | 0.6 to 2.4572 | mg/dL | 1.0072 | 5.172 |
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/132/men) | 60 | 1.9528 to 117.5 | nmol/L | 61.048 | 8.8907 |
| [Serum iron](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/127/men) | 60 | 25.434 to 225.82 | µg/dL | 127.92 | 11.486 |
| [Serum lactate dehydrogenase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/965/men) | 60 | 78.535 to 286.22 | U/L | 78.535 (lower edge) | 4.4733 |
| [Serum magnesium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/133/men) | 60 | 1.5372 to 2.4145 | mg/dL | 2.4145 (upper edge) | 51.051 |
| [Serum phosphorus](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/850/men) | 60 | 2.1 to 5.015 | mg/dL | 3.4018 | 23.275 |
| [Serum potassium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/112/men) | 60 | 3.2064 to 5.212 | mmol/L | 3.9986 | 1.0258 |
| [Serum sodium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/111/men) | 60 | 131.99 to 147.65 | mmol/L | 139.89 | 9.5185 |
| [Serum total CO₂ (bicarbonate estimate)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/114/men) | 60 | 19 to 37.7 | mmol/L | 23.861 | 3.0675 |
| [Serum triglycerides without a fasting requirement](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1235/men) | 60 | 34.25 to 803 | mg/dL | 803 (upper edge) | 0.001637 |
| [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/864/men) | 60 | 3.1 to 10.342 | mg/dL | 5.9873 | 29.957 |
| [Sex hormone-binding globulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1104/men) | 60 | 13.9 to 150.01 | nmol/L | 17.156 | 0.82338 |
| [Simple reaction time variability](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7479/men) | 60 | 19.948 to 132.76 | ms | 19.948 (lower edge) | 66.741 |
| [Simple visual reaction time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/165/men) | 60 | 174.7 to 487.61 | ms | 174.7 (lower edge) | 66.427 |
| [Six-minute walk distance (6MWD)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6472/men) | 66 | 214.61 to 770.27 | m | 753.18 | 2.4367 |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1239/men) | 60 | 0.4 to 2097.1 | mg/L | 0.4 (lower edge) | 6.9327 |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/men) | 60 | 0.61272 to 1838.2 | mg/g | 0.61272 (lower edge) | 4.011 |
| [Suprailiac skinfold](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/447/men) | 60 | 4.139 to 42 | mm | 31.313 | 29.087 |
| [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7/men) | 60 | 94.545 to 198.5 | mmHg | 119.76 | 14.911 |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/men) | 60 | 0.04 to 11.351 | mIU/L | 11.351 (upper edge) | 0.07656 |
| [Time for five rapid chair rises (5×STS)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/911/men) | 71 | 5.7336 to 21.564 | s | 5.7336 (lower edge) | 24.519 |
| [Timed urine creatinine clearance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6705/men) | 60 | 12.915 to 463.41 | mL/min | 463.41 (upper edge) | 1.951 |
| [Total 25-hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/130/men) | 60 | 18.288 to 134.32 | nmol/L | 62.394 | 8.1814 |
| [Total bilirubin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/122/men) | 60 | 0.2 to 1.7 | mg/dL | 0.81699 | 27.117 |
| [Total blood homocysteine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/960/men) | 60 | 5.103 to 34.038 | µmol/L | 5.103 (lower edge) | 9.3648 |
| [Total cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/95/men) | 60 | 121.21 to 354.2 | mg/dL | 201.38 | 11.034 |
| [Total iron-binding capacity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/128/men) | 60 | 220.67 to 508.69 | µg/dL | 357.23 | 25.25 |
| [Total prostate-specific antigen (PSA)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/506/men) | 60 | 0.11 to 13.537 | ng/mL | 0.11 (lower edge) | 0.10452 |
| [Total serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/115/men) | 60 | 8.3284 to 10.601 | mg/dL | 9.2582 | 5.8832 |
| [Total serum IgE](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1208/men) | 60 | 5.2453 to 2564.8 | kU/L | 2564.8 (upper edge) | 2.5983 |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/124/men) | 60 | 5.9997 to 8.6526 | g/dL | 7.159 | 6.9147 |
| [Total testosterone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/138/men) | 60 | 43.16 to 1103.2 | ng/dL | 742.92 | 0.82067 |
| [Total-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1226/men) | 60 | 2.0706 to 10.83 | Ratio | 4.5443 | 20.08 |
| [Transferrin saturation](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/129/men) | 60 | 7.176 to 72.672 | % | 33.256 | 17.762 |
| [Triceps skinfold thickness](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/474/men) | 60 | 3.4112 to 37 | mm | 14.821 | 10.983 |
| [Triglyceride-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7080/men) | 60 | 0.70677 to 24.655 | ratio | 0.70677 (lower edge) | 69.664 |
| [Triglyceride–glucose index (TyG)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6626/men) | 60 | 7.6211 to 11.265 | index | 8.5918 | 14.547 |
| [Triglyceride–glucose index × BMI (TyG-BMI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7083/men) | 60 | 149.56 to 411.43 | index | 251.38 | 13.921 |
| [Triglyceride–glucose index × waist circumference (TyG-WC)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7084/men) | 60 | 616.76 to 1378.2 | index | 897.03 | 12.871 |
| [Triglyceride–glucose index × waist-to-height ratio (TyG-WHtR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7085/men) | 60 | 3.5161 to 7.8497 | index | 5.1201 | 12.348 |
| [Two-hour plasma glucose after a 75 g glucose load](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/966/men) | 60 | 45 to 482.93 | mg/dL | 45 (lower edge) | 12.968 |
| [Uncorrected QT interval on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/691/men) | 60 | 329.71 to 492.49 | ms | 421.11 | 37.8 |
| [Urine specific gravity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/142/men) | 60 | 1.004 to 1.0353 | ratio | 1.0353 (upper edge) | 6.2531 |
| [Visceral adiposity index (VAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6640/men) | 60 | 0.45885 to 13.674 | index | 0.45885 (lower edge) | 68.895 |
| [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/131/men) | 60 | 150.58 to 2068.5 | pg/mL | 150.58 (lower edge) | 16.32 |
| [VLDL cholesterol estimated from fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/2719/men) | 60 | 8.8367 to 76.86 | mg/dL | 36.931 | 10.605 |
| [Waist circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/20/men) | 60 | 74.139 to 142 | cm | 105.9 | 17.273 |
| [Waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/31/men) | 60 | 0.43368 to 0.81922 | ratio | 0.59088 | 17.273 |
| [Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/32/men) | 60 | 0.8502 to 1.1748 | ratio | 1.0136 | 67.843 |
| [Waist-to-thigh circumference ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7048/men) | 60 | 1.6254 to 2.4471 | ratio | 1.9472 | 19.273 |
| [Weight-adjusted waist index (WWI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7052/men) | 60 | 9.4397 to 12.844 | cm/√kg | 11.052 | 9.0712 |
| [White blood cell count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/108/men) | 60 | 3.342 to 14.555 | 1000 cells/uL | 5.8716 | 16.577 |

## Women

| Measurement | Age | Range shown | Unit | Minimum at | Score |
|---|---:|---|---|---|---:|
| [A Body Shape Index (ABSI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6638/women) | 60 | 0.068843 to 0.095182 | m^(11/6)·kg^(−2/3) | 0.068843 (lower edge) | 3.5691 |
| [Absolute basophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/967/women) | 60 | 0 to 0.1048 | 10³/µL | 0 (lower edge) | 19.038 |
| [Absolute eosinophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/971/women) | 60 | 0 to 0.96093 | 10³/µL | 0.15812 | 7.5642 |
| [Absolute lymphocyte count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/972/women) | 60 | 0.872 to 4.8964 | 10³/µL | 4.8964 (upper edge) | 0.82274 |
| [Absolute monocyte count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/973/women) | 60 | 0.13765 to 1.1766 | 10³/µL | 0.13765 (lower edge) | 11.006 |
| [Absolute neutrophil count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/974/women) | 60 | 1.2 to 10.21 | 10³/µL | 3.0161 | 2.6996 |
| [Activated partial thromboplastin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/975/women) | 58 | 22.099 to 117.14 | sec | 55.32 | 0.59334 |
| [Alanine aminotransferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/119/women) | 60 | 5.6514 to 85.45 | U/L | 25.469 | 4.2686 |
| [Albumin-adjusted serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7235/women) | 60 | 8.2641 to 10.634 | mg/dL | 8.7363 | 26.412 |
| [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/121/women) | 60 | 39.063 to 210.78 | U/L | 39.063 (lower edge) | 8.5475 |
| [Animals named in one minute](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/866/women)\* | 60 | 6.905 to 35 | correct words | 32.973 | 0.29427 |
| [Apolipoprotein B](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/98/women) | 60 | 49.085 to 201.97 | mg/dL | 49.085 (lower edge) | 0.66749 |
| [Aspartate aminotransferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/120/women) | 60 | 11.355 to 83.45 | U/L | 25.748 | 5.1142 |
| [AST-to-ALT ratio (De Ritis ratio)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7075/women) | 60 | 0.58045 to 3.3967 | ratio | 0.58045 (lower edge) | 4.8045 |
| [AST-to-platelet ratio index (APRI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6610/women) | 60 | 0.078531 to 1.1318 | index | 0.21842 | 4.8501 |
| [Blood creatine kinase activity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/792/women) | 60 | 28.591 to 473.36 | IU/L | 382.65 | 0.17227 |
| [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/110/women) | 60 | 5.3051 to 32.86 | mg/dL | 14.737 | 7.9591 |
| [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7088/women) | 60 | 21.916 to 57.693 | % | 35.245 | 12.004 |
| [Body mass index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/27/women) | 60 | 17.274 to 49.977 | kg/m² | 24.517 | 10.356 |
| [Body weight](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/19/women) | 60 | 42.379 to 132.47 | kg | 62.461 | 10.451 |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/women) | 60 | 3 to 53.259 | mg/L | 3 (lower edge) | 51.188 |
| [Calculated free testosterone (Vermeulen)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6888/women) | 60 | 1.012 to 37.581 | pmol/L | 37.581 (upper edge) | 0.023919 |
| [Calculated LDL cholesterol (Friedewald)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/93/women) | 60 | 55.532 to 272.34 | mg/dL | 231.95 | 5.7144 |
| [Calculated LDL cholesterol (Martin–Hopkins)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1229/women) | 60 | 55.58 to 262.32 | mg/dL | 249.7 | 0.0058988 |
| [Calculated LDL cholesterol (Sampson, NIH equation 2)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1230/women) | 60 | 58.136 to 273.43 | mg/dL | 234.85 | 5.5662 |
| [CERAD delayed word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/867/women)\* | 60 | 0.039063 to 10 | words | 5.1849 | 0.23852 |
| [CERAD immediate word recall](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/868/women)\* | 60 | 5.6134 to 29 | words | 25.697 | 0.25781 |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7074/women) | 60 | 27.536 to 80.94 | kgf | 63.19 | 0.13609 |
| [Conicity index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6639/women) | 60 | 1.0955 to 1.5636 | index | 1.0955 (lower edge) | 1.5518 |
| [Controlling Nutritional Status (CONUT) score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7483/women)\* | 60 | 0 to 4 | points | 0 (lower edge) | 3.0613 |
| [Diastolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/8/women) | 60 | 47.408 to 116 | mmHg | 80.047 | 5.5956 |
| [Directly measured LDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1224/women) | 60 | 72.08 to 189.92 | mg/dL | 108.41 | 0.015043 |
| [ECG PR interval (PQ interval)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/682/women) | 60 | 107.16 to 242.98 | ms | 157.1 | 19.46 |
| [Eosinophil percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/994/women) | 60 | 0 to 10.89 | percent | 2.4773 | 7.5118 |
| [Erythrocyte sedimentation rate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/135/women) | 60 | 1.93 to 54.07 | mm/h | 10.862 | 24.198 |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/139/women) | 60 | 3.06 to 105.98 | pg/mL | 33.036 | 0.025698 |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/951/women) | 60 | 3.7915 to 47.581 | µIU/mL | 3.7915 (lower edge) | 48.918 |
| [Fasting plasma glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/85/women) | 60 | 75.578 to 288.09 | mg/dL | 75.578 (lower edge) | 45.893 |
| [Fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/97/women) | 60 | 46.028 to 459.6 | mg/dL | 46.028 (lower edge) | 45.715 |
| [Fat-free mass index from relative fat mass (RFM)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/36/women) | 60 | 11.877 to 24.327 | kg/m² | 16.876 | 10.936 |
| [Fatty Liver Index (FLI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7077/women) | 60 | 4.5877 to 99.717 | points | 35.042 | 47.139 |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/126/women) | 60 | 5.07 to 584.39 | ng/mL | 5.07 (lower edge) | 7.9564 |
| [FEV₁/FVC ratio at baseline](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/83/women) | 60 | 0.4659 to 0.96306 | ratio | 0.8276 | 48.542 |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1275/women) | 60 | 0.45083 to 420.24 | mg/L | 420.24 (upper edge) | 0.0972 |
| [First-morning urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1276/women) | 60 | 1.0015 to 468.46 | mg/g | 468.46 (upper edge) | 0.07958 |
| [Forced expiratory volume in one second (FEV₁, best baseline value)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/81/women) | 60 | 0.96611 to 3.3072 | L | 2.9148 | 3.4066 |
| [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/82/women) | 60 | 1.4387 to 4.2456 | L | 4.2456 (upper edge) | 2.6644 |
| [Free thyroxine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/137/women) | 60 | 0.42681 to 1.3873 | ng/dL | 1.1604 | 0.00064706 |
| [Free triiodothyronine (T3)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1113/women) | 60 | 2.1108 to 4.5434 | pg/mL | 4.3165 | 0.028249 |
| [Frontal QRS axis on ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/692/women) | 60 | −64.887 to 111.39 | degrees | 43.771 | 12.128 |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/125/women) | 60 | 7.6672 to 247.71 | U/L | 7.6672 (lower edge) | 5.8369 |
| [Geriatric Nutritional Risk Index (Lorentz reference weight)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7482/women) | 60 | 87.859 to 119.13 | points | 111.36 | 7.2161 |
| [Geriatric Nutritional Risk Index with BMI 22 as reference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7569/women) | 60 | 87.859 to 119.13 | points | 111.19 | 7.2018 |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/94/women) | 60 | 25.504 to 111.79 | mg/dL | 64.98 | 10.646 |
| [Heart rate variability (high-frequency power)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6465/women) | 63 | 1.1723 to 389.03 | ms² | 126.55 | 4.2989 |
| [Heart rate variability (low-frequency power)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6466/women) | 63 | 2.0539 to 840.32 | ms² | 223.27 | 1.2411 |
| [Heart rate–corrected QT interval (Bazett)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/545/women) | 60 | 390.99 to 496.59 | ms | 390.99 (lower edge) | 32.013 |
| [Hematocrit](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/101/women) | 60 | 30.945 to 49.663 | % | 40.11 | 5.3675 |
| [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/100/women) | 60 | 10.3 to 16.871 | g/dL | 13.956 | 5.1732 |
| [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/87/women) | 60 | 4.4627 to 12.596 | % | 4.6851 | 45.993 |
| [Hip circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/21/women) | 60 | 81.019 to 148.06 | cm | 106.33 | 12.088 |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6603/women) | 60 | 0.80942 to 22.664 | index | 0.80942 (lower edge) | 47.469 |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1099/women) | 60 | 16.32 to 159.79 | pg/mL | 16.755 | 7.1451 |
| [International normalized ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7234/women) | 58 | 0.8095 to 6.8611 | ratio | 1.2439 | 0.0043605 |
| [Lipid accumulation product (LAP)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7079/women) | 60 | 10.128 to 247.84 | cm·mmol/L | 10.128 (lower edge) | 47.716 |
| [Lymphocyte percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1022/women) | 60 | 12.973 to 59.563 | percent | 34.577 | 5.4439 |
| [Maximum calf circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/30/women) | 60 | 28.313 to 52.281 | cm | 47.982 | 6.2803 |
| [Maximum handgrip strength](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/53/women) | 60 | 10.74 to 40.424 | kgf | 40.424 (upper edge) | 0.034496 |
| [Mean corpuscular hemoglobin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/104/women) | 60 | 22.148 to 36.23 | pg | 28.932 | 26.025 |
| [Mean corpuscular hemoglobin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/105/women) | 60 | 30.344 to 36.748 | g/dL | 34.816 | 12.074 |
| [Mean corpuscular volume](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/103/women) | 60 | 70.209 to 105.59 | fL | 88.443 | 3.1313 |
| [Metabolic score for insulin resistance (METS-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7082/women) | 60 | 23.314 to 81.721 | index | 41.66 | 3.8596 |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6628/women) | 60 | 17.369 to 34.906 | cm | 23.38 | 28.799 |
| [Mid-thigh circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/29/women) | 60 | 37.296 to 75.614 | cm | 51.407 | 8.3101 |
| [Mid-upper arm circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/28/women) | 60 | 22.193 to 49.282 | cm | 33.19 | 8.4152 |
| [Mini-Mental State Examination score](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/884/women)\* | 69 | 18.733 to 30 | points | 30 (upper edge) | 3.6253 |
| [Monocyte percentage](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1040/women) | 60 | 1.3107 to 14.502 | percent | 7.7967 | 2.8295 |
| [Non-HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/96/women) | 60 | 77.972 to 318.36 | mg/dL | 194.65 | 2.5492 |
| [Occiput-to-wall distance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7205/women) | 60 | 0 to 6.5153 | cm | 0 (lower edge) | 3.0818 |
| [Onodera prognostic nutritional index](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7152/women) | 60 | 39 to 69.445 | points | 53.323 | 5.2473 |
| [Oral temperature](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/10/women) | 60 | 35.872 to 37.444 | °C | 35.872 (lower edge) | 0.1718 |
| [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/84/women) | 60 | 118.66 to 545.98 | L/min | 545.98 (upper edge) | 1.2215 |
| [Platelet count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/107/women) | 60 | 118.25 to 520.13 | 1000 cells/uL | 246.32 | 3.1851 |
| [Prothrombin time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1064/women) | 58 | 9.057 to 77.738 | sec | 13.497 | 0.0038758 |
| [QRS duration on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/690/women) | 60 | 71 to 150.66 | ms | 91.589 | 10.092 |
| [Random blood glucose](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/958/women) | 60 | 75 to 355.52 | mg/dL | 75 (lower edge) | 42.097 |
| [Red blood cell count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/102/women) | 60 | 3.4213 to 5.6507 | million cells/uL | 4.4304 | 5.4444 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/106/women) | 60 | 11.4 to 18.59 | % | 11.4 (lower edge) | 3.5284 |
| [Relative fat mass from waist and height (RFM)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6636/women) | 60 | 0.43066 to 0.85959 | ratio | 0.57047 | 10.991 |
| [Resting brachial pulse pressure](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7414/women) | 60 | 24.715 to 110.78 | mmHg | 44.922 | 8.1378 |
| [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/9/women) | 60 | 50.592 to 116 | beats/min | 50.592 (lower edge) | 7.0543 |
| [Resting heart rate variability over five minutes (pNN50)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6463/women) | 60 | 0 to 59.629 | % of successive pairs | 0 (lower edge) | 0.23258 |
| [Resting heart rate variability over five minutes (RMSSD)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6462/women) | 60 | 3.0049 to 84.915 | ms | 7.4959 | 0.0019943 |
| [Resting heart rate variability over five minutes (SDNN)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/13/women) | 60 | 9.0602 to 58.661 | ms | 58.661 (upper edge) | 2.2044 |
| [Resting LF/HF heart-rate variability ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7113/women) | 63 | 0.58734 to 11.678 | ratio | 6.0307 | 0.47701 |
| [Right-eye intraocular pressure](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/154/women) | 60 | 9.0017 to 24.99 | mmHg | 13.712 | 0.008232 |
| [Serum albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/123/women) | 60 | 3.1 to 5.2 | g/dL | 5.2 (upper edge) | 7.7917 |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/847/women) | 60 | 0.17778 to 2.4818 | nmol/L | 0.17778 (lower edge) | 9.2054 |
| [Serum chloride](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/113/women) | 60 | 94.076 to 111.36 | mmol/L | 104.77 | 5.1365 |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/109/women) | 60 | 0.44478 to 1.7986 | mg/dL | 0.70326 | 2.4213 |
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/132/women) | 60 | 2.2316 to 122.11 | nmol/L | 83.552 | 7.5638 |
| [Serum follicle-stimulating hormone (FSH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/848/women) | 60 | 11.865 to 133.06 | IU/L | 11.865 (lower edge) | 45.664 |
| [Serum iron](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/127/women) | 60 | 24 to 206.15 | µg/dL | 106.85 | 5.2225 |
| [Serum lactate dehydrogenase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/965/women) | 60 | 86.92 to 273.16 | U/L | 86.92 (lower edge) | 6.5662 |
| [Serum luteinizing hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1098/women) | 60 | 1.613 to 84.366 | mIU/mL | 84.366 (upper edge) | 0.31721 |
| [Serum magnesium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/133/women) | 60 | 1.5516 to 2.5469 | mg/dL | 2.2204 | 25.075 |
| [Serum phosphorus](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/850/women) | 60 | 2.3322 to 5.2588 | mg/dL | 3.6069 | 6.0665 |
| [Serum potassium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/112/women) | 60 | 3.0623 to 4.9829 | mmol/L | 3.9251 | 5.5343 |
| [Serum sodium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/111/women) | 60 | 134.15 to 148.75 | mmol/L | 142.37 | 50.695 |
| [Serum total CO₂ (bicarbonate estimate)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/114/women) | 60 | 20.241 to 39.185 | mmol/L | 34.872 | 50.419 |
| [Serum triglycerides without a fasting requirement](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1235/women) | 60 | 52.359 to 701.14 | mg/dL | 52.359 (lower edge) | 44.235 |
| [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/864/women) | 60 | 2.3187 to 9.5776 | mg/dL | 2.3187 (lower edge) | 22.905 |
| [Sex hormone-binding globulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1104/women) | 60 | 14.427 to 220.13 | nmol/L | 220.13 (upper edge) | 0.0088973 |
| [Simple reaction time variability](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7479/women) | 60 | 20.345 to 138.89 | ms | 20.345 (lower edge) | 48.909 |
| [Simple visual reaction time](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/165/women) | 60 | 192.22 to 555.9 | ms | 192.22 (lower edge) | 20.713 |
| [Six-minute walk distance (6MWD)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6472/women) | 66 | 179.75 to 382.21 | m | 179.75 (lower edge) | 0.69776 |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1239/women) | 60 | 0.4 to 1087.3 | mg/L | 0.4 (lower edge) | 11.44 |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/women) | 60 | 0.45442 to 1356.5 | mg/g | 0.45442 (lower edge) | 11.425 |
| [Suprailiac skinfold](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/447/women) | 60 | 4.685 to 42.966 | mm | 32.51 | 4.1825 |
| [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7/women) | 60 | 96.964 to 205.47 | mmHg | 134.74 | 13.666 |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/women) | 60 | 0.0111 to 21.205 | mIU/L | 0.0111 (lower edge) | 0.46989 |
| [Time for five rapid chair rises (5×STS)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/911/women) | 60 | 5.2581 to 25.072 | s | 5.2581 (lower edge) | 1.4449 |
| [Timed urine creatinine clearance](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6705/women) | 60 | 10.684 to 229.86 | mL/min | 104.53 | 1.5026 |
| [Total 25-hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/130/women) | 60 | 15.502 to 139.29 | nmol/L | 95.415 | 7.5594 |
| [Total bilirubin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/122/women) | 60 | 0.2 to 1.6067 | mg/dL | 0.7465 | 12.979 |
| [Total blood homocysteine](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/960/women) | 60 | 4.3804 to 24.453 | µmol/L | 4.3804 (lower edge) | 4.1086 |
| [Total cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/95/women) | 60 | 128.93 to 376.05 | mg/dL | 253.69 | 0.40705 |
| [Total iron-binding capacity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/128/women) | 60 | 235 to 520 | µg/dL | 382.11 | 8.622 |
| [Total serum calcium](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/115/women) | 60 | 8.3939 to 10.798 | mg/dL | 9.5159 | 3.4465 |
| [Total serum IgE](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1208/women) | 60 | 2.03 to 1707.2 | kU/L | 2.03 (lower edge) | 7.0563 |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/124/women) | 60 | 5.9 to 8.6933 | g/dL | 7.0234 | 5.9292 |
| [Total testosterone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/138/women) | 60 | 2.0913 to 72.627 | ng/dL | 2.0913 (lower edge) | 1.0984 |
| [Total-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1226/women) | 60 | 2.0497 to 9.9374 | Ratio | 3.3977 | 4.3335 |
| [Transferrin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1454/women) | 50 | 128.13 to 388.8 | mg/dL | 386.13 | 0.55032 |
| [Transferrin saturation](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/129/women) | 60 | 6.6191 to 65.117 | % | 31.569 | 8.6216 |
| [Triceps skinfold thickness](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/474/women) | 60 | 7.8173 to 49.76 | mm | 27.028 | 11.208 |
| [Triglyceride-to-HDL cholesterol ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7080/women) | 60 | 0.57208 to 17.249 | ratio | 0.57208 (lower edge) | 49.366 |
| [Triglyceride–glucose index (TyG)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6626/women) | 60 | 7.6292 to 10.288 | index | 7.6292 (lower edge) | 40.968 |
| [Triglyceride–glucose index × BMI (TyG-BMI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7083/women) | 60 | 147.52 to 467.75 | index | 228.44 | 4.0879 |
| [Triglyceride–glucose index × waist circumference (TyG-WC)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7084/women) | 60 | 563.28 to 1262.1 | index | 563.28 (lower edge) | 45.594 |
| [Triglyceride–glucose index × waist-to-height ratio (TyG-WHtR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7085/women) | 60 | 3.5824 to 7.9733 | index | 3.5824 (lower edge) | 15.311 |
| [Two-hour plasma glucose after a 75 g glucose load](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/966/women) | 60 | 53.911 to 484.77 | mg/dL | 127.47 | 44.366 |
| [Uncorrected QT interval on resting ECG](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/691/women) | 60 | 326.07 to 495.16 | ms | 426.88 | 9.6327 |
| [Urine specific gravity](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/142/women) | 60 | 1.0024 to 1.0345 | ratio | 1.0305 | 0.02318 |
| [Visceral adiposity index (VAI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6640/women) | 60 | 0.42974 to 16.212 | index | 0.42974 (lower edge) | 48.031 |
| [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/131/women) | 60 | 203.65 to 3578.2 | pg/mL | 203.65 (lower edge) | 0.037656 |
| [VLDL cholesterol estimated from fasting triglycerides](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/2719/women) | 60 | 9.3119 to 73.208 | mg/dL | 9.3119 (lower edge) | 47.439 |
| [Waist circumference](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/20/women) | 60 | 69.364 to 141.28 | cm | 84.758 | 50.481 |
| [Waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/31/women) | 60 | 0.43066 to 0.85959 | ratio | 0.57047 | 10.991 |
| [Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/32/women) | 60 | 0.74149 to 1.1158 | ratio | 0.76598 | 45.28 |
| [Waist-to-thigh circumference ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7048/women) | 60 | 1.4275 to 2.4962 | ratio | 1.4275 (lower edge) | 12.628 |
| [Weight-adjusted waist index (WWI)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/7052/women) | 60 | 9.4072 to 13.378 | cm/√kg | 9.4072 (lower edge) | 3.8802 |
| [White blood cell count](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/108/women) | 60 | 3.1 to 14.2 | 1000 cells/uL | 5.2568 | 10.692 |

## Assay resolution

Laboratories sometimes assign the same number to everyone below the detection limit. For example, NHANES III recorded C-reactive protein below 3 mg/L as 2.1 mg/L. We kept these records in the association test. They cannot establish a precise minimum below the limit.

For numerical examples we require a range supported by quantified readings. Where laboratories differ, another assay may distinguish readings within that range. Possible codes include pronounced clusters near an assay floor. These are precautions, not confirmed lab substitutions. A computed measure can have more than one flagged ingredient. The counts below can therefore overlap.

| Measurement | Sex | Input | Study | Recorded value | Records | Basis |
|---|---|---|---|---:|---:|---|
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | Men | C-reactive protein | III | 2.1 mg/L | 3,433 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=84) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | Men | C-reactive protein | A | 0.1 mg/L | 29 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB11.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | Men | C-reactive protein | B | 0.1 mg/L | 42 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L11_B.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | Men | C-reactive protein | C | 0.1 mg/L | 22 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L11_C.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | Men | C-reactive protein | D | 0.1 mg/L | 28 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/CRP_D.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | Men | C-reactive protein | CRELES 2005 (HSJD) | 2.98 mg/L | 52 | [Possible](https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Codebook_w1.pdf#page=271) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | Men | C-reactive protein | CRELES 2005 (HSJD) | 3.08 mg/L | 45 | [Possible](https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Codebook_w1.pdf#page=271) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/men) | Men | C-reactive protein | CRELES 2005 (HSJD) | 3.2 mg/L | 12 | [Possible](https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Codebook_w1.pdf#page=271) |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/139/men) | Men | Estradiol | H | 2.117 pg/mL | 5 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/TST_H.htm) |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/951/men) | Men | Fasting insulin | III | 1.76 µIU/mL | 8 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=95) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/126/men) | Men | Ferritin | A | 3 ng/mL | 4 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB06.htm) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/126/men) | Men | Ferritin | B | 3 ng/mL | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L06_B.htm) |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6603/men) | Men | Fasting insulin | III | 1.76 µIU/mL | 7 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=95) |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1099/men) | Men | Parathyroid hormone | D | 6.36 pg/mL | 1 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/PTH_D.htm) |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/847/men) | Men | Serum C-peptide | III | 0.021 nmol/L | 10 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=94) |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/847/men) | Men | Serum C-peptide | C | 0.021 nmol/L | 2 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L10AM_C.htm) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1239/men) | Men | Spot urine albumin concentration | III | 0.4 mg/L | 106 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1239/men) | Men | Spot urine albumin concentration | B | 0.2 mg/L | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L16_B.htm) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1239/men) | Men | Spot urine albumin concentration | C | 0.2 mg/L | 1 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L16_C.htm) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1239/men) | Men | Spot urine albumin concentration | D | 0.21 mg/L | 2 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/ALB_CR_D.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/men) | Men | Spot urine albumin concentration | III | 0.4 mg/L | 106 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/men) | Men | Spot urine albumin concentration | B | 0.2 mg/L | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L16_B.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/men) | Men | Spot urine albumin concentration | C | 0.2 mg/L | 1 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L16_C.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/men) | Men | Spot urine albumin concentration | D | 0.21 mg/L | 2 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/ALB_CR_D.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/men) | Men | Spot urine albumin concentration | F | 0.21 mg/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ALB_CR_F.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/men) | Men | urine creatinine | III | 7.9 mg/dL | 7 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/men) | Men | Thyroid-stimulating hormone | III | 0 mIU/L | 5 | [Possible](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=131) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/men) | Men | Thyroid-stimulating hormone | B | 0.04 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L40T4_B.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/men) | Men | Thyroid-stimulating hormone | F | 0.035 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/THYROD_F.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/men) | Men | Thyroid-stimulating hormone | G | 0.035 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/THYROD_G.htm) |
| [Total prostate-specific antigen (PSA)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/506/men) | Men | Prostate-specific antigen | B | 0.1 ng/mL | 8 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L11PSA_B.htm) |
| [Total prostate-specific antigen (PSA)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/506/men) | Men | Prostate-specific antigen | C | 0.1 ng/mL | 11 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L11PSA_C.htm) |
| [Total prostate-specific antigen (PSA)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/506/men) | Men | Prostate-specific antigen | E | 0.07 ng/mL | 5 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/PSA_E.htm) |
| [Total prostate-specific antigen (PSA)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/506/men) | Men | Prostate-specific antigen | F | 0.07 ng/mL | 7 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/PSA_F.htm) |
| [Total serum IgE](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1208/men) | Men | Serum Total IgE antibody | D | 1.41 kU/L | 22 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AL_IGE_D.htm) |
| [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1125/women) | Women | C-reactive protein | III | 2.1 mg/L | 3,181 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=84) |
| [Estradiol](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/139/women) | Women | Estradiol | H | 2.117 pg/mL | 203 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/TST_H.htm) |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/951/women) | Women | Fasting insulin | III | 1.76 µIU/mL | 2 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=95) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/126/women) | Women | Ferritin | III | 2 ng/mL | 6 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=78) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/126/women) | Women | Ferritin | A | 3 ng/mL | 66 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB06.htm) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/126/women) | Women | Ferritin | B | 3 ng/mL | 65 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L06_B.htm) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/126/women) | Women | Ferritin | C | 2 ng/mL | 2 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L06TFR_C.htm) |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/126/women) | Women | Ferritin | D | 2 ng/mL | 3 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/FERTIN_D.htm) |
| [First-morning urine albumin](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1275/women) | Women | First-morning urine albumin | F | 0.21 mg/L | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ALB_CR_F.htm) |
| [First-morning urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1276/women) | Women | First-morning urine albumin | F | 0.21 mg/L | 2 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ALB_CR_F.htm) |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/125/women) | Women | Gamma-glutamyl transferase | A | 3 U/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB18.htm) |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/125/women) | Women | Gamma-glutamyl transferase | C | 3 U/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L40_C.htm) |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/125/women) | Women | Gamma-glutamyl transferase | D | 4 U/L | 1 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/BIOPRO_D.htm) |
| [Insulin resistance from fasting glucose and insulin (HOMA-IR)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/6603/women) | Women | Fasting insulin | III | 1.76 µIU/mL | 2 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=95) |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1099/women) | Women | Parathyroid hormone | C | 6 pg/mL | 5 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/L11_C.htm) |
| [Intact parathyroid hormone (PTH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1099/women) | Women | Parathyroid hormone | D | 6.36 pg/mL | 4 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/PTH_D.htm) |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/847/women) | Women | Serum C-peptide | III | 0.021 nmol/L | 1 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=94) |
| [Serum follicle-stimulating hormone (FSH)](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/848/women) | Women | Serum FSH | III | 0.1 IU/L | 4 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=84) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1239/women) | Women | Spot urine albumin concentration | III | 0.4 mg/L | 104 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1239/women) | Women | Spot urine albumin concentration | B | 0.2 mg/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L16_B.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/women) | Women | Spot urine albumin concentration | III | 0.4 mg/L | 104 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/women) | Women | Spot urine albumin concentration | B | 0.2 mg/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L16_B.htm) |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/118/women) | Women | urine creatinine | III | 7.9 mg/dL | 35 | [Documented](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=96) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/women) | Women | Thyroid-stimulating hormone | III | 0 mIU/L | 33 | [Possible](https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf#page=131) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/women) | Women | Thyroid-stimulating hormone | A | 0.01 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LAB18T4.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/women) | Women | Thyroid-stimulating hormone | B | 0.04 mIU/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/L40T4_B.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/women) | Women | Thyroid-stimulating hormone | F | 0.035 mIU/L | 3 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/THYROD_F.htm) |
| [Thyroid-stimulating hormone](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/136/women) | Women | Thyroid-stimulating hormone | G | 0.035 mIU/L | 1 | [Possible](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/THYROD_G.htm) |
| [Total serum IgE](https://nopara73.github.io/LongevityWorldClock/screening/?s=screening-v2026-12-28.2#test/1208/women) | Women | Serum Total IgE antibody | D | 1.41 kU/L | 37 | [Documented](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AL_IGE_D.htm) |
