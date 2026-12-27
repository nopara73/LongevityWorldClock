"""Linked methods, timing, study counts and medical judgments."""

import html

from lwc.files import EVIDENCE, read_json
from paper.text import DIRECTION

from .cohort import LIMITS, MASKED
from .medical import ICON, VERDICTS
from .passages import DOCUMENTS, passages
from .records import SEX, percent
from .review import DISPLAY_MODEL, EFFORT, MODEL, QUESTION


def overview(e, *, fitted=False):
    next_step = (
        "[Step 14](../docs/repeatability.md) eliminates unreliable measurements and combinations that depend on them. [Follow the survivors into the panels](../docs/model.md)."
        if fitted
        else f"This study ends at Step 13. The [clock paper and equations]({e.source}) use the {e.clock} screening."
    )
    counts = []
    for j, label in [
        (11, "Linked data"),
        (12, "Survival after accounting for age"),
        (13, "Medical direction"),
    ]:
        c = e.count(j)
        target = "../docs/surveys.md" if j == 11 else f"retained-{j}.md"
        counts.append(
            f"| [{j} · {label}]({target}) | {c['men']} | {c['women']} | {c['both']} | {c['either']} |"
        )
    return f"""# Which measurements are associated with survival?

[Explore all biomarkers]({e.url}) · [Read the paper]({e.url}paper.pdf) · [Download the interactive study]({e.download}Mortality-and-medical-evidence.html)

We measured how much of the variation in time lived each biomarker explained after allowing for age. We checked for recommendations pointing against a supported part of each curve. We kept an association unless we found a conflict. The [worked example](../docs/screen.md) follows grip strength from the original observations to the statistical result.

| Requirement | Men | Women | Both | Either |
|---|---:|---:|---:|---:|
{chr(10).join(counts)}

A biomarker counts once in “Either” even if it qualified in both sexes. [Every decision](decisions.md) distinguishes a test with too little information from one with a result that fell short.

- [Source access and individual files](sources.md) · [All Step 9 decisions](recommendations.md)
- [Study dates and who counts at each month](follow-up.md)
- [The complete monthly search for grip strength](grip.md)
- [Statistical methods](methods.md) and [checks of the calculations](checks.md)
- [Step 13](../docs/direction.md), [each verdict](medical.md) and [agreement between runs](agreement.md)

We pooled observations across studies. Differences in population and incomplete follow-up can produce misleading associations. A survival difference between people cannot establish what happens when someone changes a measurement.

{next_step}

[Technical appendix](reproduce.md)
"""


def methods(e):
    raw = e.rows[53, 1]
    w = raw["winning"]
    m = raw["model"]
    return rf"""# Measuring an association with survival

A person who dies tomorrow and a person who dies in ten years both count as deaths. The time between the measurement and the death carries information. We use that time up to a common limit, so people we know survived that long can contribute too.

## Who contributes

We take one eligible development record per person and biomarker. Each person counts equally. We pool the studies within each sex, using their sampling designs to estimate uncertainty. The [calendar table](follow-up.md) explains which observations qualify at each month. No weights, imputed follow-up times, matching, sample splits within development or separate study effects enter these regressions.

For a common limit of $t$ months, $Y$ is the time to death capped at $t$. People alive at $t$ get $t$. A death recorded in month $t$ also gets $t$ and counts as a death by the cutoff. Someone last seen alive before $t$ has an unknown outcome and is left out.

## Adjusting for age

Take a biomarker $X$ and age at the examination $A$. For each month, rebuild all of the following with the people eligible that month.

1. Use a natural cubic spline of age with knots at the minimum, quartiles and maximum. Merge tied knots. Use the finest age recorded consistently with the exam. A whole-year age stays a whole-year age. No artificial birthdays are assigned.
2. Subtract the fitted average $E[X\mid A]$ from each reading to obtain a deviation $D$ in the original units.
3. Regress $Y$ on the age spline and two terms describing $D$. The curve for $D$ is a [natural cubic spline](https://hbiostat.org/rmsc/genreg.html) with knots at the 0.5th, 50th and 99.5th percentiles. It is linear beyond the outer knots. Its slope moves in only one direction and so can cross zero at most once. We also show the straight line for comparison. Only the two-term curve enters the test.
4. A curve can have a residual relationship with age even when its input has been adjusted. This is why we include age again. Equivalently, project both curve columns and the outcome off the age terms before regression.

The intercept and all age terms belong to this association study. The clock takes no age input.

## Testing the curve

Write $Z$ for the two age-adjusted columns, $u$ for the age-only residuals in months and $h=Z^\top u$. A large association in either direction counts. The joint score is

$$
Q=h^\top V^{{-1}}h.
$$

To estimate $V$, sum the two score contributions within each sampling unit. Use survey strata within waves. Center sums within strata with $m>1$ units and multiply by $\sqrt{{m/(m-1)}}$. Retain zero contributions from unsampled domains of the same design. Two-unit strata reduce to one signed difference. Units without a partner contribute their uncentered sum. Add the outer products of these vectors. This accounts for people sampled together who may have similar outcomes. It cannot recover unavailable design information.

Use the largest untransformed $Q$ across all estimable months. We select the first month in the event of a tie. At month {w["month"]} for men’s grip, the two entries of $h$ were {m["cross"][0]:.3f} and {m["cross"][1]:.3f}. The estimated covariance was

$$
V=\begin{{pmatrix}}
{m["variance"][0][0]:.3f}&{m["variance"][0][1]:.3f}\\
{m["variance"][1][0]:.3f}&{m["variance"][1][1]:.3f}
\end{{pmatrix}}.
$$

This gives $Q={w["stat"]:.3f}$. The [monthly table](grip.md) shows all the competing results.

A month needs residual variation in time lived, separate measurement terms and a nonsingular sampling covariance. A perfect fit gives no residual uncertainty and is also excluded. We set no minimum R², death count or fraction of the original sample. Tiny samples can give erratic results. A high statistic in a sparse month has to compete with the entire search in the shuffled data.

### Shuffling the readings

Our null hypothesis is that the biomarker carries no information about time lived beyond age. A difference between populations can carry that information. We therefore allow exchanges between studies and waves. Age, dates, follow-up, deaths and the sampling design stay with the recipient.

1. For each biomarker and sex, take everyone who could have been followed for at least one full month, before dropping anyone for early loss of contact. Fit the age curve to the biomarker alone. To keep the spread of readings at each age, estimate the local root mean square of the residuals at the age knots. Each person contributes linearly to the two neighboring knots according to distance. Interpolate the resulting scales between knots. Subtract the fitted mean and divide by this scale. A zero-spread residual stays zero.
2. Order people within each sampling unit by age, breaking age ties randomly once. Exchange entire vectors of standardized deviations between units of the same size. Each donor group goes to exactly one recipient group. People without a recorded dependency form units of one. Group size is determined once, before the monthly search. There is no restriction by cohort, wave, hospital, survey stratum or mortality outcome.
3. Restore each recipient’s age-specific scale and mean. The resulting values are artificial readings for a statistical test. They never enter a clinical record or either clock.
4. Use that same assignment across all months. Start each monthly calculation with the eligible people for that month. Refit the age curves, recompute the biomarker knots and both terms, and recalculate the sampling covariance and $Q$. Keep the largest $Q$ for that shuffle. An empty search ranks below any estimable one.
5. Repeat {raw["draws"]:,} times, or enumerate the possible assignments if there are fewer. Include the observed assignment once in both numerator and denominator. Count ties in the upper tail. This accounts for seeing the strongest duration, even though the same participants appear at many durations.

This application of [residual permutation](https://pmc.ncbi.nlm.nih.gov/articles/PMC4010955/) and [whole-block exchange](https://pmc.ncbi.nlm.nih.gov/articles/PMC4644991/) is approximate. Fitting age trends and scales does not guarantee that the remaining deviations have the same distribution. Differences in instruments, the shape of the distribution, household composition, cluster dependence or follow-up can break the assumption. We preserve documented sampling units, including the [public survey design](https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx). We cannot recover links the source does not identify.

Groups of a unique size stay put. When every eligible group is unique, there is no test. Otherwise we use every possible exchange route. Study names never determine whether a test qualifies. If the studies have no group sizes in common, the fitted curve still uses everyone but the shuffle cannot test a difference between those studies. The [exchange table](exchanges.md) shows exactly where this limitation applies.

### Correcting for the other biomarkers

Apply [Benjamini–Hochberg](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) separately in men and women. We retain a measurement at $q\leq0.05$. Unestimable tests count as 1 for this calculation only. Within sex, relative fat mass is a reversible transformation of waist-to-height ratio in the same people. We use the ratio scale once. Both names have their own medical review.

The 5% target concerns the expected share of false discoveries across the list under suitable dependence assumptions. Correlations between biomarkers and imperfect exchangeability limit that interpretation.

### How much variation did the curve explain?

Let $E_0$ be the sum of squared errors for age alone and $E_1$ for age plus the curve. Total R² uses the variation around the overall mean as the denominator, giving $1-E_1/\sum_i(Y_i-\bar Y)^2$. Partial R² is $1-E_1/E_0$. For grip in men this is $1-{m["sse"]:.2f}/{m["sse0"]:.2f}$, or {percent(w["partial"], 3)}. These describe the people used to fit the curve. Searching for a strong result can exaggerate the apparent fit.

### Reading the two sides

At the selected month, we compare two readings at the same age. We subtract the expected biomarker reading at that age, then evaluate the fitted curve at each difference. The age terms cancel when we subtract the two fitted survival times. For relative fat mass we fit the shared waist-to-height ratio and convert the example readings back using $64+12I_{{\rm female}}-20/(\mathrm{{waist}}/\mathrm{{height}})$.

For a contrast, multiply the difference of the spline basis vectors by the two coefficients. Compute its standard error using their covariance. This uses the same sampling groups and strata, replacing the age-only residuals with the full regression residuals in the sandwich estimate. We multiply the standard error by the square root of the permutation critical value for the maximum $Q$. For men’s grip this multiplier is {raw["critical"]:.3f}.

The approximate 95% intervals allow for searching months and positions on one curve. We use the null distribution to approximate uncertainty around a fitted curve, with the observed age fit and knots held fixed. These intervals do not establish the location of a turn or cover all biomarkers simultaneously. See [how much simulation noise matters](checks.md#precision-of-the-simulation).

### Translating the curve into readings

We use age 60 when it falls within the observed ages and there are at least 20 readings within five years of it, or everyone if the sample is smaller. Otherwise we use the rounded median age within the observed range. We expand the five-year radius to include the nearest 20 observations when needed, using the whole sample if smaller. These choices concern the illustration alone. All eligible ages enter the fitted curve.

We limit examples to the overlap of two ranges. The first runs from the 0.5th to 99.5th percentile of observed readings near the reference age. The second runs between the outer knots of the fitted curve after adding the expected measurement at that age. Each example is a fitted value. Nobody needs to have had exactly that reading.

The comparison grid includes both ends, the age reference, the seven interior divisions of the fitted percentile range, quarter intervals on the illustrated scale and any fitted turn inside the range. We omit points outside the overlap and collapse duplicate display values. For integer scores we use attainable whole points. We show the overall difference, differences on each side of a turn, and differences between neighbors. Small increments show where a curve flattens. A natural cubic with three knots has no exactly flat stretch between its outer knots unless it is constant. We do not impose a plateau threshold.

For each side of a turn, take the two endpoints and an intermediate reading. To keep the middle example close to observed values even when the data have a long tail, take the median of the interior grid percentiles on that side. Use the midpoint when none falls inside. Round to a convenient value inside the interval. The rounding increment is the smallest 1, 2 or 5 times a power of ten at least one sixth of the span. If rounding leaves the interval, keep the original interior reading. A discrete score needs a whole point between the endpoints. For a one-way curve we use the same rule on the entire range.

The question describes the association once when the trend is the same in both sexes. We give the rounded endpoint of a one-way relationship and the location of a turn when it falls inside the illustrated range. We compare each end with the turn, or one end with the other for a one-way relationship. We call the difference uncertain when its approximate interval includes zero. A well-supported difference between endpoints need not hold at every intermediate reading. No test locates an exact peak. The [reader]({e.url}#step-13/judgments) shows the separate contrasts and their intervals.

### Medical judgment and reproducibility

{DIRECTION}

We compared each supported arm with recommendations in the [Step 9 collection](sources.md). The search covered what we could obtain, with gaps in access. We used the population, units and measurement procedure in each passage. For example, a goal for one type of cholesterol cannot be transferred to another. An exact change of scale is different. For each sex we can convert waist-to-height ratio to relative fat mass and back.

{QUESTION}

We matched the Step 9 measurement advice and relevant additional passages to each biomarker. A recommendation for a specific population counts within its stated scope. We did not assume a diagnosis or medication from a single test. A threshold for diagnosis, a different peak, a warning or a recommendation to measure leaves the direction open. When two arms disagree with each other, one supported conflict is sufficient to exclude the result.

We froze the [inputs and selection rule](review-plan.json) before asking {DISPLAY_MODEL} (`{MODEL}`, {EFFORT} reasoning) to compare the passages and curves. The model saw paraphrases, the population, the supported ranges and a description of any uncertain arms. Both sexes appeared together when eligible. Only a specified directional passage can substantiate a conflict. [All cases](medical.md) include the sources and both readings.

We chose the first reading for selection in advance. We repeated each comparison independently with the same inputs, no history and no tools. The [repeat](agreement.md) checks interpretation of the same extracts. It cannot detect a passage missing from both runs. We knew some results when we selected the passages. No clinician independently validated the comparisons.

[Back to the worked example](../docs/screen.md) · [Check the calculations](checks.md)
"""


def monthly(e):
    r = e.rows[53, 1]
    rows = e.series(53, 1)
    top = r["winning"]
    cells = [
        "| Month | Eligible | Lost | Included | Deaths by cutoff | Deaths before cutoff | Partial R² | Test statistic Q |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for z in rows:
        t = f"**{z['month']}**" if z["month"] == top["month"] else str(z["month"])
        cells.append(
            f"| {t} | {z['eligible']:,} | {z['lost']} | {z['n']:,} | {z['deaths']} | {z['earlier']} | {percent(z['partial'], 3)} | {z['stat']:.3f} |"
        )
    return f"""# Men’s grip strength across follow-up windows

Outcomes were known for {top["n"]:,} men at month {top["month"]}. The table counts deaths at the boundary separately from deaths that shortened the observed time. The highest statistic among {r["tested"]} estimable months determined the cutoff. Records with unknown outcomes are shown under “Lost”.

![Grip evidence and study size across months](figures/grip-months.png)

[Open the interactive curve]({e.url}#test/53/men) · [How to read the scores](methods.md#testing-the-curve)

{chr(10).join(cells)}
"""


def followup(e):
    studies = read_json(EVIDENCE / "cohort_notes.json")["sources"]
    per = {
        "I-1971": "Exam month to the [July 1993 vital-status cutoff](https://wwwn.cdc.gov/Nchs/data/nhefs/1992vital.pdf). A last contact before then can leave the outcome unknown.",
        "II-1976": "Exam month through December 1992.",
        "III": f"Up to {MASKED['III']} months. Public dates are masked.",
        "A": "Up to "
        + ", ".join(str(v) for k, v in MASKED.items() if k != "III")
        + " months in order from 1999–2000 through 2013–14.",
        "CRELES-2005": "Registry end month 725 minus the first interview month. The end month is recorded even for people who died.",
        "CRELES-2010": "Same registry rule using each person’s entry month.",
        "Olmsted-1995": "Only collection year is known. From the end of that year to the start of June 2009.",
        "HealthABC-EE1": "Visit date through December 2004. Remove examinations before follow-up entry, including fallback visits.",
        "Birmingham-CKD": "Recorded visit date through 31 January 2017.",
    }
    notes = {
        "Hidaka-1993": "Summer 1993 to October 2005.",
        "Nomura-2014": "Eight years from baseline.",
        "Goiania-2008": "End of 2008 to start of 2018.",
        "Flanders-HD": "Minimum follow-up supported by the study schedule.",
        "MUSIC-2003": "End of 2004 to November 2008, allowing for partial months.",
        "Houston-ADMDC": "Closing date unclear. Use the shortest recorded follow-up among nondeaths as a conservative proxy.",
        "Shinshu-IMPACT": "End of 2012 to May 2015, allowing for partial months.",
        "Kitano-2013": "End of 2013 to December 2016, allowing for partial months.",
        "Utano-PD": "Last enrollment window in 2007 to May 2014.",
        "Boston-MIMIC": "Deidentified dates. At least 365 days of coverage after the last discharge. Eleven whole average months fit.",
        "Swiss-CAP": "The hospital follow-up lasted at most 30 days. No full average month.",
        "Wuhan": "No documented common full month from admission. Discharge ends observation.",
    }
    for k, explain in notes.items():
        months = LIMITS[k]
        per[k] = f"{months} month{'s' if months != 1 else ''}. {explain}"
    entries = []
    for r in studies:
        k = r["waves"][0]
        if k == "I":
            continue
        url = next(iter(r["links"].values()))
        entries.append(f"| [{r['title']}]({url}) | {r['period']} | {per.pop(k)} |")
    assert not per
    return f"""# How long could we have followed each person?

Start with the [examinations and mortality records](../docs/surveys.md). Exclude the internal holdout and later validation waves. If entry into a study required surviving beyond the examination, we leave that examination out. Counting the intervening time would guarantee survival by design.

For a comparison at month *t*, first check that the study could have followed this person for *t* months. Use the examination and study dates. The date of death cannot make a participant eligible.

Then check whether the person’s outcome at that month is known. A person who died counts up to death or the cutoff, whichever came first. A person known to be alive at the cutoff contributes the whole time. If contact ended earlier and there is no known death, leave that person out. Discharge alone never counts as follow-up beyond discharge.

## Calendar limits

When individual examination dates are unavailable, a conservative common limit applies to everyone in that recruitment wave. The US [public mortality files](https://www.cdc.gov/nchs/data/datalinkage/2019ndi-linkage-methods-and-analytic-considerations-508.pdf) can perturb follow-up. For NHANES III and continuous NHANES we used the shortest recorded follow-up among nondeaths across development participants in each wave. This approximates potential observation. It can discard usable later months.

| Study | Enrollment | Potential follow-up from measurement |
|---|---|---|
{chr(10).join(entries)}

The table lists source eligibility before the monthly cutoff. A study can supply linked records at Step 11 without contributing any complete month at Step 12. A value recorded in days uses 365.25 ÷ 12 days per month. A duration recorded in years is multiplied by 12. We retain fractions when available and test whole months.

Differences in recruitment, protocol, access to care and loss to follow-up may affect the pooled results. [Source definitions](../docs/cohorts.md) describe individual examinations. [Step 12](../docs/screen.md) shows how the eligibility calculation works for grip.
"""


def audience(k, s):
    return f"#review/{k}/{SEX[s].lower()}"


def outcome(v):
    return f"{ICON[v]} {VERDICTS[v]}"


def review_card(e, k, *, question=False, repeat=True):
    group = [e.reviews[k, s] for s in SEX if (k, s) in e.reviews]
    first = group[0]
    ref = e.url + audience(k, first["sex"])
    lines = [f"**[{first['heading']}]({ref})**", first["description"]]
    if question:
        lines.append(QUESTION)
    refs = passages(k)
    for t in [refs["assessment"], *refs["additional"]]:
        lines.append(
            f"[{DOCUMENTS[t['doc']]['source']} · {t['locator']}]({t['url']}) — {t['text']}"
        )
    for r in group:
        s = r["sex"]
        response = e.repeat[k, s]
        lines += [f"**{SEX[s]} · {outcome(r['judgment'])}**", html.escape(r["reason"], quote=False)]
        if repeat and not question:
            lines.append(
                f"*Repeat · {VERDICTS[response['judgment']]}.* "
                + html.escape(response["reason"], quote=False)
            )
    return "\n\n".join(lines)


def ratio(n, d):
    return f"{n}/{d} ({percent(n / d, 1)})" if d else "—"


def agreement_table(e):
    rows = ["| Group | Same verdict | Same pass or exclude decision |", "|---|---:|---:|"]
    for key, who in [("overall", "Overall"), ("men", "Men"), ("women", "Women")]:
        r = e.agreement[key]
        rows.append(
            f"| {who} | {ratio(r['same_verdict'], r['total'])} | {ratio(r['same_decision'], r['total'])} |"
        )
    return "\n".join(rows)


def agreement(e):
    summary = e.agreement["overall"]
    table = summary["table"]
    n = summary["total"]
    first = sum(table["opposite"].values())
    second = sum(row["opposite"] for row in table.values())
    lines = [
        "# How often did the two judgments agree?",
        "",
        f"We sent {e.count(12)['either']} sets of curves and source extracts to {DISPLAY_MODEL} twice. Each call started with an empty history. The first run determined eligibility. We kept the second for this comparison alone. Both returned all {n} sex-specific answers. None was missing.",
        "",
        "An opposing recommendation excluded an association. A switch between support and silence leaves the decision unchanged.",
        "",
        agreement_table(e),
        "",
        "## How the answers were distributed",
        "",
        f"The model identified an opposing recommendation in {ratio(first, n)} cases on the first run and {ratio(second, n)} on the repeat. A frequent answer can drive up agreement. These percentages tell us how often the model repeated itself. They cannot tell us whether a physician would agree.",
        "",
        "| First answer ↓ / Repeat → | Opposed | Supported in part | No direction found | Total |",
        "|---|---:|---:|---:|---:|",
    ]
    for key in ("opposite", "aligned", "silent"):
        row = table[key]
        lines.append(
            f"| {VERDICTS[key]} | {row['opposite']} | {row['aligned']} | {row['silent']} | {sum(row.values())} |"
        )
    lines.extend(
        [
            "| Total | "
            + " | ".join(
                str(sum(row[t] for row in table.values()))
                for t in ("opposite", "aligned", "silent")
            )
            + f" | {n} |",
            "",
            "## Every disagreement",
            "",
        ]
    )
    if summary["different"]:
        lines.extend(
            [
                f"The answer changed in {len(summary['different'])} cases. In {len(summary['changed'])} the repeat would have changed eligibility. Open a name to compare the explanations and the curve.",
                "",
                "| Biomarker | Sex | First | Repeat | Would selection change? |",
                "|---|---|---|---|---|",
            ]
        )
        for k, s in summary["different"]:
            first, other = e.reviews[k, s], e.repeat[k, s]
            name = f"[{first['heading']}]({e.url}{audience(k, s)})"
            changed = "Yes" if [k, s] in summary["changed"] else "No"
            lines.append(
                f"| {name} | {SEX[s]} | {VERDICTS[first['judgment']]} | {VERDICTS[other['judgment']]} | {changed} |"
            )
    else:
        lines.append("Every answer matched.")
    lines.extend(
        [
            "",
            "[All answers and explanations](medical.md) · [Step 13](../docs/direction.md) · [Methods](methods.md#medical-judgment-and-reproducibility)",
        ]
    )
    return "\n".join(lines) + "\n"


def medical(e):
    part = [
        "# Survival curves and the recommendations we checked",
        "",
        f"We asked {DISPLAY_MODEL} to compare each curve with the listed passages. Only an opposing recommendation excluded a result. A missing sex means it did not reach this step.",
        "",
        QUESTION,
        "",
        "The links lead to the original sources. We summarize their advice. The reasons beneath each sex are the model’s own words, including the independent repeat. [Source coverage](sources.md) was incomplete.",
        "",
        f"[Find a biomarker]({e.url}#step-13/judgments) · [Compare both readings](agreement.md#every-disagreement) · [Step 13](../docs/direction.md) · [How to read the values](methods.md#translating-the-curve-into-readings)",
        "",
        "| Recommendation | Men | Women | Men, repeat | Women, repeat |",
        "|---|---:|---:|---:|---:|",
    ]
    for key in ("opposite", "aligned", "silent"):
        counts = [
            sum(s == sex and r["judgment"] == key for (_, s), r in group.items())
            for group in (e.reviews, e.repeat)
            for sex in SEX
        ]
        part.append(f"| {outcome(key)} | " + " | ".join(map(str, counts)) + " |")
    part.extend(
        [
            "",
            "Open a name to see the curve and its uncertainty. A pass may mean we found no advice either way. It does not establish a treatment target.",
            "",
        ]
    )
    part.extend(
        [
            "## Passed without an affirmative recommendation",
            "",
            f"[Filter these cases in the reader]({e.url}#step-13/silent) · [Cases with some support]({e.url}#step-13/aligned)",
            "",
        ]
    )
    for key, label in [
        ("silent", "No applicable direction found"),
        ("aligned", "Supported over part of the range"),
    ]:
        for sex, group in SEX.items():
            keep = [r for (_, s), r in e.reviews.items() if s == sex and r["judgment"] == key]
            part.extend(
                [
                    f"### {group} · {label} ({len(keep)})",
                    "",
                    ", ".join(
                        e.mark(r["metric"], r["heading"], sex)
                        for r in sorted(keep, key=lambda x: x["heading"].lower())
                    )
                    or "None.",
                    "",
                ]
            )
    part.extend(["## Evidence for each measurement", ""])
    order = sorted(
        e.set(12),
        key=lambda k: next(
            e.reviews[k, s]["heading"].casefold() for s in SEX if (k, s) in e.reviews
        ),
    )
    part.append("\n\n---\n\n".join(review_card(e, k) for k in order))
    return "\n".join(part) + "\n"


def checks(e):
    z = e.calibration
    check = e.audit
    limits = ", ".join(
        e.mark(r["metric"], f"{e.name(r['metric'])} ({SEX[r['sex']].lower()})", r["sex"])
        for r in e.primary
        if r["p"] is not None and r["mc"][0] <= 0.05 <= r["mc"][1]
    )
    sensitive = ", ".join(
        e.mark(r["metric"], f"{e.name(r['metric'])} ({SEX[r['sex']].lower()})", r["sex"])
        for r in e.primary
        if r.get("borderline")
    )
    lines = []
    for code, name in [
        ("synthetic", "Simulated cohorts"),
        ("grip_design", "Simulated biomarker in the men’s grip sample"),
    ]:
        a = z["cases"][code]
        lines.append(
            f"| {name} | {a['hits']} of {a['n']} | {percent(a['hits'] / a['n'], 1)} | {percent(a['lo'], 1)} to {percent(a['hi'], 1)} |"
        )
    return f"""# How often did the search find a signal by chance?

A measurement that tells us only how old a person is should rarely pass. We checked the whole duration search in two settings where the biomarker had no information beyond age.

- **Simulated cohorts.** Three populations of 600 people, sampled in groups of five. Age affected both the reading and survival. We varied study length and allowed early loss of contact.
- **Men’s grip sample.** We kept the actual ages, group sizes, enrollment dates, outcomes and contact times. We replaced grip with a simulated measurement that varied with age. It had a skewed distribution, greater spread at older ages, rounding and a shared component for people sampled together.

For each repetition we drew {z["draws"]:,} assignments across the combined sample and repeated the monthly search. We counted how often the resulting p-value was at most 0.05, before testing other biomarkers. The primary analysis used up to {e.rows[53, 1]["draws"]:,} shuffles per test.

| Setting | False findings | Rate | 95% binomial interval |
|---|---:|---:|---:|
{chr(10).join(lines)}

These checks concern the false-positive rate for a single measurement under the stated assumptions. They cannot establish exchangeability in the actual data, validate the uncertainty on a nonzero curve, rule out selective loss of contact or guarantee a false discovery rate for the full list.

## Precision of the simulation

A different random seed can move a result near the cutoff. For each sex we took exact binomial bounds on the simulated tail probabilities, allowing for the number of tests by dividing 0.05 by that number. We applied the multiple-testing calculation to both ends. These ranges measure simulation noise alone. They do not change the decisions. Enumerated assignments have no simulation noise.

{("The ranges crossed 0.05 for " + limits + ".") if limits else "No range crossed 0.05."}

**How stable are the intervals?** Their width depends on the 95th percentile of the largest test statistic across months. We used binomial ranks to bound that percentile with approximately 95% confidence for each biomarker. We checked whether each comparison would still exclude zero at both limits, holding the fitted curve fixed. This quantifies simulation noise in the interval width. It does not address sampling error or uncertainty about the model.

{("At least one comparison could change its interpretation for " + sensitive + ".") if sensitive else "The same comparisons excluded zero throughout these ranges."} The flag concerns the statistical evidence. It does not automatically change the medical judgment.

## Independent arithmetic

We rebuilt the curves with cubic interpolation through the knots and a single least-squares regression. This checks the projection calculation with a different basis. We also recalculated the sampling covariance directly from uncompressed sampling groups.

We reconciled {check["entered"]} biomarker and sex combinations with their development records. We separately checked the reference age and observed range behind all {check["examples"]} sex-specific descriptions. The independent calculation reproduced {check["fits"]} distinct selected fits and all {check["grip_months"]} estimable months for men’s grip. The largest difference, divided by the larger of one and the absolute reference value, was {max(check["maximum_scaled_disagreement"].values()):.2g}. This checks arithmetic on the same people.

[Where readings moved](exchanges.md) · [Methods](methods.md) · [Decision table](decisions.md)
"""


def exchanges(e):
    tables = []
    real = [r for r in e.primary if "exchange" in r and "shared" not in r]
    across = [r["exchange"] for r in real if r["exchange"]["studies"] > 1]
    waves = [r["exchange"] for r in real if r["exchange"]["waves"] > 1]
    for sex, label in SEX.items():
        tables += [
            "",
            f"## {label}",
            "",
            "| Biomarker | People | Groups | Movable | Moved | Across waves | Across studies | Age-specific spread |",
            "|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for k in e.order:
            r = e.rows.get((k, sex))
            if not r or r.get("shared"):
                continue
            if not (a := r.get("exchange")):
                tables.append(f"| {e.mark(k, sex=sex)} | — | — | — | — | — | — | No fit |")
                continue
            d = a["draws"] * a["n"]

            def rate(key, available=True, a=a, d=d):
                return percent(a[key] / d, 2) if available and d else "—"

            tables.append(
                f"| {e.mark(k, sex=sex)} | {a['n']:,} | {a['units']:,} | {percent(a['movable'] / a['n'], 1)} | {rate('moved')} | {rate('cross', a['waves'] > 1)} | {rate('between', a['studies'] > 1)} | {a['spread'][0]:.3g}–{a['spread'][1]:.3g} |"
            )
    return f"""# Which readings could move?

A survey may sample a whole neighborhood together. Shuffling individuals separately would break this link. For each sex and measurement we exchanged complete groups of the same size. A person without an identified sampling group counts as a group of one. We allowed exchanges across all studies and waves.

Of {len(waves)} distinct searches with several waves, {sum(a["cross"] > 0 for a in waves)} actually exchanged readings across waves. Of {len(across)} with several study programs, {sum(a["between"] > 0 for a in across)} exchanged readings between programs. A small percentage means that differences between programs were hard to assess. Where the percentage is zero, no readings crossed those boundaries. The test there can only assess the variation that the available exchanges could change.

**People** counts all measurements available to shuffle before the monthly search. **Movable** is the share with a group of matching size. **Moved** is the average share of all people assigned a different donor. The two crossing columns use that same denominator. Crossing study programs also counts as crossing waves. We group all NHANES surveys together for the study column, and both CRELES cohorts together. A dash means that comparison was unavailable.

The final column gives the smallest and largest fitted residual spread over age in the measurement’s units. The shuffles retain the fitted age profile. Equal group size alone cannot establish that the standardized deviations are exchangeable. Relative fat mass shares the waist-to-height ratio test.

[How we shuffled](methods.md#shuffling-the-readings) · [Statistical checks](checks.md)
{chr(10).join(tables)}
"""
