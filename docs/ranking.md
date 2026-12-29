# Fit a score that ranks mortality risk

We need a single score for each person. We add up the contributions from their measurements. A higher score predicts earlier death.

Step 12 tested each biomarker separately. Now we want to know what each one adds to the others. At 120/80 and 120/70, systolic pressure is identical. Pulse pressure distinguishes the two readings, 40 and 50 mmHg.

### What counts as a correct prediction?

Within each study wave we compared people of the same sex. If one died while the other was still under observation, we knew the order. We gave one point for the correct order, half for a tie and zero for the reverse. The weighted fraction of points earned is the **C-index**. Guessing scores 0.50.

### How we account for chronological age

Suppose age alone gives one person an 80% chance of dying first. If they did, we multiply that comparison’s weight by 0.4. If the other died first, we multiply by 1.6. The expected weights then balance, since **0.80 × 0.4 = 0.20 × 1.6**.

That reasoning depends on how well the age model works. We estimated it in training and [tested what age alone could still predict](sensitivity.md). You never enter your age into the calculator.

### How we fit the curves

Each contribution can fall and then rise. Once it rises, it cannot turn back down. In training, a wrong prediction costs more the further apart the scores are. We also penalize sharp bends, large coefficients and reliance on imprecise estimates. We chose the penalties by testing on different fifths of the training sample.

[Training details](fitting.md) · [Where the comparisons came from](cohorts.md)

Explore the evidence · [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#fit/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-29.1#fit/women)

[Next → Find how few readings keep 95% of the gain over chance](panel.md)
