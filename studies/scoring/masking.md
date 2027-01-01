# Archived hidden measurement results

This comparison uses the [frozen equations](../reconstruction/baseline/). See the [current panel check](uncertainty.md).

We checked how often each central range contained the actual contribution of the hidden measurements. Each person counts once per scenario. The last column of each coverage table repeats the 95% check using survey weights.

[How we hid measurements and calculated the ranges](uncertainty.md)

## Combined samples

| Sex | Measurements hidden | People | 50% range | 80% range | 90% range | 95% range | Inside 95% | Weighted 95% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Men | Random half | 16,620 | 42.5% | 70.9% | 82.8% | 89.3% | 14,843 | 89.6% |
| Men | Handgrip | 1,939 | 70.3% | 90.4% | 96.0% | 98.1% | 1,903 | 98.3% |
| Men | Spirometry | 4,127 | 49.8% | 80.1% | 89.2% | 93.8% | 3,872 | 94.6% |
| Men | Body measurements | 15,749 | 48.8% | 79.0% | 88.9% | 94.0% | 14,809 | 94.4% |
| Men | Blood count | 15,046 | 47.8% | 77.9% | 88.0% | 93.1% | 14,011 | 94.2% |
| Men | All bloodwork | 15,606 | 42.2% | 70.3% | 81.4% | 88.0% | 13,738 | 89.1% |
| Women | Random half | 18,792 | 46.1% | 75.4% | 86.5% | 92.1% | 17,303 | 92.1% |
| Women | Handgrip | 2,166 | 60.5% | 86.3% | 93.4% | 97.3% | 2,107 | 97.9% |
| Women | Spirometry | 4,412 | 55.1% | 81.8% | 89.3% | 93.9% | 4,144 | 95.3% |
| Women | Body measurements | 17,883 | 49.2% | 78.9% | 88.5% | 93.7% | 16,756 | 94.5% |
| Women | Blood count | 16,867 | 46.2% | 76.1% | 87.4% | 93.7% | 15,809 | 94.0% |
| Women | All bloodwork | 17,776 | 43.3% | 72.3% | 83.3% | 89.9% | 15,982 | 89.6% |

### Error when hiding half the groups at random

We ranked each sex by predicted standard deviation and divided the records into fifths. The first fifth has the lowest predicted uncertainty. All errors are in mortality score units.

| Sex | Fifth | People | Mean absolute error | Inside 95% range |
|---|---:|---:|---:|---:|
| Men | 1 | 3,324 | 0.007474 | 90.8% |
| Men | 2 | 3,324 | 0.012280 | 91.8% |
| Men | 3 | 3,324 | 0.016330 | 89.6% |
| Men | 4 | 3,324 | 0.018998 | 89.4% |
| Men | 5 | 3,324 | 0.027779 | 85.0% |
| Women | 1 | 3,759 | 0.007232 | 91.8% |
| Women | 2 | 3,759 | 0.011164 | 92.9% |
| Women | 3 | 3,758 | 0.015292 | 92.9% |
| Women | 4 | 3,758 | 0.018551 | 92.1% |
| Women | 5 | 3,758 | 0.023655 | 90.7% |

## Internal holdout

| Sex | Measurements hidden | People | 50% range | 80% range | 90% range | 95% range | Inside 95% | Weighted 95% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Men | Random half | 11,829 | 42.6% | 70.9% | 82.7% | 89.3% | 10,562 | 89.4% |
| Men | Handgrip | 1,939 | 70.3% | 90.4% | 96.0% | 98.1% | 1,903 | 98.3% |
| Men | Spirometry | 4,127 | 49.8% | 80.1% | 89.2% | 93.8% | 3,872 | 94.6% |
| Men | Body measurements | 11,143 | 48.5% | 79.8% | 89.4% | 94.2% | 10,502 | 94.7% |
| Men | Blood count | 10,482 | 46.5% | 76.6% | 87.4% | 93.0% | 9,748 | 93.7% |
| Men | All bloodwork | 11,043 | 42.7% | 70.4% | 81.8% | 88.3% | 9,751 | 88.9% |
| Women | Random half | 13,656 | 46.1% | 75.4% | 86.5% | 92.2% | 12,590 | 92.0% |
| Women | Handgrip | 2,166 | 60.5% | 86.3% | 93.4% | 97.3% | 2,107 | 97.9% |
| Women | Spirometry | 4,412 | 55.1% | 81.8% | 89.3% | 93.9% | 4,144 | 95.3% |
| Women | Body measurements | 12,965 | 49.9% | 79.6% | 89.4% | 94.5% | 12,256 | 95.2% |
| Women | Blood count | 11,943 | 44.8% | 75.2% | 86.6% | 93.3% | 11,141 | 93.4% |
| Women | All bloodwork | 12,844 | 43.1% | 72.3% | 83.4% | 90.1% | 11,567 | 90.1% |

### Error when hiding half the groups at random

We ranked each sex by predicted standard deviation and divided the records into fifths. The first fifth has the lowest predicted uncertainty. All errors are in mortality score units.

| Sex | Fifth | People | Mean absolute error | Inside 95% range |
|---|---:|---:|---:|---:|
| Men | 1 | 2,366 | 0.006968 | 91.0% |
| Men | 2 | 2,366 | 0.010518 | 91.4% |
| Men | 3 | 2,366 | 0.015757 | 89.1% |
| Men | 4 | 2,366 | 0.018334 | 89.4% |
| Men | 5 | 2,365 | 0.026420 | 85.5% |
| Women | 1 | 2,732 | 0.006680 | 91.7% |
| Women | 2 | 2,731 | 0.009777 | 92.3% |
| Women | 3 | 2,731 | 0.013618 | 93.6% |
| Women | 4 | 2,731 | 0.017950 | 92.5% |
| Women | 5 | 2,731 | 0.022315 | 90.9% |

## Later survey waves

| Sex | Measurements hidden | People | 50% range | 80% range | 90% range | 95% range | Inside 95% | Weighted 95% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Men | Random half | 4,791 | 42.4% | 70.7% | 83.0% | 89.4% | 4,281 | 90.0% |
| Men | Body measurements | 4,606 | 49.6% | 77.2% | 87.8% | 93.5% | 4,307 | 93.5% |
| Men | Blood count | 4,564 | 50.9% | 80.7% | 89.1% | 93.4% | 4,263 | 95.3% |
| Men | All bloodwork | 4,563 | 41.1% | 70.0% | 80.5% | 87.4% | 3,987 | 89.5% |
| Women | Random half | 5,136 | 46.1% | 75.4% | 86.5% | 91.8% | 4,713 | 92.1% |
| Women | Body measurements | 4,918 | 47.3% | 76.9% | 86.2% | 91.5% | 4,500 | 92.6% |
| Women | Blood count | 4,924 | 49.7% | 78.5% | 89.2% | 94.8% | 4,668 | 95.5% |
| Women | All bloodwork | 4,932 | 43.7% | 72.3% | 83.3% | 89.5% | 4,415 | 88.5% |

### Error when hiding half the groups at random

We ranked each sex by predicted standard deviation and divided the records into fifths. The first fifth has the lowest predicted uncertainty. All errors are in mortality score units.

| Sex | Fifth | People | Mean absolute error | Inside 95% range |
|---|---:|---:|---:|---:|
| Men | 1 | 959 | 0.011277 | 92.0% |
| Men | 2 | 958 | 0.015232 | 90.8% |
| Men | 3 | 958 | 0.017180 | 90.8% |
| Men | 4 | 958 | 0.019744 | 89.4% |
| Men | 5 | 958 | 0.031455 | 83.8% |
| Women | 1 | 1,028 | 0.011225 | 93.0% |
| Women | 2 | 1,027 | 0.015913 | 91.7% |
| Women | 3 | 1,027 | 0.017495 | 91.2% |
| Women | 4 | 1,027 | 0.019530 | 92.8% |
| Women | 5 | 1,027 | 0.026502 | 90.1% |
