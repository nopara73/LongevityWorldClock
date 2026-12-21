# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2026-12-21.11)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.11/Longevity-World-Clock.pdf) · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/)

## Abstract

Siim Land, perhaps the healthiest human being alive, came up with his own set of health targets. Bryan Johnson, a longevity influencer, came up with his own. So did Michael Lustgarten, the most meticulous self-experimenter. XPRIZE Healthspan put $101 million behind yet another set of targets. Dr. Brad Stanfield, Peter Attia, Andrew Huberman, the WHO, the American Heart Association, every committee ever assembled to tell us how to be healthy—everyone has their own set of targets.

What are they all trying to measure? Health. And what are biological aging clocks supposed to measure? Health. Biological aging clocks are academia’s attempt to put a single number on the very thing everyone else is trying to optimize. So why isn’t everyone just picking a biological aging clock and trying to beat it? What’s with all the individual lab targets, fitness tests and whatnot? **There’s a remarkable disconnect between academia and practice. The Longevity World Clock aims to close this gap.**

Whereas most biological aging clocks start with the biomarkers available in a particular dataset, we approach biological age estimation as a biomarker discovery problem. We set out to inventory *all the ways a human being can be measured.* We systematically evaluate their individual and combined predictive value for all-cause mortality.\
**Our ultimate ambition is to develop a biological aging clock worth optimizing for.**

## [Men · 15 inputs](docs/men.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Mean systolic blood pressure}) + f_{2}(\text{Waist circumference}) \\
&{}+ f_{3}(\text{Handgrip strength}) + f_{4}(\text{Sleep regularity index}) \\
&{}+ f_{5}(\text{Forced expiratory volume in one second}) \\
&{}+ f_{6}(\text{Peak expiratory flow}) + f_{7}(\text{Glycated hemoglobin}) \\
&{}+ f_{8}(\text{Red cell distribution width}) + f_{9}(\text{Serum cystatin C}) \\
&{}+ f_{10}(\text{Urine albumin-to-creatinine ratio}) + f_{11}(\text{Serum albumin}) \\
&{}+ f_{12}(\text{C-reactive protein}) + f_{13}(\text{Mean gum attachment loss}) \\
&{}+ f_{14}(\text{Relative grip strength}) + f_{15}(\text{Weight-adjusted waist index})
\end{aligned}
\right)\,\mathrm{d}a
```

## [Women · 9 inputs](docs/women.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Waist circumference}) + g_{2}(\text{Peak expiratory flow}) \\
&{}+ g_{3}(\text{Fasting plasma glucose}) + g_{4}(\text{Red cell distribution width}) \\
&{}+ g_{5}(\text{Urine albumin-to-creatinine ratio}) + g_{6}(\text{Serum albumin}) \\
&{}+ g_{7}(\text{Mean gum attachment loss}) + g_{8}(\text{Waist-to-thigh ratio})
\end{aligned}
\right)\,\mathrm{d}a
```

## Steps to reproduce

1. [Inventory all the ways a human being can be measured](docs/inventory.md)
2. [Define and screen measurements](docs/filters.md)
3. [Apply the access, evidence and actionability rules](docs/access.md)
4. [Link surveys and inspect age curves](docs/surveys.md)
5. [Test mortality rankings within age groups](docs/screen.md)
6. [Select sparse panels and tune each biomarker curve](docs/model.md)
7. [Reproduce the held-out comparisons](docs/reproduce.md)
8. [Convert scores to years using age-informed reference distributions](docs/years.md)
