# Exclude conflicts with recommendations

If your lungs lose capacity, your score shouldn’t improve.

Take [FEV₁/FVC](https://nopara73.github.io/LongevityWorldClock/curves/#m83). It measures how much of a full forced breath you can blow out in the first second. Suppose you still blow out 3 litres in that second, but the total falls from 4.5 to 4 litres. The ratio rises from 67% to 75%. Both the men’s and women’s curves give you a better score.

That’s why **we check the combination and each of its inputs**.

We compare every improvement on the curve with the [101 sources](../research/selection/sources.md). Direct advice against the change rules it out. A proposed healthy range or a personal preference needs a second finding against the same change, such as crossing a risk boundary. A flat score gives no incentive either way.

For each participant, we hold the other inputs fixed and vary one across its measured range. If the score can improve anywhere by going against those recommendations or losing capacity, we exclude the combination for that sex. We only count improvements inside the measured range of the combination.

We checked [all 70 sex-specific combinations](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/combined). The input check alone ruled out [another 44 curves](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/inputs). These are possible changes. We didn’t observe people making them.

**[56 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-14/kept) remain**, 48 for men and 51 for women.

[Each input and its result](../research/selection/decisions.md#one-input-at-a-time) · [All conflicts](../research/selection/decisions.md#step-14-conflicts) · [How we interpret recommendations](../research/selection/methods.md)

## Painful losses

- **[Pulse pressure](https://nopara73.github.io/LongevityWorldClock/curves/#m7414)** fell out for both sexes. At a systolic pressure of 135 mmHg, raising diastolic pressure from 80 to 85 mmHg narrowed the gap and improved the score.
- **[Waist-to-hip ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m32)** fell out for women. With hips at 100 cm, increasing the waist from 70 to 75 cm improved the score. The men’s result fell out at Step 13.
- **[Triglyceride-to-HDL ratio](https://nopara73.github.io/LongevityWorldClock/curves/#m7080)** fell out for women. Raising HDL above 100 mg/dL could improve the score even where the recommendations caution against going higher.
- **[Calculated LDL cholesterol](https://nopara73.github.io/LongevityWorldClock/curves/#m93)** fell out for both sexes. All three formulas could give a better score for raising LDL against direct advice.
- **[Resting heart rate](https://nopara73.github.io/LongevityWorldClock/curves/#m9)** fell out for women. The two readings disagreed about applying a low-pulse example without knowing heart rate variability. We used the first reading as planned.
- **[Albumin-adjusted calcium](https://nopara73.github.io/LongevityWorldClock/curves/#m7235)** fell out for both sexes. With calcium held fixed, raising albumin beyond the upper reference limit could improve the score.

[Next → Eliminate biomarkers that undermine clock repeatability](finalists.md)
