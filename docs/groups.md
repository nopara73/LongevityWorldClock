# Put the mortality curves on a common scale

The men’s grip curve covers 58 months. The men’s red cell distribution width curve covers 130 months. Expressing both as days per year gives them the same units. It doesn’t tell us whether a difference of one unit on each curve is equally informative.

### Start with a pair of readings

![Men’s grip strength · score before calibration](assets/step-18.svg)

At 30 kgf the grip curve gives 15.188. At 50 kgf it gives 0.000. The gap is **15.188**. If the man with weaker grip dies first, the curve ranks this pair correctly. If he outlives the stronger man, it gets the pair wrong.

### Learn how much to trust the gap

If we estimate grip from lung function, a good prediction could just tell us that lung function matters. To learn how much to trust grip itself, we used only the **503,443 comparisons** where both men took the grip test.

A small multiplier makes the prediction close to a coin toss. A large one makes it more confident and costs us more when we’re wrong. We chose the multiplier that best balanced those bets.

For grip the fitted multiplier is **0.032789**. Our gap becomes 15.188 × 0.032789 = **0.4980**. In the model used for calibration, this corresponds to 62.2% for the predicted order of this pair. It says nothing about either man’s absolute probability of dying.

### Repeat for each curve

We fit each multiplier separately for men and women using pairs with that measurement. The multiplier changes the size of the gap while preserving every bend and plateau. Expressing the curve in hours instead of days would make the multiplier 24 times smaller and leave the result unchanged.

[The fitting calculation](fitting.md#calibration) · [Every multiplier for men](men.md#how-the-curves-add-up) · [Every multiplier for women](women.md#how-the-curves-add-up)

[Next → Discount information the curves share](ranking.md)
