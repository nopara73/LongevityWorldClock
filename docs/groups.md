# Put the mortality curves on a common scale

The men’s grip curve covers 58 months. The men’s red cell distribution width curve covers 130 months. Expressing both as days per year gives them the same units. It doesn’t tell us whether a difference of one unit on each curve is equally informative.

### Start with a pair of readings

![Men’s grip strength · score before calibration](assets/step-17.svg)

At 30 kgf the grip curve gives 15.188. At 50 kgf it gives 0.000. The gap is **15.188**. If the man with weaker grip dies first, the curve ranks this pair correctly. If he outlives the stronger man, it gets the pair wrong.

### Learn how much to trust the gap

A very small multiplier makes every comparison close to a coin toss. A large multiplier makes a confident prediction, which costs us more when it’s wrong. We choose the multiplier that best balances those bets across development pairs.

For grip the fitted multiplier is **0.069773**. Our gap becomes 15.188 × 0.069773 = **1.0597**. In the model used for calibration, this corresponds to 74.3% for the predicted order of this pair. It says nothing about either man’s absolute probability of dying.

### Repeat for each curve

We fit one multiplier per biomarker, separately for men and women. Multiplying by a positive number changes the size of the gap while preserving every bend and plateau. If we’d expressed the original curve in hours instead of days, the multiplier would be 24 times smaller and the result would be the same.

[The fitting calculation](fitting.md#calibration) · [Every multiplier for men](men.md#how-the-curves-add-up) · [Every multiplier for women](women.md#how-the-curves-add-up)

[Next → Discount information the curves share](ranking.md)
