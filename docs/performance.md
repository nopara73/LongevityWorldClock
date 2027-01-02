# Test the equations on people held out of training

We can check a prediction only when we know which person in a pair died first.

### Count the comparisons we can settle

A higher score for the person who died first earns one point. Equal scores earn half a point. We compare within sex and study wave, give each participant equal weight and give less credit to comparisons where age already makes the order easy to predict.

We kept 3,575,276 comparable pairs of men and 3,768,843 pairs of women in the internal test. People appear in many pairs. Our intervals account for that dependence and for the sampling design.

### Try the score on two groups

We held out participants within studies and the 2015–18 US surveys. “Pool observed” is the average share of Step 14 biomarkers measured per person. We learned weights in development and interpreted local tests using other sampling units’ readings. Both tests are exploratory because we saw the results during development.

| Panel | Test | People | Deaths | Pool observed | C-index (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,442 | 3,609 | 51.0% | 0.6421 (0.6291–0.6550) |
| Women | Internal | 15,006 | 2,907 | 51.0% | 0.6318 (0.6181–0.6454) |
| Men | Later | 4,795 | 162 | 66.4% | 0.7281 (0.6692–0.7799) |
| Women | Later | 5,158 | 81 | 71.4% | 0.6861 (0.5996–0.7613) |

![C-index on the two test samples](assets/step-23.svg)

One eligible record lacked a compatible complete profile. The later surveys had shorter follow-up and fewer deaths.

Compared with Step 20, distributing influence changed the internal C-index by -0.17 percentage points in men and +0.04 in women. [All paired comparisons](full-results.md#changes-in-mortality-ranking)

All four paired 95% intervals for the difference included zero. Everyone in the test samples had at least one missing reading.

### How much did the age change between visits?

We scored each visit independently. The two middle columns show median absolute changes in years before and after distributing influence. The last column shows the share whose displayed age moved by more than ten years with the final weights.

| Panel | Retested | Step 20 | Step 21 | Over 10 years |
| --- | ---: | ---: | ---: | ---: |
| Men | 178 | 5.72 | 4.66 | 20.2% |
| Women | 217 | 5.60 | 5.73 | 22.1% |

The median change was smaller for men and slightly larger for women. Subtracting Step 20 from Step 21 gives **-1.06 years (95% CI -1.55 to -0.24)** for men and **+0.14 years (95% CI -0.58 to +0.57)** for women.

The root mean square gives larger swings more weight. It changed by -0.34 years (95% CI -0.85 to +0.18) for men and +0.17 years (95% CI -0.27 to +0.60) for women.

We had no joint grip and laboratory retests. Both clocks estimated grip from the other readings. [Timing and paired intervals](full-results.md#repeat-visits)

[Next → Convert the mortality score to years](years.md)
