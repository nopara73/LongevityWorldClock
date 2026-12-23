# Archived decisions

For the study design and current evidence see the [analysis](analysis-plan.md). This archive explains which judgments involved previously seen data.

- [Model decisions through v2026-12-22.12](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-22.12/docs/model-decisions.md) preserve the reasoning behind the surveys, fitting, scale, handling of incomplete profiles and panel changes up to that edition.
- [Comparisons by release](screen-history.md) give the edition identifiers, changes in the screened measurements and paired comparisons of both equations.
- [Individual rechecks](rechecks.md) trace names, protocols and candidates that needed a decision of their own.

## Measurement identity and eligibility

We count methods of measuring the same quantity once. We chose a seated count for resting heart rate and compared methods in people who had both the manual measurement and an ECG. They can differ even at the same visit. We removed tasks where a participant chooses an ordinary pace or level of effort. We kept best efforts. We also distinguished transient indicators of exposure from harmful substances that accumulate in the body. [Methods](methods.md) · [Behavior and exposure](behavior-review.md)

We judged access by whether an ordinary person in most countries could obtain the complete result about as easily as routine bloodwork. We kept discoveries from outside the 97 recommendations. Only the [frozen documents](recognition.md) can establish support for an adult use. We knew some results when choosing the documents. We also tested how the selected panels change when we remove the support credited to documents 86–97.

## Mortality and medical interpretation

A measurement can predict who dies earlier among peers even if its median barely changes with age. We removed the age-trend requirement and checked medical consistency after testing mortality. An exploratory comparison of several curve families on development records informed our choice of a penalized spline with at most one turn. We used that same family for every eligible reading. We allowed for the choice of direction, shape and smoothing in the [test of a single measurement](criteria.md#allowing-for-direction-and-shape). That calculation does not account for the choice of research design itself. A weakly supported tail remains unresolved even when the other side is convincing.

## Clinical cohorts and reference scores

In hospital-only studies observation stops at live discharge. We also trained both equations without patient studies. Both [sensitivity analyses](sensitivity.md) include fresh selection, fitting and calculation of reference years. Our internal and later US comparisons reuse evaluation samples. New participants with all required measurements would provide a stronger test.

Several terms in each equation depend on the same body measurements. In the [simulations used for reference years](scale.md) we require them to agree within each simulated profile. The mortality model estimates the expected contribution of each term separately for incomplete records. The calculator requires a complete set of observed inputs.
