# Test the equations on people held out of training

The score is meant to rank people by mortality risk. For each pair we need to know who died first. If we lose contact with one person while both are alive, the pair can’t settle the question.

### Count the comparisons we can settle

A higher score for the person who died first earns one point. Equal scores earn half a point. We compare within sex and study wave, use the sampling weights and give less credit to comparisons where age already makes the order easy to predict.

We kept 3,575,298 comparable pairs of men and 3,768,843 pairs of women in the internal test. People appear in many pairs. Our intervals account for that dependence and for the sampling design.

### Try the score on two groups

We reserved people within the contributing studies and set aside the 2015–18 US surveys as a later test. Neither group trained the score. We have seen both sets of results while developing the method, so both comparisons are exploratory.

| Panel | Test | People | Deaths | Terms observed | C-index (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Men | Internal | 13,443 | 3,610 | 51.4% | 0.6391 (0.6158–0.6618) |
| Women | Internal | 15,006 | 2,907 | 51.1% | 0.6287 (0.6045–0.6523) |
| Men | Later | 4,795 | 162 | 64.7% | 0.6940 (0.5983–0.7755) |
| Women | Later | 5,158 | 81 | 69.0% | 0.7129 (0.5516–0.8336) |

![C-index on the two test samples](assets/step-21.svg)

The later surveys have shorter follow-up and fewer deaths. Their higher C-indices don’t establish that the score has improved. The two groups faced different comparisons.

**No one in either test supplied every reading.** These results apply to records with estimated contributions. Performance with every test measured is unknown.

[Paired differences, shorter records and age checks](full-results.md)

[Next → Convert the mortality score to years](years.md)
