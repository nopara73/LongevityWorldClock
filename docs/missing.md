# Estimate the contributions of missing readings

A man’s urine albumin is 15 mg/L. We know what that reading contributes on its own. To calculate the albumin-to-creatinine ratio, we also need his urine creatinine.

### What might the missing result be?

Some urine samples are more dilute than others. With the same amount of albumin per litre, a higher creatinine concentration gives a lower ratio. Here are three possible results for this man.

| Creatinine | Albumin / creatinine | Ratio contribution |
| --- | ---: | ---: |
| 50 mg/dL | 30 mg/g | 0.0109377 |
| 100 mg/dL | 15 mg/g | 0.0076728 |
| 150 mg/dL | 10 mg/g | 0.0027866 |

![One urine albumin result, different concentrations](assets/step-17.svg)

### Average the contributions

We learned from the development sample which creatinine readings are more likely given the albumin result. For each possible reading we calculate the ratio and look up its contribution. Then we take the probability-weighted average.

With just urine albumin, the estimated contribution of the ratio is **0.0040455**. If creatinine comes back at 100 mg/dL, we use **0.0076728**.

We use the same albumin reading in both calculations. Every other combination shares its ingredients in the same way.

Only [readings used by the final equation](measurements.md) can help fill gaps. We fit the estimates again after choosing the weights. For example, grip cannot affect a man’s score, even if other readings are missing.

The research database uses age at examination. For a visitor we average over the possible ages given the submitted readings. The calculator never asks for age.

[How we calculate the average](fitting.md#partial-records) · [What happened when we hid real readings](risk-curves.md)

[Next → Put the mortality curves on a common scale](groups.md)
