# Hidden measurement results

We checked how often each central range contained the actual contribution of the hidden measurements. Each person counts once per scenario. The last column of each coverage table repeats the 95% check using survey weights.

[How we hid measurements and calculated the ranges](uncertainty.md)

## Combined samples

| Sex | Measurements hidden | People | 50% range | 80% range | 90% range | 95% range | Inside 95% | Weighted 95% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Men | Random half | 16,620 | 42.5% | 71.0% | 82.6% | 89.1% | 14,815 | 89.4% |
| Men | Handgrip | 1,939 | 71.0% | 90.8% | 96.2% | 98.2% | 1,904 | 98.4% |
| Men | Spirometry | 4,127 | 49.8% | 80.0% | 89.1% | 93.8% | 3,872 | 94.6% |
| Men | Body measurements | 15,749 | 48.9% | 79.0% | 88.9% | 94.0% | 14,803 | 94.3% |
| Men | Blood count | 15,046 | 47.8% | 77.5% | 87.7% | 92.7% | 13,954 | 94.0% |
| Men | All bloodwork | 15,606 | 41.8% | 70.2% | 81.1% | 87.6% | 13,677 | 88.8% |
| Women | Random half | 18,792 | 46.0% | 75.4% | 86.2% | 92.0% | 17,284 | 91.9% |
| Women | Handgrip | 2,166 | 60.5% | 86.3% | 93.4% | 97.3% | 2,107 | 97.9% |
| Women | Spirometry | 4,412 | 55.0% | 81.7% | 89.3% | 93.9% | 4,144 | 95.3% |
| Women | Body measurements | 17,883 | 49.6% | 78.9% | 88.7% | 93.8% | 16,768 | 94.6% |
| Women | Blood count | 16,867 | 46.1% | 76.2% | 87.2% | 93.4% | 15,757 | 93.7% |
| Women | All bloodwork | 17,776 | 43.0% | 71.8% | 83.0% | 89.4% | 15,886 | 89.0% |

### Error when hiding half the groups at random

We ranked each sex by predicted standard deviation and divided the records into fifths. The first fifth has the lowest predicted uncertainty. All errors are in mortality score units.

| Sex | Fifth | People | Mean absolute error | Inside 95% range |
|---|---:|---:|---:|---:|
| Men | 1 | 3,324 | 0.007837 | 91.0% |
| Men | 2 | 3,324 | 0.013096 | 91.7% |
| Men | 3 | 3,324 | 0.017800 | 89.0% |
| Men | 4 | 3,324 | 0.020073 | 89.4% |
| Men | 5 | 3,324 | 0.030274 | 84.7% |
| Women | 1 | 3,759 | 0.007580 | 92.0% |
| Women | 2 | 3,759 | 0.012054 | 92.8% |
| Women | 3 | 3,758 | 0.016605 | 92.8% |
| Women | 4 | 3,758 | 0.020234 | 91.9% |
| Women | 5 | 3,758 | 0.026600 | 90.4% |

## Internal holdout

| Sex | Measurements hidden | People | 50% range | 80% range | 90% range | 95% range | Inside 95% | Weighted 95% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Men | Random half | 11,829 | 42.5% | 71.1% | 82.5% | 89.2% | 10,550 | 89.3% |
| Men | Handgrip | 1,939 | 71.0% | 90.8% | 96.2% | 98.2% | 1,904 | 98.4% |
| Men | Spirometry | 4,127 | 49.8% | 80.0% | 89.1% | 93.8% | 3,872 | 94.6% |
| Men | Body measurements | 11,143 | 48.6% | 79.8% | 89.4% | 94.2% | 10,498 | 94.7% |
| Men | Blood count | 10,482 | 46.5% | 76.5% | 87.4% | 92.7% | 9,718 | 93.6% |
| Men | All bloodwork | 11,043 | 42.1% | 70.3% | 81.5% | 87.9% | 9,712 | 88.6% |
| Women | Random half | 13,656 | 45.8% | 75.4% | 86.3% | 92.1% | 12,580 | 92.0% |
| Women | Handgrip | 2,166 | 60.5% | 86.3% | 93.4% | 97.3% | 2,107 | 97.9% |
| Women | Spirometry | 4,412 | 55.0% | 81.7% | 89.3% | 93.9% | 4,144 | 95.3% |
| Women | Body measurements | 12,965 | 50.5% | 79.7% | 89.5% | 94.5% | 12,255 | 95.2% |
| Women | Blood count | 11,943 | 44.8% | 75.2% | 86.5% | 93.0% | 11,102 | 93.1% |
| Women | All bloodwork | 12,844 | 42.8% | 71.7% | 83.0% | 89.5% | 11,499 | 89.5% |

### Error when hiding half the groups at random

We ranked each sex by predicted standard deviation and divided the records into fifths. The first fifth has the lowest predicted uncertainty. All errors are in mortality score units.

| Sex | Fifth | People | Mean absolute error | Inside 95% range |
|---|---:|---:|---:|---:|
| Men | 1 | 2,366 | 0.007134 | 91.4% |
| Men | 2 | 2,366 | 0.011528 | 91.1% |
| Men | 3 | 2,366 | 0.016921 | 89.0% |
| Men | 4 | 2,366 | 0.019786 | 89.0% |
| Men | 5 | 2,365 | 0.029015 | 85.5% |
| Women | 1 | 2,732 | 0.006977 | 91.9% |
| Women | 2 | 2,731 | 0.010336 | 92.6% |
| Women | 3 | 2,731 | 0.014751 | 93.1% |
| Women | 4 | 2,731 | 0.019475 | 91.9% |
| Women | 5 | 2,731 | 0.025214 | 91.0% |

## Later survey waves

| Sex | Measurements hidden | People | 50% range | 80% range | 90% range | 95% range | Inside 95% | Weighted 95% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Men | Random half | 4,791 | 42.2% | 70.7% | 82.9% | 89.0% | 4,265 | 89.8% |
| Men | Body measurements | 4,606 | 49.7% | 77.1% | 87.8% | 93.5% | 4,305 | 93.5% |
| Men | Blood count | 4,564 | 50.9% | 80.0% | 88.5% | 92.8% | 4,236 | 95.0% |
| Men | All bloodwork | 4,563 | 41.1% | 69.9% | 80.1% | 86.9% | 3,965 | 89.2% |
| Women | Random half | 5,136 | 46.6% | 75.3% | 86.1% | 91.6% | 4,704 | 91.7% |
| Women | Body measurements | 4,918 | 47.4% | 76.9% | 86.5% | 91.8% | 4,513 | 92.9% |
| Women | Blood count | 4,924 | 49.0% | 78.7% | 89.0% | 94.5% | 4,655 | 95.3% |
| Women | All bloodwork | 4,932 | 43.6% | 72.0% | 82.9% | 88.9% | 4,387 | 87.8% |

### Error when hiding half the groups at random

We ranked each sex by predicted standard deviation and divided the records into fifths. The first fifth has the lowest predicted uncertainty. All errors are in mortality score units.

| Sex | Fifth | People | Mean absolute error | Inside 95% range |
|---|---:|---:|---:|---:|
| Men | 1 | 959 | 0.011809 | 91.8% |
| Men | 2 | 958 | 0.015844 | 90.8% |
| Men | 3 | 958 | 0.018807 | 89.6% |
| Men | 4 | 958 | 0.021004 | 89.1% |
| Men | 5 | 958 | 0.033231 | 83.8% |
| Women | 1 | 1,028 | 0.012441 | 92.9% |
| Women | 2 | 1,027 | 0.017030 | 92.2% |
| Women | 3 | 1,027 | 0.019342 | 91.6% |
| Women | 4 | 1,027 | 0.021463 | 91.6% |
| Women | 5 | 1,027 | 0.029603 | 89.6% |
