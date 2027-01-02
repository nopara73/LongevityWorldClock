# Test the equations on people held out of training

We can check a prediction only when we know which person in a pair died first.

### Count the comparisons we can settle

A higher score for the person who died first earns one point. Equal scores earn half a point. We compare within sex and study wave, give each participant equal weight and give less credit to comparisons where age already makes the order easy to predict.

We kept 3,575,276 comparable pairs of men and 3,768,843 pairs of women in the internal test. People appear in many pairs. Our intervals account for that dependence and for the sampling design.

### Try the score on two groups

We held out participants within studies and the 2015–18 US surveys. “Pool observed” is the average share of Step 14 biomarkers measured per person. We learned weights in development and interpreted local tests using other sampling units’ readings. Both tests are exploratory because we saw the results during development.

| Panel | Test | People | Deaths | Pool observed | C-index (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,442 | 3,609 | 51.0% | 0.6411 (0.6282–0.6538) |
| Women | Internal | 15,006 | 2,907 | 51.0% | 0.6323 (0.6186–0.6458) |
| Men | Later | 4,795 | 162 | 66.4% | 0.7243 (0.6628–0.7784) |
| Women | Later | 5,158 | 81 | 71.4% | 0.6865 (0.6028–0.7596) |

![C-index on the two test samples](assets/step-23.svg)

One eligible record lacked a compatible complete profile. The later surveys had shorter follow-up and fewer deaths.

Compared with Step 20, distributing influence changed the internal C-index by -0.011 percentage points in men and -0.003 in women. [All paired comparisons](full-results.md#changes-in-mortality-ranking)

All four paired 95% intervals for the difference included zero. Only 35 test participants had every direct reading.

### How much did the age change between visits?

We scored each visit independently. We compared the root mean square (RMS) change in years that we optimized with the median absolute change a typical person experienced. The last column shows how often the final age moved by more than ten years.

| Panel | Retested | RMS at Step 20 | RMS at Step 21 | Median at Step 20 | Median at Step 21 | Over 10 years |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Men | 178 | 9.27 | 9.62 | 5.10 | 5.18 | 24.2% |
| Women | 217 | 8.69 | 8.77 | 5.57 | 5.39 | 21.2% |

Subtracting Step 20 from Step 21 gives **+0.08 years (95% CI -0.61 to +0.58)** for men and **-0.18 years (95% CI -0.59 to +0.35)** for women.

The root mean square gives larger swings more weight. It changed by +0.35 years (95% CI -0.04 to +0.68) for men and +0.09 years (95% CI -0.16 to +0.33) for women.

RMS change rose in both test groups. The 95% intervals include zero for both sexes. When we used only blood tests, the increase in men was **+0.31 years (95% CI +0.04 to +0.54)**. This was an exploratory comparison. The joint retests included no grip test. [Timing and paired intervals](full-results.md#repeat-visits)

[Next → Convert the mortality score to years](years.md)
