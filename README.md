# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2026-12-22.11)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-22.11/Longevity-World-Clock.pdf) · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/)

## Abstract

Siim Land, perhaps the healthiest human being alive, came up with his own set of health targets. Bryan Johnson, a longevity influencer, came up with his own. So did Michael Lustgarten, the most meticulous self-experimenter. Even Siim’s wife, Inka Land, has her own set of targets. XPRIZE Healthspan put $101 million behind yet another set. From individual researchers to the World Health Organization, there is little consensus on what constitutes optimal human health.

What are they all trying to measure? Health. And what are biological aging clocks supposed to measure? Health. Biological aging clocks are academia’s attempt to put a single number on the very thing everyone else is trying to optimize. So why isn’t everyone just picking a biological aging clock and trying to beat it? What’s with all the individual lab targets, fitness tests and whatnot? **There’s a remarkable disconnect between academia and practice. The Longevity World Clock aims to close this gap.**

Whereas most biological aging clocks start with the biomarkers available in a particular dataset, we approach biological age estimation as a biomarker discovery problem. We set out to inventory *all the ways a human being can be measured.* We systematically evaluate their individual and combined predictive value for all-cause mortality.\
**Our ultimate ambition is to develop a biological aging clock worth optimizing for.**

## [Men · 13 inputs](docs/men.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Mean systolic blood pressure}) + f_{2}(\text{Waist circumference}) \\
&{}+ f_{3}(\text{Forced expiratory volume in one second}) \\
&{}+ f_{4}(\text{Peak expiratory flow}) + f_{5}(\text{Glycated hemoglobin}) \\
&{}+ f_{6}(\text{Red cell distribution width}) \\
&{}+ f_{7}(\text{Urine albumin-to-creatinine ratio}) + f_{8}(\text{Serum albumin}) \\
&{}+ f_{9}(\text{C-reactive protein}) + f_{10}(\text{Mid-arm muscle circumference}) \\
&{}+ f_{11}(\text{Waist-to-thigh ratio})
\end{aligned}
\right)\,\mathrm{d}a
```

## [Women · 14 inputs](docs/women.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) + g_{2}(\text{Waist circumference}) \\
&{}+ g_{3}(\text{Forced expiratory volume in one second}) \\
&{}+ g_{4}(\text{Peak expiratory flow}) + g_{5}(\text{Fasting plasma glucose}) \\
&{}+ g_{6}(\text{Fasting triglycerides}) + g_{7}(\text{Red cell distribution width}) \\
&{}+ g_{8}(\text{Urine albumin-to-creatinine ratio}) + g_{9}(\text{Serum albumin}) \\
&{}+ g_{10}(\text{Erythrocyte sedimentation rate}) + g_{11}(\text{C-reactive protein}) \\
&{}+ g_{12}(\text{Blood cadmium}) + g_{13}(\text{Triglyceride-glucose index}) \\
&{}+ g_{14}(\text{Waist-to-thigh ratio}) + g_{15}(\text{Lipid accumulation product}) \\
&{}+ g_{16}(\text{Triglyceride-glucose index times waist})
\end{aligned}
\right)\,\mathrm{d}a
```

## Steps to reproduce

### What qualifies as a biomarker?

1. [Inventory all the ways a human being can be measured](docs/inventory.md)<br>We consider ~1.2 billion possible ways a human being can be described. Of these, we identify 9,691 as relevant.
2. [Decide what qualifies as a biomarker](docs/filters.md)<br>We eliminate duplicates, remove subjective assessments and replace qualitative concepts with measurable quantities wherever possible. 6,971 biomarkers remain.

### What makes a worthwhile target?

3. [Eliminate measurements that require chronological age](docs/age-dependency.md)<br>Most second-generation aging clocks we reviewed use chronological age as an input. If we’re trying to measure how old you are biologically, telling the clock how old you are chronologically gives it part of the answer. We therefore exclude age-dependent biomarkers. [6,873 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#step-3/kept) remain.
4. [Eliminate measurements of behavior](docs/behavior.md)<br>How often you exercise is a measure of behavior. How fit you are is a measure of its outcome. We’re interested in the latter. [6,718 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#step-4/kept) remain.
5. [Eliminate practically immutable measurements](docs/modifiability.md)<br>We want targets we can actually do something about. [6,304 biomarkers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.11#step-5/kept) remain.
6. [Eliminate inaccessible measurements](docs/access.md)

### What makes a credible target?

7. [Require recognition in guidelines or recommendations](docs/recognition.md)
8. [Require a dedicated systematic review or meta-analysis](docs/reviews.md)

### What makes an aging biomarker?

9. [Acquire sufficient age and mortality data](docs/surveys.md)
10. [Require a consistent age-related trend](docs/trajectories.md)
11. [Require that trend to be unambiguously unfavorable](docs/direction.md)
12. [Require mortality prediction among peers](docs/screen.md)

### How do we build the clock?

13. [Count the readings behind each biomarker](docs/model.md)
14. [Estimate missing measurements and check the estimates](docs/missing.md)
15. [Group biomarkers that carry similar information](docs/groups.md)
16. [Fit a score that ranks mortality risk](docs/ranking.md)
17. [Find how few readings keep 95% of the gain over chance](docs/panel.md)
18. [Check for U-shaped curves and plateaus](docs/risk-curves.md)
19. [Test the equations on people held out of training](docs/performance.md)
20. [Convert the mortality score to years](docs/years.md)
