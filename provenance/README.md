# Technical appendix · Reconstruct the inventory decisions

[Browse the inventory](../docs/inventory.md) · [How the catalogues changed it](../docs/coverage.md)

The [inventory overview](../docs/inventory.md) gives the current counts for names and families in the [frozen records](../evidence/inventory.jsonl). The original 8,900 rows retain their IDs. Use Python 3.12 from the repository root. These commands run locally with the standard library and the published files.

```sh
python -m lwc.trace "grip"
python -m lwc.trace "VO2max"
python -m lwc.trace --raw 1221
python -m lwc.trace --metric 53
```

The lookup matches normalized fragments of measurement names, including Unicode subscripts. Use `raw` for an inventory row, `entry` for a quantitative translation and `metric` for a canonical measurement. The identifiers are separate. One starting item can yield several measurements, and multiple entries can refer to one metric.

The [review bibliography](review-titles.json) maps Step 8 citations to their titles, journals and publication years. We fetched the metadata from [Europe PMC](https://europepmc.org/RestfulWebService) by PMID or PMCID and [Crossref](https://api.crossref.org/) by DOI. It includes related papers we rejected. The [decisions](../evidence/reviews.jsonl) explain which reviews counted. To check a result, open the measurement or search Step 8 by title or PMID.

The command reports the first failed [public step](../README.md#steps-to-reproduce) in `exit`. After the review check each sex has its own record. The internal list indices begin at zero, so the command adds one to a numerical index for display. `joint` indicates a term kept for the single-marker results and excluded from the joint fit for the listed reason. `selection` means full panel only. A null exit with a term number identifies an input to the published equation. [Full disposition and mortality table](../docs/eligibility.md)

## Rechecking the candidate pool

The [change table](../docs/screen-history.md) traces the [current reassessment](screening-revision.json) to v2026-12-22.11. The [earlier decisions](decisions-v2026-12-22.11.jsonl) and [reasons](rationales-v2026-12-22.11.jsonl) retain their original keys. [Grouped records](../evidence/grouped.jsonl) preserve raw IDs, source IDs, candidate definitions, the family assignment and the revised first exclusion. Only names in the active inventory count individually. See the [consumer price check](../docs/costs.md) for the benchmark and how we handled fees.

An earlier [Step 4 review](behavior-history.json) had retained internal dose measurements. To recover its starting set at the recorded v2026-12-22.8 commit, take records in `evidence/decisions.jsonl` with `behavior` and no `change`. Include `biomonitoring`, `chemical` and `environment`. Also include `prior_behavior` when the same metric’s criterion in `evidence/behavior_exclusions.jsonl` contains “exposure” in any letter case. The other exclusions remain in the file so the boundary can be checked. The [tests](../tests/test_exposures.py) check the archived membership and each revised exit.

The historical development figures use `chosen_budget`, the matching row in `curve` and `full_oof` in that edition’s two `results/path-primary-*.json` files. [Paired differences](revision-comparison.json) compare the revised equations with v2026-12-22.11 on the same participants, as described in [reproduction](../docs/reproduce.md#compare-two-editions). The [earlier comparison](behavior-comparison.json) remains the historical comparison of v2026-12-22.8 and v2026-12-22.11.

## Comparing catalogues

The [snapshot index](comparison-sources.json) records the URLs, SHA-256 hashes, field counts and exact label matches. Save each public source by the name in `key` in a local folder. Use Python 3.12 with lxml and run `python provenance/compare_labels.py <folder>` at the repository root. This optional check parses the 12 NHANES listings (including overlapping 2017–18 and pre-pandemic releases), the UK Biobank numerical fields, PhenX protocols and MedlinePlus test titles. It also checks 28 family sizes against countable source fields or catalogue totals. Follow the linked individual publications in the inventory for the others. Live catalogues may have changed since the snapshot. A hash mismatch identifies an unavailable or altered snapshot and prevents an unmarked substitution.

The comparison uses the original 8,900 names, ignoring case, punctuation, spaces and accents. The [frozen study](../docs/reproduce.md) needs neither these web pages nor lxml. For the study, the reviewed inventory, sources, routes and decisions are already preserved. Search for a family by name, example or scope, or use `python -m lwc.trace --raw 100001`. A shared exclusion describes the covered family. A null shared exclusion marks a mixed group.

## Bringing later names back into the inventory

Keep the original wording even after splitting a measurement. For new candidates, add a stable ID, a source and screening decisions through the first exclusion or the last filter. Put aliases, umbrella terms and older names outside the structured records in [other names](../evidence/other_names.jsonl). Run `python -m lwc.backfill --write` before reproducing the study.

The [inventory builder](../lwc/backfill.py) checks proposals, recommendation wording, access records, study protocols, formula inputs and labels. It ignores case and repeated spaces. A `backfill` row links a later name to existing proposal IDs, preserving the distinction between an ingredient, a related topic and the tested measurement. It contributes no extra vote. The [addition list](https://nopara73.github.io/LongevityWorldClock/research/#inventory/backfilled) also shows the candidates that needed their own decisions after [v2026-12-22.4](https://github.com/nopara73/LongevityWorldClock/releases/tag/v2026-12-22.4).

## Recovering the original exclusions

Of the original 8,900 rows, 7,593 have a quantitative mapping in the workbook history. Every one of the other 1,307 is in the [initial exclusions](initial-exclusions.jsonl). The archive contains historical classifications. Some are wrong. We recovered the explanations after the first fit. The current analysis restores row 1221 as metric 7074 and preserves the original error under `history`. The 121 [additional candidates](../docs/coverage.md) have IDs 8907–9027. Family entries begin at 100001. They carry no individual metric codes. See the [comparison of screens](../docs/screen-history.md) and [earlier access decisions](../docs/access-changes.md).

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
