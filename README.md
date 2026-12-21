# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2026-12-21.2)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-21.2/Longevity-World-Clock.pdf)

People of the same age face different mortality risks, and we want to know how much of that difference a practical set of measurements can reveal.

## [Men · 15 inputs](docs/men.md) · no fully measured holdout cases

```math
\begin{aligned}
S_{\mathrm{men}} = &\; f_{1}(\mathrm{SBP}) + f_{2}(\mathrm{Waist}) + f_{3}(\mathrm{Grip}) \\
&+ f_{4}(\mathrm{SRI}) + f_{5}(\mathrm{FEV_1}) + f_{6}(\mathrm{PEF}) \\
&+ f_{7}(\mathrm{HbA1c}) + f_{8}(\mathrm{RDW}) + f_{9}(\mathrm{CysC}) \\
&+ f_{10}(\mathrm{UACR}) + f_{11}(\mathrm{Alb}) + f_{12}(\mathrm{CRP}) \\
&+ f_{13}(\mathrm{CAL}) + f_{14}(\mathrm{Grip/Mass}) + f_{15}(\mathrm{WWI}) \\
\mathrm{LWC}_{\mathrm{men}} = &\; 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(S_{\mathrm{men}}\right)\,\mathrm{d}a
\end{aligned}
```

## [Women · 9 inputs](docs/women.md) · 764 fully measured in the holdout

```math
\begin{aligned}
S_{\mathrm{women}} = &\; g_{1}(\mathrm{Waist}) + g_{2}(\mathrm{PEF}) + g_{3}(\mathrm{FPG}) \\
&+ g_{4}(\mathrm{RDW}) + g_{5}(\mathrm{UACR}) + g_{6}(\mathrm{Alb}) \\
&+ g_{7}(\mathrm{CAL}) + g_{8}(\mathrm{Waist/Thigh}) \\
\mathrm{LWC}_{\mathrm{women}} = &\; 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(S_{\mathrm{women}}\right)\,\mathrm{d}a
\end{aligned}
```

## Steps to reproduce

1. [Build the biomarker inventory](docs/inventory.md)
2. [Define and screen measurements](docs/filters.md)
3. [Apply the access, evidence and actionability rules](docs/access.md)
4. [Link surveys and inspect age curves](docs/surveys.md)
5. [Test mortality rankings within age groups](docs/screen.md)
6. [Group related tests and fit sparse curves](docs/model.md)
7. [Reproduce the held-out comparisons](docs/reproduce.md)
8. [Convert scores to years using age-informed reference distributions](docs/years.md)
