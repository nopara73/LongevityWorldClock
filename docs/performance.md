# Test the equations on people held out of training

The score is meant to rank people by mortality risk. For each pair we need to know who died first. If we lose contact with one person while both are alive, the pair can’t settle the question.

### Count the comparisons we can settle

A higher score for the person who died first earns one point. Equal scores earn half a point. We compare within sex and study wave, give each participant equal weight and give less credit to comparisons where age already makes the order easy to predict.

We kept 3,575,276 comparable pairs of men and 3,768,843 pairs of women in the internal test. People appear in many pairs. Our intervals account for that dependence and for the sampling design.

### Try the score on two groups

We reserved people within the contributing studies and set aside the 2015–18 US surveys as a later test. “Pool observed” is the average fraction of Step 14 biomarkers available per person. We fit the weights in development. To interpret local lab results we used other sampling units’ visible readings. We saw both sets of results during development, so both comparisons are exploratory.

| Panel | Test | People | Deaths | Pool observed | C-index (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,442 | 3,609 | 51.0% | 0.6438 (0.6310–0.6564) |
| Women | Internal | 15,006 | 2,907 | 51.0% | 0.6314 (0.6175–0.6450) |
| Men | Later | 4,795 | 162 | 66.4% | 0.7260 (0.6652–0.7794) |
| Women | Later | 5,158 | 81 | 71.4% | 0.6918 (0.6053–0.7666) |

![C-index on the two test samples](assets/step-22.svg)

One eligible record lacked a compatible complete profile. The later surveys have shorter follow-up and fewer deaths. Their C-indices describe a different group and time period.

**No one in either test supplied every reading.** These results apply to records with estimated contributions. Performance with every test measured is unknown.

### How much did the age change between visits?

We compared the same tests at both visits. “Individual” weights each biomarker by its own repeatability. “Whole clock” uses the weights from [Step 20](stability.md). The two columns give median absolute changes in years. The last column shows how often the final clock moved by over ten years.

| Panel | Retested | Individual | Whole clock | Over 10 years |
| --- | ---: | ---: | ---: | ---: |
| Men | 178 | 5.61 | 5.72 | 24.2% |
| Women | 217 | 7.40 | 5.60 | 23.5% |

We estimated grip at both visits. We had no paired grip measurements alongside these blood tests. [Timing and paired intervals](full-results.md#repeat-visits)

[Next → Convert the mortality score to years](years.md)
