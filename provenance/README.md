# Technical appendix · Reconstruct the inventory decisions

[Browse the inventory](../docs/inventory.md) · [How the catalogues changed it](../docs/coverage.md)

The [frozen inventory](../evidence/inventory.jsonl) contains 9,021 individual starting entries and 42 family rows. The original 8,900 rows retain their IDs. Use Python 3.12 from the repository root. These commands run locally with the standard library and the published files.

```sh
python -m lwc.trace "grip"
python -m lwc.trace "VO2max"
python -m lwc.trace --raw 1221
python -m lwc.trace --metric 53
```

The lookup matches normalized fragments of measurement names, including Unicode subscripts. Use `raw` for an inventory row, `entry` for a quantitative translation and `metric` for a canonical measurement. The identifiers are separate. One starting item can yield several measurements, and multiple entries can refer to one metric.

`exit` is the first failed round. After Round 7 each sex has its own record. `joint` indicates a term kept for the single-marker results and excluded from the joint fit for the listed reason. `selection` means full panel only. A null exit with a term number identifies an input to the published equation. [Full disposition and mortality table](../docs/eligibility.md)

## Comparing catalogues

The [snapshot index](comparison-sources.json) records the URLs, SHA-256 hashes, field counts and exact label matches. Save each public source by the name in `key` in a local folder. Use Python 3.12 with lxml and run `python provenance/compare_labels.py <folder>` at the repository root. This optional check parses the 12 NHANES listings (including overlapping 2017–18 and pre-pandemic releases), the UK Biobank numerical fields, PhenX protocols and MedlinePlus test titles. It also checks 28 family sizes against countable source fields or catalogue totals. Follow the linked individual publications in the inventory for the others. Live catalogues may have changed since the snapshot. A hash mismatch identifies an unavailable or altered snapshot and prevents an unmarked substitution.

The comparison uses the original 8,900 names, ignoring case, punctuation, spaces and accents. The [frozen study](../docs/reproduce.md) needs neither these web pages nor lxml. For the study, the reviewed inventory, sources, routes and decisions are already preserved. Search for a family by name, example or scope, or use `python -m lwc.trace --raw 100001`. A shared exclusion describes the covered family. A null shared exclusion marks a mixed group.

## Recovering the decisions before Round 1

Of the original 8,900 rows, 7,593 have a quantitative mapping in the workbook history. Every one of the other 1,307 is in the [initial exclusions](initial-exclusions.jsonl). The archive contains historical classifications. Some are wrong. We recovered the explanations after the first fit. The current analysis restores row 1221 as metric 7074 and preserves the original error under `history`. The 121 [additional candidates](../docs/coverage.md) have IDs 8907–9027. Family entries begin at 100001. They carry no individual metric codes. See the [change table](../docs/access-changes.md).

| First recorded reason | Rows |
|---|---:|
| Codebook category | 672 |
| Quantitative scale unconfirmed during the original search | 523 |
| Category or procedure | 60 |
| Later categorical entry, including 30 genetic or blood group reports | 31 |
| Represented by another measurement | 12 |
| Explicit exclusion | 9 |
| **Total** | **1,307** |

We restored 1,276 reasons from the original quantitative audit. We matched names, disambiguated two identical PAN1 labels by specimen domain and restored one corrected spelling and two expanded cognitive test names. `archive_row` identifies the older index. The earlier file's SHA-256 was `e84d803b5d56e55398c94ba49e1dee7ab08f1482783be9fef6cceed98a0a2a26`. The remaining 31 had explicit categorical types in the later inventory. The release includes the relevant data as ordinary text. Neither that earlier file nor a Google account is needed.

## Where an exclusion can mislead

The 523 uncertain scales include categorical outputs, unnamed assays, imaging parameters, trial metadata and real numerical measurements. The historical label describes a gap in that extraction. It is poor evidence that the quantity cannot be measured. The [additional review](rechecks.jsonl) makes specific corrections and links to related measurements without assuming protocols are interchangeable.

Examples include free triiodothyronine, total T3 and total T4, which were already evaluated under IDs 1113, 1112 and 1111. A single automated pulse reading differs from the visit mean. The international normalized ratio and a clotting time in seconds are distinct tests. These relationships should not create extra votes for the measurement or be used to claim exhaustive coverage.

### Grip strength is the consequential example

Raw entry 1221 has a numerical definition. The public [2011–12](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) and [2013–14](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm) examinations report the sum of the two hand maxima in kg (`MGDCGSZ`). For example, maxima of 50 and 35 give a single-hand maximum of 50 and a sum of 85. A second person with 47 and 45 scores 47 and 92. The two rankings reverse. [Cooper et al.](https://www.bmj.com/content/341/bmj.c4467) explicitly excluded a sum-based study from the maximum-grip meta-analysis.

We did not transfer the single-hand review decision to the two-hand sum. In a separate [paired analysis](../lwc/grip.py), we reconstructed the official sum independently and checked it against the published variable. We also calculated both measures from trials marked as maximal by the examiner. For the comparison we required all three results, identical participants and pairs, two examination waves, the existing grip baseline age window of 30–79 years, full follow-up, examination weights and the same design-based uncertainty as in the main screen. We checked that the weighted development medians peaked in the same five-year bracket. No mortality result affected the definitions.

| Internal holdout | People | Deaths | Pairs | Best hand C | Two-hand sum C | Sum minus best, 95% CI |
|---|---:|---:|---:|---:|---:|---:|
| Men | 1,097 | 86 | 685 | 0.648 | 0.637 | −0.011 (−0.100, 0.078) |
| Women | 1,173 | 74 | 627 | 0.637 | 0.639 | +0.002 (−0.033, 0.036) |

Replacing the sum from maximal efforts with the official sum changed three values in men and four in women, with the same displayed C-indices. The differences are imprecise. This exploratory comparison does not establish equivalence or authorize using the sum in the published formula. [Results, fitted medians and uncertainty](../results/grip.json)

Other candidate omissions remain open for a new development cycle. The published discovery counts and 95% budget target are conditional on the archived list. Challenging them requires selecting and testing a new model with separate evaluation data.
