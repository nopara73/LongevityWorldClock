# What changed in the clock

We compared this edition with [v2026-12-22.11](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-22.11). We changed how we count large families, which measurements qualify and how we check what a test costs. We then repeated the search and fitted both equations from the beginning.

| Step | Earlier | Now | Change |
|---|---:|---:|---:|
| [1. Inventory](inventory.md) | 9,691 | 3,797 | -5,894 |
| [2. Definitions](filters.md) | 6,971 | 2,210 | -4,761 |
| [3. Age input](age-dependency.md) | 6,873 | 2,112 | -4,761 |
| [4. Behavior](behavior.md) | 6,718 | 1,794 | -4,924 |
| [5. Modifiability](modifiability.md) | 6,304 | 1,483 | -4,821 |
| [6. Access](access.md) | 471 | 543 | +72 |
| [7. Recognition](recognition.md) | 404 | 450 | +46 |
| [8. Reviews](reviews.md) | 280 | 332 | +52 |

## Where the numbers changed

**Inventory.** We moved 5,911 labels covering 4,764 distinct measurements into 66 groups. We also added 17 names. The number of family entries changed (42 → **97**). You can still [find the original names and decisions](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#inventory/grouped). Family sizes never enter the count of individually screened measurements.

**Pressure readings.** The previous labels mixed a [supine Doppler exam](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/LEXABPI.htm) with a [seated arm-cuff exam](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/BPX.htm). We separated the Doppler readings ([first](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7199), [second](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7200), [average](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7201)) from the seated readings ([first](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/528), [second](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/529), [average](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7)). Only the seated readings met the access rule. We use the average in place of individual trials in the joint model.

**Activity and exposure.** Applying the old rule to the revised list would leave 1,973 after Step 4. We removed 9 measures of activity or treatment history and 170 exposure readings. [What changed and why](behavior-review.md)

**Ability to change.** Among the 1,794 remaining, 132 previous passes now fail at the lipoprotein(a) threshold. We also restored [an aortic diameter](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/510) because it changed in a [weight-loss study](https://pubmed.ncbi.nlm.nih.gov/36203934/). Its imaging protocol still fails at Step 6.

**Hearing.** Could clearing earwax make unaided hearing an ordinary target? Among people with [a right-ear average](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6623) above 25 dB HL in the previous development sample, examiners recorded impacted wax in 41 of 737 men and 19 of 446 women. Those unweighted counts [use the same ear](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/AUX_G.htm). They cannot tell us whether treatment would restore hearing in the others. We judged the exception too narrow.

**Practical access.** Of the 471 former passes, 58 stopped before this step. Among those reconsidered here, 43 lost eligibility and 173 gained it. [Prices, fees and alternative budgets](costs.md)

**Evidence.** 37 former candidates stopped before the data search (14 at Step 4, 4 at Step 5, 19 at Step 6). We checked [89 additional candidates](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#step-9/new) for data. We also distinguished reviews of a spot urine concentration from daily excretion, and single voids from 24-hour urine volume. [Assays and protocols](assays.md)

| Step | Men | Women | Either |
|---|---:|---:|---:|
| [9. Data](surveys.md) | 177 → 177 | 176 → 175 | 177 → 177 |
| [10. Age trend](trajectories.md) | 111 → 110 | 116 → 117 | 135 → 137 |
| [11. Direction](direction.md) | 56 → 52 | 64 → 60 | 67 → 63 |
| [12. Mortality](screen.md) | 46 → 41 | 56 → 52 | 58 → 54 |

The same test can clear the screen in just one sex. “Either” counts it once.

<details>
<summary>Each additional candidate checked for data</summary>

| Newly eligible measurement | Men | Women |
|---|---|---|
| [24 hr Creatinine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1490) | Step 9 · No matched data | Step 9 · No matched data |
| [24-hour urinary calcium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1485) | Step 9 · No matched data | Step 9 · No matched data |
| [Absolute CD4 Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/969) | Step 9 · No matched data | Step 9 · No matched data |
| [Absolute CD8 Count](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/970) | Step 9 · No matched data | Step 9 · No matched data |
| [Adjusted 24-hour urine volume](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/773) | Step 9 · No matched data | Step 9 · No matched data |
| [Aldosterone-to-renin activity ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7138) | Step 9 · No matched data | Step 9 · No matched data |
| [Alpha-fetoprotein](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/498) | Step 9 · No matched data | Step 9 · No matched data |
| [Alpha-tocopherol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1326) | Step 11 · Uncertain direction | Step 11 · Uncertain direction |
| [Ammonia](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/777) | Step 9 · No matched data | Step 9 · No matched data |
| [Annual grip strength loss](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6915) | Step 9 · No matched data | Step 9 · No matched data |
| [Apolipoprotein B to Apolipoprotein A1 ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2489) | Step 12 · C 0.525, q 0.1043 | Passed · C 0.581, q 0.0007 |
| [Average Diameter for HDL Particles](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2490) | Step 9 · No matched data | Step 9 · No matched data |
| [Average Diameter for LDL Particles](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2491) | Step 9 · No matched data | Step 9 · No matched data |
| [Average Diameter for VLDL Particles](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2492) | Step 9 · No matched data | Step 9 · No matched data |
| [Basal metabolic rate from fat-free mass (Cunningham 1980)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6702) | Step 10 · Unresolved reversal | Step 10 · Unresolved reversal |
| [Bioimpedance phase angle](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/221) | Passed · C 0.565, q 0.0002 | Passed · C 0.535, q 0.0029 |
| [Blood selenium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2154) | Step 10 · Inconsistent or insufficient trend | Step 10 · Inconsistent or insufficient trend |
| [Body weight variability between visits](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6931) | Step 9 · No matched data | Step 9 · No matched data |
| [Bone alkaline phosphatase](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/987) | Step 11 · Uncertain direction | Step 11 · Uncertain direction |
| [CD4 Cells, Percent](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/991) | Step 9 · No matched data | Step 9 · No matched data |
| [CD4/CD8 Ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/990) | Step 9 · No matched data | Step 9 · No matched data |
| [CD8 Cells, Percent](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/992) | Step 9 · No matched data | Step 9 · No matched data |
| [CGM glucose coefficient of variation](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/92) | Step 9 · No matched data | Step 9 · No matched data |
| [CGM glucose standard deviation](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6489) | Step 9 · No matched data | Step 9 · No matched data |
| [CGM time in range (70–180 mg/dL)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/89) | Step 9 · No matched data | Step 9 · No matched data |
| [CGM time in tight range (70–140 mg/dL)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6486) | Step 9 · No matched data | Step 9 · No matched data |
| [Concentration of Large HDL Particles](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2556) | Step 9 · No matched data | Step 9 · No matched data |
| [Concentration of Large VLDL Particles](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2558) | Step 9 · No matched data | Step 9 · No matched data |
| [Concentration of Small HDL Particles](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2562) | Step 9 · No matched data | Step 9 · No matched data |
| [Concentration of Small LDL Particles](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2563) | Step 9 · No matched data | Step 9 · No matched data |
| [Creatine Kinase, MB Isoenzyme](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/793) | Step 9 · No matched data | Step 9 · No matched data |
| [D-dimer](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/993) | Step 9 · No matched data | Step 9 · No matched data |
| [Deep (N3) sleep duration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/77) | Step 9 · No matched data | Step 9 · No matched data |
| [Estimated total water body volume](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/235) | Step 11 · Uncertain direction | Step 10 · Inconsistent or insufficient trend |
| [Extracellular-to-intracellular water ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/236) | Step 11 · Uncertain direction | Step 11 · Uncertain direction |
| [Fat-free mass index (FFMI)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/36) | Step 10 · Unresolved reversal | Step 10 · Inconsistent or insufficient trend |
| [Fructosamine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/952) | Step 9 · No matched data | Step 9 · No matched data |
| [HDL particle number](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1228) | Step 9 · No matched data | Step 9 · No matched data |
| [High-sensitivity cardiac troponin T (hs-cTnT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/570) | Passed · C 0.585, q &lt;0.0001 | Passed · C 0.611, q &lt;0.0001 |
| [IGF-1](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/815) | Step 11 · Uncertain direction | Step 11 · Uncertain direction |
| [Inhibin B](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/816) | Step 12 · C 0.566, q 0.4147 | Step 9 · No development linkage |
| [Isoleucine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2606) | Step 9 · No matched data | Step 9 · No matched data |
| [Jump power](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/922) | Step 9 · No matched data | Step 9 · No matched data |
| [Lactate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2607) | Step 9 · No matched data | Step 9 · No matched data |
| [LDL particle number](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1231) | Step 9 · No matched data | Step 9 · No matched data |
| [LDL particle size](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1232) | Step 9 · No matched data | Step 9 · No matched data |
| [Leucine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2608) | Step 9 · No matched data | Step 9 · No matched data |
| [Load–velocity estimate of back squat one-repetition maximum](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6634) | Step 9 · No matched data | Step 9 · No matched data |
| [Mean continuous-monitor glucose](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/88) | Step 9 · No matched data | Step 9 · No matched data |
| [Mean walking step width](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7099) | Step 9 · No matched data | Step 9 · No matched data |
| [Methylmalonic acid](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2235) | Passed · C 0.561, q 0.0014 | Passed · C 0.564, q &lt;0.0001 |
| [Mini-Cog score](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6617) | Step 9 · No matched data | Step 9 · No matched data |
| [Odor identification](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1794) | Step 10 · Flat or at resolution floor | Step 10 · Flat or at resolution floor |
| [Oxidized LDL concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6897) | Step 9 · No matched data | Step 9 · No matched data |
| [Oxygen desaturation index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1879) | Step 9 · No matched data | Step 9 · No matched data |
| [Plasma aldosterone concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7135) | Step 9 · No matched data | Step 9 · No matched data |
| [Plasma free normetanephrine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7140) | Step 9 · No matched data | Step 9 · No matched data |
| [Plasma non-esterified fatty acids](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7145) | Step 9 · No matched data | Step 9 · No matched data |
| [Plasma renin activity](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7136) | Step 9 · No matched data | Step 9 · No matched data |
| [Pyridoxal 5'-phosphate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1425) | Step 10 · Inconsistent or insufficient trend | Step 10 · Inconsistent or insufficient trend |
| [Quantitative urinary luteinizing hormone (LH)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/150) | Step 9 · No matched data | Step 9 · No matched data |
| [Red blood cell folate](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1426) | Step 11 · Uncertain direction | Step 11 · Uncertain direction |
| [Red-cell omega-3 index](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1427) | Step 9 · No matched data | Step 9 · No matched data |
| [REM sleep duration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/76) | Step 9 · No matched data | Step 9 · No matched data |
| [Retinol](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1430) | Step 11 · Uncertain direction | Step 11 · Uncertain direction |
| [Semen volume](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1102) | Step 9 · No matched data | Step 9 · No matched data |
| [Serum alpha-1 antitrypsin concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6689) | Step 9 · No matched data | Step 9 · No matched data |
| [Serum ceruloplasmin concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7142) | Step 9 · No matched data | Step 9 · No matched data |
| [Serum Copper](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1432) | Step 11 · Uncertain direction | Step 10 · Inconsistent or insufficient trend |
| [Serum growth hormone](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6892) | Step 9 · No matched data | Step 9 · No matched data |
| [Serum selenium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1434) | Step 10 · Inconsistent or insufficient trend | Step 11 · Uncertain direction |
| [Serum vitamin C](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1435) | Step 10 · Unresolved reversal | Step 11 · Uncertain direction |
| [Serum zinc](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1461) | Step 11 · Uncertain direction | Step 10 · Inconsistent or insufficient trend |
| [Small LDL particle concentration](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1234) | Step 9 · No matched data | Step 9 · No matched data |
| [Standing 30:15 RR interval ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/7118) | Step 9 · No matched data | Step 9 · No matched data |
| [Stop-signal reaction time](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/896) | Step 9 · No matched data | Step 9 · No matched data |
| [Stride length coefficient of variation](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6879) | Step 9 · No matched data | Step 9 · No matched data |
| [Stride time coefficient of variation](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6878) | Step 9 · No matched data | Step 9 · No matched data |
| [The volume of urine collection #2](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1566) | Step 9 · No matched data | Step 9 · No matched data |
| [The volume of urine collection #3](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1567) | Step 9 · No matched data | Step 9 · No matched data |
| [Time-loss injury incidence](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6884) | Step 9 · No matched data | Step 9 · No matched data |
| [Timed urine creatinine clearance](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6705) | Step 11 · Uncertain direction | Step 11 · Uncertain direction |
| [Two-hour plasma glucose (OGTT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/966) | Passed · C 0.550, q 0.0400 | Passed · C 0.567, q 0.0005 |
| [Urine osmolality](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1586) | Step 10 · Unresolved reversal | Step 11 · Uncertain direction |
| [Valine](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2718) | Step 9 · No matched data | Step 9 · No matched data |
| [Visit-to-visit diastolic blood pressure variability](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6926) | Step 9 · No matched data | Step 9 · No matched data |
| [Visit-to-visit fasting glucose variability](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6930) | Step 9 · No matched data | Step 9 · No matched data |
| [Visit-to-visit HbA1c variability](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6929) | Step 9 · No matched data | Step 9 · No matched data |
| [Visit-to-visit systolic blood pressure variability](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6924) | Step 9 · No matched data | Step 9 · No matched data |

</details>

## Finalists and formula inputs

| Panel | Passed individually | Terms tried together | Readings chosen | Development gain retained |
|---|---:|---:|---:|---:|
| Men | 46 → 41 | 41 → 36 | 13 → 6 | 98.1% → 95.3% |
| Women | 56 → 52 | 46 → 42 | 14 → 13 | 95.4% → 95.2% |

### Men

**New finalists** · [Bioimpedance phase angle](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/221), [High-sensitivity cardiac troponin T (hs-cTnT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/570), [Two-hour plasma glucose (OGTT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/966), [Methylmalonic acid](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2235)

**Lost finalists** · [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/82), [FEV1 to FVC ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/83), [Audiometric hearing threshold](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/156), [Blood lead](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1512), [Baseline mid-expiratory flow (FEF₂₅–₇₅)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1594), [LogMAR, initial](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1770), [Blood cadmium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2125), [Pure-tone average hearing threshold](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6623), [FEV₁/FEV₆ ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6629)

**Added to the equation** · None

**Removed from the equation** · Glycated hemoglobin, Upper arm circumference, C-reactive protein, Mean seated systolic pressure, Thigh circumference, Triceps skinfold, Waist circumference

### Women

**New finalists** · [Bioimpedance phase angle](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/221), [High-sensitivity cardiac troponin T (hs-cTnT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/570), [Two-hour plasma glucose (OGTT)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/966), [Methylmalonic acid](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2235), [Apolipoprotein B to Apolipoprotein A1 ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2489)

**Lost finalists** · [Forced vital capacity (best baseline value)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/82), [FEV1 to FVC ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/83), [Audiometric hearing threshold](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/156), [Blood lead](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1512), [Baseline mid-expiratory flow (FEF₂₅–₇₅)](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1594), [LogMAR, initial](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/1770), [Blood cadmium](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/2125), [Pure-tone average hearing threshold](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6623), [FEV₁/FEV₆ ratio](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-22.12#test/6629)

**Added to the equation** · Serum glucose, Standing height, Body weight

**Removed from the equation** · Blood cadmium, Fasting plasma glucose, Fasting triglycerides, Thigh circumference

## The equations on the same people

We applied each frozen model to the same test records. In the first comparison each model could estimate missing readings from its own auxiliary tests. The second requires all inputs for both equations. It was possible only for men in the internal test.

| Population | Test | People | Deaths | Pairs | Previous C | Revised C | Change (95% interval) |
|---|---|---:|---:|---:|---:|---:|---:|
| Men | Internal, estimates allowed | 11,556 | 3,203 | 61,045 | 0.6551 | 0.6412 | -0.0139 (-0.0298 to +0.0021) |
| Women | Internal, estimates allowed | 13,454 | 2,609 | 59,349 | 0.6098 | 0.6066 | -0.0033 (-0.0110 to +0.0044) |
| Men | Internal, fully measured | 1,736 | 687 | 12,507 | 0.7076 | 0.6746 | -0.0330 (-0.0721 to +0.0061) |
| Men | Later US surveys, estimates allowed | 4,794 | 162 | 5,421 | 0.7201 | 0.7038 | -0.0163 (-0.0528 to +0.0203) |
| Women | Later US surveys, estimates allowed | 5,158 | 81 | 2,820 | 0.7431 | 0.7305 | -0.0126 (-0.0481 to +0.0229) |

The estimates favor the prior equations, but every interval for the difference includes zero. These are comparisons of the entire revision. They cannot isolate the contribution of cadmium or any other single change. We had seen earlier results in both groups before revising the study.

[Previous filter order](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-22.11/docs/screen-history.md) · [All mortality comparisons](eligibility.md) · [How to reproduce the comparison](reproduce.md#compare-two-editions)
