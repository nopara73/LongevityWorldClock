# Eliminate biomarkers that undermine clock repeatability

If you take the same tests twice, a change in one result can offset a change in another. What matters is how much your biological age changes when you repeat the whole set.

We calculated biological age separately at two visits for 404 men and 470 women. We looked for weights that brought each person’s two ages as close together as possible while preserving the spread of ages between people and our ability to rank mortality risk. [Step 20 shows how](stability.md).

**We excluded biomarkers that received zero weight.** We also stopped using their readings to estimate missing results, unless a surviving formula needed them.

We lost [12 of 48 in men](https://nopara73.github.io/LongevityWorldClock/curves/#step-15/lost?sex=men) and [8 of 51 in women](https://nopara73.github.io/LongevityWorldClock/curves/#step-15/lost?sex=women). Most still contributed in the other sex. Only 2 of the 56 candidates disappeared entirely.

**[54 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-15/kept) remain**, [36 for men](https://nopara73.github.io/LongevityWorldClock/curves/#step-15/kept?sex=men) and [43 for women](https://nopara73.github.io/LongevityWorldClock/curves/#step-15/kept?sex=women).

## Painful losses

### Out of both clocks

- **[Forced vital capacity](https://nopara73.github.io/LongevityWorldClock/curves/#m82)** gave more consistent scores than peak flow in women. Its [repeatability](fitting.md#repeatability) was 0.95 out of 1, compared with 0.87 for peak flow. Yet both clocks kept peak flow and dropped forced vital capacity.
- **[Combined grip strength](https://nopara73.github.io/LongevityWorldClock/curves/#m7074)**, the sum of each hand’s best effort, fell out here in men and at [Step 13](screen.md) in women. Men also lost [maximum grip strength](https://nopara73.github.io/LongevityWorldClock/curves/#m53). Nobody repeated grip alongside the other tests, so we had to [estimate grip at both visits](fitting.md#repeatability).

### Out of the men’s clock

- **[Hemoglobin](https://nopara73.github.io/LongevityWorldClock/curves/#m100) and [hematocrit](https://nopara73.github.io/LongevityWorldClock/curves/#m101)** both received zero weight. The clock still used red blood cell count and red cell distribution width.
- **[Upper arm circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m28) and [thigh circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m29)** both fell out. So did [arm muscle circumference](https://nopara73.github.io/LongevityWorldClock/curves/#m6628), which accounts for the thickness of the triceps skinfold.

### Out of the women’s clock

- **[Ferritin](https://nopara73.github.io/LongevityWorldClock/curves/#m126)** gave a consistent score across visits, with repeatability of 0.87 out of 1. It still received zero weight alongside the other tests.
- **[Total iron-binding capacity](https://nopara73.github.io/LongevityWorldClock/curves/#m128)** dropped out as a separate predictor. We still use the reading to calculate [transferrin saturation](women.md#calculated-values).

[Next → Compare ways to combine the mortality curves](model.md)
