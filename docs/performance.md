# Test the equations on people held out of training

We can check a prediction only when we know which person in a pair died first.

### Count the comparisons we can settle

A higher score for the person who died first earns one point. Equal scores earn half a point. We compare within sex and study wave, give each participant equal weight and give less credit to comparisons where age already makes the order easy to predict.

We kept 3,547,561 comparable pairs of men and 3,768,843 pairs of women in the internal test. People appear in many pairs. Our intervals account for that dependence and for the sampling design.

### Try the score on two groups

We held out participants within studies and the 2015–18 US surveys. To enter either test a person needed at least one measured term in the final equation. “Measured” is the average share of those terms we could calculate from actual readings. We learned weights in development and interpreted local tests using other sampling units’ readings. Both tests are exploratory because we saw the results during development.

| Panel | Test | People | Deaths | Measured | C-index (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 12,865 | 3,525 | 54.0% | 0.6329 (0.6200–0.6456) |
| Women | Internal | 15,006 | 2,907 | 52.3% | 0.6320 (0.6182–0.6457) |
| Men | Later | 4,795 | 162 | 71.5% | 0.7257 (0.6622–0.7812) |
| Women | Later | 5,158 | 81 | 73.2% | 0.6863 (0.6030–0.7591) |

![C-index on the two test samples](assets/step-23.svg)

We scored every eligible record. The later surveys had shorter follow-up and fewer deaths.

Compared with Step 20, distributing influence changed the internal C-index by -0.019 percentage points in men and -0.017 in women. [All paired comparisons](full-results.md#changes-in-mortality-ranking)

All four paired 95% intervals for the difference included zero. Only 35 test participants had every direct reading.

### How much did the age change between visits?

We scored each visit independently. We compared the root mean square (RMS) change in years that we optimized with the median absolute change a typical person experienced. The last column shows how often the final age moved by more than ten years.

| Panel | Retested | RMS at Step 20 | RMS at Step 21 | Median at Step 20 | Median at Step 21 | Over 10 years |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | 178 | 9.10 | 9.43 | 4.71 | 4.61 | 26.4% |
| Women | 217 | 8.69 | 8.78 | 5.48 | 5.32 | 22.1% |

Subtracting Step 20 from Step 21 gives **-0.10 years (95% CI -0.48 to +0.93)** for men and **-0.17 years (95% CI -0.55 to +0.28)** for women.

The root mean square gives larger swings more weight. It changed by +0.32 years (95% CI -0.05 to +0.64) for men and +0.09 years (95% CI -0.16 to +0.31) for women.

RMS change rose in both test groups. The 95% intervals include zero for both sexes. When we used only blood tests, the increase in men was **+0.27 years (95% CI +0.01 to +0.49)**. This was an exploratory comparison. The joint retests included no grip test. [Timing and paired intervals](full-results.md#repeat-visits)

[Next → Convert the mortality score to years](years.md)
