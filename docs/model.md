# How many measurements do we need?

In women, [triglycerides divided by HDL](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#test/7080) and the [atherogenic index of plasma](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#test/7081) ranked exactly the same pairs correctly. Both scored 0.563478. One formula changes the units and takes a logarithm. Neither operation can change who ranks first. Giving both a place in the model would count the same evidence twice.

We kept one version when the rankings were interchangeable and the protocols agreed. We preferred visit averages to individual readings and left out a test available only in a much earlier study. That left [39 candidates for men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#joint/men) and [40 for women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#joint/women).

A harder case is [waist size](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#test/20) and [waist divided by thigh size](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#test/7048). They share a tape reading but they can rank people differently. We counted each underlying measurement once. We grouped strongly correlated tests and limited how much influence a group could get simply by having more members. [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#groups/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#groups/women)

**No survey measured everything.** To compare panels on the same people, we estimated missing values from measurements that overlapped across surveys. That can make a short panel look good by borrowing information from tests the calculator won’t have. We hid known relationships to check the errors in [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#gaps/men) · [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#gaps/women).

**How close is close enough?** Suppose the full panel ranks 70% of comparable pairs correctly. Chance gets 50%. We chose to keep 95% of the 20-point gain. A smaller panel would need 69%.

| Explore the search | Full C | Selected C | Inputs for 90% | 95% | 99% |
|---|---:|---:|---:|---:|---:|
| [Men](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#panel/men) | 0.7001 | 0.6925 | 5 | **7** | 29 |
| [Women](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#panel/women) | 0.6795 | 0.6713 | 8 | **9** | 29 |

We tried combinations at every budget, taking turns to leave out one of five groups of development participants. Different groups can produce different selections. These averages describe how the search worked at each budget. [See every combination selected](full-results.md).

The search settled on **7 readings for men** and **9 for women**. Both use waist, thigh, peak expiratory flow, red cell distribution width, blood albumin, urine albumin and urine creatinine. The women’s equation also uses fasting glucose and mid-expiratory flow.

Finally we let the association bend separately for each test. For example, the [women’s fasting glucose curve](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#bends/women) has a low point. In the [men’s equation](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-21.11#bends/men), the search retained the same smoothing for every term. To find out whether these choices help, we need people outside the search.

[Next → Testing the equations](performance.md) · [Model and search details](fitting.md)
