# Men · 36 readings and 36 curves

The [calculator](https://nopara73.github.io/LongevityWorldClock/?sex=men) uses this fictional profile for **Load example**. Its score is **0.051014**, equivalent to **20.8 reference years**.

## Input readings

| Measurement | Example | Unit |
| --- | ---: | ---: |
| Mean seated systolic pressure | 122 | mmHg |
| Mean seated diastolic pressure | 76 | mmHg |
| Resting pulse | 67 | beats/min |
| Hip circumference | 99 | cm |
| Triceps skinfold | 14 | mm |
| Baseline FEV1 | 3.5 | L |
| Baseline peak expiratory flow | 505 | L/min |
| Simple visual reaction time | 250 | ms |
| Red cell count | 4.9 | million/µL |
| Red cell distribution width (RDW-CV) | 13.3 | % |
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
| Total serum calcium | 9.4 | mg/dL |
| Serum sodium | 140 | mmol/L |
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

The calculator also accepts Mid-upper arm circumference, Serum chloride, Baseline forced vital capacity, Maximum handgrip strength, Hemoglobin, Hematocrit, Serum iron, Absolute lymphocyte count, Maximum grip strength of the weaker hand, Mid-thigh circumference. They can help estimate missing contributions. Once all 36 readings above are known, these extra results cannot change the score.

## Calculated values

| Biomarker | Calculation in the units above |
| --- | ---: |
| Spot urine albumin-to-creatinine ratio | 100 × urine albumin / urine creatinine |

## How the curves add up

Each link opens the curve. “Pairs” counts the training comparisons in which both people had the measurement. We used those pairs to learn the multiplier. Multiply the annualized score by the multiplier, discount and [final influence factor](influence.md), then divide by the sum of the discounts over the original 48 curves (28.876416). Add the final column before rounding.

| Biomarker | Reading | Unit | Annualized | Pairs | Multiplier | Discount | Final factor | Contribution |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Systolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/curves/#m7) | 122 | mmHg | 0.04854 | 13,713,531 | 0.01756522 | 0.73657 | 0.98431 | 2.140824e-05 |
| [Diastolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/curves/#m8) | 76 | mmHg | 0.01891 | 13,652,439 | 0.01534504 | 0.76191 | 1.5294 | 1.171177e-05 |
| [Resting heart rate](https://nopara73.github.io/LongevityWorldClock/curves/#m9) | 67 | beats/min | 7.39566 | 12,731,009 | 0.0274173 | 0.74570 | 1.107 | 0.005796415 |
| [Hip circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m21) | 99 | cm | 1.47208 | 7,551,751 | 0.02594112 | 0.43100 | 2.6785 | 0.001526672 |
| [Forced expiratory volume in one second (FEV₁, best baseline value)](https://nopara73.github.io/LongevityWorldClock/curves/#m81) | 3.5 | L | 11.38291 | 7,382,695 | 0.01082873 | 0.36331 | 3.8766 | 0.006012025 |
| [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/curves/#m84) | 505 | L/min | 3.46688 | 7,401,918 | 0.01566793 | 0.42909 | 3.2921 | 0.002657227 |
| [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/curves/#m87) | 5.4 | % | 0.00003 | 10,422,053 | 0.0228081 | 0.52527 | 2.5946 | 2.71882e-08 |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/curves/#m94) | 53 | mg/dL | 0.45477 | 11,412,435 | 0.02422049 | 0.89082 | 0.54878 | 0.0001864722 |
| [Red blood cell count](https://nopara73.github.io/LongevityWorldClock/curves/#m102) | 4.9 | million/µL | 0.43365 | 14,782,397 | 0.01775036 | 0.39841 | 2.6256 | 0.000278846 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/curves/#m106) | 13.3 | % | 11.41262 | 9,889,093 | 0.01992898 | 0.49155 | 2.6517 | 0.0102662 |
| [Platelet count](https://nopara73.github.io/LongevityWorldClock/curves/#m107) | 248 | 10³/µL | 0.40451 | 9,887,434 | 0.01644199 | 0.79703 | 0.70844 | 0.0001300509 |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/curves/#m109) | 0.92 | mg/dL | 0.40746 | 11,272,795 | 0.01883803 | 0.44299 | 2.4475 | 0.000288201 |
| [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/curves/#m110) | 16 | mg/dL | 0.09296 | 9,977,364 | 0.01840608 | 0.47522 | 0.4734 | 1.333058e-05 |
| [Serum sodium](https://nopara73.github.io/LongevityWorldClock/curves/#m111) | 140 | mmol/L | 2.33439 | 10,017,142 | 0.03085397 | 0.67301 | 0.41028 | 0.0006887163 |
| [Serum potassium](https://nopara73.github.io/LongevityWorldClock/curves/#m112) | 4.2 | mmol/L | 2.37602 | 10,015,092 | 0.02393946 | 0.77429 | 0.34985 | 0.000533596 |
| [Serum total CO₂ (bicarbonate estimate)](https://nopara73.github.io/LongevityWorldClock/curves/#m114) | 25 | mmol/L | 0.03810 | 9,780,722 | 0.01025857 | 0.82245 | 0.083508 | 9.297385e-07 |
| [Total serum calcium](https://nopara73.github.io/LongevityWorldClock/curves/#m115) | 9.4 | mg/dL | 0.51978 | 10,796,159 | 0.01520628 | 0.75971 | 0.075642 | 1.57296e-05 |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m118) | 4.8 | mg/g | 0.74814 | 10,228,737 | 0.02186337 | 0.43624 | 1.6308 | 0.0004029841 |
| [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/curves/#m121) | 76 | U/L | 3.98593 | 9,791,117 | 0.02052739 | 0.68851 | 1.5314 | 0.002987567 |
| [Total bilirubin](https://nopara73.github.io/LongevityWorldClock/curves/#m122) | 0.6 | mg/dL | 0.68176 | 9,787,072 | 0.02808212 | 0.83099 | 0.35224 | 0.0001940692 |
| [Serum albumin](https://nopara73.github.io/LongevityWorldClock/curves/#m123) | 4.3 | g/dL | 0.42526 | 14,789,788 | 0.01983904 | 0.46990 | 1.1162 | 0.0001532393 |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/curves/#m124) | 7 | g/dL | 0.05395 | 12,762,738 | 0.03278306 | 0.75828 | 0.72174 | 3.351831e-05 |
| [Ferritin](https://nopara73.github.io/LongevityWorldClock/curves/#m126) | 91 | ng/mL | 1.52320 | 8,455,851 | 0.01774764 | 0.83702 | 2.5845 | 0.002025226 |
| [Total iron-binding capacity](https://nopara73.github.io/LongevityWorldClock/curves/#m128) | 300 | µg/dL | 1.85281 | 12,620,265 | 0.01695959 | 0.75926 | 1.0563 | 0.0008727698 |
| [Vitamin B12](https://nopara73.github.io/LongevityWorldClock/curves/#m131) | 410 | pg/mL | 0.04602 | 3,506,440 | 0.009842516 | 0.89685 | 1.0998e-05 | 1.547205e-10 |
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/curves/#m132) | 26 | nmol/L | 7.95462 | 10,141,756 | 0.03652775 | 0.86513 | 0.49502 | 0.004309232 |
| [Simple visual reaction time](https://nopara73.github.io/LongevityWorldClock/curves/#m165) | 250 | ms | 9.95753 | 511,265 | 0.03821678 | 0.85903 | 0.40614 | 0.004597809 |
| [Triceps skinfold thickness](https://nopara73.github.io/LongevityWorldClock/curves/#m474) | 14 | mm | 0.01199 | 16,806,368 | 0.02867638 | 0.56177 | 2.7766 | 1.857009e-05 |
| [Serum C-peptide](https://nopara73.github.io/LongevityWorldClock/curves/#m847) | 0.7 | nmol/L | 0.01610 | 1,696,969 | 0.02401368 | 0.71994 | 1.6114 | 1.553744e-05 |
| [Serum phosphorus](https://nopara73.github.io/LongevityWorldClock/curves/#m850) | 3.5 | mg/dL | 1.44099 | 10,775,863 | 0.0365967 | 0.88730 | 0.42979 | 0.0006964393 |
| [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/curves/#m864) | 5.8 | mg/dL | 0.04557 | 10,976,948 | 0.02022837 | 0.80849 | 0.68414 | 1.765754e-05 |
| [Random blood glucose](https://nopara73.github.io/LongevityWorldClock/curves/#m958) | 104 | mg/dL | 3.22237 | 9,907,822 | 0.02645624 | 0.53531 | 2.0444 | 0.003231038 |
| [Total blood homocysteine](https://nopara73.github.io/LongevityWorldClock/curves/#m960) | 10 | µmol/L | 2.81504 | 2,804,584 | 0.01788457 | 0.63532 | 1.1328 | 0.001254757 |
| [Lymphocyte percentage](https://nopara73.github.io/LongevityWorldClock/curves/#m1022) | 30 | % | 0.67016 | 9,972,670 | 0.01944563 | 0.66496 | 1.0042 | 0.0003013353 |
| [C-reactive protein (CRP)](https://nopara73.github.io/LongevityWorldClock/curves/#m1125) | 1.2 | mg/L | 2.09645 | 3,046,656 | 0.01803487 | 0.54902 | 0.60619 | 0.000435763 |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/curves/#m1239) | 6 | mg/L | 2.35163 | 10,251,637 | 0.0206623 | 0.44760 | 1.3788 | 0.001038485 |

The contributions sum to **0.051014**. See [how we handle missing readings](missing.md).

## From the score to years

The [reference table](../studies/scoring/men.json) gives 20.7551 years at a score of 0.0510 and 20.9145 years at 0.0515. Our example lies 2.7% of the way between them. Interpolating gives **20.8 reference years**. [How we built the table](years.md)

The list $\mathbf{x}$ contains each reading once. Function $f_i$ uses the readings it needs to [calculate](#calculated-values) the contribution in row $i$ of the [curve table](#how-the-curves-add-up).

```math
\begin{gathered}
\underbrace{\mathrm{LWC}_{\mathrm{men}}(\mathbf{x})}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\sum_{i=1}^{36} f_i(\mathbf{x})
\right)\,\mathrm{d}a \\[10pt]
\mathbf{x} = \left[
\begin{aligned}
\text{🩺}&\enspace\text{Mean seated systolic pressure} \\
\text{🩺}&\enspace\text{Mean seated diastolic pressure} \\[5pt]
\text{⌚}&\enspace\text{Resting pulse} \\[5pt]
\text{📏}&\enspace\text{Hip circumference} \\[5pt]
\text{🗜️}&\enspace\text{Triceps skinfold} \\[5pt]
\text{💨}&\enspace\text{Baseline FEV1} \\
\text{💨}&\enspace\text{Baseline peak expiratory flow} \\[5pt]
\text{👁️}&\enspace\text{Simple visual reaction time} \\[5pt]
\text{🩸}&\enspace\text{Red cell count} \\
\text{🩸}&\enspace\text{Red cell distribution width (RDW-CV)} \\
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
\text{🩸}&\enspace\text{Total serum calcium} \\
\text{🩸}&\enspace\text{Serum sodium} \\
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
