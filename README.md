# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2026-12-27.7)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-27.7/Longevity-World-Clock.pdf) · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/)

## Abstract

Siim Land, perhaps the healthiest human being alive, came up with his own set of health targets. Bryan Johnson, a longevity influencer, came up with his own. So did Michael Lustgarten, the most meticulous self-experimenter. Even Siim’s wife, Inka Land, has her own set of targets. XPRIZE Healthspan put $101 million behind yet another set. From individual researchers to the World Health Organization, there is little consensus on what constitutes optimal human health.

What are they all trying to measure? Health. And what are biological aging clocks supposed to measure? Health. Biological aging clocks are academia’s attempt to put a single number on the very thing everyone else is trying to optimize. So why isn’t everyone just picking a biological aging clock and trying to beat it? What’s with all the individual lab targets, fitness tests and whatnot? **There’s a remarkable disconnect between academia and practice. The Longevity World Clock aims to close this gap.**

Whereas most biological aging clocks start with the biomarkers available in a particular dataset, we approach biological age estimation as a biomarker discovery problem. We set out to inventory *all the ways a human being can be measured.* We systematically evaluate their individual and combined predictive value for all-cause mortality.\
**Our ultimate ambition is to develop a biological aging clock worth optimizing for.**

## [Men · 20 inputs](docs/men.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Mean systolic blood pressure}) + f_{2}(\text{Resting pulse}) \\
&{}+ f_{3}(\text{Upper arm circumference}) + f_{4}(\text{Peak expiratory flow}) \\
&{}+ f_{5}(\text{Glycated hemoglobin}) + f_{6}(\text{Hematocrit}) \\
&{}+ f_{7}(\text{Red cell count}) + f_{8}(\text{Mean corpuscular volume}) \\
&{}+ f_{9}(\text{Red cell distribution width}) + f_{10}(\text{White cell count}) \\
&{}+ f_{11}(\text{Blood urea nitrogen}) + f_{12}(\text{Total calcium}) \\
&{}+ f_{13}(\text{Urine albumin-to-creatinine ratio}) \\
&{}+ f_{14}(\text{Alkaline phosphatase}) + f_{15}(\text{Serum albumin}) \\
&{}+ f_{16}(\text{Total protein}) + f_{17}(\text{Gamma-glutamyltransferase}) \\
&{}+ f_{18}(\text{Rate-corrected QT interval}) + f_{19}(\text{QT interval}) \\
&{}+ f_{20}(\text{C-reactive protein}) + f_{21}(\text{Spot urine albumin}) \\
&{}+ f_{22}(\text{Albumin-adjusted calcium})
\end{aligned}
\right)\,\mathrm{d}a
```

## [Women · 25 inputs](docs/women.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) \\
&{}+ g_{2}(\text{Mean seated diastolic pressure}) + g_{3}(\text{Resting pulse}) \\
&{}+ g_{4}(\text{Upper arm circumference}) + g_{5}(\text{Peak expiratory flow}) \\
&{}+ g_{6}(\text{HDL cholesterol}) + g_{7}(\text{Hemoglobin}) \\
&{}+ g_{8}(\text{Hematocrit}) + g_{9}(\text{Red cell count}) \\
&{}+ g_{10}(\text{Mean corpuscular volume}) \\
&{}+ g_{11}(\text{Mean corpuscular hemoglobin}) \\
&{}+ g_{12}(\text{Mean corpuscular hemoglobin concentration}) \\
&{}+ g_{13}(\text{Red cell distribution width}) + g_{14}(\text{White cell count}) \\
&{}+ g_{15}(\text{Blood urea nitrogen}) \\
&{}+ g_{16}(\text{Urine albumin-to-creatinine ratio}) \\
&{}+ g_{17}(\text{Alkaline phosphatase}) + g_{18}(\text{Serum albumin}) \\
&{}+ g_{19}(\text{Gamma-glutamyltransferase}) + g_{20}(\text{Serum iron}) \\
&{}+ g_{21}(\text{Total 25-hydroxyvitamin D}) \\
&{}+ g_{22}(\text{Erythrocyte sedimentation rate}) + g_{23}(\text{Triceps skinfold}) \\
&{}+ g_{24}(\text{Serum uric acid}) + g_{25}(\text{Serum glucose}) \\
&{}+ g_{26}(\text{Absolute lymphocyte count}) + g_{27}(\text{C-reactive protein}) \\
&{}+ g_{28}(\text{Spot urine albumin}) + g_{29}(\text{Mid-arm muscle circumference}) \\
&{}+ g_{30}(\text{Onodera prognostic nutritional index}) \\
&{}+ g_{31}(\text{Pulse pressure})
\end{aligned}
\right)\,\mathrm{d}a
```

## Steps to reproduce

[Steps 1–13](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#inventory) report the current screening ([PDF](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/paper.pdf)). The equations above and Steps 14–22 use the [v2026-12-27.7 screening](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-27.7/docs/screen.md).

### What qualifies as a biomarker?

1. [Inventory all the ways a human being can be measured](docs/inventory.md)<br>We consider ~1.2 billion possible ways a human being can be described. Of these, we identify [4,272](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#inventory/individual) as relevant.
2. [Decide what qualifies as a biomarker](docs/filters.md)<br>We eliminate duplicates, remove subjective assessments and replace qualitative concepts with measurable quantities wherever possible. [2,417 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-2/kept) remain.

### What makes a worthwhile target?

3. [Eliminate measurements that require chronological age](docs/age-dependency.md)<br>Most second-generation aging clocks we reviewed use chronological age as an input. If we’re trying to measure how old you are biologically, telling the clock how old you are chronologically gives it part of the answer. We therefore exclude age-dependent biomarkers. [2,316 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-3/kept) remain.
4. [Eliminate measurements of personal history](docs/personal-history.md)<br>We want to know what shape you’re in, regardless of how you got there. [2,282 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-4/kept) remain.
5. [Eliminate measurements of progression](docs/progression.md)<br>We want to know what shape you’re in, regardless of whether you’re getting better or worse. [2,245 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-5/kept) remain.
6. [Eliminate measurements of volition](docs/behavior.md)<br>You can walk faster simply by deciding to. You cannot increase your maximum walking speed the same way. We exclude measurements that can be improved by an act of will alone. [1,960 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-6/kept) remain.
7. [Eliminate practically immutable measurements](docs/modifiability.md)<br>We want targets we can actually do something about. [1,649 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-7/kept) remain.
8. [Eliminate inaccessible measurements](docs/access.md)<br>We want measurements that are widely available. To make this less arbitrary, we use routine bloodwork as our benchmark for accessibility. [442 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-8/kept) remain.

### What makes a credible target?

9. [Require a recommended use](docs/recognition.md)<br>We excluded measurements with no documented recommendation for their use. [335 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-9/kept) remain.
10. [Require a dedicated systematic review or meta-analysis](docs/reviews.md)<br>We want well-researched biomarkers. We use the existence of a dedicated systematic review or meta-analysis as a proxy for that. [239 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-10/kept) remain.

### What makes a longevity biomarker?

11. [Acquire age and mortality data](docs/surveys.md)<br>We need to know each person’s age and sex at the time of measurement, how long they were followed and whether they died during that period. [161 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-11/kept) remain.
12. [Require predictive value for mortality](docs/screen.md)<br>We can argue endlessly about what constitutes good health. Death leaves considerably less room for interpretation. [106 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-12/kept) remain.
13. [Exclude conflicts with recommendations](docs/direction.md)<br>We exclude a relationship if any of our 99 sources recommends moving in the opposite direction. [102 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-13/kept) remain.
14. [Eliminate unreliable measurements](docs/repeatability.md)<br>If your health hasn’t changed, your biological age shouldn’t either. [34 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#step-14/kept) remain.

### How do we build the clock?

We fitted the published equations using the candidates from Step 13.

15. [Count the readings behind each biomarker](docs/model.md)
16. [Estimate missing measurements and check the estimates](docs/missing.md)
17. [Group biomarkers that carry similar information](docs/groups.md)
18. [Fit a score that ranks mortality risk](docs/ranking.md)
19. [Find how few readings keep 95% of the gain over chance](docs/panel.md)
20. [Check for U-shaped curves and plateaus](docs/risk-curves.md)
21. [Test the equations on people held out of training](docs/performance.md)
22. [Convert the mortality score to years](docs/years.md)

## Opportunities for individualization

Three steps in particular lend themselves to personalization.

- **[Step 8 — Accessibility](docs/access.md).** If you already get an annual DEXA scan, you have little reason to exclude it.
- **[Step 9 — Recommendations](docs/recognition.md).** You may be familiar with guidelines and recommendations we overlooked.
- **[Step 11 — Databases](docs/surveys.md).** If you have access to better data, you might be able to identify better targets.

Just point your clanker at this repository, tell it what you’d change and let it get to work.
