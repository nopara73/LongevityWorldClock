# Research rules

## Inventory and numbers

Add every measurement discovered at any stage to the starting inventory, including splits, proxies, variants, ingredients and rejected ideas. Keep the original wording and parents. Link alternate names to their decisions, screen genuinely new measurements from the start and run `python -m lwc.backfill --write` before reproduction. Keep bulk catalogue imports in searchable families with traceable members. Record materially different quantities or contexts individually. Backfilling a name must never count an archived member twice. Reconcile every later discovery and historical recheck by original ID. Link verified equivalents to their decisions, explain nonmeasurements and screen each distinct protocol from Step 2 through its first exclusion or final result. A label alone never counts as screening.

Generate current numbers from the released evidence and results wherever they appear. Release checks must compare the README, paper, calculator, reader and appendices with those records. Fail the release on disagreement. In archived comparisons, label both releases explicitly. Distinguish changes between editions from exclusions within an edition. Account separately for changes in counting units, grouping, splits and aliases. Verify both accounts against the underlying IDs.

## Screening

Run the filters in the published order. After inventory and definitions, check age dependency, personal history, progression, volition, modifiability, access, recommended use and dedicated reviews in sequence. Require an explicit decision for every measurement that reaches each filter. Step 11 requires usable linked measurements, ages at measurement, sex, mortality status and follow-up time. Never filter on an age trend, peak or reversal. When the order changes, reassess newly reached measurements and retain the old evidence.

For Step 12, use all available development records separately by sex. Pool compatible readings. Apply the same monthly cutoff to deaths and survivors with enough potential follow-up. Omit unknown outcomes and examinations before follow-up entry. Fit a continuous age curve and a single-turn natural cubic spline to individual time lived. Use the maximum raw two-term statistic over estimable months. This is an unweighted association screen. Keep clock evaluation separate.

Estimate the age profile without mortality. Shuffle residuals in intact, compatible sampling groups across studies and waves, retaining age dependence, genuine dependencies and the original outcomes. Don’t restrict exchanges by population label. Use one assignment across all months per draw. Refit the complete search, including the knots and sampling covariance, on every draw. Count ties and the observed assignment. Apply Benjamini–Hochberg within sex. Check actual exchanges and null calibration. Report insufficient support and limitations of exchangeability, follow-up and pooling. See the [methods](../research/methods.md).

Step 13 — **Require a medically defensible direction of improvement.** We exclude relationships that contradict established medical knowledge or where the desirable direction of change is medically controversial.

- **13a.** Describe only the observed association with survival. Generate it from each fitted curve in ordinary units. State a shared trend once. Include relevant turns, differences by sex and uncertainty. Keep age references, protocols and detailed calculations separate. Never frame the question as a clock score, incentive or intervention.
- **13b.** Select the lightest general-purpose model in the newest available generation at its lowest reasoning effort. Prefer a dated snapshot when available. Freeze the [request set and first-pass rule](../research/review-plan.json) before the first call. For every biomarker, use only its description and the question below. Ask for separate verdicts and one-sentence reasons by eligible sex. Never add a sex that failed Step 12.

Would you generally recommend optimizing this biomarker in the direction suggested by our findings? Judge only the direction of change across the range described. Do not require the exact numerical optimum to be an established target.

Use two complete, independent passes with identical inputs and settings. Start each call with no tools, conversation history, prior judgments or other biomarkers. Only **Yes** in the first pass qualifies for that sex. Use the second pass solely to measure reproducibility. Report missing answers, exact three-way agreement and pass/exclude agreement overall and by sex. Show every disagreement. Never break ties, replace a decision or resample to obtain agreement.

Preserve both responses and the exact inputs, model settings and links to each curve. Replay these records to reproduce the results. State that model judgments have no independent clinical validation. A population association cannot establish a treatment effect.

While the clocks are paused, [rerun the affected screening steps only](../research/reproduce.md). For a clock release, [rerun the affected steps](reproduce.md#rerun-a-changed-step). Follow dependencies until the inputs and methods match the verified analysis, including sensitivity analyses. Equal counts alone are insufficient. Record the comparison, refresh affected locks and regenerate the publication through Actions.
