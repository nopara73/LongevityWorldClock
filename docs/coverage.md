# What did the first search miss?

A source we used for [identifying an odor](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/3077) also described [detecting a faint odor](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/8907). Someone can detect a smell without knowing what it is. Our first inventory had only the first test.

We compared the original 8,900 labels with four public catalogues, then checked protocols, papers and selected measures within the larger families. We added **[121 individual candidates](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#inventory/new)**. We also corrected a separate error in the original list by restoring [the sum of the two hand maxima](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/1221).

| Catalogue | Records or fields | Different labels | Exact matches to the original names |
|---|---:|---:|---:|
| [NHANES examination and lab listings, 1999–2023](https://wwwn.cdc.gov/nchs/nhanes/search/variablelist.aspx?Cycle=2021-2023) | 33,530 | 8,569 | 1,393 |
| [UK Biobank numerical fields](https://biobank.ndph.ox.ac.uk/ukb/scdown.cgi?fmt=txt&id=1) | 5,959 | 5,424 | 1,325 |
| [PhenX protocols](https://www.phenxtoolkit.org/protocols) | 1,008 | 1,008 | 10 |
| [MedlinePlus lab tests](https://medlineplus.gov/lab-tests/) | 303 | 303 | 4 |

We ignored punctuation, accents, case and spacing. A label miss can be as simple as a study using an abbreviation. These counts guided the search. They cannot measure completeness. We inspected promising gaps and did not adjudicate every unmatched label.

A second kind of omission was harder to spot. The list already included creatinine and cystatin C. It lacked their [ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#test/7076), which produced C = 0.606 in men and 0.600 in women. The [NIH Toolbox](https://nihtoolbox.org/wp-content/uploads/2025/09/NIH-Toolbox-V3-Brochure-Sept-2025.pdf) and [XPRIZE Healthspan protocol](https://assets-us-01.kc-usercontent.com:443/9bc15d1f-8a5c-007d-b507-e3496e85af86/6ac665ad-aa6e-4c74-915b-dea51773312d/XPRIZE%20Healthspan%20Competition%20Guidelines_V2.2_FINAL.pdf#page=42) prompted checks of specific tasks. [Leg press power per kilogram](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/9020) requires velocity. An ordinary leg press machine can tell you how much you lifted and leave that number unknown.

## What happened to the additions?

| Test the new candidates against… | Removed | Left |
|---|---:|---:|
| [1 · Identity](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r1) | 0 | 121 |
| [2 · Recognition](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r2) | 39 | 82 |
| [3 · No age input](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r3) | 0 | 82 |
| [4 · State or capacity](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r4) | 2 | 80 |
| [5 · Access](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r5) | 54 | 26 |
| [6 · Dedicated review](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r6) | 11 | 15 |
| [7 · Can change](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r7) | 0 | 15 |
| [8 · Suitable data](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r8) | 2 | 13 |
| [9 · Age trajectory](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r9) | 2 | 11 |
| [10 · Direction](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r10) | 2 | 9 |
| [11 · Mortality](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#r11) | 0 | 9 |

The 9 new finalists all used existing readings. Two gave the same mortality ranking. None entered the short equations. Rebuilding the candidate set can still change the benchmark and the measurements selected. See [every addition, source and decision](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#inventory/new).

## How big are the groups we considered together?

Two catalogues illustrate the scale. The [dbSNP snapshot](https://ncbiinsights.ncbi.nlm.nih.gov/2025/03/18/dbsnp-release-157/) lists 1,172,689,405 live identifiers. At about [28.2 million CpG positions](https://pmc.ncbi.nlm.nih.gov/articles/PMC7865158/) on a human reference genome, a lab could also measure the fraction of DNA molecules carrying a methylation mark.

That gives **roughly 1.20 billion potential site-level readouts** under those two conventions. A genotype and a methylation fraction at the same location answer different questions. The variant catalogue includes entries outside our inherited-variant decision. The estimate counts neither independent traits nor tests performed on one person.

The other catalogues overlap and have incompatible units. For example the CDC lists 420 chemical names in individual specimens and 77 in pools, but only 424 different names across both lists. We kept the family counts separate. One shared exclusion covers the stated scope of a family. We cannot say every member passed earlier steps. For mixed families, only the linked individual entries received decisions.

| Family · open for examples, source and rationale | Scale in that catalogue | Shared exclusion |
|---|---|---|
| [Inherited variant genotypes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100001) | ≈1.17 billion live RefSNP identifiers | Round 7 |
| [Inherited structural variants](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100002) | 68,818 structural variants | Round 7 |
| [Polygenic scores from germline variants](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100003) | 7,037 published score identifiers | Round 7 |
| [Mitochondrial sequence heteroplasmy](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100004) | ≈16,600 reference positions | Round 5 |
| [Site-specific DNA methylation](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100005) | ≈28.2 million reference CpG sites | Round 5 |
| [Protein-coding RNA expression](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100006) | 19,433 protein-coding genes | Round 5 |
| [Long noncoding RNA expression](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100007) | 35,934 long noncoding RNA genes | Round 5 |
| [Small noncoding RNA expression](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100008) | 7,565 small noncoding RNA genes | Round 5 |
| [Plasma proteins by proximity extension](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100009) | ≈5,400 protein targets | Round 5 |
| [Protein abundance by aptamer binding](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100010) | ≈11,000 protein signals | Round 5 |
| [Small molecules in human specimens](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100011) | 217,920 annotated compounds | Mixed |
| [Individual lipid structures](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100012) | 50,720 listed structures | Mixed |
| [Targeted mass-spectrometry metabolite panel](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100013) | Up to 630 reported metabolites | Round 5 |
| [NMR measurements of circulating metabolites](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100014) | 251 numerical fields | Round 5 |
| [Leukocyte phenotypes by flow cytometry](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100015) | 731 immune traits | Mixed |
| [T-cell receptor beta variable gene usage](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100016) | 40–48 functional TRBV genes per haploid genome | Round 5 |
| [IgG N-glycan peak areas](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100017) | 24 chromatographic peaks | Round 5 |
| [Antibody binding across viral species](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100018) | 206 viral species | Round 5 |
| [Infectious disease antigen signals](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100019) | 45 numerical fields | Mixed |
| [Gut prokaryotic species abundance](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100020) | 4,644 species clusters | Round 5 |
| [Gut bacteriophage abundance](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100021) | 142,809 nonredundant viral genomes | Round 5 |
| [MRI cortical area, thickness and volume](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100022) | 444 numeric atlas fields | Round 5 |
| [Regional grey matter volume](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100023) | 139 numeric fields | Round 5 |
| [Diffusion MRI of white matter tracts](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100024) | 432 skeleton-based fields | Round 5 |
| [Brain perfusion by arterial spin labelling](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100025) | 50 numeric fields | Round 5 |
| [Pairwise resting-state brain connectivity](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100026) | 64,620 possible undirected correlations | Round 5 |
| [Radiomic features per segmented region](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100027) | 169 standardized feature definitions | Round 5 |
| [Environmental chemicals in individual specimens](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100028) | 420 distinct chemical labels | Mixed |
| [Environmental chemicals in pooled specimens](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100029) | 77 chemical labels in pools | Round 1 |
| [Body composition by DXA](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100030) | 72 numeric scan fields | Round 5 |
| [Bone composition and shape by DXA](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100031) | 120 numeric scan fields | Round 5 |
| [Regional muscle and fat by MRI](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100032) | 20 numeric imaging fields | Round 5 |
| [Impedance-based body composition](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100033) | 37 numeric report fields | Mixed |
| [Cardiac MRI measurements](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100034) | 82 numeric fields | Round 5 |
| [Ambulatory rhythm event summaries](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100035) | 46 numeric fields after recording metadata | Round 5 |
| [Retinal geometry from fundus photographs](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100036) | 50 numeric image fields | Round 5 |
| [Refraction across repeated readings](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100037) | 76 numeric second-instrument fields | Mixed |
| [Time fractions across acceleration thresholds](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100038) | 67 threshold summaries | Round 4 |
| [Nutrients estimated from yesterday’s diet](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100039) | 63 numeric intake fields | Round 4 |
| [Food-group quantities from diet recall](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100040) | 93 numeric food groups | Round 4 |
| [Blood-cell panel](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100041) | 31 numeric fields | Mixed |
| [Routine and specialist serum chemistry](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#entry/100042) | 30 numeric fields | Mixed |

The inventory cannot cover every possible ratio, sampling interval, tissue, laboratory platform or feature of an image. A missing entry marks a limit of this search.

[Browse the whole list](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.12#inventory) · [Continue to the first filter](filters.md) · [Catalogue comparison details](../provenance/README.md#comparing-catalogues)
