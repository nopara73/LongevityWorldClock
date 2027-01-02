# Men · 43 readings and 44 curves

The [calculator](https://nopara73.github.io/LongevityWorldClock/?sex=men) uses this fictional profile for **Load example**. Its score is **0.054302**, equivalent to **21.7 reference years**.

## Input readings

| Measurement | Example | Unit |
| --- | ---: | ---: |
| Mean seated systolic pressure | 122 | mmHg |
| Mean seated diastolic pressure | 76 | mmHg |
| Resting pulse | 67 | beats/min |
| Hip circumference | 99 | cm |
| Mid-thigh circumference | 54 | cm |
| Mid-upper arm circumference | 32 | cm |
| Triceps skinfold | 14 | mm |
| Maximum handgrip strength | 50 | kgf |
| Maximum grip strength of the weaker hand | 40 | kgf |
| Baseline FEV1 | 3.5 | L |
| Baseline forced vital capacity | 4.5 | L |
| Baseline peak expiratory flow | 505 | L/min |
| Simple visual reaction time | 250 | ms |
| Hemoglobin | 14.8 | g/dL |
| Hematocrit | 44 | % |
| Red cell count | 4.9 | million/µL |
| Red cell distribution width (RDW-CV) | 13.3 | % |
| Absolute lymphocyte count | 1.8 | 10³/µL |
| Lymphocyte percentage | 30 | % |
| Platelet count | 248 | 10³/µL |
| Random blood glucose | 104 | mg/dL |
| HDL cholesterol | 53 | mg/dL |
| Serum creatinine | 0.92 | mg/dL |
| Blood urea nitrogen | 16 | mg/dL |
| Serum uric acid | 5.8 | mg/dL |
| Serum albumin | 4.3 | g/dL |
| Total serum protein | 7 | g/dL |
| Alkaline phosphatase | 76 | U/L |
| Total bilirubin | 0.6 | mg/dL |
| Serum chloride | 103 | mmol/L |
| Serum potassium | 4.2 | mmol/L |
| Serum total CO₂ (bicarbonate estimate) | 25 | mmol/L |
| Phosphorus | 3.5 | mg/dL |
| Total iron-binding capacity | 300 | µg/dL |
| Ferritin | 91 | ng/mL |
| Serum folate | 26 | nmol/L |
| Vitamin B12 | 410 | pg/mL |
| Total blood homocysteine | 10 | µmol/L |
| C-reactive protein | 1.2 | mg/L |
| Glycated hemoglobin | 5.4 | % |
| Serum C-peptide | 0.7 | nmol/L |
| Spot urine albumin | 6 | mg/L |
| Spot urine creatinine | 125 | mg/dL |

The calculator also accepts Total serum calcium, Serum iron, Serum sodium. They can help estimate missing contributions. Once all 43 readings above are known, these extra results cannot change the score.

## Calculated values

| Biomarker | Calculation in the units above |
| --- | ---: |
| Spot urine albumin-to-creatinine ratio | 100 × urine albumin / urine creatinine |
| Mid-arm muscle circumference (skinfold-corrected) | Arm circumference − π × triceps skinfold / 10 |
| Combined handgrip strength (sum of both hand maxima) | Best effort of each hand, added together |

## How the curves add up

Each link opens the curve. “Pairs” counts the training comparisons in which both people had the measurement. We used those pairs to learn the multiplier. Multiply the annualized score by the multiplier, discount and [whole-clock stability weight](stability.md), then divide by the sum of the discounts over the original 48 curves (28.876416). Add the final column before rounding.

| Biomarker | Reading | Unit | Annualized | Pairs | Multiplier | Discount | Stability | Contribution |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/curves/#m7) | 122 | mmHg | 0.04854 | 13,713,531 | 0.01756522 | 0.73657 | 0.71809 | 0.0000156 |
| [Diastolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/curves/#m8) | 76 | mmHg | 0.01891 | 13,652,439 | 0.01534504 | 0.76191 | 0.75842 | 0.0000058 |
| [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/curves/#m9) | 67 | beats/min | 7.39566 | 12,731,009 | 0.0274173 | 0.74570 | 0.95032 | 0.0049761 |
| [Hip circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m21) | 99 | cm | 1.47208 | 7,551,751 | 0.02594112 | 0.43100 | 2.25112 | 0.0012831 |
| [Mid-upper arm circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m28) | 32 | cm | 1.35883 | 17,553,692 | 0.01747956 | 0.32825 | 0.27847 | 0.0000752 |
| [Mid-thigh circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m29) | 54 | cm | 0.19819 | 8,814,827 | 0.01864765 | 0.37457 | 1.46210 | 0.0000701 |
| [Maximum handgrip strength](https://nopara73.github.io/LongevityWorldClock/curves/#m53) | 50 | kgf | 0.00000 | 503,443 | 0.03278903 | 0.38176 | 0.53500 | 0.0000000 |
| [Forced expiratory volume in one second (FEV₁, best baseline value)](https://nopara73.github.io/LongevityWorldClock/curves/#m81) | 3.5 | L | 11.38291 | 7,382,695 | 0.01082873 | 0.36331 | 1.88438 | 0.0029224 |
| [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/curves/#m82) | 4.5 | L | 8.99216 | 7,326,346 | 0.01235253 | 0.39003 | 1.53105 | 0.0022970 |
| [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/curves/#m84) | 505 | L/min | 3.46688 | 7,401,918 | 0.01566793 | 0.42909 | 2.12455 | 0.0017148 |
| [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/curves/#m87) | 5.4 | % | 0.00003 | 10,422,053 | 0.0228081 | 0.52527 | 1.76896 | 0.0000000 |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/curves/#m94) | 53 | mg/dL | 0.45477 | 11,412,435 | 0.02422049 | 0.89082 | 0.33651 | 0.0001143 |
| [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/curves/#m100) | 14.8 | g/dL | 0.01709 | 16,556,937 | 0.01632086 | 0.32127 | 0.81059 | 0.0000025 |
| [Hematocrit](https://nopara73.github.io/LongevityWorldClock/curves/#m101) | 44 | % | 0.12418 | 16,447,147 | 0.01639547 | 0.32949 | 0.56284 | 0.0000131 |
| [Red blood cell count](https://nopara73.github.io/LongevityWorldClock/curves/#m102) | 4.9 | million/µL | 0.43365 | 14,782,397 | 0.01775036 | 0.39841 | 1.44914 | 0.0001539 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/curves/#m106) | 13.3 | % | 11.41262 | 9,889,093 | 0.01992898 | 0.49155 | 2.23842 | 0.0086663 |
| [Platelet count](https://nopara73.github.io/LongevityWorldClock/curves/#m107) | 248 | 10³/µL | 0.40451 | 9,887,434 | 0.01644199 | 0.79703 | 0.74509 | 0.0001368 |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/curves/#m109) | 0.92 | mg/dL | 0.40746 | 11,272,795 | 0.01883803 | 0.44299 | 2.33900 | 0.0002754 |
| [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/curves/#m110) | 16 | mg/dL | 0.09296 | 9,977,364 | 0.01840608 | 0.47522 | 1.30184 | 0.0000367 |
| [Serum potassium](https://nopara73.github.io/LongevityWorldClock/curves/#m112) | 4.2 | mmol/L | 2.37602 | 10,015,092 | 0.02393946 | 0.77429 | 0.34707 | 0.0005294 |
| [Serum chloride](https://nopara73.github.io/LongevityWorldClock/curves/#m113) | 103 | mmol/L | 0.16730 | 9,788,429 | 0.01602455 | 0.60740 | 0.46562 | 0.0000263 |
| [Serum total CO₂ (bicarbonate estimate)](https://nopara73.github.io/LongevityWorldClock/curves/#m114) | 25 | mmol/L | 0.03810 | 9,780,722 | 0.01025857 | 0.82245 | 0.30164 | 0.0000034 |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m118) | 4.8 | mg/g | 0.74814 | 10,228,737 | 0.02186337 | 0.43624 | 2.00588 | 0.0004957 |
| [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/curves/#m121) | 76 | U/L | 3.98593 | 9,791,117 | 0.02052739 | 0.68851 | 1.54670 | 0.0030174 |
| [Total bilirubin](https://nopara73.github.io/LongevityWorldClock/curves/#m122) | 0.6 | mg/dL | 0.68176 | 9,787,072 | 0.02808212 | 0.83099 | 0.23722 | 0.0001307 |
| [Serum albumin](https://nopara73.github.io/LongevityWorldClock/curves/#m123) | 4.3 | g/dL | 0.42526 | 14,789,788 | 0.01983904 | 0.46990 | 0.81186 | 0.0001115 |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/curves/#m124) | 7 | g/dL | 0.05395 | 12,762,738 | 0.03278306 | 0.75828 | 1.06100 | 0.0000493 |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/curves/#m126) | 91 | ng/mL | 1.52320 | 8,455,851 | 0.01774764 | 0.83702 | 1.48134 | 0.0011608 |
| [Total iron-binding capacity](https://nopara73.github.io/LongevityWorldClock/curves/#m128) | 300 | µg/dL | 1.85281 | 12,620,265 | 0.01695959 | 0.75926 | 0.77050 | 0.0006366 |
| [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/curves/#m131) | 410 | pg/mL | 0.04602 | 3,506,440 | 0.009842516 | 0.89685 | 0.98519 | 0.0000139 |
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/curves/#m132) | 26 | nmol/L | 7.95462 | 10,141,756 | 0.03652775 | 0.86513 | 1.13072 | 0.0098432 |
| [Simple visual reaction time](https://nopara73.github.io/LongevityWorldClock/curves/#m165) | 250 | ms | 9.95753 | 511,265 | 0.03821678 | 0.85903 | 0.64274 | 0.0072763 |
| [Triceps skinfold thickness](https://nopara73.github.io/LongevityWorldClock/curves/#m474) | 14 | mm | 0.01199 | 16,806,368 | 0.02867638 | 0.56177 | 1.70512 | 0.0000114 |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/curves/#m847) | 0.7 | nmol/L | 0.01610 | 1,696,969 | 0.02401368 | 0.71994 | 1.82262 | 0.0000176 |
| [Serum phosphorus](https://nopara73.github.io/LongevityWorldClock/curves/#m850) | 3.5 | mg/dL | 1.44099 | 10,775,863 | 0.0365967 | 0.88730 | 0.41948 | 0.0006797 |
| [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/curves/#m864) | 5.8 | mg/dL | 0.04557 | 10,976,948 | 0.02022837 | 0.80849 | 0.41665 | 0.0000108 |
| [Random blood glucose](https://nopara73.github.io/LongevityWorldClock/curves/#m958) | 104 | mg/dL | 3.22237 | 9,907,822 | 0.02645624 | 0.53531 | 1.96368 | 0.0031034 |
| [Total blood homocysteine](https://nopara73.github.io/LongevityWorldClock/curves/#m960) | 10 | µmol/L | 2.81504 | 2,804,584 | 0.01788457 | 0.63532 | 1.36987 | 0.0015174 |
| [Absolute lymphocyte count](https://nopara73.github.io/LongevityWorldClock/curves/#m972) | 1.8 | 10³/µL | 0.00490 | 9,972,391 | 0.02290685 | 0.71876 | 0.15823 | 0.0000004 |
| [Lymphocyte percentage](https://nopara73.github.io/LongevityWorldClock/curves/#m1022) | 30 | % | 0.67016 | 9,972,670 | 0.01944563 | 0.66496 | 0.87208 | 0.0002617 |
| [C-reactive protein (CRP)](https://nopara73.github.io/LongevityWorldClock/curves/#m1125) | 1.2 | mg/L | 2.09645 | 3,046,656 | 0.01803487 | 0.54902 | 0.38884 | 0.0002795 |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/curves/#m1239) | 6 | mg/L | 2.35163 | 10,251,637 | 0.0206623 | 0.44760 | 2.00396 | 0.0015093 |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/curves/#m6628) | 27.602 | cm | 5.24303 | 16,763,453 | 0.01729845 | 0.40482 | 0.67300 | 0.0008557 |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/curves/#m7074) | 90 | kgf | 0.00662 | 308,857 | 0.05200649 | 0.38228 | 0.37310 | 0.0000017 |

The contributions sum to **0.054302**. See [how we handle missing readings](missing.md).

## From the score to years

The [reference table](../studies/scoring/men.json) gives 21.5713 years at a score of 0.0540 and 21.7551 years at 0.0545. Our example lies 60.4% of the way between them. Interpolating gives **21.7 reference years**. [How we built the table](years.md)

The list $\mathbf{x}$ contains each reading once. Function $f_i$ uses the readings it needs to [calculate](#calculated-values) the contribution in row $i$ of the [curve table](#how-the-curves-add-up).

```math
\begin{gathered}
\underbrace{\mathrm{LWC}_{\mathrm{men}}(\mathbf{x})}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\sum_{i=1}^{44} f_i(\mathbf{x})
\right)\,\mathrm{d}a \\[10pt]
\mathbf{x} = \left[
\begin{aligned}
\text{🩺}&\enspace\text{Mean seated systolic pressure} \\
\text{🩺}&\enspace\text{Mean seated diastolic pressure} \\[5pt]
\text{⌚}&\enspace\text{Resting pulse} \\[5pt]
\text{📏}&\enspace\text{Hip circumference} \\
\text{📏}&\enspace\text{Mid-thigh circumference} \\
\text{📏}&\enspace\text{Mid-upper arm circumference} \\[5pt]
\text{🗜️}&\enspace\text{Triceps skinfold} \\[5pt]
\text{✊}&\enspace\text{Maximum handgrip strength} \\
\text{✊}&\enspace\text{Maximum grip strength of the weaker hand} \\[5pt]
\text{💨}&\enspace\text{Baseline FEV1} \\
\text{💨}&\enspace\text{Baseline forced vital capacity} \\
\text{💨}&\enspace\text{Baseline peak expiratory flow} \\[5pt]
\text{👁️}&\enspace\text{Simple visual reaction time} \\[5pt]
\text{🩸}&\enspace\text{Hemoglobin} \\
\text{🩸}&\enspace\text{Hematocrit} \\
\text{🩸}&\enspace\text{Red cell count} \\
\text{🩸}&\enspace\text{Red cell distribution width (RDW-CV)} \\
\text{🩸}&\enspace\text{Absolute lymphocyte count} \\
\text{🩸}&\enspace\text{Lymphocyte percentage} \\
\text{🩸}&\enspace\text{Platelet count} \\
\text{🩸}&\enspace\text{Random blood glucose} \\
\text{🩸}&\enspace\text{HDL cholesterol} \\
\text{🩸}&\enspace\text{Serum creatinine} \\
\text{🩸}&\enspace\text{Blood urea nitrogen} \\
\text{🩸}&\enspace\text{Serum uric acid} \\
\text{🩸}&\enspace\text{Serum albumin} \\
\text{🩸}&\enspace\text{Total serum protein} \\
\text{🩸}&\enspace\text{Alkaline phosphatase} \\
\text{🩸}&\enspace\text{Total bilirubin} \\
\text{🩸}&\enspace\text{Serum chloride} \\
\text{🩸}&\enspace\text{Serum potassium} \\
\text{🩸}&\enspace\text{Serum total CO₂ (bicarbonate estimate)} \\
\text{🩸}&\enspace\text{Phosphorus} \\
\text{🩸}&\enspace\text{Total iron-binding capacity} \\
\text{🩸}&\enspace\text{Ferritin} \\
\text{🩸}&\enspace\text{Serum folate} \\
\text{🩸}&\enspace\text{Vitamin B12} \\
\text{🩸}&\enspace\text{Total blood homocysteine} \\
\text{🩸}&\enspace\text{C-reactive protein} \\
\text{🩸}&\enspace\text{Glycated hemoglobin} \\
\text{🩸}&\enspace\text{Serum C-peptide} \\[5pt]
\text{🧪}&\enspace\text{Spot urine albumin} \\
\text{🧪}&\enspace\text{Spot urine creatinine}
\end{aligned}
\right]
\end{gathered}
```

Each dot shows the example profile. Each horizontal axis spans the measured range. The vertical axis runs from zero to the largest contribution in that range, separately for each curve.

![Men · All weighted curves](assets/men.svg)

Each function includes its final coefficient. [Numerical coefficients](../studies/scoring/weights.json) · [Every curve point](../research/selection/curves.jsonl) · [Reference scale and correlations](../studies/scoring/men.json)
