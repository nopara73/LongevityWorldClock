# Men · 40 readings and 41 curves

The [calculator](https://nopara73.github.io/LongevityWorldClock/?sex=men) uses this fictional profile for **Load example**. Its score is **0.042662**, equivalent to **20.3 reference years**.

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
| Phosphorus | 3.5 | mg/dL |
| Total iron-binding capacity | 300 | µg/dL |
| Ferritin | 91 | ng/mL |
| Serum folate | 26 | nmol/L |
| Total blood homocysteine | 10 | µmol/L |
| C-reactive protein | 1.2 | mg/L |
| Glycated hemoglobin | 5.4 | % |
| Serum C-peptide | 0.7 | nmol/L |
| Spot urine albumin | 6 | mg/L |
| Spot urine creatinine | 125 | mg/dL |

The calculator also accepts Vitamin B12, Serum total CO₂ (bicarbonate estimate), Total serum calcium, Hematocrit, Serum iron, Serum sodium. They can help estimate missing contributions. Once all 40 readings above are known, these extra results cannot change the score.

## Calculated values

| Biomarker | Calculation in the units above |
| --- | ---: |
| Spot urine albumin-to-creatinine ratio | 100 × urine albumin / urine creatinine |
| Mid-arm muscle circumference (skinfold-corrected) | Arm circumference − π × triceps skinfold / 10 |
| Combined handgrip strength (sum of both hand maxima) | Best effort of each hand, added together |

## How the curves add up

Each link opens the curve. “Pairs” counts the training comparisons in which both people had the measurement. We used those pairs to learn the multiplier. Multiply the annualized score by the multiplier, discount and [final influence factor](influence.md), then divide by the sum of the discounts over the original 48 curves (28.876416). Add the final column before rounding.

| Biomarker | Reading | Unit | Annualized | Pairs | Multiplier | Discount | Final factor | Contribution |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/curves/#m7) | 122 | mmHg | 0.04854 | 13,713,531 | 0.01756522 | 0.73657 | 0.97886 | 0.0000213 |
| [Diastolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/curves/#m8) | 76 | mmHg | 0.01891 | 13,652,439 | 0.01534504 | 0.76191 | 1.55396 | 0.0000119 |
| [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/curves/#m9) | 67 | beats/min | 7.39566 | 12,731,009 | 0.0274173 | 0.74570 | 0.83839 | 0.0043900 |
| [Hip circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m21) | 99 | cm | 1.47208 | 7,551,751 | 0.02594112 | 0.43100 | 1.46690 | 0.0008361 |
| [Mid-upper arm circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m28) | 32 | cm | 1.35883 | 17,553,692 | 0.01747956 | 0.32825 | 1.26663 | 0.0003420 |
| [Mid-thigh circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m29) | 54 | cm | 0.19819 | 8,814,827 | 0.01864765 | 0.37457 | 2.00696 | 0.0000962 |
| [Maximum handgrip strength](https://nopara73.github.io/LongevityWorldClock/curves/#m53) | 50 | kgf | 0.00000 | 503,443 | 0.03278903 | 0.38176 | 0.30488 | 0.0000000 |
| [Forced expiratory volume in one second (FEV₁, best baseline value)](https://nopara73.github.io/LongevityWorldClock/curves/#m81) | 3.5 | L | 11.38291 | 7,382,695 | 0.01082873 | 0.36331 | 2.23707 | 0.0034693 |
| [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/curves/#m82) | 4.5 | L | 8.99216 | 7,326,346 | 0.01235253 | 0.39003 | 1.52675 | 0.0022906 |
| [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/curves/#m84) | 505 | L/min | 3.46688 | 7,401,918 | 0.01566793 | 0.42909 | 2.46005 | 0.0019856 |
| [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/curves/#m87) | 5.4 | % | 0.00003 | 10,422,053 | 0.0228081 | 0.52527 | 2.19268 | 0.0000000 |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/curves/#m94) | 53 | mg/dL | 0.45477 | 11,412,435 | 0.02422049 | 0.89082 | 0.40010 | 0.0001360 |
| [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/curves/#m100) | 14.8 | g/dL | 0.01709 | 16,556,937 | 0.01632086 | 0.32127 | 1.02829 | 0.0000032 |
| [Red blood cell count](https://nopara73.github.io/LongevityWorldClock/curves/#m102) | 4.9 | million/µL | 0.43365 | 14,782,397 | 0.01775036 | 0.39841 | 2.24228 | 0.0002381 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/curves/#m106) | 13.3 | % | 11.41262 | 9,889,093 | 0.01992898 | 0.49155 | 1.87965 | 0.0072773 |
| [Platelet count](https://nopara73.github.io/LongevityWorldClock/curves/#m107) | 248 | 10³/µL | 0.40451 | 9,887,434 | 0.01644199 | 0.79703 | 0.81806 | 0.0001502 |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/curves/#m109) | 0.92 | mg/dL | 0.40746 | 11,272,795 | 0.01883803 | 0.44299 | 2.59299 | 0.0003053 |
| [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/curves/#m110) | 16 | mg/dL | 0.09296 | 9,977,364 | 0.01840608 | 0.47522 | 0.80375 | 0.0000226 |
| [Serum potassium](https://nopara73.github.io/LongevityWorldClock/curves/#m112) | 4.2 | mmol/L | 2.37602 | 10,015,092 | 0.02393946 | 0.77429 | 0.47683 | 0.0007273 |
| [Serum chloride](https://nopara73.github.io/LongevityWorldClock/curves/#m113) | 103 | mmol/L | 0.16730 | 9,788,429 | 0.01602455 | 0.60740 | 0.52139 | 0.0000294 |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m118) | 4.8 | mg/g | 0.74814 | 10,228,737 | 0.02186337 | 0.43624 | 1.53732 | 0.0003799 |
| [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/curves/#m121) | 76 | U/L | 3.98593 | 9,791,117 | 0.02052739 | 0.68851 | 1.32302 | 0.0025811 |
| [Total bilirubin](https://nopara73.github.io/LongevityWorldClock/curves/#m122) | 0.6 | mg/dL | 0.68176 | 9,787,072 | 0.02808212 | 0.83099 | 0.33228 | 0.0001831 |
| [Serum albumin](https://nopara73.github.io/LongevityWorldClock/curves/#m123) | 4.3 | g/dL | 0.42526 | 14,789,788 | 0.01983904 | 0.46990 | 1.28886 | 0.0001769 |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/curves/#m124) | 7 | g/dL | 0.05395 | 12,762,738 | 0.03278306 | 0.75828 | 0.82747 | 0.0000384 |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/curves/#m126) | 91 | ng/mL | 1.52320 | 8,455,851 | 0.01774764 | 0.83702 | 2.45773 | 0.0019259 |
| [Total iron-binding capacity](https://nopara73.github.io/LongevityWorldClock/curves/#m128) | 300 | µg/dL | 1.85281 | 12,620,265 | 0.01695959 | 0.75926 | 0.83240 | 0.0006877 |
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/curves/#m132) | 26 | nmol/L | 7.95462 | 10,141,756 | 0.03652775 | 0.86513 | 0.38382 | 0.0033412 |
| [Simple visual reaction time](https://nopara73.github.io/LongevityWorldClock/curves/#m165) | 250 | ms | 9.95753 | 511,265 | 0.03821678 | 0.85903 | 0.31446 | 0.0035599 |
| [Triceps skinfold thickness](https://nopara73.github.io/LongevityWorldClock/curves/#m474) | 14 | mm | 0.01199 | 16,806,368 | 0.02867638 | 0.56177 | 1.63915 | 0.0000110 |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/curves/#m847) | 0.7 | nmol/L | 0.01610 | 1,696,969 | 0.02401368 | 0.71994 | 1.16202 | 0.0000112 |
| [Serum phosphorus](https://nopara73.github.io/LongevityWorldClock/curves/#m850) | 3.5 | mg/dL | 1.44099 | 10,775,863 | 0.0365967 | 0.88730 | 0.32118 | 0.0005204 |
| [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/curves/#m864) | 5.8 | mg/dL | 0.04557 | 10,976,948 | 0.02022837 | 0.80849 | 0.64128 | 0.0000166 |
| [Random blood glucose](https://nopara73.github.io/LongevityWorldClock/curves/#m958) | 104 | mg/dL | 3.22237 | 9,907,822 | 0.02645624 | 0.53531 | 1.81956 | 0.0028756 |
| [Total blood homocysteine](https://nopara73.github.io/LongevityWorldClock/curves/#m960) | 10 | µmol/L | 2.81504 | 2,804,584 | 0.01788457 | 0.63532 | 1.00814 | 0.0011167 |
| [Absolute lymphocyte count](https://nopara73.github.io/LongevityWorldClock/curves/#m972) | 1.8 | 10³/µL | 0.00490 | 9,972,391 | 0.02290685 | 0.71876 | 0.05946 | 0.0000002 |
| [Lymphocyte percentage](https://nopara73.github.io/LongevityWorldClock/curves/#m1022) | 30 | % | 0.67016 | 9,972,670 | 0.01944563 | 0.66496 | 0.98847 | 0.0002966 |
| [C-reactive protein (CRP)](https://nopara73.github.io/LongevityWorldClock/curves/#m1125) | 1.2 | mg/L | 2.09645 | 3,046,656 | 0.01803487 | 0.54902 | 0.60808 | 0.0004371 |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/curves/#m1239) | 6 | mg/L | 2.35163 | 10,251,637 | 0.0206623 | 0.44760 | 1.72282 | 0.0012976 |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/curves/#m6628) | 27.602 | cm | 5.24303 | 16,763,453 | 0.01729845 | 0.40482 | 0.68429 | 0.0008701 |
| [Combined handgrip strength (sum of both hand maxima)](https://nopara73.github.io/LongevityWorldClock/curves/#m7074) | 90 | kgf | 0.00662 | 308,857 | 0.05200649 | 0.38228 | 0.45170 | 0.0000021 |

The contributions sum to **0.042662**. See [how we handle missing readings](missing.md).

## From the score to years

The [reference table](../studies/scoring/men.json) gives 20.2502 years at a score of 0.0425 and 20.4153 years at 0.0430. Our example lies 32.3% of the way between them. Interpolating gives **20.3 reference years**. [How we built the table](years.md)

The list $\mathbf{x}$ contains each reading once. Function $f_i$ uses the readings it needs to [calculate](#calculated-values) the contribution in row $i$ of the [curve table](#how-the-curves-add-up).

```math
\begin{gathered}
\underbrace{\mathrm{LWC}_{\mathrm{men}}(\mathbf{x})}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\sum_{i=1}^{41} f_i(\mathbf{x})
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
\text{🩸}&\enspace\text{Phosphorus} \\
\text{🩸}&\enspace\text{Total iron-binding capacity} \\
\text{🩸}&\enspace\text{Ferritin} \\
\text{🩸}&\enspace\text{Serum folate} \\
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
