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

The [review bibliography](review-titles.json) maps Step 10 citations to their titles, journals and publication years. We fetched the metadata from [Europe PMC](https://europepmc.org/RestfulWebService) by PMID or PMCID and [Crossref](https://api.crossref.org/) by DOI. It includes related papers we rejected. The [decisions](../evidence/reviews.jsonl) explain which reviews counted. To check a result, open the measurement or search Step 10 by title or PMID.

The command reports the first failed [public step](../README.md#steps-to-reproduce) in `exit`. After the review check each sex has its own record. The internal list indices begin at zero, so the command adds one to a numerical index for display. `joint` indicates a term kept for the single-marker results and excluded from the joint fit for the listed reason. `selection` means full panel only. A null exit with a term number identifies an input to the published equation. [Full disposition and mortality table](../docs/eligibility.md)

## Checking the progression filter

The [v2026-12-24.3 ledger](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-24.3/evidence/decisions.jsonl) excluded DunedinPoAm (6581) and DunedinPACE (6582) for estimating a rate. Both use a present blood sample. We corrected the description of their inputs at Step 4 without changing that verdict. Those two IDs alone joined the retained lists at Steps 5–7. Both stopped at Step 8.

We replayed the [catalogue](../lwc/catalogue.py) against the archived primary run, the run omitting clinical cohorts and the run setting aside documents 86–100. Each retained exactly its own prior IDs from Step 8 onward. The definitions and protocols entering linkage matched in full. The only changed entries in each analysis lock were the decisions, rationales and screening counts. The data sources, participant and fold rules, analysis code, settings, equations, estimates and year scales were unchanged. We reused each run’s results and updated the dependent checksums in the [comparison record](edition-comparison.json).

## Estimates and repeatability

The [mapping](estimator-aliases.json) follows all 69 changes to aliases from v2026-12-27.7. Match each entry to the [Step 2 definitions](../evidence/quantification.jsonl) by entry ID. Of these, 61 became separate quantities and eight point to a different estimate. The [screening comparison](../research/changes.md) follows the new quantities through Step 13.

The [paired clock comparison](reliability-comparison.json) records prior terms that failed Step 14, changes to the panels, measurements and example ages, and test results on the same participants. See the [tables](../docs/screen-history.md) and [reproduction instructions](../docs/reproduce.md#compare-editions).

## Rechecking the candidate pool

The [change table](../docs/screen-history.md) compares the [current analysis](edition-comparison.json) with v2026-12-24.2 and v2026-12-22.12. In the comparison file, `from_previous` and `changes` align the early steps by criterion. A null entry means that the comparison edition had no such filter. The [protocol archive](protocols.jsonl) and [active method mapping](../evidence/methods.jsonl) distinguish combining names from combining observations. The [original rechecks](rechecks.jsonl) link to [individual resolutions](../docs/rechecks.md). The [earlier review](screening-revision.json) compared v2026-12-22.12 with v2026-12-22.11. [Grouped records](../evidence/grouped.jsonl) preserve the bulk catalogue labels under their families. Only names in the active inventory count individually.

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

Examples include free triiodothyronine, total T3 and total T4, which were already evaluated under IDs 1113, 1112 and 1111. Pulse and ECG can describe the same resting rate with different readings. The international normalized ratio and a clotting time in seconds are distinct tests. These relationships should not create extra votes for the measurement or be used to claim exhaustive coverage.

### Grip strength is the consequential example

Raw entry 1221 has a numerical definition. The public [2011–12](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm) and [2013–14](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm) examinations report the sum of the two hand maxima in kg (`MGDCGSZ`). For example, maxima of 50 and 35 give a single-hand maximum of 50 and a sum of 85. A second person with 47 and 45 scores 47 and 92. The two rankings reverse. [Cooper et al.](https://www.bmj.com/content/341/bmj.c4467) explicitly excluded a sum-based study from the maximum-grip meta-analysis.

We required review evidence for each protocol. The [paired analysis](../lwc/grip.py) used the same participants and pairs for best hand, sum of two maxima and the official sum. We reconstructed the published variable separately from the examiner's effort flags. Both hands must have valid trials for a two-hand sum. We used the full study age range, full follow-up, examination weights and survey uncertainty.

[See the measured comparison in v2026-12-25.5](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/measurements.md#comparing-research-protocols) · [Archived numerical results](v2026-12-25.5/grip.json)
