"""The investigation after screening. Every number comes from the fitted panels."""

from .curve_checks import bands_table, performance, settings_table
from .metadata import reader
from .steps import NUMBER, STEPS, TITLES, VIEWS
from .study import SIDES, interval


def repeatability(info, study):
    """Explain the pooled filter before returning to the published model."""
    data, counts, rows = study.repeats, study.repeat_counts, study.retest
    rdw = rows[106]
    fit = rdw["pooled"]
    url = reader(info, VIEWS["repeatability"])

    def gain(k, digits=1):
        return f"{rows[k]['pooled']['reduction']:.{digits}%}"

    return f"""# {TITLES["repeatability"]}

Suppose your first blood test shows a red cell distribution width of 14.5%. What would we predict for your next test? We could use 14.5% again, or we could give everyone the same prediction.

That common prediction was **{rdw["median"]:.2f}%**, the median of {rdw["reference_n"]:,} first readings in the development sample. If your next test came back at 14.7%, your first reading would have missed by 0.2 percentage points and the median by {abs(14.7 - rdw["median"]):.2f} points.

Among the {fit["n"]:,} people with both readings, the median missed by {fit["population_mae"]:.3f} percentage points on average. Using each person’s own first reading cut the error to {fit["personal_mae"]:.3f} points, a **{gain(106)} reduction**.

## How much better is enough?

We chose a reduction of more than half. We took the absolute value of each error so that high and low guesses could never cancel out. We averaged each set of errors before comparing the two averages.

We pooled the sexes and used the original measurements without adjusting for age or sex. For each person we compared the error from their first reading with half the error from the median. We tested the mean difference with a one-sided paired t-test and applied the Benjamini–Hochberg correction at {data["fdr"]:.0%} across all {counts["total"]} candidates. Missing tests counted as p = 1 for this correction alone.

Of the [{counts["tested"]} biomarkers we could test]({url}/tested), {counts["above"]} cleared the numerical threshold and {counts["nominal"]} passed the test before correction. **[{counts["retain"]} biomarkers]({url}/kept) remain.**

NHANES III participants returned after {data["first_day"]}–{data["last_day"]} days. The two grip studies covered {rows[53]["minimum_days"]}–{rows[53]["maximum_days"]} days. We used each grip study’s own first-visit median and divided both visits by its first-visit interquartile range before pooling. Grip strength reduced error by {gain(53)} and combined grip strength by {gain(7074)}. We used every available interval for selection and [checked the effect of timing separately](../studies/variation/step-14.md#does-the-interval-matter).

## Painful losses

- **[{counts["insufficient"]} estimates exceeded half without enough evidence]({url}/insufficient).** Fasting glucose reached {gain(85)}, platelet count {gain(107)} and HDL cholesterol {gain(94, 2)}. Platelet count passed before correction, but its adjusted p-value was {rows[107]["q"]:.3f}.
- **[{counts["below"]} estimates fell at or below half]({url}/below).** The urine albumin-to-creatinine ratio came close at {gain(118, 2)}. C-reactive protein reached {gain(1125)} and resting heart rate {gain(9)}.
- **[{counts["untested"]} lacked comparable readings]({url}/untested).** These included calf circumference, the ECG measurements and two-hour glucose. We could draw no conclusion about their repeatability.

[Every decision]({url}/all) · [Further examples and calculations](../studies/variation/step-14.md#painful-losses) · [Data and reproduction instructions](../studies/variation/README.md#reproduce-step-14)

The published equations use the sex-specific candidates from [Step 13](direction.md). This pooled test tells us how well a reading predicts a repeat visit. It does not establish that changing the reading will improve health.

[Next → {TITLES["model"]}](model.md)
"""


def joint(info, study):
    files = {}

    def chapter(slug, blocks):
        title = TITLES[slug]
        nxt, url = STEPS[NUMBER[slug]]
        view = VIEWS[slug]
        links = " · ".join(f"[{side.title()}]({reader(info, view + '/' + side)})" for side in SIDES)
        files[f"docs/{slug}.md"] = (
            "\n\n".join(
                [
                    f"# {title}",
                    *blocks,
                    "Explore the evidence · " + links,
                    f"[Next → {nxt}]({url}.md)",
                ]
            )
            + "\n"
        )

    def table(title, rows):
        return "\n".join(
            [
                "| " + title + " |",
                "|---|" + "---:|" * title.count("|"),
                *["| " + " | ".join(str(v) for v in row) + " |" for row in rows],
            ]
        )

    men, women = (study[k] for k in SIDES)
    pools = []
    for side in SIDES:
        p = study[side]["path"]["panels"]["full"]
        pools.append(
            [
                side.title(),
                study.screening["consistent"][side],
                len(p["ids"]),
                len(p["fields"]),
                p["complete_train"],
            ]
        )
    chapter(
        "model",
        [
            "We fitted the published equations from the sex-specific lists at [Step 13](direction.md). The [repeatability test](repeatability.md) evaluates those candidates separately.",
            "A woman with an 80 cm waist and a height of 160 cm has a waist-to-height ratio of **0.50**. From the same two numbers we can estimate her relative fat mass at **76 − 20 ÷ 0.50 = 36%**.",
            "Those two indices always put women in the same order. We gave them one place in the model, using waist-to-height ratio. Waist circumference itself can still tell us something different.",
            "The reverse happens too. A single urine albumin-to-creatinine ratio requires two laboratory readings.",
            "**We count the numbers you have to supply.** If several calculations use your height, it counts once.",
            table(
                "Sex | Passed Step 13 | Distinct terms | Readings needed | People with all readings in training",
                pools,
            ),
            "Nobody supplied every reading in the full set. If we required complete records, we couldn’t even start comparing panels.",
            "### Why two qualifying measurements in women have no term of their own",
            f"[Relative fat mass]({reader(info, 'test/6636/women')}) gives the same ranking as waist-to-height ratio. We counted the ratio once.",
            f"[Transferrin]({reader(info, 'test/1454/women')}) passed the individual test in just {study.single[2, 1454]['n']} women. All had blood drawn for this test after the day of hospital admission. We could follow each woman from her blood draw, but we couldn’t combine that later result with her measurements on admission.",
            "[Follow each measurement into the model](eligibility.md) · [Units and protocols](measurements.md)",
        ],
    )

    fg = women["factors"]
    i, j, k = (fg["ids"].index(x) for x in (20, 135, 123))
    assert not fg["overlap"][i][j]
    hidden = []
    for side in SIDES:
        item = study[side]
        for scheme, label in (
            ("random", "Individual correlations"),
            ("block", "Links between groups"),
        ):
            r = item["hidden"][scheme]
            hidden.append(
                [
                    side.title(),
                    label,
                    r["n"],
                    *(f"{r[method]['mae']:.3f}" for method in ("zero", "psd", "conditional")),
                ]
            )
    bp = next(r for r in men["audit"]["one_test"] if r["metric"] == 7)
    c = bp["performance"]["estimates"]
    chapter(
        "missing",
        [
            "No woman in the training sample had both a waist measurement and a blood test called erythrocyte sedimentation rate (ESR). How could we estimate the relationship between them?",
            f"We had **{fg['overlap'][i][k]:,}** women with both waist and serum albumin, and **{fg['overlap'][j][k]:,}** with both ESR and albumin. Albumin gave us one link between the two groups. Combining all the links suggested a correlation of **{fg['completed'][i][j]:.2f}** between waist and ESR.",
            "### How close did we get?",
            "We hid correlations we could measure, then tried three ways to recover them. We assumed zero, made the smallest adjustments needed to fit the correlations together, or used links through shared tests. The table gives the average absolute error. Smaller is better.",
            table("Sex | Hidden | Entries | Assume zero | Adjust together | Shared tests", hidden),
            "For a missing test, we estimated a range of plausible readings from the tests that person did have. We averaged the score contributions across that range. On a U-shaped curve, a single average reading can hide risk at both ends.",
            "### What an estimate can borrow",
            f"We hid systolic blood pressure in men. The correlation between measured and estimated pressure was **{bp['corr']:.2f}**. Yet pressure ranked **{c['small']['c']:.1%}** of comparable pairs correctly when measured and **{c['hidden']['c']:.1%}** when estimated. Other readings used to estimate pressure carry survival information of their own.",
            "That is why we report results on complete records separately. **The calculator requires every input.**",
            "[How we estimate missing values](fitting.md#fit-two-correlation-matrices-on-each-training-sample)",
        ],
    )
    groups = []
    for side in SIDES:
        f = study[side]["factors"]
        h, r = (f["ids"].index(k) for k in (21, 32))
        groups.append(
            [
                side.title(),
                len(f["ids"]),
                len(f["groups"]),
                f"{f['age_adjusted'][h][r]:.3f}",
                f"{f['weights'][h]:.3f}",
            ]
        )
    chapter(
        "groups",
        [
            "If we added ten copies of the same blood test, the test shouldn’t become ten times as important.",
            "To spot less obvious copies, we compared readings after allowing for age and differences between studies. Two measurements can look similar simply because both rise with age.",
            "We grouped tests when every pair in the group had a correlation of at least 0.707 in either direction. That amounts to sharing about half their variation or more. Here’s how closely hip circumference tracked a ratio that uses it.",
            table("Sex | Terms | Groups | Hip vs waist-to-hip ratio | Hip multiplier", groups),
            "We used multiple factor analysis to reduce the influence of very similar readings. Four identical copies would each get a multiplier of ½. Their squared multipliers would add up to one, just like a single reading.",
            "**We kept all the terms.** The grouping changes how much the model relies on each one. It doesn’t yet save you any measurements.",
            "[How the multipliers work](fitting.md#use-multiple-factor-analysis-to-control-redundancy)",
        ],
    )
    chapter(
        "ranking",
        [
            "We need a single score for each person. We add up the contributions from their measurements. A higher score predicts earlier death.",
            "Step 12 tested each reading separately. Here the other measurements matter. For example, once we know someone’s hip circumference, their waist-to-hip ratio can tell us something about their waist.",
            "### What counts as a correct prediction?",
            "Within each study wave we compared people of the same sex. If one died while the other was still under observation, we knew the order. We gave one point for the correct order, half for a tie and zero for the reverse. The weighted fraction of points earned is the **C-index**. Guessing scores 0.50.",
            "### How we account for chronological age",
            "Suppose age alone gives one person an 80% chance of dying first. If they did, we multiply that comparison’s weight by 0.4. If the other died first, we multiply by 1.6. The expected weights then balance, since **0.80 × 0.4 = 0.20 × 1.6**.",
            "That reasoning depends on how well the age model works. We estimated it in training and [tested what age alone could still predict](sensitivity.md). You never enter your age into the calculator.",
            "### How we fit the curves",
            "We let each contribution bend as the measurement changes. In training, a wrong prediction costs more the further apart the scores are. We also penalize sharp bends, large coefficients and reliance on imprecise estimates. We chose the penalties by testing on different fifths of the training sample.",
            "[Training details](fitting.md) · [Where the comparisons came from](cohorts.md)",
        ],
    )
    rows = []
    for side in SIDES:
        path = study[side]["path"]
        rows.append(
            [
                side.title(),
                f"{path['full_oof']:.4f}",
                *(path["thresholds"][str(k)] for k in (90, 95, 99)),
                f"{path['oof']:.4f}",
                f"{(path['oof'] - 0.5) / (path['full_oof'] - 0.5):.2%}",
            ]
        )
    path = men["path"]
    omitted = []
    for side in SIDES:
        alternatives = sorted(
            (x for x in study[side]["path"]["stability"] if x["n"] and not x["selected"]),
            key=lambda x: (-x["n"], study.names[x["metric"]]),
        )
        links = [
            f"[{study.names[r['metric']]}]({reader(info, 'test/' + str(r['metric']) + '/' + side)}) ({r['n']}/5)"
            for r in alternatives
        ]
        if links:
            omitted.append(f"**{side.title()}** · " + ", ".join(links))
    target = 0.5 + 0.95 * (path["full_oof"] - 0.5)
    chapter(
        "panel",
        [
            "If a panel ranks 70% of pairs correctly, it improves on chance by 20 percentage points. Keeping 95% of that gain means ranking at least **69%** correctly.",
            "We searched for the smallest panel to clear that bar. We used five-fold cross-validation. Each fifth of the development sample took a turn as the test group while the other four supplied the fitted panels.",
            "At each budget we compared panels on the same participants, estimating missing readings. The 90%, 95% and 99% columns give the first budget that reached each target.",
            table("Sex | Full C | 90% | **95%** | 99% | Selected C | Gain kept", rows),
            f"For men, the full panel scored {path['full_oof']:.4f}, so the target was 0.50 + 0.95 × ({path['full_oof']:.4f} − 0.50) ≈ **{target:.4f}**.",
            "The search tried promising combinations and swaps. A smaller combination may exist. We also used the development records to screen individual biomarkers, so we checked the chosen panels again on people held out from the start.",
            "[Every budget and input list](full-results.md) · [Selected readings](measurements.md)",
            "### Finalists left out of the shorter equations",
            "Triceps skinfold illustrates how a result can depend on the sample. Together with arm circumference, it lets us estimate arm muscle circumference. Four of the five training panels for men used both the skinfold and the muscle estimate. The search on all the training records kept arm circumference alone.",
            "Hand grip predicted mortality in both sexes. Neither shorter equation needed it to reach the target. The same happened with the triglyceride–glucose index multiplied by waist-to-height ratio. A test can be informative on its own and still miss the cut when it competes with combinations of other tests.",
            "The following biomarkers made at least one of the five training panels at the chosen budget. The counts show how often.",
            *omitted,
        ],
    )
    turns = []
    for side in SIDES:
        d = study[side]["curves"]
        n = len(d["shapes"])
        changed = sum(bool(r["turns"]) for r in d["shapes"])
        turns.append(
            [
                side.title(),
                n,
                changed,
                sum(any(r["flat"]) for r in d["shapes"]),
                sum(r["chosen"] != 0 for r in d["settings"]),
            ]
        )
    chapter(
        "risk-curves",
        [
            "A reading can be a poor sign at both extremes. It can also stop telling us much beyond a certain point. A straight line can’t express either pattern.",
            "We held the selected measurements fixed. For each curve we tried five degrees of smoothing. A change near the middle of the distribution would affect many more people than a change at either end. To give the ends a fair test, we gave equal importance to comparisons at the low end, in the middle and at the high end where all three were available.",
            table(
                "Sex | Curves | Changed direction | Flat at one or both ends | Less smoothing selected",
                turns,
            ),
            "A turn can shift or disappear if we change the training sample. We repeated each fit five times, each time leaving out a different fifth of participants. The [curve tables](curves.md) show how often each turn reappeared.",
            "One measurement may enter several curves. To see the total change in a person’s age, change that reading in the [calculator](https://nopara73.github.io/LongevityWorldClock/) and let it recompute all affected terms. A fitted minimum does not establish a treatment target.",
        ],
    )
    measured = []
    all_tests = []
    for side in SIDES:
        d = study[side]
        v = d["audit"]["measured"]
        measured.append(
            [
                side.title(),
                study.n_inputs(side),
                f"{v['n']:,}",
                f"{v['deaths']:,}",
                f"{v['pairs']:,}",
                interval(v["estimates"].get("small")),
            ]
        )
        for key, label in [("audit", "Internal"), ("later", "Later surveys")]:
            a = d[key]
            v = a["all"]
            all_tests.append(
                [
                    side.title(),
                    label,
                    f"{v['n']:,}",
                    f"{a['coverage']['small']['missing_fraction']:.1%}",
                    interval(v["estimates"].get("small")),
                    interval(v["estimates"].get("full")),
                ]
            )

    def retention(side):
        r = study[side]["audit"]["all"]["retained"]
        return f"{r['fraction']:.1%} ({r['lo']:.1%} to {r['hi']:.1%})"

    partial = []
    sparse = []
    for side in SIDES:
        group = study.participation[side]["direct"]
        tested = group["results"]
        missing = ", ".join(
            f"[{study.names[j]}]({reader(info, f'test/{j}/{side}')})" for j in group["omitted"]
        )
        partial.append(
            [
                side.title(),
                len(group["fields"]),
                missing or "None",
                f"{tested['n']:,}",
                f"{tested['deaths']:,}",
                interval(tested["estimates"].get("observed_sum")),
                interval(tested["estimates"].get("reconstructed")),
            ]
        )
        k, observed, t = study.least_observed(side)
        win = t["winning"]
        sparse.append(
            [
                side.title(),
                f"[{study.names[k]}]({reader(info, f'test/{k}/{side}')})",
                f"{observed:,}",
                f"{win['deaths']:,} of {win['n']:,}",
                win["month"],
            ]
        )
    chapter(
        "performance",
        [
            "We set aside people before fitting the equations. The most direct test uses only those who supplied every reading the calculator asks for.",
            "### With every input measured",
            table("Sex | Inputs | People | Deaths | Pairs | C (95% interval)", measured),
            "A dash means there were no usable comparisons. Where no one had a complete set of readings, performance of the complete equation remains unknown.",
            "### How much can we check directly?",
            "We took the largest part of each equation measured together in development. On held-out people with those readings, we compared that sum with the result after estimating the missing terms. We kept the fitted coefficients fixed.",
            table(
                "Sex | Measured inputs | Terms omitted | People | Deaths | Measured part C (95% interval) | With estimates C (95% interval)",
                partial,
            ),
            f"The partial sums have no conversion to years. Compare the same pairs in [men]({reader(info, 'direct/men')}) and [women]({reader(info, 'direct/women')}).",
            "### The least observed term in each equation",
            "Step 12 can use a test taken after admission. To learn how the tests fit together we need them at the same visit. The last two columns refer to the follow-up window selected in Step 12.",
            table(
                "Sex | Biomarker | Measured at joint training visit | Deaths in Step 12 | Months",
                sparse,
            ),
            "Prothrombin time came from a single hospital cohort. With so few observations its contribution could be unstable. An estimate from other tests cannot tell us how well the actual measurement works in the general population."
            if "pt" in men["formula"]["fields"]
            else "",
            "### With missing readings estimated",
            "We could compare the selected panel with the full panel on the same people by using their other tests to fill gaps. The percentage estimates how many contributions to the selected equation came from missing readings.",
            table(
                "Sex | Sample | People | Estimated | Selected C (95% interval) | Full C (95% interval)",
                all_tests,
            ),
            f"In the internal test the selected panel retained **{retention('men')}** of the full panel’s gain over chance in men and **{retention('women')}** in women. These are estimates with 95% confidence intervals. The 95% target was a selection rule in development.",
            "The later US surveys had shorter follow-up. Neither test provides independent confirmation. Earlier results from both groups informed the design. The intervals account for participants appearing in multiple comparisons and for the sampling design. They leave uncertainty about missing measurements and panel selection unresolved.",
            "[Sensitivity to age and study mix](sensitivity.md) · [Performance at every budget](full-results.md) · [Individual curves](curves.md)",
        ],
    )
    files["docs/sensitivity.md"] = sensitivity(study, table)
    files["docs/curves.md"] = curves(study)
    return files


def sensitivity(study, table):
    age = []
    pairs = []
    comparisons = []
    unavailable = []
    for side in SIDES:
        for split, sample in (("audit", "Internal"), ("later", "Later")):
            row = study.age_checks[side][split]
            adjusted = row["adjusted"]
            age.append(
                [
                    side.title(),
                    sample,
                    f"{row['age_raw']:.3f}",
                    *(interval(adjusted[k]) for k in ("age", "quadratic", "cyclic")),
                ]
            )
            exact = row["matched"]
            pairs.append(
                [
                    side.title(),
                    sample,
                    f"{exact['pairs']:,}",
                    interval(exact["estimate"]),
                    f"{row['pairs']:,}",
                    interval(adjusted["clock"]),
                ]
            )
        for key, label in (("us", "US only"), ("community", "Without clinical cohorts")):
            a = study.participation[side]["refit_" + key]
            if a["unsupported"]:
                unavailable.append(
                    f"**{side.title()} · {label}.** We couldn't refit the same panel without "
                    + ", ".join(study.names[k] for k in a["unsupported"])
                    + "."
                )
                continue
            r = a["tests"]["pooled"]
            comparisons.append(
                [
                    side.title(),
                    label,
                    f"{r['n']:,}",
                    interval(r["estimates"]["all"]),
                    interval(r["estimates"]["same"]),
                    interval(r["estimates"][key]),
                    interval(r["deltas"]["same-" + key], "diff", 4),
                ]
            )
    sections = [
        "# How much can age alone predict?",
        "A useful check on our adjustment is to enter age itself as a prediction. Before adjustment, the older person often dies first. After adjustment, predictions based on age alone should score close to 0.50. We also tried two nonlinear functions of age, squared distance from 45 and the sine of age divided by five.",
        table(
            "Sex | Sample | Age alone, unadjusted | Age, adjusted | Squared distance, adjusted | Sine, adjusted",
            age,
        ),
        "Values are weighted C-indices. Parentheses give 95% confidence intervals. A departure from 0.50 signals that some age information may still affect the ranking. A result close to 0.50 overall can hide differences between studies.",
        "## Comparing people of exactly the same recorded age",
        "We kept each prediction fixed and counted only pairs of people the same age in completed years. That changes who can be compared. The intervals reflect shared participants and sampling units. A larger pair count alone does not establish a gain in precision.",
        table(
            "Sex | Sample | Same-age pairs | Same-age C | All eligible pairs | Continuously adjusted C",
            pairs,
        ),
        "[Age adjustment and training](fitting.md) · [Results for each wave](../results/age-checks.json)",
        "## How much the training population matters",
        "We kept the selected terms and smoothing settings, then refitted coefficients and estimated correlations using only US records or leaving out clinical cohorts. The internal test compares the same people within a row. We also hid auxiliary measurements that were unavailable to the restricted fit.",
        table(
            "Sex | Restricted training | People | Published C | Same information C | Restricted C | Same information minus restricted (95% CI)",
            comparisons,
        ),
        *unavailable,
        "These comparisons cannot tell us what a separate search would have selected from each population. Missing readings were estimated. People recruited through hospitals can differ from those recruited through community surveys.",
        "[Study populations and follow-up](cohorts.md) · [Return to validation](performance.md)",
    ]
    return "\n\n".join(sections) + "\n"


def curves(study):
    sections = [
        "# Checking the shape of each contribution",
        "We compared a common smoothing penalty with separate penalties for each curve. In each row the first and second models score the same people. Positive differences favor separate penalties. A dash means there was no comparable pair.",
        performance(study),
        "The internal test includes people with estimated measurements except where indicated. The 95% intervals condition on the selected curves. Tail comparisons can be especially imprecise.",
        "## Choices made in development",
        "For every term we split comparisons into three groups. Low and high compare a reading beyond the corresponding outer knot with one in the middle. Middle compares two central readings. We required the term to be observed in both people. When a group had comparisons in fewer than two folds, we retained the shared penalty. Otherwise each group had equal weight.",
        "The final column records interior turning points and flat tails. We also counted how many of five refits had a turn. Those refits overlap and a turn can move or change direction.",
        "[Details of the fitting procedure](fitting.md#let-each-selected-term-choose-how-much-to-bend)",
    ]
    for side in SIDES:
        d = study[side]
        sections.extend([f"## {side.title()}", settings_table(d["curves"])])
        for split, name in (("audit", "Internal test"), ("later", "Later surveys")):
            for isolated, title in (
                (False, "all curves together"),
                (True, "changing one contribution at a time"),
            ):
                sections.append(
                    f"<details>\n<summary>{name} · {title}</summary>\n\n"
                    + bands_table(d, split, isolated)
                    + "\n\n</details>"
                )
    sections.append("[Back to the curves](risk-curves.md) · [Test results](performance.md)")
    return "\n\n".join(sections) + "\n"
