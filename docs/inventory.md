# Inventory all the ways a human being can be measured

The [source workbook](https://docs.google.com/spreadsheets/d/1bJRR2H0Xe8YGeFup7uCGXUHV2sLV7A0i-RXQrIfWEkc/edit) collected **8,900 candidate entries**, from vital signs and laboratory measurements to exercise, cognition, wearable outputs, genetics and multi-input calculators. These include variants, overlapping observations and qualitative concepts. This is a finite starting list. There is no reliable denominator for every possible human measurement.

Use [the measurement lookup](../provenance/README.md) to trace any original entry. For example, `python -m lwc.trace "VO2max"` distinguishes the direct test from its estimates.

## Reproduce the starting point

1. Check out a release. The [inventory](../evidence/inventory.jsonl) gives each entry its workbook row number, `raw`. The [source index](../evidence/sources.jsonl) resolves `source` and `extra` to 2,477 distinct source references.
2. Follow the mapping from `raw` to `entry` and `metric` in [quantification](../evidence/quantification.jsonl). One source entry can generate several measurements. An alias can lead to the same metric as another entry.
3. Run `python -m lwc.catalogue` in a working copy or use the [isolated replay](reproduce.md). The script checks keys, foreign references and coverage, then recomputes every set through Round 7. It does not need a login, a language model or the live spreadsheet.

The records were extracted from a workbook snapshot last modified on 19 December 2026 UTC. The exported XLSX had SHA-256 `a0f127f38c8da55e8b3f3ac232cedd8852355e48106f05f5a722c46150a86105`. A fresh Google export can have different container metadata. The [study lock](../results/lock.json) covers the normalized files that actually enter the study.

## What is reproducible

The archive preserves candidate generation as data. The original search was iterative, with human and AI suggestions, public survey dictionaries, recommendations, commercial tests and follow-up additions. It had no registered search string. Replaying those judgments cannot prove completeness. Sources have their own terms of use. The MIT license applies to the project code.

To extend the inventory, add stable IDs and source references, resolve the new entries at every applicable step and rerun the whole pipeline. Keep the old release intact.

[Continue to the first four screens](filters.md)
