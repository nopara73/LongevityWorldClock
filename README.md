# Longevity World Clock

[![Checks](https://github.com/nopara73/LongevityWorldClock/actions/workflows/checks.yml/badge.svg)](https://github.com/nopara73/LongevityWorldClock/actions/workflows/checks.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Can we estimate biological age in years without asking someone how old they are?

We use chronological age to study how measurements change over a lifetime and to compare mortality among people the same age. The score a person receives must depend only on their measurements and the sex-specific formula.

## Candidate panels

The first step is figuring out how few measurements we need. These candidates come from an exploratory analysis of NHANES III and the 1999–2018 surveys.

| Panel | Distinct readings | Formula terms |
| --- | ---: | ---: |
| Men | 7 | 7 |
| Men, requiring waist and height | 7 | 11 |
| Women | 12 | 15 |

Waist and height give us waist-to-height ratio. The same two readings also give us body roundness index. Height carries no separate weight in the score.

**The clock is still in development.** No participant had a complete set of readings for these candidate panels. We estimated missing values from other measurements during the exploratory analysis. We still need to test the panels in people with all readings available and calibrate the predictions to age in years.

## Inspect the measurements

The [panel definitions](research/panels.json) list every term and the readings needed to calculate it. The commands below use Python 3.11 or newer with no external dependencies.

```sh
python research/panels.py
python research/panels.py men
python research/panels.py men-waist
python research/panels.py women
python -m unittest discover -s tests -v
```

The inspector lists inputs. It does not compute a personal age or mortality risk. Keep participant records in the ignored `data/` directory. This repository contains no individual health records.

## How we'll evaluate the clock

- Fit and evaluate men and women separately. Learn age trends and any reconstruction of missing values using training participants only.
- Compare models on the same held-out people and survival pairs. Match by age at examination and survey wave, then use all available mortality follow-up.
- Report how much of the full model's improvement over chance each smaller panel retains. Count every measurement used to fill a gap separately from the inputs to the finished formula.
- Check age calibration separately. A model can rank mortality risk correctly and still give the wrong age in years.
