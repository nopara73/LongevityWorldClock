# Require a medically defensible direction of improvement

According to the [fitted curve](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#test/20/men), men aged 60 with a 108 cm waist lived longer on average than men of the same age with a 90 cm waist.

Should a man with a 90 cm waist try to make it larger? Step 12 compared different men. It can’t tell us what would happen if one man gained weight.

We exclude relationships that contradict established medical knowledge or where the desirable direction of change is medically controversial.

### How we judged the direction

We translated each curve into a short description. When both sexes passed Step 12, we showed the two results together. We asked GPT-6.3 Astra to judge each sex separately. Here is the complete example, followed by the model’s answers.

**[Waist circumference](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/20/men)**

For waist circumference, survival was longest near 108 cm in men. Both lower and higher readings were associated with shorter survival. Smaller waist circumference was associated with longer survival, down to 69.4 cm in women.

Would you generally recommend optimizing this biomarker in the direction suggested by our findings? Judge only the direction of change across the range described. Do not require the exact numerical optimum to be an established target.

**Men · ❌ No**

Increasing waist circumference toward 108 cm in men with smaller waists would generally conflict with recommendations to reduce abdominal adiposity and cardiometabolic risk.

**Women · ✅ Yes**

Reducing waist circumference in women toward the lower end of the described range generally aligns with recommendations to reduce abdominal adiposity and cardiometabolic risk.

The numbers illustrate the [fitted curves](../research/methods.md#translating-the-curve-into-readings), usually at age 60. They don’t establish personal targets.

Only **Yes** passed. Of the 203 judgments across 112 biomarkers, 104 were Yes, 32 were No and 67 were Controversial.

### How often did the answer change?

We fixed every prompt before the first run. Then we asked twice, starting each call with an empty history and no tools. We kept the model and its low reasoning setting the same. We decided in advance to use the first answer for selection.

| Group | Same verdict | Same pass or exclude decision |
|---|---:|---:|
| Overall | 185/203 (91.1%) | 194/203 (95.6%) |
| Men | 92/101 (91.1%) | 97/101 (96.0%) |
| Women | 93/102 (91.2%) | 97/102 (95.1%) |

A switch between No and Controversial changes the verdict but leaves the decision unchanged. In **9 of 203 cases**, using the second answer would have changed which associations passed.

[See every disagreement](../research/agreement.md#every-disagreement) · [Read both answers for every biomarker](../research/medical.md)

This measures how often the model repeated itself. No clinician independently reviewed the decisions. We knew some of the associations when we chose the wording.

### Painful losses

**[Total cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/95/men)**

For total cholesterol, survival was longest near 232 mg/dL in men. Both lower and higher readings were associated with shorter survival. Higher total cholesterol was associated with longer survival, up to 248 mg/dL in women. The apparent decrease in survival above that value was uncertain.

**Men · ❌ No**

Although lowering elevated cholesterol is generally beneficial, intentionally raising lower cholesterol toward the observed survival optimum is not supported by established cardiovascular evidence.

**Women · ❌ No**

Intentionally increasing total cholesterol toward 248 mg/dL is not generally recommended, as higher atherogenic cholesterol increases cardiovascular risk despite the observed survival association.

**[Serum creatinine](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#review/109/men)**

Lower serum creatinine was associated with longer survival, down to 0.6 mg/dL in men and 0.44 mg/dL in women.

**Men · ⚠️ Controversial**

Lower creatinine can reflect better kidney function, but reductions toward the lower end of this range may reflect muscle loss rather than improved health.

**Women · ⚠️ Controversial**

Lower creatinine can indicate better kidney function, but very low levels may reflect reduced muscle mass or malnutrition, making deliberate lowering questionable.

We started with 112 biomarkers with a mortality association. We kept [53 in men](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#step-13/kept?sex=men) and [51 in women](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#step-13/kept?sex=women). 42 passed in both.

**[62 biomarkers](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-25.1/#step-13/kept) remain.**

This screening ends here. The [published equations](https://github.com/nopara73/LongevityWorldClock/tree/v2026-12-25.5) use the [screening that produced them](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/direction.md).

[Continue with the published clock → v2026-12-25.5, Step 14](https://github.com/nopara73/LongevityWorldClock/blob/v2026-12-25.5/docs/model.md)
