# Decide what qualifies as a biomarker

Different names can mean the same thing. A single name can also hide several measurements. We had to decide what to count.

Someone squeezes a grip gauge three times with each hand. The best attempt on the left measures 40 kilograms of force and the best on the right measures 50. Their [strongest grip](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/53) is 50. Their [combined grip](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/7074) is 40 + 50 = 90. The same six attempts give two distinct measurements. We kept both.

Now consider two men with the same height and waist but different neck sizes. [Relative fat mass](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/6636) gives them the same body fat estimate. The [U.S. Navy equation](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/6698) also uses neck circumference, so it can tell them apart. In women it uses hip circumference too. We screened the two estimates separately.

Even formulas with identical inputs can rank people differently. Three equations estimate [LDL cholesterol](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/93) from the same blood tests. They disagree about how much cholesterol to assign to other particles. Each had to pass on its own. [Compare the estimates and follow each one through the filters](estimates.md).

We merged exact changes of scale, such as [body roundness index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8369) and [waist-to-height ratio](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/31). We also counted ordinary and high-sensitivity assays of [C-reactive protein](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/1125) once. They measure the same protein.

Counting once still leaves a choice of method. Among 11,397 people in the training data who had both a [resting pulse count and an electrocardiogram (ECG)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/9), the median difference was -6 beats per minute (ECG minus pulse). The middle 95% ran from -24 to +12. We counted resting heart rate once and used the pulse protocol. [Compare measurements taken on the same people](methods.md).

We needed objective readings. Asking people to rate their health from 1 to 10 still asks for an opinion. We dropped scores that depend on such ratings, even when some ingredients came from a lab.

Of the [4,272 names](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#inventory/individual), 904 pointed to existing decisions and [219 had no numerical result of their own](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-2/unmapped). Splitting broad concepts such as blood pressure turned the remaining 3,149 entries into 3,260 proposed readings.

We merged 695 duplicates, including 161 alternative methods for 121 quantities. We removed 135 ratings or scores that rely on judgment and 13 entries about the procedure itself, such as [the time spent measuring blood pressure](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/525). **[2,417 distinct objective measurements](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-2/kept) remain.**

[Splits](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#step-2/split) · [Replacements](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#step-2/different) · [Merges](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#step-2/merged) · [Ratings](https://nopara73.github.io/LongevityWorldClock/research/?v=v2026-12-27.7#step-2/ratings) · [Scores and procedural exclusions](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#step-2/lost)

## Painful losses

| Measurement | Why it fell out |
|---|---|
| [Fried frailty phenotype](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8324) | Weak grip is measured, but the score also asks people how often they feel exhausted. |
| [Apparent age in a photograph](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8667) | The result depends on the ages observers assign to a face. |
| [Depression symptoms (PHQ-9)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8342) | A precise sum still depends on how often someone says they experienced each symptom. |
| [UCLA Loneliness Scale](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8683) | It asks how isolated someone feels. Two people with the same social contacts can answer differently. |
| [Comfortable breath hold (BOLT)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8216) | The timer stops at the first urge to breathe, which the participant judges. |
| [Duke treadmill score](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8388) | Two people with the same exercise time and ECG can report different amounts of chest pain. |
| [Perceived exertion (Borg scale)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8393) | The participant rates how hard the exercise feels. |
| [Self-rated health (EQ VAS)](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8407) | The person chooses where to put their health on a 0–100 scale. |
| [Subjective age](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8666) | The number records how old someone feels. |
| [Pittsburgh Sleep Quality Index](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#entry/8796) | The total incorporates the sleeper’s own rating of sleep quality. |
| [Sitting–rising test](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/6851) | An observer can deduct points for a partial loss of balance. |
| [Berg Balance Scale](https://nopara73.github.io/LongevityWorldClock/screening/screening-v2026-12-27.2/#metric/6616) | The examiner grades how safely the person performs the tasks. |

[Next → Eliminate measurements that require chronological age](age-dependency.md)
