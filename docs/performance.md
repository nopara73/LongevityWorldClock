# Test the equations on people held out of training

The score is meant to rank people by mortality risk. For each pair we need to know who died first. If we lose contact with one person while both are alive, the pair can’t settle the question.

### Count the comparisons we can settle

A higher score for the person who died first earns one point. Equal scores earn half a point. We compare within sex and study wave, give each participant equal weight and give less credit to comparisons where age already makes the order easy to predict.

We kept 3,575,276 comparable pairs of men and 3,768,843 pairs of women in the internal test. People appear in many pairs. Our intervals account for that dependence and for the sampling design.

### Try the score on two groups

We reserved people within the contributing studies and set aside the 2015–18 US surveys as a later test. We fit the weights in development. To interpret local lab results we used other sampling units’ visible readings. We saw both sets of results during development, so both comparisons are exploratory.

| Panel | Test | People | Deaths | Terms observed | C-index (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,442 | 3,609 | 50.6% | 0.6451 (0.6328–0.6572) |
| Women | Internal | 15,006 | 2,907 | 50.6% | 0.6322 (0.6181–0.6460) |
| Men | Later | 4,795 | 162 | 64.6% | 0.7348 (0.6799–0.7833) |
| Women | Later | 5,158 | 81 | 69.4% | 0.6933 (0.5959–0.7761) |

![C-index on the two test samples](assets/step-20.svg)

One eligible record lacked a compatible complete profile. The later surveys have shorter follow-up and fewer deaths. Their C-indices describe a different group and time period.

**No one in either test supplied every reading.** These results apply to records with estimated contributions. Performance with every test measured is unknown.

[Paired differences and age checks](full-results.md)

[Next → Convert the mortality score to years](years.md)
