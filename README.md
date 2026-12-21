# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2026-12-21.5)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.5/Longevity-World-Clock.pdf) · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/)

## Abstract

Siim Land, perhaps the healthiest human being alive, came up with his own set of health targets. Bryan Johnson, a longevity influencer, came up with his own. So did Michael Lustgarten, the most meticulous self-experimenter. XPRIZE Healthspan put $101 million behind yet another set of targets. Dr. Brad Stanfield, Peter Attia, Andrew Huberman, the WHO, the American Heart Association, every committee ever assembled to tell us how to be healthy—everyone has their own set of targets.

What are they all trying to measure? Health. And what are biological aging clocks supposed to measure? Health. Biological aging clocks are academia’s attempt to put a single number on the very thing everyone else is trying to optimize. So why isn’t everyone just picking a biological aging clock and trying to beat it? What’s with all the individual lab targets, fitness tests and whatnot? There’s a remarkable disconnect between academia and practice. The Longevity World Clock aims to close this gap.

Whereas most biological aging clocks start with the biomarkers available in a particular dataset, we approach biological age estimation as a biomarker discovery problem. We set out to inventory *all the ways a human being can be measured.* We screen 8,900 candidate entries and test how well the eligible measurements predict all-cause mortality, individually and in combination. Our ultimate ambition is to develop a biological aging clock worth optimizing for.

## [Men · 15 inputs](docs/men.md) · no fully measured holdout cases

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\text{Biological age in years}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\mathrm{SBP}) + f_{2}(\mathrm{Waist}) + f_{3}(\mathrm{Grip}) \\
&{}+ f_{4}(\mathrm{SRI}) + f_{5}(\mathrm{FEV_1}) + f_{6}(\mathrm{PEF}) \\
&{}+ f_{7}(\mathrm{HbA1c}) + f_{8}(\mathrm{RDW}) + f_{9}(\mathrm{CysC}) \\
&{}+ f_{10}(\mathrm{UACR}) + f_{11}(\mathrm{Alb}) + f_{12}(\mathrm{CRP}) \\
&{}+ f_{13}(\mathrm{CAL}) + f_{14}(\mathrm{Grip/Mass}) + f_{15}(\mathrm{WWI})
\end{aligned}
\right)\,\mathrm{d}a
```

## [Women · 9 inputs](docs/women.md) · 764 fully measured in the holdout

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\text{Biological age in years}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\mathrm{Waist}) + g_{2}(\mathrm{PEF}) + g_{3}(\mathrm{FPG}) \\
&{}+ g_{4}(\mathrm{RDW}) + g_{5}(\mathrm{UACR}) + g_{6}(\mathrm{Alb}) \\
&{}+ g_{7}(\mathrm{CAL}) + g_{8}(\mathrm{Waist/Thigh})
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
