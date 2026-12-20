# Define the measurement before testing it

Run `python -m lwc.catalogue` to replay the archived choices. Stable keys let a reader challenge one decision and trace its consequences.

| Round | Question | Remaining |
|---|---|---:|
| Start | Candidate inventory | 8,900 |
| 1 | Is the measurement numerical, distinct and independent of personal ratings? | 6,855 |
| 2 | Does a selected recommendation source recognize it or the construct it measures? | 1,281 |
| 3 | Can we calculate it without chronological age? | 1,208 |
| 4 | Does it measure a physiological state or capacity? | 1,056 |

## 1 · Measurement identity

The historical [quantitative list](../evidence/quantification.jsonl) has 7,654 entries derived from 7,593 inventory rows. The other 1,307 have no retained quantitative mapping in the archived list. The [recovered audit](../provenance/README.md) accounts for all 1,307 and documents mistakes, including combined grip strength. Among the 7,654 entries, 686 are aliases and 101 require ratings. A [further review](../evidence/adjudication.jsonl) removed 12 instruments that depend on a judgement, including ratings inside composite scores.

Measurements calculated from the same observations that must always agree after unit conversion share one identity. Separate blood pressure readings and their average need not agree. They can enter the inventory separately. A later [joint modelling step](model.md) removes redundant representations. Self-rating one's health and timing a standardized test have different evidential status even if both yield numbers. A numerical recall of an event or duration can still be inaccurate.

## 2 · Recognition

The [85 sources](../evidence/documents.jsonl) include formal guidelines, recommendations and selected public longevity protocols. They do not have equal authority. The [matching record](../evidence/recognition.jsonl) links the metric to the named construct. A proxy can qualify even if the document gives only the target construct. This is a relevance filter. It does not imply endorsement of the proxy or agreement on an optimal value.

## 3 · No birthday

The [age audit](../evidence/age_exclusions.jsonl) removes equations, norms and test targets that require age. Raw measurements and independently specified age-free alternatives remain eligible. Sex is used to define separate models. Measured height is allowed as an ingredient.

## 4 · State or behavior

The [behavior audit](../evidence/behavior_exclusions.jsonl) removes intake, activity prescriptions, adherence and similar scores. An individual's capacity on a standardized test can remain. Ambiguity remains for sleep measurements. Wrist-estimated sleep timing consistency is treated as an observed state, whereas an intended bedtime is a behavior.

The judgments in these four rounds are historical research inputs with the listed corrections. The release does not claim a new systematic review or independent double coding.

[Next, decide what is feasible](access.md)
