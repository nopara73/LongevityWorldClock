# A common blood draw is the access benchmark

| Round | Kept | Removed at this step |
|---|---:|---:|
| 5 · Practical access | 424 | 632 |
| 6 · Dedicated synthesis | 282 | 142 |
| 7 · Modifiable | 270 | 12 |

## 5 · Could a person get the actual measurement?

Accept a normal outpatient visit, common laboratory service, ordinary gym or affordable home equipment. Judge the specified test, including the required hardware and protocol. A large imaging center, exercise physiology laboratory or unusual send-out assay exceeds the benchmark. The rule is an operational choice. It does not guarantee local availability or affordability.

The [decision file](../evidence/access.jsonl) records the assigned [route](../evidence/routes.jsonl) and the previous decision. The review covered the entire list reaching this point, including historical exclusions. Only 1,056 decisions apply after earlier corrections.

| Case | Decision | What happened later |
|---|---|---|
| Cystatin C | Include by explicit exception | Selected for men |
| Grip strength | Include a hand dynamometer | Selected for men |
| Leg press | Include a standard gym machine | No matched population for mortality and a usable age profile |
| Spirometry | Include basic home or clinic measurements | Peak flow entered both equations |
| Direct VO₂max and VO₂peak | Exclude gas analysis | A Cooper run estimate qualified for access but failed the evidence step |
| DXA compartments | Exclude imaging | Impedance estimates were reviewed separately |
| High-sensitivity cardiac troponin T | Exclude specialized assay | Did not reach the mortality screen |
| Periodontal attachment loss | Include a dental exam | Selected for both sexes, requires probing multiple sites |

A home device can pass this screen while differing from the research instrument. The access decision says nothing about agreement between devices. In particular, these equations have no validation using a household peak-flow meter or an arbitrary wearable's sleep score.

## 6 · Does a review focus on the metric?

Keep measurements with an identified dedicated systematic review, meta-analysis or a dedicated pooled analysis within a larger review. A paper can examine multiple methods for measuring one construct if it evaluates the variant under consideration. A trial review using the value as an incidental readout is insufficient. The [review ledger](../evidence/reviews.jsonl) records citations and exclusions. It contains earlier appraisals, not a new literature search. It establishes precedent for studying the measurement, without requiring mortality as the outcome.

## 7 · Can the result change?

Use [the decision ledger](../evidence/actionability.jsonl) to exclude traits that are practically fixed in adults. Height can enter a modifiable ratio. This is a feasibility judgment about changing the reading. Changing the reading need not change survival.

[Next, assemble the surveys](surveys.md)
