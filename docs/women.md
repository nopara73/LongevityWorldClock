# Women · 42 readings and 43 curves

The [calculator](https://nopara73.github.io/LongevityWorldClock/?sex=women) uses this fictional profile for **Load example**. Its score is **0.039894**, equivalent to **20.5 reference years**.

## Input readings

| Measurement | Example | Unit |
| --- | ---: | ---: |
| Mean seated diastolic pressure | 76 | mmHg |
| Standing height | 165 | cm |
| Hip circumference | 98 | cm |
| Mid-thigh circumference | 51 | cm |
| Mid-upper arm circumference | 28 | cm |
| Triceps skinfold | 20 | mm |
| Maximum handgrip strength | 31 | kgf |
| Baseline FEV1 | 2.65 | L |
| Baseline peak expiratory flow | 385 | L/min |
| Hemoglobin | 13.4 | g/dL |
| Hematocrit | 40 | % |
| Red cell count | 4.46 | million/µL |
| Red cell distribution width (RDW-CV) | 13.3 | % |
| White blood cell count | 6 | 10³/µL |
| Absolute lymphocyte count | 1.8 | 10³/µL |
| Lymphocyte percentage | 30 | % |
| Platelet count | 248 | 10³/µL |
| Random blood glucose | 104 | mg/dL |
| Serum triglycerides without a fasting requirement | 133 | mg/dL |
| HDL cholesterol | 53 | mg/dL |
| Serum creatinine | 0.74 | mg/dL |
| Blood urea nitrogen | 16 | mg/dL |
| Serum uric acid | 5.8 | mg/dL |
| Serum albumin | 4.3 | g/dL |
| Total serum protein | 7 | g/dL |
| Alkaline phosphatase | 76 | U/L |
| Gamma-glutamyltransferase | 24 | U/L |
| Alanine aminotransferase | 22 | U/L |
| Serum chloride | 103 | mmol/L |
| Serum sodium | 140 | mmol/L |
| Serum total CO₂ (bicarbonate estimate) | 25 | mmol/L |
| Serum iron | 90 | µg/dL |
| Total iron-binding capacity | 300 | µg/dL |
| Serum folate | 26 | nmol/L |
| Total 25-hydroxyvitamin D | 72 | nmol/L |
| Total blood homocysteine | 10 | µmol/L |
| C-reactive protein | 1.2 | mg/L |
| Glycated hemoglobin | 5.4 | % |
| Fasting plasma glucose | 92 | mg/dL |
| Fasting insulin | 9 | µIU/mL |
| Spot urine albumin | 6 | mg/L |
| Spot urine creatinine | 125 | mg/dL |

The calculator also accepts Total bilirubin, Serum C-peptide, Total serum calcium, Ferritin, Baseline forced vital capacity, Phosphorus, Serum potassium. They can help estimate missing contributions. Once all 42 readings above are known, these extra results cannot change the score.

## Calculated values

| Biomarker | Calculation in the units above |
| --- | ---: |
| Spot urine albumin-to-creatinine ratio | 100 × urine albumin / urine creatinine |
| Transferrin saturation | 100 × serum iron / total iron-binding capacity |
| Mid-arm muscle circumference (skinfold-corrected) | Arm circumference − π × triceps skinfold / 10 |
| Body adiposity index (BAI) | Hip in cm / (height in metres)¹·⁵ − 18 |

## How the curves add up

Each link opens the curve. “Pairs” counts the training comparisons in which both people had the measurement. We used those pairs to learn the multiplier. Multiply the annualized score by the multiplier, discount and [whole-clock stability weight](stability.md), then divide by the sum of the discounts over the original 51 curves (30.542080). Add the final column before rounding.

| Biomarker | Reading | Unit | Annualized | Pairs | Multiplier | Discount | Stability | Contribution |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Diastolic blood pressure (resting mean)](https://nopara73.github.io/LongevityWorldClock/curves/#m8) | 76 | mmHg | 0.00004 | 13,314,970 | 0.02914108 | 0.93505 | 1.55826 | 0.0000001 |
| [Hip circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m21) | 98 | cm | 0.66268 | 8,315,326 | 0.03150081 | 0.43802 | 0.74882 | 0.0002242 |
| [Mid-upper arm circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m28) | 28 | cm | 0.24066 | 19,303,980 | 0.03041281 | 0.41094 | 2.23881 | 0.0002205 |
| [Mid-thigh circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m29) | 51 | cm | 0.01058 | 9,297,270 | 0.01802322 | 0.51665 | 0.86353 | 0.0000028 |
| [Maximum handgrip strength](https://nopara73.github.io/LongevityWorldClock/curves/#m53) | 31 | kgf | 0.00222 | 474,920 | 0.0650291 | 0.69072 | 0.80262 | 0.0000026 |
| [Forced expiratory volume in one second (FEV₁, best baseline value)](https://nopara73.github.io/LongevityWorldClock/curves/#m81) | 2.65 | L | 1.17032 | 7,811,400 | 0.01897343 | 0.39064 | 4.35427 | 0.0012366 |
| [Peak expiratory flow before bronchodilator](https://nopara73.github.io/LongevityWorldClock/curves/#m84) | 385 | L/min | 0.41824 | 7,873,115 | 0.02403595 | 0.46165 | 0.96648 | 0.0001469 |
| [Fasting glucose](https://nopara73.github.io/LongevityWorldClock/curves/#m85) | 92 | mg/dL | 0.01000 | 2,254,424 | 0.01975745 | 0.31609 | 1.76115 | 0.0000036 |
| [Hemoglobin A1c](https://nopara73.github.io/LongevityWorldClock/curves/#m87) | 5.4 | % | 0.65867 | 10,713,667 | 0.01759182 | 0.35437 | 5.89096 | 0.0007920 |
| [HDL cholesterol](https://nopara73.github.io/LongevityWorldClock/curves/#m94) | 53 | mg/dL | 0.91396 | 11,374,885 | 0.03467526 | 0.74339 | 0.80713 | 0.0006226 |
| [Hemoglobin](https://nopara73.github.io/LongevityWorldClock/curves/#m100) | 13.4 | g/dL | 0.08144 | 17,854,071 | 0.03399805 | 0.38617 | 0.85254 | 0.0000298 |
| [Hematocrit](https://nopara73.github.io/LongevityWorldClock/curves/#m101) | 40 | % | 0.02129 | 18,008,458 | 0.02962395 | 0.39472 | 1.40442 | 0.0000114 |
| [Red blood cell count](https://nopara73.github.io/LongevityWorldClock/curves/#m102) | 4.46 | million/µL | 0.00853 | 15,559,297 | 0.03068954 | 0.54857 | 0.68540 | 0.0000032 |
| [Red cell distribution width (RDW-CV)](https://nopara73.github.io/LongevityWorldClock/curves/#m106) | 13.3 | % | 4.34722 | 10,243,370 | 0.03266314 | 0.47014 | 2.24347 | 0.0049037 |
| [Platelet count](https://nopara73.github.io/LongevityWorldClock/curves/#m107) | 248 | 10³/µL | 0.01548 | 10,243,418 | 0.02753145 | 0.86409 | 0.60081 | 0.0000072 |
| [White blood cell count](https://nopara73.github.io/LongevityWorldClock/curves/#m108) | 6 | 10³/µL | 0.87622 | 17,446,582 | 0.04055878 | 0.67532 | 1.56643 | 0.0012309 |
| [Serum creatinine](https://nopara73.github.io/LongevityWorldClock/curves/#m109) | 0.74 | mg/dL | 0.02208 | 11,450,085 | 0.01993791 | 0.43598 | 2.18328 | 0.0000137 |
| [Blood urea nitrogen](https://nopara73.github.io/LongevityWorldClock/curves/#m110) | 16 | mg/dL | 0.01183 | 10,243,026 | 0.01741164 | 0.46143 | 1.83210 | 0.0000057 |
| [Serum sodium](https://nopara73.github.io/LongevityWorldClock/curves/#m111) | 140 | mmol/L | 3.16023 | 10,237,178 | 0.02308163 | 0.67923 | 0.21856 | 0.0003545 |
| [Serum chloride](https://nopara73.github.io/LongevityWorldClock/curves/#m113) | 103 | mmol/L | 0.69905 | 10,050,531 | 0.02151387 | 0.70526 | 0.45537 | 0.0001581 |
| [Serum total CO₂ (bicarbonate estimate)](https://nopara73.github.io/LongevityWorldClock/curves/#m114) | 25 | mmol/L | 2.83996 | 10,037,650 | 0.03307154 | 0.74466 | 0.17623 | 0.0004036 |
| [Spot urine albumin-to-creatinine ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m118) | 4.8 | mg/g | 0.00374 | 10,468,389 | 0.02691507 | 0.41019 | 0.42982 | 0.0000006 |
| [Alanine aminotransferase](https://nopara73.github.io/LongevityWorldClock/curves/#m119) | 22 | U/L | 0.00282 | 10,046,668 | 0.02471421 | 0.88957 | 0.53279 | 0.0000011 |
| [Alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/curves/#m121) | 76 | U/L | 2.84900 | 10,048,604 | 0.03273482 | 0.64411 | 0.69928 | 0.0013754 |
| [Serum albumin](https://nopara73.github.io/LongevityWorldClock/curves/#m123) | 4.3 | g/dL | 2.99717 | 15,989,686 | 0.04942146 | 0.57200 | 0.62619 | 0.0017371 |
| [Total serum protein](https://nopara73.github.io/LongevityWorldClock/curves/#m124) | 7 | g/dL | 0.00358 | 14,458,017 | 0.04228883 | 0.83362 | 0.86999 | 0.0000036 |
| [Gamma-glutamyl transferase](https://nopara73.github.io/LongevityWorldClock/curves/#m125) | 24 | U/L | 0.57855 | 4,503,872 | 0.03780112 | 0.67215 | 1.79788 | 0.0008653 |
| [Serum iron](https://nopara73.github.io/LongevityWorldClock/curves/#m127) | 90 | µg/dL | 0.23445 | 15,236,828 | 0.05313636 | 0.42533 | 0.03314 | 0.0000057 |
| [Transferrin saturation](https://nopara73.github.io/LongevityWorldClock/curves/#m129) | 30 | % | 0.07146 | 14,070,684 | 0.06011009 | 0.43601 | 0.92387 | 0.0000567 |
| [Total 25-hydroxyvitamin D](https://nopara73.github.io/LongevityWorldClock/curves/#m130) | 72 | nmol/L | 0.58890 | 9,818,816 | 0.04355537 | 0.69605 | 1.04397 | 0.0006103 |
| [Serum folate](https://nopara73.github.io/LongevityWorldClock/curves/#m132) | 26 | nmol/L | 6.76231 | 10,375,145 | 0.04387611 | 0.78324 | 1.98778 | 0.0151247 |
| [Triceps skinfold thickness](https://nopara73.github.io/LongevityWorldClock/curves/#m474) | 20 | mm | 0.78050 | 17,876,216 | 0.03138249 | 0.50179 | 3.39650 | 0.0013668 |
| [Serum uric acid](https://nopara73.github.io/LongevityWorldClock/curves/#m864) | 5.8 | mg/dL | 4.17555 | 11,213,019 | 0.01950128 | 0.60494 | 0.31301 | 0.0005048 |
| [Fasting insulin](https://nopara73.github.io/LongevityWorldClock/curves/#m951) | 9 | µIU/mL | 0.69867 | 2,027,591 | 0.02866256 | 0.44776 | 0.43861 | 0.0001288 |
| [Random blood glucose](https://nopara73.github.io/LongevityWorldClock/curves/#m958) | 104 | mg/dL | 7.39848 | 10,187,236 | 0.01649603 | 0.33345 | 0.83781 | 0.0011163 |
| [Total blood homocysteine](https://nopara73.github.io/LongevityWorldClock/curves/#m960) | 10 | µmol/L | 7.11345 | 3,203,138 | 0.01718583 | 0.63918 | 0.91074 | 0.0023301 |
| [Absolute lymphocyte count](https://nopara73.github.io/LongevityWorldClock/curves/#m972) | 1.8 | 10³/µL | 0.57820 | 10,268,511 | 0.05107566 | 0.75991 | 0.88224 | 0.0006482 |
| [Lymphocyte percentage](https://nopara73.github.io/LongevityWorldClock/curves/#m1022) | 30 | % | 0.12971 | 10,268,900 | 0.03909449 | 0.62904 | 0.06868 | 0.0000072 |
| [C-reactive protein (CRP)](https://nopara73.github.io/LongevityWorldClock/curves/#m1125) | 1.2 | mg/L | 0.28205 | 3,602,579 | 0.0280081 | 0.54573 | 0.56000 | 0.0000790 |
| [Serum triglycerides without a fasting requirement](https://nopara73.github.io/LongevityWorldClock/curves/#m1235) | 133 | mg/dL | 7.57859 | 4,670,494 | 0.02667419 | 0.58710 | 0.42817 | 0.0016638 |
| [Spot urine albumin concentration](https://nopara73.github.io/LongevityWorldClock/curves/#m1239) | 6 | mg/L | 3.32810 | 10,560,720 | 0.02708953 | 0.41650 | 0.87644 | 0.0010776 |
| [Mid-arm muscle circumference (skinfold-corrected)](https://nopara73.github.io/LongevityWorldClock/curves/#m6628) | 21.717 | cm | 0.66393 | 17,812,994 | 0.02421745 | 0.59849 | 0.79248 | 0.0002497 |
| [Body adiposity index (BAI)](https://nopara73.github.io/LongevityWorldClock/curves/#m7088) | 28.238 | % estimate | 3.55067 | 8,295,894 | 0.0234027 | 0.61295 | 0.33997 | 0.0005669 |

The contributions sum to **0.039894**. See [how we handle missing readings](missing.md).

## From the score to years

The [reference table](../studies/scoring/women.json) gives 20.3926 years at a score of 0.0395 and 20.5404 years at 0.0400. Our example lies 78.7% of the way between them. Interpolating gives **20.5 reference years**. [How we built the table](years.md)

The list $\mathbf{x}$ contains each reading once. Function $g_i$ uses the readings it needs to [calculate](#calculated-values) the contribution in row $i$ of the [curve table](#how-the-curves-add-up).

```math
\begin{gathered}
\underbrace{\mathrm{LWC}_{\mathrm{women}}(\mathbf{x})}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\sum_{i=1}^{43} g_i(\mathbf{x})
\right)\,\mathrm{d}a \\[10pt]
\mathbf{x} = \left[
\begin{aligned}
\text{🩺}&\enspace\text{Mean seated diastolic pressure} \\[5pt]
\text{📏}&\enspace\text{Standing height} \\
\text{📏}&\enspace\text{Hip circumference} \\
\text{📏}&\enspace\text{Mid-thigh circumference} \\
\text{📏}&\enspace\text{Mid-upper arm circumference} \\[5pt]
\text{🗜️}&\enspace\text{Triceps skinfold} \\[5pt]
\text{✊}&\enspace\text{Maximum handgrip strength} \\[5pt]
\text{💨}&\enspace\text{Baseline FEV1} \\
\text{💨}&\enspace\text{Baseline peak expiratory flow} \\[5pt]
\text{🩸}&\enspace\text{Hemoglobin} \\
\text{🩸}&\enspace\text{Hematocrit} \\
\text{🩸}&\enspace\text{Red cell count} \\
\text{🩸}&\enspace\text{Red cell distribution width (RDW-CV)} \\
\text{🩸}&\enspace\text{White blood cell count} \\
\text{🩸}&\enspace\text{Absolute lymphocyte count} \\
\text{🩸}&\enspace\text{Lymphocyte percentage} \\
\text{🩸}&\enspace\text{Platelet count} \\
\text{🩸}&\enspace\text{Random blood glucose} \\
\text{🩸}&\enspace\text{Serum triglycerides without a fasting requirement} \\
\text{🩸}&\enspace\text{HDL cholesterol} \\
\text{🩸}&\enspace\text{Serum creatinine} \\
\text{🩸}&\enspace\text{Blood urea nitrogen} \\
\text{🩸}&\enspace\text{Serum uric acid} \\
\text{🩸}&\enspace\text{Serum albumin} \\
\text{🩸}&\enspace\text{Total serum protein} \\
\text{🩸}&\enspace\text{Alkaline phosphatase} \\
\text{🩸}&\enspace\text{Gamma-glutamyltransferase} \\
\text{🩸}&\enspace\text{Alanine aminotransferase} \\
\text{🩸}&\enspace\text{Serum chloride} \\
\text{🩸}&\enspace\text{Serum sodium} \\
\text{🩸}&\enspace\text{Serum total CO₂ (bicarbonate estimate)} \\
\text{🩸}&\enspace\text{Serum iron} \\
\text{🩸}&\enspace\text{Total iron-binding capacity} \\
\text{🩸}&\enspace\text{Serum folate} \\
\text{🩸}&\enspace\text{Total 25-hydroxyvitamin D} \\
\text{🩸}&\enspace\text{Total blood homocysteine} \\
\text{🩸}&\enspace\text{C-reactive protein} \\
\text{🩸}&\enspace\text{Glycated hemoglobin} \\
\text{🩸}&\enspace\text{Fasting plasma glucose} \\
\text{🩸}&\enspace\text{Fasting insulin} \\[5pt]
\text{🧪}&\enspace\text{Spot urine albumin} \\
\text{🧪}&\enspace\text{Spot urine creatinine}
\end{aligned}
\right]
\end{gathered}
```

Each dot shows the example profile. Each horizontal axis spans the measured range. The vertical axis runs from zero to the largest contribution in that range, separately for each curve.

![Women · All weighted curves](assets/women.svg)

Each function includes its final coefficient. [Numerical coefficients](../studies/scoring/weights.json) · [Every curve point](../research/selection/curves.jsonl) · [Reference scale and correlations](../studies/scoring/women.json)
