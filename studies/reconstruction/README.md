# Reconstructing participant profiles

The [equations](../scoring/README.md) use Method 2 with [three components for men and five for women](adjusted/components.md). The [database](clock.py), [personal estimates](../../lwc/personal.py), uncertainty checks and [age reference](../../lwc/profile_reference.py) share the same development fit. We use partially pooled local distributions where available, with development reference distributions as the fallback. The database preserves the original measured readings.

[Current coverage and limits](../scoring/README.md#coverage) · [Restoring hidden measurements](../scoring/uncertainty.md) · [Reproduction](../scoring/reproduce.md)

## Reconstruction experiments

These comparisons use [frozen equations](baseline/). The diagnostic results below describe the experiments that informed the choice of method.

[What if we have just one person's lab results?](adjusted/new-lab.md) In the highest-scoring tenth of the main sample, about half the improvement survived without local comparison readings. The separate audit exposed gaps where we lacked compatible measurements from other sources.

## Tests of adjusted pairing

[We reconstructed profiles for 122,460 participants](adjusted/README.md) before adding the mixture. Suppose both fasting glucose and triglycerides are missing. We keep the same possible values for each. To decide which values go together, we look at how the two readings varied together in people who had both measured, after accounting for age and their other readings.

We apply [adjusted empirical pairing](simultaneous/README.md) across all missing panels together. We found joint observations for 15,118 people. For 106,752 we kept the original joint estimates. The other 590 had only one missing input. The [same rule](../../docs/research-rules.md#unified-database) applies to research and personal estimates.

[Whole-study tests](adjusted/README.md#hidden-panels) · [Coverage by source and measurement](transfer/grid.csv) · [Errors by study and panel](adjusted/panels.csv) · [Bias in years](adjusted/README.md#bias-in-years)

[What happens if we pair missing readings the way they occur in real people?](pairing/README.md)

The [original reconstruction](transfer/README.md) estimates missing quantities even when the participant’s study never offered that test. It preserves the original readings and records which procedure each estimate represents. The tests below document the earlier approach that required procedure-level overlap.

[Results of the hidden measurement tests](results.md) · [Errors by biomarker](by-biomarker.md) · [Uncertainty from missing readings](uncertainty.md)

**Reconstruction within connected protocols.** We used one joint model per sex with empirical measurement distributions. We estimated missing correlations through measurements the studies share. This gave lower error than [factor analysis](factors.md) in both sexes.

For [Step 19](overlap.md), 2,389 of the 2,403 pairs of curve scores have direct measurements. We use those pairs as measured and estimate only the 14 missing correlations.

For [Step 21](../scoring/uncertainty.md), we score each possible complete profile (“ghost”). Their probabilities tell us how much each one counts. The average gives the person’s score and the standard deviation tells us how uncertain it is because of missing measurements.

The [masked comparison](validation.md) tested mortality rankings on the same people, first with all their usable readings and then with progressively more readings hidden. The [Step 22 results](../../docs/performance.md) use the same fitted reconstruction as the calculator.

Suppose someone has a urine albumin result and no urine creatinine result. Each possible creatinine reading gives a different albumin-to-creatinine ratio. Every profile must use that person's actual albumin in both places.

We keep one record of what was measured. The model supplies possible completions on demand. Their probabilities add up to one for each person. The same fitted model can represent a research participant whose age we know or someone who submits readings alone. The released clocks still use their published methods.

## Use the database

This example reproduces the connected-protocol model before adjusted pairing. Start with the [verified measurement store](../../lwc/profiles/README.md) and the four [additional grip datasets](results.md#grip-data). Keep study, protocol, participant and partition keys with the original readings. Use one development fit per sex.

```python
import numpy as np
import pandas as pd

from studies.reconstruction.cohort import files, fit
from studies.reconstruction.inputs import label

people, readings, panels = files(store, additions=grip_sources)
model = fit(people, readings, panels[0], sex=1)

# Synthetic example with a collection method used in NHANES wave A.
row = pd.Series({label("A", "A", k): v for k, v in [(1239, 12.0), (1253, np.nan), (118, np.nan)]})
research = model.research(row, 52, wave="A")
personal = model.personal(row, wave="A")
mean, variance = personal.moments(lambda x: x[:, 2])
```

The wave identifies the procedures. Each returned object has the requested columns, an observed flag for each column, a matrix of possible readings and a probability for each row. To summarize a nonlinear function, apply it to the complete rows before taking its mean and variance. For a population, [population_moments](joint.py) includes variation between people and uncertainty within each person's possible profiles.

### How the model works

1. [Resolve the ingredients](inputs.py) of each quantity recursively. Use separate columns for incompatible protocols. Fit only to underlying measurements, including ingredients with no standalone term. Give every development participant equal weight.
2. [Learn the joint distribution](joint.py) from empirical measurement ranks, age trends and the correlations of readings measured together. Calibrate the correlations on the original measurement scales. Estimate gaps using shared measurements. Separate disconnected groups. A request that would rely on an unsupported link fails explicitly.
3. For research, condition on examination age. For personal use, start from the observed distribution of development ages and weight each age by the likelihood of the submitted readings at that age. Integrate over those ages. The likelihood uses a Gaussian model for the ranks, an approximation for tied or rounded values.
4. With one missing input, sum over its distinct possible readings. For several, integrate on a deterministic grid with 2,048 subdivisions and additional boundaries for age probabilities. Keep measurements fixed and calculate related results on the same row. A reported combination may determine a missing input exactly or constrain the possible rows. If none satisfy the available information, report the gap.

[Study rules](../../docs/research-rules.md#unified-database) describe which evidence each subsequent use requires.

## Reproduce the checks

Use the study environment with `python-calamine` and `pyreadstat`. Set `$store` to the private verified store with its original masking audit, `$extras` to the four pinned source files and `$out` to a new private directory. Keep the original study available via `LWC_DATA` for replay of the participant masks. Use one BLAS thread. The checks read frozen curve values and never fit or evaluate a clock.

```powershell
python -m studies.reconstruction.verify $store $extras $out
python -m studies.reconstruction.checks $store $out
python -m studies.reconstruction.checks $store $out --later
python -m studies.reconstruction.stress $store $out pairs
python -m studies.reconstruction.stress $store $out isolated
python -m studies.reconstruction.stress $extras $out extra
python -m studies.reconstruction.stress $store $out waves
python -m studies.reconstruction.summary $out
```

Keep per-source files private. The public table in `by-biomarker.md` aggregates over sources. Review the counts before publishing any new table.

## Historical comparison of survey and equal weights

The [original estimator](profiles.py) remains available to reproduce this comparison.

The comparison used the measurement files and partitions at `c9cbba9`. There were 31,471 men and 35,138 women in development. We hid each shared-input group once per eligible test participant, in two complementary halves. The same 16,620 men and 18,792 women supplied 985,944 hidden readings for the two methods. No laboratory conversions changed in this comparison.

| Result | Men, survey | Men, equal | Women, survey | Women, equal |
| --- | ---: | ---: | ---: | ---: |
| Median distribution gap, percentage points | 4.77 | 2.96 | 4.33 | 2.92 |
| Mean absolute error in correlations between readings | 0.0427 | 0.0392 | 0.0424 | 0.0371 |
| Mean absolute error in correlations between curve contributions | 0.0590 | 0.0585 | 0.0504 | 0.0497 |

The distribution gap is the largest difference in cumulative percentages between hidden readings and reconstructed profiles for one biomarker. For 62 of 93 comparisons by sex this gap shrank. The mean absolute error of each person’s median estimate fell for 74. The median relative decrease in individual error across biomarkers was 0.32% for men and 0.34% for women. CRP worsened on both measures in both sexes.

Correlation errors cover 972 male and 1,122 female pairs with both readings hidden together. The curve comparison retains the original age, wave and survey adjustments in evaluation. The same holdouts have been used for method development, so these are exploratory results. They measure recovery of participants in these studies and do not establish population representativeness.
