# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2027-01-02.3)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2027-01-02.3/Longevity-World-Clock.pdf) · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/) · [Interactive Guide](https://nopara73.github.io/LongevityWorldClock/curves/#guide)

## Abstract

Siim Land, perhaps the healthiest human being alive, came up with his own set of health targets. Bryan Johnson, a longevity influencer, came up with his own. So did Michael Lustgarten, the most meticulous self-experimenter. Even Siim’s wife, Inka Land, has her own set of targets. XPRIZE Healthspan put $101 million behind yet another set. From individual researchers to the World Health Organization, there is little consensus on what constitutes optimal human health.

What are they all trying to measure? Health. And what are biological aging clocks supposed to measure? Health. Biological aging clocks are academia’s attempt to put a single number on the very thing everyone else is trying to optimize. So why isn’t everyone just picking a biological aging clock and trying to beat it? What’s with all the individual lab targets, fitness tests and whatnot? **There’s a remarkable disconnect between academia and practice. The Longevity World Clock aims to close this gap.**

Whereas most biological aging clocks start with the biomarkers available in a particular dataset, we approach biological age estimation as a biomarker discovery problem. We set out to inventory *all the ways a human being can be measured.* We systematically evaluate their individual and combined predictive value for all-cause mortality.\
**Our ultimate ambition is to develop a biological aging clock worth optimizing for.**

## [Men · 40 inputs](docs/men.md)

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

## [Women · 43 inputs](docs/women.md)

```math
\begin{gathered}
\underbrace{\mathrm{LWC}_{\mathrm{women}}(\mathbf{x})}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\sum_{i=1}^{45} g_i(\mathbf{x})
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
\text{💨}&\enspace\text{Baseline forced vital capacity} \\
\text{💨}&\enspace\text{Baseline peak expiratory flow} \\[5pt]
\text{🩸}&\enspace\text{Hemoglobin} \\
\text{🩸}&\enspace\text{Hematocrit} \\
\text{🩸}&\enspace\text{Red cell count} \\
\text{🩸}&\enspace\text{Red cell distribution width (RDW-CV)} \\
\text{🩸}&\enspace\text{White blood cell count} \\
\text{🩸}&\enspace\text{Absolute lymphocyte count} \\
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
\text{🩸}&\enspace\text{Total bilirubin} \\
\text{🩸}&\enspace\text{Serum chloride} \\
\text{🩸}&\enspace\text{Serum total CO₂ (bicarbonate estimate)} \\
\text{🩸}&\enspace\text{Serum iron} \\
\text{🩸}&\enspace\text{Total iron-binding capacity} \\
\text{🩸}&\enspace\text{Serum folate} \\
\text{🩸}&\enspace\text{Total 25-hydroxyvitamin D} \\
\text{🩸}&\enspace\text{Total blood homocysteine} \\
\text{🩸}&\enspace\text{C-reactive protein} \\
\text{🩸}&\enspace\text{Glycated hemoglobin} \\
\text{🩸}&\enspace\text{Serum C-peptide} \\
\text{🩸}&\enspace\text{Fasting plasma glucose} \\
\text{🩸}&\enspace\text{Fasting insulin} \\[5pt]
\text{🧪}&\enspace\text{Spot urine albumin} \\
\text{🧪}&\enspace\text{Spot urine creatinine}
\end{aligned}
\right]
\end{gathered}
```

## Steps to reproduce

### What qualifies as a biomarker?

1. [Inventory all the ways a human being can be measured](docs/inventory.md)<br>We consider ~1.2 billion possible ways a human being can be described. Of these, we identify [4,320](https://nopara73.github.io/LongevityWorldClock/curves/#inventory/individual) as relevant.
2. [Decide what qualifies as a biomarker](docs/filters.md)<br>We eliminate duplicates, remove subjective assessments and replace qualitative concepts with measurable quantities wherever possible. [2,458 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-2/kept) remain.

### What makes a worthwhile target?

3. [Eliminate measurements that require chronological age](docs/age-dependency.md)<br>Most second-generation aging clocks we reviewed use chronological age as an input. If we’re trying to measure how old you are biologically, telling the clock how old you are chronologically gives it part of the answer. We therefore exclude age-dependent biomarkers. [2,355 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-3/kept) remain.
4. [Eliminate measurements of personal history](docs/personal-history.md)<br>We want to know what shape you’re in, regardless of how you got there. [2,320 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-4/kept) remain.
5. [Eliminate measurements of progression](docs/progression.md)<br>We want to know what shape you’re in, regardless of whether you’re getting better or worse. [2,283 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-5/kept) remain.
6. [Eliminate measurements of volition](docs/behavior.md)<br>You can walk faster simply by deciding to. You cannot increase your maximum walking speed the same way. We exclude measurements that can be improved by an act of will alone. [1,998 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-6/kept) remain.
7. [Eliminate practically immutable measurements](docs/modifiability.md)<br>We want targets we can actually do something about. [1,687 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-7/kept) remain.
8. [Eliminate inaccessible measurements](docs/access.md)<br>We want measurements that are widely available. To make this less arbitrary, we use routine bloodwork as our benchmark for accessibility. [478 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-8/kept) remain.

### What makes a credible target?

9. [Require a recommended use](docs/recognition.md)<br>We excluded measurements with no documented recommendation for their use. [355 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-9/kept) remain.
10. [Require a dedicated systematic review or meta-analysis](docs/reviews.md)<br>We want well-researched biomarkers. We use the existence of a dedicated systematic review or meta-analysis as a proxy for that. [242 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-10/kept) remain.

### What makes a longevity biomarker?

11. [Acquire age and mortality data](docs/surveys.md)<br>We need to know each person’s age and sex at the time of measurement, how long they were followed and whether they died during that period. [160 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-11/kept) remain.
12. [Acquire repeatability data](docs/repeatability.md)<br>To find out how much a reading varies from day to day, we need people who took the same test twice. [103 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-12/kept) remain.
13. [Require predictive value for mortality](docs/screen.md)<br>We can argue endlessly about what constitutes good health. Death leaves considerably less room for interpretation. [96 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/kept) remain.
14. [Exclude conflicts with recommendations](docs/direction.md)<br>A better score shouldn’t come from going against a recommendation or losing physical capacity. We check each biomarker and every input in its formula. [56 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept) remain.
15. [Eliminate biomarkers that undermine clock repeatability](docs/finalists.md)<br>If your health hasn’t changed, your biological age shouldn’t either. [54 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-15/kept) remain.

### How do we build the clock?

16. [Compare ways to combine the mortality curves](docs/model.md)
17. [Estimate the contributions of missing readings](docs/missing.md)
18. [Put the mortality curves on a common scale](docs/groups.md)
19. [Discount information the curves share](docs/ranking.md)
20. [Optimize the clock for repeatability](docs/stability.md)
21. [Distribute influence across biomarkers](docs/influence.md)<br>We want the clock to reflect your overall health without any single measurement having disproportionate influence. [53 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-21/kept) remain.
22. [Estimate uncertainty from missing readings](docs/risk-curves.md)
23. [Test the equations on people held out of training](docs/performance.md)
24. [Convert the mortality score to years](docs/years.md)

## Opportunities for individualization

Three steps in particular lend themselves to personalization.

- **[Step 8 — Accessibility](docs/access.md).** If you already get an annual DEXA scan, you have little reason to exclude it.
- **[Step 9 — Recommendations](docs/recognition.md).** You may be familiar with guidelines and recommendations we overlooked.
- **[Step 11 — Databases](docs/surveys.md).** If you have access to better data, you might be able to identify better targets.

Just point your clanker at this repository, tell it what you’d change and let it get to work.
