# Test the equations on people held out of training

We can check a prediction only when we know which person in a pair died first.

### Count the comparisons we can settle

A higher score for the person who died first earns one point. Equal scores earn half a point. We compare within sex and study wave, give each participant equal weight and give less credit to comparisons where age already makes the order easy to predict.

We kept 3,575,276 comparable pairs of men and 3,768,843 pairs of women in the internal test. People appear in many pairs. Our intervals account for that dependence and for the sampling design.

### Try the score on two groups

We held out participants within studies and the 2015–18 US surveys. “Pool observed” is the average share of Step 14 biomarkers measured per person. We learned weights in development and interpreted local tests using other sampling units’ readings. Both tests are exploratory because we saw the results during development.

| Panel | Test | People | Deaths | Pool observed | C-index (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,442 | 3,609 | 51.0% | 0.6412 (0.6283–0.6539) |
| Women | Internal | 15,006 | 2,907 | 51.0% | 0.6323 (0.6185–0.6459) |
| Men | Later | 4,795 | 162 | 66.4% | 0.7221 (0.6607–0.7761) |
| Women | Later | 5,158 | 81 | 71.4% | 0.6893 (0.6042–0.7633) |

![C-index on the two test samples](assets/step-22.svg)

One eligible record lacked a compatible complete profile. The later surveys had shorter follow-up and fewer deaths.

Optimizing years cost the men’s clock 0.26 C-index percentage points in the internal test. The other three [paired comparisons](full-results.md#changes-in-mortality-ranking) with the score benchmark were inconclusive.

In the internal test, 35 men and 0 women had all the direct readings. No one in the later surveys did. These results mainly describe partial records.

### How much did the age change between visits?

We scored each visit independently. The two middle columns show median absolute changes in years after optimizing the mortality score or the displayed age. The last column shows the share whose displayed age moved by more than ten years with the final weights.

| Panel | Retested | Optimize scores | Optimize years | Over 10 years |
| --- | ---: | ---: | ---: | ---: |
| Men | 178 | 5.72 | 5.10 | 24.2% |
| Women | 217 | 5.60 | 5.57 | 22.1% |

The paired intervals for both median changes include zero. The change in RMS, which gives larger swings more weight, was -0.09 years (95% CI -0.45 to +0.32) for men and -0.28 years (95% CI -0.53 to -0.05) for women.

We had no joint grip and laboratory retests. The women’s clock estimated grip from the other readings. [Timing and paired intervals](full-results.md#repeat-visits)

[Next → Convert the mortality score to years](years.md)
