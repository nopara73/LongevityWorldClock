# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2026-12-30.1)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-30.1/Longevity-World-Clock.pdf) · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/) · [Interactive Guide](https://nopara73.github.io/LongevityWorldClock/curves/#guide)

## Abstract

Siim Land, perhaps the healthiest human being alive, came up with his own set of health targets. Bryan Johnson, a longevity influencer, came up with his own. So did Michael Lustgarten, the most meticulous self-experimenter. Even Siim’s wife, Inka Land, has her own set of targets. XPRIZE Healthspan put $101 million behind yet another set. From individual researchers to the World Health Organization, there is little consensus on what constitutes optimal human health.

What are they all trying to measure? Health. And what are biological aging clocks supposed to measure? Health. Biological aging clocks are academia’s attempt to put a single number on the very thing everyone else is trying to optimize. So why isn’t everyone just picking a biological aging clock and trying to beat it? What’s with all the individual lab targets, fitness tests and whatnot? **There’s a remarkable disconnect between academia and practice. The Longevity World Clock aims to close this gap.**

Whereas most biological aging clocks start with the biomarkers available in a particular dataset, we approach biological age estimation as a biomarker discovery problem. We set out to inventory *all the ways a human being can be measured.* We systematically evaluate their individual and combined predictive value for all-cause mortality.\
**Our ultimate ambition is to develop a biological aging clock worth optimizing for.**

## [Men · 43 inputs](docs/men.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{🩺}\enspace\text{Mean systolic blood pressure}) \\
{}+{}&f_{2}(\text{🩺}\enspace\text{Mean seated diastolic pressure}) \\
{}+{}&f_{3}(\text{⌚}\enspace\text{Resting pulse}) \\
{}+{}&f_{4}(\text{📏}\enspace\text{Hip circumference}) \\
{}+{}&f_{5}(\text{📏}\enspace\text{Mid-upper arm circumference}) \\
{}+{}&f_{6}(\text{📏}\enspace\text{Mid-thigh circumference}) \\
{}+{}&f_{34}(\text{🗜️}\enspace\text{Triceps skinfold}) \\
{}+{}&f_{44}(\text{📏}\enspace\text{🗜️}\enspace\text{Mid-arm muscle circumference}) \\
{}+{}&f_{7}(\text{✊}\enspace\text{Maximum handgrip strength}) \\
{}+{}&f_{45}(\text{✊}\enspace\text{Combined handgrip strength}) \\
{}+{}&f_{8}(\text{💨}\enspace\text{Forced expiratory volume in one second}) \\
{}+{}&f_{9}(\text{💨}\enspace\text{Forced vital capacity}) \\
{}+{}&f_{10}(\text{💨}\enspace\text{Baseline peak expiratory flow}) \\
{}+{}&f_{33}(\text{👁️}\enspace\text{Simple visual reaction time}) \\
{}+{}&f_{11}(\text{🩸}\enspace\text{Glycated hemoglobin}) \\
{}+{}&f_{12}(\text{🩸}\enspace\text{HDL cholesterol}) \\
{}+{}&f_{13}(\text{🩸}\enspace\text{Hemoglobin}) \\
{}+{}&f_{14}(\text{🩸}\enspace\text{Hematocrit}) \\
{}+{}&f_{15}(\text{🩸}\enspace\text{Red cell count}) \\
{}+{}&f_{16}(\text{🩸}\enspace\text{Red cell distribution width (CV)}) \\
{}+{}&f_{17}(\text{🩸}\enspace\text{Platelet count}) \\
{}+{}&f_{18}(\text{🩸}\enspace\text{Serum creatinine}) \\
{}+{}&f_{19}(\text{🩸}\enspace\text{Blood urea nitrogen}) \\
{}+{}&f_{20}(\text{🩸}\enspace\text{Serum potassium}) \\
{}+{}&f_{21}(\text{🩸}\enspace\text{Serum chloride}) \\
{}+{}&f_{23}(\text{🩸}\enspace\text{Alkaline phosphatase}) \\
{}+{}&f_{24}(\text{🩸}\enspace\text{Total bilirubin}) \\
{}+{}&f_{25}(\text{🩸}\enspace\text{Serum albumin}) \\
{}+{}&f_{26}(\text{🩸}\enspace\text{Total serum protein}) \\
{}+{}&f_{27}(\text{🩸}\enspace\text{Ferritin}) \\
{}+{}&f_{28}(\text{🩸}\enspace\text{Serum iron}) \\
{}+{}&f_{29}(\text{🩸}\enspace\text{Total iron-binding capacity}) \\
{}+{}&f_{30}(\text{🩸}\enspace\text{Transferrin saturation}) \\
{}+{}&f_{31}(\text{🩸}\enspace\text{Vitamin B12}) \\
{}+{}&f_{32}(\text{🩸}\enspace\text{Serum folate}) \\
{}+{}&f_{35}(\text{🩸}\enspace\text{Serum C-peptide}) \\
{}+{}&f_{36}(\text{🩸}\enspace\text{Phosphorus}) \\
{}+{}&f_{37}(\text{🩸}\enspace\text{Serum uric acid}) \\
{}+{}&f_{38}(\text{🩸}\enspace\text{Random blood glucose}) \\
{}+{}&f_{39}(\text{🩸}\enspace\text{Total blood homocysteine}) \\
{}+{}&f_{40}(\text{🩸}\enspace\text{Absolute lymphocyte count}) \\
{}+{}&f_{41}(\text{🩸}\enspace\text{Lymphocyte percentage}) \\
{}+{}&f_{42}(\text{🩸}\enspace\text{C-reactive protein}) \\
{}+{}&f_{22}(\text{🧪}\enspace\text{Spot urine albumin-to-creatinine ratio}) \\
{}+{}&f_{43}(\text{🧪}\enspace\text{Spot urine albumin})
\end{aligned}
\right)\,\mathrm{d}a
```

## [Women · 46 inputs](docs/women.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{🩺}\enspace\text{Mean seated diastolic pressure}) \\
{}+{}&g_{2}(\text{📏}\enspace\text{Hip circumference}) \\
{}+{}&g_{3}(\text{📏}\enspace\text{Mid-upper arm circumference}) \\
{}+{}&g_{4}(\text{📏}\enspace\text{Mid-thigh circumference}) \\
{}+{}&g_{48}(\text{📏}\enspace\text{Body adiposity index}) \\
{}+{}&g_{34}(\text{🗜️}\enspace\text{Triceps skinfold}) \\
{}+{}&g_{47}(\text{📏}\enspace\text{🗜️}\enspace\text{Mid-arm muscle circumference}) \\
{}+{}&g_{5}(\text{✊}\enspace\text{Maximum handgrip strength}) \\
{}+{}&g_{6}(\text{💨}\enspace\text{Forced expiratory volume in one second}) \\
{}+{}&g_{7}(\text{💨}\enspace\text{Forced vital capacity}) \\
{}+{}&g_{8}(\text{💨}\enspace\text{Baseline peak expiratory flow}) \\
{}+{}&g_{9}(\text{🩸}\enspace\text{Fasting plasma glucose}) \\
{}+{}&g_{10}(\text{🩸}\enspace\text{Glycated hemoglobin}) \\
{}+{}&g_{11}(\text{🩸}\enspace\text{HDL cholesterol}) \\
{}+{}&g_{12}(\text{🩸}\enspace\text{Hemoglobin}) \\
{}+{}&g_{13}(\text{🩸}\enspace\text{Hematocrit}) \\
{}+{}&g_{14}(\text{🩸}\enspace\text{Red cell count}) \\
{}+{}&g_{15}(\text{🩸}\enspace\text{Red cell distribution width (CV)}) \\
{}+{}&g_{16}(\text{🩸}\enspace\text{Platelet count}) \\
{}+{}&g_{17}(\text{🩸}\enspace\text{White blood cell count}) \\
{}+{}&g_{18}(\text{🩸}\enspace\text{Serum creatinine}) \\
{}+{}&g_{19}(\text{🩸}\enspace\text{Blood urea nitrogen}) \\
{}+{}&g_{20}(\text{🩸}\enspace\text{Serum potassium}) \\
{}+{}&g_{21}(\text{🩸}\enspace\text{Serum chloride}) \\
{}+{}&g_{23}(\text{🩸}\enspace\text{Alkaline phosphatase}) \\
{}+{}&g_{24}(\text{🩸}\enspace\text{Total bilirubin}) \\
{}+{}&g_{25}(\text{🩸}\enspace\text{Serum albumin}) \\
{}+{}&g_{26}(\text{🩸}\enspace\text{Total serum protein}) \\
{}+{}&g_{27}(\text{🩸}\enspace\text{Gamma-glutamyltransferase}) \\
{}+{}&g_{28}(\text{🩸}\enspace\text{Ferritin}) \\
{}+{}&g_{29}(\text{🩸}\enspace\text{Serum iron}) \\
{}+{}&g_{30}(\text{🩸}\enspace\text{Total iron-binding capacity}) \\
{}+{}&g_{31}(\text{🩸}\enspace\text{Transferrin saturation}) \\
{}+{}&g_{32}(\text{🩸}\enspace\text{Total 25-hydroxyvitamin D}) \\
{}+{}&g_{33}(\text{🩸}\enspace\text{Serum folate}) \\
{}+{}&g_{35}(\text{🩸}\enspace\text{Serum C-peptide}) \\
{}+{}&g_{36}(\text{🩸}\enspace\text{Phosphorus}) \\
{}+{}&g_{37}(\text{🩸}\enspace\text{Serum uric acid}) \\
{}+{}&g_{38}(\text{🩸}\enspace\text{Fasting insulin}) \\
{}+{}&g_{39}(\text{🩸}\enspace\text{Random blood glucose}) \\
{}+{}&g_{40}(\text{🩸}\enspace\text{Total blood homocysteine}) \\
{}+{}&g_{41}(\text{🩸}\enspace\text{Absolute lymphocyte count}) \\
{}+{}&g_{42}(\text{🩸}\enspace\text{Lymphocyte percentage}) \\
{}+{}&g_{43}(\text{🩸}\enspace\text{C-reactive protein}) \\
{}+{}&g_{44}(\text{🩸}\enspace\text{Random serum triglycerides}) \\
{}+{}&g_{46}(\text{🩸}\enspace\text{VLDL cholesterol estimated from fasting triglycerides}) \\
{}+{}&g_{22}(\text{🧪}\enspace\text{Spot urine albumin-to-creatinine ratio}) \\
{}+{}&g_{45}(\text{🧪}\enspace\text{Spot urine albumin})
\end{aligned}
\right)\,\mathrm{d}a
```

## Steps to reproduce

### What qualifies as a biomarker?

1. [Inventory all the ways a human being can be measured](docs/inventory.md)<br>We consider ~1.2 billion possible ways a human being can be described. Of these, we identify [4,301](https://nopara73.github.io/LongevityWorldClock/curves/#inventory/individual) as relevant.
2. [Decide what qualifies as a biomarker](docs/filters.md)<br>We eliminate duplicates, remove subjective assessments and replace qualitative concepts with measurable quantities wherever possible. [2,446 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-2/kept) remain.

### What makes a worthwhile target?

3. [Eliminate measurements that require chronological age](docs/age-dependency.md)<br>Most second-generation aging clocks we reviewed use chronological age as an input. If we’re trying to measure how old you are biologically, telling the clock how old you are chronologically gives it part of the answer. We therefore exclude age-dependent biomarkers. [2,343 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-3/kept) remain.
4. [Eliminate measurements of personal history](docs/personal-history.md)<br>We want to know what shape you’re in, regardless of how you got there. [2,308 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-4/kept) remain.
5. [Eliminate measurements of progression](docs/progression.md)<br>We want to know what shape you’re in, regardless of whether you’re getting better or worse. [2,271 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-5/kept) remain.
6. [Eliminate measurements of volition](docs/behavior.md)<br>You can walk faster simply by deciding to. You cannot increase your maximum walking speed the same way. We exclude measurements that can be improved by an act of will alone. [1,986 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-6/kept) remain.
7. [Eliminate practically immutable measurements](docs/modifiability.md)<br>We want targets we can actually do something about. [1,675 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-7/kept) remain.
8. [Eliminate inaccessible measurements](docs/access.md)<br>We want measurements that are widely available. To make this less arbitrary, we use routine bloodwork as our benchmark for accessibility. [466 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-8/kept) remain.

### What makes a credible target?

9. [Require a recommended use](docs/recognition.md)<br>We excluded measurements with no documented recommendation for their use. [356 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-9/kept) remain.
10. [Require a dedicated systematic review or meta-analysis](docs/reviews.md)<br>We want well-researched biomarkers. We use the existence of a dedicated systematic review or meta-analysis as a proxy for that. [242 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-10/kept) remain.

### What makes a longevity biomarker?

11. [Acquire age and mortality data](docs/surveys.md)<br>We need to know each person’s age and sex at the time of measurement, how long they were followed and whether they died during that period. [161 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-11/kept) remain.
12. [Require predictive value for mortality](docs/screen.md)<br>We can argue endlessly about what constitutes good health. Death leaves considerably less room for interpretation. [116 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-12/kept) remain.
13. [Exclude conflicts with recommendations](docs/direction.md)<br>A better score shouldn’t come from going against a recommendation or losing physical capacity. We check each biomarker and every input in its formula. [75 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-13/kept) remain.
14. [Eliminate unreliable measurements](docs/repeatability.md)<br>If your health hasn’t changed, your biological age shouldn’t either. [53 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept) remain.

### How do we build the clock?

Both clocks require every biomarker and every input to pass Step 14.

15. [Compare ways to combine the mortality curves](docs/model.md)
16. [Estimate the contributions of missing readings](docs/missing.md)
17. [Put the mortality curves on a common scale](docs/groups.md)
18. [Discount information the curves share](docs/ranking.md)
19. [Find how few readings keep 95% of the gain over chance](docs/panel.md)
20. [Estimate uncertainty from missing readings](docs/risk-curves.md)
21. [Test the equations on people held out of training](docs/performance.md)
22. [Convert the mortality score to years](docs/years.md)

## Opportunities for individualization

Three steps in particular lend themselves to personalization.

- **[Step 8 — Accessibility](docs/access.md).** If you already get an annual DEXA scan, you have little reason to exclude it.
- **[Step 9 — Recommendations](docs/recognition.md).** You may be familiar with guidelines and recommendations we overlooked.
- **[Step 11 — Databases](docs/surveys.md).** If you have access to better data, you might be able to identify better targets.

Just point your clanker at this repository, tell it what you’d change and let it get to work.
