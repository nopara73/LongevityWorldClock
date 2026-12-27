# Which records feed the clock?

The [screening supplement](../research/release.json) supplies the decisions through Step 13. The [source register](../research/sources.md) documents accessible material. The [recommendation and review decisions](../research/decisions-9-11.jsonl) and [survival results](../research/results/screening.json) give the current screening by measurement and sex.

[Step 14](../studies/variation/decisions-14.md) checks every surviving biomarker and the readings needed to compute it. Each search starts from that sex’s Step 13 list after removing any biomarker that failed repeatability itself or needed an input that failed.

[Eligibility](eligibility.json) records the two source digests, the decisions by sex, measured overlap, isolated tests and equivalent terms. The [selection summary](selection.json) gives the selected budget and development performance for each model. The [development lock](lock.json) fixes the candidate sets, fitted parameters and age adjustments before evaluation.

The files `screen.json`, `availability.json` and `screening.json` in **this directory** preserve the original inventory, data acquisition and cohort records. Some also contain earlier screening decisions. Use the [full decision table](../docs/eligibility.md) to follow a measurement into the equations. The [archive](../provenance/v2026-12-25.5/) preserves analyses specific to the previous clock.

The [published formulas](../README.md) use the primary coefficients and the corresponding year tables. The [validation chapter](../docs/performance.md) distinguishes observed from reconstructed readings. The [year lock](years-lock.json) ties each conversion to the same equations.
