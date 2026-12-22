# Longevity World Clock (LWC)

Status: Seeking Feedback · [Download Paper (PDF, v2026-12-22.5)](https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-22.5/Longevity-World-Clock.pdf) · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/)

## Abstract

Siim Land, perhaps the healthiest human being alive, came up with his own set of health targets. Bryan Johnson, a longevity influencer, came up with his own. So did Michael Lustgarten, the most meticulous self-experimenter. Even Siim’s wife, Inka Land, has her own set of targets. XPRIZE Healthspan put $101 million behind yet another set. From individual researchers to the World Health Organization, there is little consensus on what constitutes optimal human health.

What are they all trying to measure? Health. And what are biological aging clocks supposed to measure? Health. Biological aging clocks are academia’s attempt to put a single number on the very thing everyone else is trying to optimize. So why isn’t everyone just picking a biological aging clock and trying to beat it? What’s with all the individual lab targets, fitness tests and whatnot? **There’s a remarkable disconnect between academia and practice. The Longevity World Clock aims to close this gap.**

Our inventory includes two DNA catalogues with about 1.2 billion possible readings, considered as groups. We fitted separate equations for men and women using data from the US, Costa Rica and Japan. Of 56 finalists, the selected combinations require 7 measurements for men and 12 for women. The same readings give the same age regardless of a person’s birthday. In the internal test, the score ranked 69.1% of comparable pairs correctly among 2,931 men with all inputs. No woman had all inputs measured together. With missing readings estimated, concordance was 65.0% in men and 60.7% in women.\
**Our ultimate ambition is to develop a biological aging clock worth optimizing for.**

## [Men · 7 inputs](docs/men.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{men}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{men},a}\!\left(
\begin{aligned}
&f_{1}(\text{Forced expiratory volume in one second}) \\
&{}+ f_{2}(\text{Peak expiratory flow}) + f_{3}(\text{Red cell distribution width}) \\
&{}+ f_{4}(\text{Urine albumin-to-creatinine ratio}) + f_{5}(\text{Serum albumin}) \\
&{}+ f_{6}(\text{C-reactive protein})
\end{aligned}
\right)\,\mathrm{d}a
```

## [Women · 12 inputs](docs/women.md)

```math
\underbrace{\mathrm{LWC}_{\mathrm{women}}}_{\substack{\text{Biological age}\\\text{in years}}}
= 18 + \int_{18}^{\infty} \widehat{F}_{\mathrm{women},a}\!\left(
\begin{aligned}
&g_{1}(\text{Mean systolic blood pressure}) + g_{2}(\text{Waist circumference}) \\
&{}+ g_{3}(\text{Forced expiratory volume in one second}) \\
&{}+ g_{4}(\text{Peak expiratory flow}) + g_{5}(\text{Red cell distribution width}) \\
&{}+ g_{6}(\text{Urine albumin-to-creatinine ratio}) + g_{7}(\text{Serum albumin}) \\
&{}+ g_{8}(\text{Erythrocyte sedimentation rate}) + g_{9}(\text{Serum glucose}) \\
&{}+ g_{10}(\text{C-reactive protein}) + g_{11}(\text{Waist-to-thigh ratio})
\end{aligned}
\right)\,\mathrm{d}a
```

## Steps to reproduce

1. [Inventory all the ways a human being can be measured](docs/inventory.md)<br>We consider ~1.2 billion possible ways a human being can be described. Of these, we identify 9,668 as relevant. Can you name a metric we missed?
2. [Decide what qualifies as a biomarker](docs/filters.md)<br>We eliminate duplicates, remove subjective assessments and replace qualitative concepts with measurable quantities wherever possible. 6,984 biomarkers remain.
3. [Check guidelines and recommendations](docs/recognition.md)
4. [Keep practical, studied measurements people can change](docs/access.md)
5. [Check age trends and compare mortality among peers](docs/surveys.md)
6. [Select sparse panels and tune each biomarker curve](docs/model.md)
7. [Check the predictions on held-out people](docs/performance.md)
8. [Convert scores to years using age-informed reference distributions](docs/years.md)
