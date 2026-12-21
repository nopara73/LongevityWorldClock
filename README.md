# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2026-12-21.12)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.12/Longevity-World-Clock.pdf) · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/)

## Abstract

Siim Land, perhaps the healthiest human being alive, came up with his own set of health targets. Bryan Johnson, a longevity influencer, came up with his own. So did Michael Lustgarten, the most meticulous self-experimenter. XPRIZE Healthspan put $101 million behind yet another set of targets. Dr. Brad Stanfield, Peter Attia, Andrew Huberman, the WHO, the American Heart Association, every committee ever assembled to tell us how to be healthy—everyone has their own set of targets.

What are they all trying to measure? Health. And what are biological aging clocks supposed to measure? Health. Biological aging clocks are academia’s attempt to put a single number on the very thing everyone else is trying to optimize. So why isn’t everyone just picking a biological aging clock and trying to beat it? What’s with all the individual lab targets, fitness tests and whatnot? **There’s a remarkable disconnect between academia and practice. The Longevity World Clock aims to close this gap.**

We started with 9,021 entries. After screening, 56 measurements predicted earlier death among peers in at least one sex. The equations require 7 readings for men and 9 for women. We had every reading for 1,819 men (C = 0.678) and 925 women (C = 0.656) in the internal test. C measures how often the higher score identified the earlier death in an age-matched pair. With missing readings estimated, the panels retained 92% and 86% of the full panel’s gain over chance, below our 95% target.\
**Our ultimate ambition is to develop a biological aging clock worth optimizing for.**

## [Men · 7 inputs](docs/men.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Waist circumference}) + f_{2}(\text{Peak expiratory flow}) \\
&{}+ f_{3}(\text{Red cell distribution width}) \\
&{}+ f_{4}(\text{Urine albumin-to-creatinine ratio}) + f_{5}(\text{Serum albumin}) \\
&{}+ f_{6}(\text{Waist-to-thigh ratio})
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
&{}+ g_{7}(\text{Mid-expiratory flow}) + g_{8}(\text{Waist-to-thigh ratio})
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
7. [Check the predictions on held-out people](docs/performance.md)
8. [Convert scores to years using age-informed reference distributions](docs/years.md)
