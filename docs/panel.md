# Find how few readings keep 95% of the gain over chance

A shorter list of tests is useful if it tells us nearly as much. We can try shorter lists without removing a single curve from the equation.

### Decide which reading to ask for next

We start with no results. At each turn we add the reading that lets us recover the most variation in the full score by a linear estimate. A new reading can also unlock a calculation that requires two ingredients. We repeat until every reading is available.

### Test each length

We used five-fold cross-validation. Four groups taught us which readings to request and how to combine them. We tested each length on the remaining group and rotated that role through all five.

The individual mortality curves had already been learned from the development sample. This tests the choice of readings given those curves. The separate test samples are in [Step 21](performance.md).

![C-index by number of readings supplied](assets/step-19.svg)

### Measure the gain over chance

For men the full score reached 0.6527. Random guessing gives 0.5000. Keeping 95% of the gain means reaching **0.50 + 0.95 × (0.6527 − 0.50) = 0.6451**.

| Panel | Full C-index | Goal | First length | C-index there |
| --- | ---: | ---: | ---: | ---: |
| Men | 0.6527 | 0.6451 | 28 | 0.6461 |
| Women | 0.6506 | 0.6431 | 22 | 0.6451 |

This is the first crossing along the tested order. A different combination could do better. We kept the same people in every comparison, including people missing all the requested tests. They receive a common estimate in this exercise. The calculator requires at least one usable result.

[Which readings entered at each length](full-results.md#reading-order). The full equation stays in place at every length. An individual’s uncertainty depends on which readings are missing.

[Next → Estimate uncertainty from missing readings](risk-curves.md)
