# Which measurements tell us the same thing?

Step 19 uses people who had both tests to calculate how closely the two mortality curve scores track each other. We have paired readings for **2,389 of 2,403** comparisons across the two eligible pools before the whole-clock fit. All 14 gaps involve grip strength.

## How well did the correlations hold up?

In a separate [method comparison](baseline/), we tested 2,104 pairs, including 47 involving estimated VLDL in women. We compared each estimate with the correlation among participants set aside for checks who had both readings. The table shows the average absolute difference, giving each pair equal weight. Smaller is better.

| Audit group | Pairs checked | Frozen comparator | Full reconstructed profiles | Measured pairs first |
| --- | ---: | ---: | ---: | ---: |
| Men | 979 | 0.0387 | 0.0275 | **0.0243** |
| Women | 1,125 | 0.0363 | 0.0235 | **0.0196** |

These participants have contributed to earlier method comparisons. People who received both tests may differ from those with missing readings. This comparison evaluates agreement on measured pairs. It cannot tell us how well the clocks predict mortality.

## Where we still need estimates

Each number below is an estimated correlation between two curve scores after adjusting for age and study wave. Nobody in the audit group had both measurements for these pairs either, so we could not check these estimates directly.

| Grip test | Other measurement | Men | Women |
| --- | --- | ---: | ---: |
| Maximum | Hematocrit | 0.139 | 0.056 |
| Maximum | Serum C-peptide | 0.073 | 0.007 |
| Maximum | Simple visual reaction time | 0.048 | Measured |
| Maximum | Mid-thigh circumference | Measured | 0.126 |
| Combined | Hematocrit | 0.151 | — |
| Combined | Ferritin | −0.030 | — |
| Combined | Total iron-binding capacity | −0.124 | — |
| Combined | Transferrin saturation | 0.052 | — |
| Combined | Simple visual reaction time | 0.055 | — |
| Combined | Serum C-peptide | 0.069 | — |
| Combined | Total blood homocysteine | −0.017 | — |
| Combined | C-reactive protein | 0.114 | — |

Maximum grip is the strongest reading from either hand. Combined grip adds the best reading from each hand. Only the men's panel includes combined grip.

## Calculation

The [overlap calculation](overlap.py) uses one row per development participant for each sex. A calculated result qualifies only if all its inputs were measured under compatible procedures. We remove the continuous age trend and study-wave differences from each observed score, then calculate Pearson correlations on the available pairs. Everyone counts equally.

For missing pairs we use the relationships both scores have with [other scores measured alongside them](../../lwc/reconstruct.py). Only missing entries take fitted values. The [discount](../scoring/README.md#give-overlapping-scores-less-influence) uses the squared correlations individually. The resulting table need not be a valid covariance matrix for generating profiles.

The 14 gaps apply to the full development sample. Each training split must determine its own gaps from its own records. To reproduce the list from the [qualified store and grip sources](README.md#use-the-database), run the following with the original study environment.

```python
import numpy as np
from studies.reconstruction.cohort import files
from studies.reconstruction.overlap import from_records

people, readings, panels = files(store, additions=grip_sources)
for sex, keys in enumerate(panels, 1):
    development = people[people.sex.eq(sex) & people.partition.eq("development")]
    r, counts = from_records(development, readings, keys)
    for i, j in zip(*np.where(np.triu(counts == 0, 1)), strict=True):
        print(sex, keys[i], keys[j], round(r.iloc[i, j], 3))
```
