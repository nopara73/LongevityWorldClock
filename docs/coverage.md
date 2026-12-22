# What did the first search miss?

A source we used for [identifying an odor](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/3077) also described [detecting a faint odor](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/8907). Someone can detect a smell without knowing what it is. Our first inventory had only the first test.

We compared the original 8,900 labels with four public catalogues, then checked protocols, papers and selected measures within the larger families. We added **[121 individual candidates](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#inventory/new)**. We also corrected a separate error in the original list by restoring [the sum of the two hand maxima](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/1221).

| Catalogue | Records or fields | Different labels | Exact matches to the original names |
|---|---:|---:|---:|
| [NHANES examination and lab listings, 1999–2023](https://wwwn.cdc.gov/nchs/nhanes/search/variablelist.aspx?Cycle=2021-2023) | 33,530 | 8,569 | 1,393 |
| [UK Biobank numerical fields](https://biobank.ndph.ox.ac.uk/ukb/scdown.cgi?fmt=txt&id=1) | 5,959 | 5,424 | 1,325 |
| [PhenX protocols](https://www.phenxtoolkit.org/protocols) | 1,008 | 1,008 | 10 |
| [MedlinePlus lab tests](https://medlineplus.gov/lab-tests/) | 303 | 303 | 4 |

We ignored punctuation, accents, case and spacing. A label miss can be as simple as a study using an abbreviation. These counts guided the search. They cannot measure completeness. We inspected promising gaps and did not adjudicate every unmatched label.

A second kind of omission was harder to spot. The list already included creatinine and cystatin C. It lacked their [ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7076), which produced C = 0.606 in men and 0.600 in women. The [NIH Toolbox](https://nihtoolbox.org/wp-content/uploads/2025/09/NIH-Toolbox-V3-Brochure-Sept-2025.pdf) and [XPRIZE Healthspan protocol](https://assets-us-01.kc-usercontent.com:443/9bc15d1f-8a5c-007d-b507-e3496e85af86/6ac665ad-aa6e-4c74-915b-dea51773312d/XPRIZE%20Healthspan%20Competition%20Guidelines_V2.2_FINAL.pdf#page=42) prompted checks of specific tasks. [Leg press power per kilogram](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/9020) requires velocity. An ordinary leg press machine can tell you how much you lifted and leave that number unknown.

## What happened to the 121 catalogue additions?

| Test the new candidates against… | Removed | Left |
|---|---:|---:|
| [Definitions](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-2) | 0 | 121 |
| [Age input](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-3) | 1 | 120 |
| [Behavior](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-4) | 6 | 114 |
| [Modifiability](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-5) | 10 | 104 |
| [Access](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-6) | 60 | 44 |
| [Recognition](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-7) | 14 | 30 |
| [Reviews](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-8) | 7 | 23 |
| [Data](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-9) | 10 | 13 |
| [Age trend](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-10) | 1 | 12 |
| [Direction](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-11) | 3 | 9 |
| [Mortality](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-12) | 0 | 9 |

9 of these candidates passed the mortality screen in at least one sex. One new ratio can change the list of finalists without adding a single new blood draw. See [every addition, source and decision](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#inventory/new).

## What surfaced later?

[We added 687 names](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#inventory/backfilled) while working through the list. Of these, 676 point to definitions, recommendations or protocols we had already used. You can now look up a specific test directly, even if we first recorded it under a broader name.

[11 measurements needed separate decisions](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#inventory/backfilled?from=screened). For example, if the best grip readings are 40 and 50 kgf, we already had the stronger hand (50) and the sum (90). We missed [the weaker hand’s best effort](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7191) (40). We couldn’t verify a review dedicated to that reading. [Whole-body MRI muscle mass](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7190) appeared in our notes about access and failed that check when we screened it.

## How big are the groups we considered together?

The [dbSNP snapshot](https://ncbiinsights.ncbi.nlm.nih.gov/2025/03/18/dbsnp-release-157/) lists 1,172,689,405 live variant identifiers. At about [28.2 million CpG positions](https://pmc.ncbi.nlm.nih.gov/articles/PMC7865158/) on a human reference genome, a lab could also measure the fraction of DNA molecules carrying a methylation mark.

That gives **roughly 1.2 billion possible readings**. A genotype and a methylation fraction at the same location answer different questions. The variant catalogue includes entries outside our inherited-variant decision. This estimate describes catalogue coverage. It cannot tell us how many independent traits a person has.

The other catalogues overlap and have incompatible units. For example the CDC lists 420 chemical names in individual specimens and 77 in pools, but only 424 different names across both lists. We kept the family counts separate. One shared exclusion covers the stated scope of a family. We cannot say every member passed earlier steps. For mixed families, only the linked individual entries received decisions.

| Family · open for examples, source and rationale | Scale in that catalogue | Shared exclusion |
|---|---|---|
| [Inherited variant genotypes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100001) | ≈1.17 billion live RefSNP identifiers | Step 5 · Modifiability |
| [Inherited structural variants](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100002) | 68,818 structural variants | Step 5 · Modifiability |
| [Polygenic scores from germline variants](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100003) | 7,037 published score identifiers | Step 5 · Modifiability |
| [Mitochondrial sequence heteroplasmy](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100004) | ≈16,600 reference positions | Step 5 · Modifiability |
| [Site-specific DNA methylation](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100005) | ≈28.2 million reference CpG sites | Step 6 · Access |
| [Protein-coding RNA expression](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100006) | 19,433 protein-coding genes | Step 6 · Access |
| [Long noncoding RNA expression](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100007) | 35,934 long noncoding RNA genes | Step 6 · Access |
| [Small noncoding RNA expression](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100008) | 7,565 small noncoding RNA genes | Step 6 · Access |
| [Plasma proteins by proximity extension](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100009) | ≈5,400 HT panel targets | Mixed |
| [Protein abundance by aptamer binding](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100010) | ≈11,000 protein signals | Mixed |
| [Small molecules in human specimens](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100011) | 217,920 annotated compounds | Mixed |
| [Individual lipid structures](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100012) | 50,720 listed structures | Mixed |
| [Targeted mass-spectrometry metabolite panel](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100013) | Up to 630 reported metabolites | Mixed |
| [NMR measurements of circulating metabolites](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100014) | 251 numerical fields | Mixed |
| [Leukocyte phenotypes by flow cytometry](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100015) | 731 immune traits | Mixed |
| [T-cell receptor beta variable gene usage](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100016) | 40–48 functional TRBV genes per haploid genome | Step 6 · Access |
| [IgG N-glycan peak areas](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100017) | 24 chromatographic peaks | Step 6 · Access |
| [Antibody binding across viral species](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100018) | 206 viral species | Step 6 · Access |
| [Infectious disease antigen signals](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100019) | 45 numerical fields | Mixed |
| [Gut prokaryotic species abundance](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100020) | 4,644 species clusters | Step 6 · Access |
| [Gut bacteriophage abundance](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100021) | 142,809 nonredundant viral genomes | Step 6 · Access |
| [MRI cortical area, thickness and volume](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100022) | 444 numeric atlas fields | Step 5 · Modifiability |
| [Regional grey matter volume](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100023) | 139 numeric fields | Step 5 · Modifiability |
| [Diffusion MRI of white matter tracts](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100024) | 432 skeleton-based fields | Step 6 · Access |
| [Brain perfusion by arterial spin labelling](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100025) | 50 numeric fields | Mixed |
| [Pairwise resting-state brain connectivity](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100026) | 64,620 possible undirected correlations | Step 6 · Access |
| [Radiomic features per segmented region](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100027) | 169 standardized feature definitions | Step 6 · Access |
| [Environmental chemicals in individual specimens](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100028) | 420 distinct chemical labels | Mixed |
| [Environmental chemicals in pooled specimens](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100029) | 77 chemical labels in pools | Step 2 · Definitions |
| [Body composition by DXA](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100030) | 72 numeric scan fields | Step 6 · Access |
| [Bone composition and shape by DXA](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100031) | 120 numeric scan fields | Mixed |
| [Regional muscle and fat by MRI](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100032) | 20 numeric imaging fields | Step 6 · Access |
| [Impedance-based body composition](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100033) | 37 numeric report fields | Mixed |
| [Cardiac MRI measurements](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100034) | 82 numeric fields | Mixed |
| [Ambulatory rhythm event summaries](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100035) | 46 numeric fields after recording metadata | Step 6 · Access |
| [Retinal geometry from fundus photographs](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100036) | 50 numeric image fields | Mixed |
| [Refraction across repeated readings](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100037) | 76 numeric second-instrument fields | Step 5 · Modifiability |
| [Time fractions across acceleration thresholds](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100038) | 67 threshold summaries | Step 4 · Behavior |
| [Nutrients estimated from yesterday’s diet](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100039) | 63 numeric intake fields | Step 4 · Behavior |
| [Food-group quantities from diet recall](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100040) | 93 numeric food groups | Step 4 · Behavior |
| [Blood-cell panel](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100041) | 31 numeric fields | Mixed |
| [Routine and specialist serum chemistry](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100042) | 30 numeric fields | Mixed |
| [Cortical regions in the DKT atlas](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100043) | 187 source labels | Step 5 · Modifiability |
| [Brain structures and subregions on MRI](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100044) | 180 source labels | Step 5 · Modifiability |
| [Brain activity during a task](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100045) | 16 source labels | Step 6 · Access |
| [Persistent organohalogens in blood](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100046) | 369 source labels | Step 4 · Behavior |
| [Volatile compounds in blood and serum](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100047) | 86 source labels | Step 4 · Behavior |
| [Urinary pesticides and repellents](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100048) | 92 source labels | Step 4 · Behavior |
| [Urinary metabolites of reactive chemicals](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100049) | 31 source labels | Step 4 · Behavior |
| [Urinary amines and nitrosamines](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100050) | 29 source labels | Step 4 · Behavior |
| [Plasticizer metabolites in urine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100051) | 28 source labels | Step 4 · Behavior |
| [Urinary phenols and preservatives](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100052) | 22 source labels | Step 4 · Behavior |
| [Tobacco alkaloids and nicotine metabolites](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100053) | 21 source labels | Step 4 · Behavior |
| [Flame retardant metabolites in urine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100054) | 13 source labels | Step 4 · Behavior |
| [Hydroxylated aromatic hydrocarbons in urine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100055) | 21 source labels | Step 4 · Behavior |
| [Specialty PFAS blood tests](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100056) | 17 source labels | Step 4 · Behavior |
| [Caffeine breakdown products in urine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100057) | 20 source labels | Step 4 · Behavior |
| [Vertebral heights by spinal level](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100058) | 39 source labels | Step 5 · Modifiability |
| [Hip shape modes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100059) | 10 source labels | Step 5 · Modifiability |
| [Aortic dimensions by level and cardiac phase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100060) | 26 source labels | Mixed |
| [Retinal thickness by layer and sector](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100061) | 42 source labels | Step 5 · Modifiability |
| [Individual fatty acids in blood](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100062) | 78 source labels | Step 6 · Access |
| [Retinal photograph grades and quality flags](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100063) | 186 source labels | Step 2 · Definitions |
| [Eye screening codes by location](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100064) | 96 source labels | Step 2 · Definitions |
| [Oral examination codes by tooth and surface](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100065) | 92 source labels | Step 2 · Definitions |
| [Skin photographs graded by different readers](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100066) | 30 source labels | Step 2 · Definitions |
| [Foot sensation testing by site and repeat](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100067) | 18 source labels | Step 2 · Definitions |
| [Vertebral fracture grades](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100068) | 13 source labels | Step 2 · Definitions |
| [Abdominal aortic calcification grades](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100069) | 13 source labels | Step 2 · Definitions |
| [Genotype and genetic test categories](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100070) | 21 source labels | Step 2 · Definitions |
| [Seropositivity by infectious agent](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100071) | 25 source labels | Step 2 · Definitions |
| [HPV types and assay flags](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100072) | 79 source labels | Step 2 · Definitions |
| [Influenza antibody labels by strain](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100073) | 19 source labels | Step 2 · Definitions |
| [Cell staining patterns](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100074) | 46 source labels | Step 2 · Definitions |
| [Antibody assay replicate labels](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100075) | 27 source labels | Step 2 · Definitions |
| [Abdominal fluid tests](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100076) | 18 source labels | Step 6 · Access |
| [Pleural fluid tests](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100077) | 16 source labels | Step 6 · Access |
| [Cerebrospinal fluid tests](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100078) | 8 source labels | Step 6 · Access |
| [Other clinical fluids tests](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100079) | 19 source labels | Step 6 · Access |
| [Joint fluid tests](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100080) | 7 source labels | Step 6 · Access |
| [Allergen-specific serum IgE](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100081) | 19 named serum IgE fields | Mixed |
| [Immunoglobulin mass spectrum peaks](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100082) | 18 source labels | Step 5 · Modifiability |
| [Immunoglobulin peak labels](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100083) | 15 source labels | Step 2 · Definitions |
| [Antibody plate optical densities](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100084) | 12 source labels | Step 5 · Modifiability |
| [Caffeine metabolites in timed urine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100085) | 30 source labels | Step 4 · Behavior |
| [Plant metabolites in timed urine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100086) | 12 source labels | Step 4 · Behavior |
| [Carotenoids and fat-soluble nutrient forms](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100087) | 37 source labels | Mixed |
| [Folate forms and oxidation products](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100088) | 19 source labels | Mixed |
| [Infection screening codes](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100089) | 63 source labels | Step 2 · Definitions |
| [Unresolved pollutant labels](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100090) | 26 source labels | Step 2 · Definitions |
| [Carotid wall thickness by site and angle](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100091) | 12 source labels | Step 6 · Access |
| [Left ventricular strain by segment](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100092) | 9 source labels | Step 6 · Access |
| [Atrial volume and ejection measurements](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100093) | 16 source labels | Step 6 · Access |
| [Timing fields from computerized cognitive tests](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100094) | 16 source labels | Step 6 · Access |
| [Unresolved serology assay labels](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100095) | 42 source labels | Step 2 · Definitions |
| [Urinary detection and resistance flags](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100096) | 14 source labels | Step 2 · Definitions |
| [Sensory test response categories](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#entry/100097) | 22 source labels | Step 2 · Definitions |

## Which names now share a decision?

We moved [5,911 labels](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#inventory/grouped) under 66 families, including regional MRI measurements, chemical panels and relative protein signals. Every label still links to its source and decision. We kept distinct consumer assays, individual exceptions and informative examples in the main list. On the plasma panel alone, 44 names kept their own entries. The [family records](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#inventory/families) explain each grouping.

The inventory cannot cover every possible ratio, sampling interval, tissue, laboratory platform or feature of an image. A missing entry marks a limit of this search.

[Browse the whole list](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#inventory) · [Continue to the first filter](filters.md) · [Catalogue comparison details](../provenance/README.md#comparing-catalogues)
