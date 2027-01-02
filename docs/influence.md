# Distribute influence across biomarkers

We want the clock to reflect your overall health without any single measurement having disproportionate influence.

### How much can one test matter?

Take two women at random from the 19,419 with a serum folate reading in development. Look up how much folate adds to each score and take the absolute difference. We averaged that difference across every possible pair.

To put it in perspective, we used the root mean square gap in the **whole score** between people in our mortality comparisons as one unit. With the Step 20 weights, the average folate difference alone was **0.099** units. With the final weights it was **0.055**.

![Serum folate · average contribution gap in units of the whole score gap](assets/step-21.svg)

### Why square the differences?

One gap of 0.10 contributes 0.0100 to the sum of squares. Two gaps of 0.05 contribute only 0.0050 together. Minimizing this sum favors spreading influence across tests. The sum fell by **12.4% in men and 18.0% in women**.

### What did we protect?

We required the person who died first to score at least as far above the other person on average, in the same units. The fraction of pairs ranked correctly can still change.

We rebuilt the age conversion for every trial. On the same development visits, RMS change in years could only stay the same or fall. The spread of ages between people had to stay at least as wide. The RMS changes held at **7.59 years for men and 8.98 for women**. [Step 23](performance.md) checks both results on people outside the fit.

Every term kept a positive weight. [Vitamin B12 in men](https://nopara73.github.io/LongevityWorldClock/curves/#m131) contributes almost nothing, with an average gap below one millionth of a unit.

**[54 biomarkers](https://nopara73.github.io/LongevityWorldClock/curves/#step-21/kept) remain**, [36 for men](https://nopara73.github.io/LongevityWorldClock/curves/#step-21/kept?sex=men) and [43 for women](https://nopara73.github.io/LongevityWorldClock/curves/#step-21/kept?sex=women). [Calculations and each biomarker’s influence](fitting.md#distributing-influence)

[Next → Estimate uncertainty from missing readings](risk-curves.md)
