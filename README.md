# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2026-12-21.8)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.8/Longevity-World-Clock.pdf) · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/)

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
&f_{1}\!\left(\text{Mean systolic blood pressure}\right) + f_{2}\!\left(\text{Waist circumference}\right) \\
&{}+ f_{3}\!\left(\text{Handgrip strength}\right) + f_{4}\!\left(\text{Sleep regularity index}\right) \\
&{}+ f_{5}\!\left(\text{Forced expiratory volume in one second}\right) \\
&{}+ f_{6}\!\left(\text{Peak expiratory flow}\right) + f_{7}\!\left(\text{Glycated hemoglobin}\right) \\
&{}+ f_{8}\!\left(\text{Red cell distribution width}\right) + f_{9}\!\left(\text{Serum cystatin C}\right) \\
&{}+ f_{10}\!\left(100\,\frac{\text{Urine albumin}}{\text{Urine creatinine}}\right) + f_{11}\!\left(\text{Serum albumin}\right) \\
&{}+ f_{12}\!\left(\text{C-reactive protein}\right) + f_{13}\!\left(\text{Mean gum attachment loss}\right) \\
&{}+ f_{14}\!\left(\frac{\text{Handgrip strength}}{\text{Body mass}}\right) + f_{15}\!\left(\frac{\text{Waist circumference}}{\sqrt{\text{Body mass}}}\right)
\end{aligned}
\right)\,\mathrm{d}a
```

## [Women · 9 inputs](docs/women.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}\!\left(\text{Waist circumference}\right) + g_{2}\!\left(\text{Peak expiratory flow}\right) \\
&{}+ g_{3}\!\left(\text{Fasting plasma glucose}\right) + g_{4}\!\left(\text{Red cell distribution width}\right) \\
&{}+ g_{5}\!\left(100\,\frac{\text{Urine albumin}}{\text{Urine creatinine}}\right) + g_{6}\!\left(\text{Serum albumin}\right) \\
&{}+ g_{7}\!\left(\text{Mean gum attachment loss}\right) + g_{8}\!\left(\frac{\text{Waist circumference}}{\text{Thigh circumference}}\right)
\end{aligned}
\right)\,\mathrm{d}a
```

## Steps to reproduce

1. [Build the biomarker inventory](docs/inventory.md)
2. [Define and screen measurements](docs/filters.md)
3. [Apply the access, evidence and actionability rules](docs/access.md)
4. [Link surveys and inspect age curves](docs/surveys.md)
5. [Test mortality rankings within age groups](docs/screen.md)
6. [Select sparse panels and tune each biomarker curve](docs/model.md)
7. [Reproduce the held-out comparisons](docs/reproduce.md)
8. [Convert scores to years using age-informed reference distributions](docs/years.md)
