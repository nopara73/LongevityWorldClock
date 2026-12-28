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

[Explore all biomarkers]({e.url}) · [Read the paper]({e.paper}) · [Download the interactive study]({e.download}Mortality-and-medical-evidence.html)

We measured how much of the variation in time lived each biomarker explained after allowing for age. We checked for recommendations pointing against a supported part of each curve. We kept an association unless we found a conflict. The [worked example](../docs/screen.md) follows grip strength from the original observations to the statistical result.

| Requirement | Men | Women | Both | Either |
|---|---:|---:|---:|---:|
{chr(10).join(counts)}

A biomarker counts once in “Either” even if it qualified in both sexes. [Every decision](decisions.md) distinguishes a test with too little information from one with a result that fell short.

- [Source access and individual files](sources.md) · [All Step 9 decisions](recommendations.md)
- [Study dates and who counts at each month](follow-up.md)
- [The complete monthly search for grip strength](grip.md)
- [Uncertainty scores and assay limits](rms.md)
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

We take one eligible development record per person and biomarker. Each person counts equally. We pool the studies within each sex, using their sampling designs to estimate uncertainty. The [calendar table](follow-up.md) explains which observations qualify at each month. We use observed follow-up, without matching, survey weights or separate study effects. The clock’s evaluation samples remain outside this analysis.

For a common limit of $t$ months, $Y$ is the time to death capped at $t$. People alive at $t$ get $t$. A death recorded in month $t$ also gets $t$ and counts as a death by the cutoff. Someone last seen alive before $t$ has an unknown outcome and is left out.

## Adjusting for age

Take a biomarker $X$ and age at the examination $A$. For each month, rebuild all of the following with the people eligible that month.

1. Use a natural cubic spline of age with knots at the minimum, quartiles and maximum. Merge tied knots. Use the finest age recorded consistently with the exam. A whole-year age stays a whole-year age. No artificial birthdays are assigned.
2. Use the original measurement $X$ at every age. A reading of 45 kgf goes in at 45 whether a man is 40 or 70.
3. For the test, use two terms describing $X$. A [natural cubic spline](https://hbiostat.org/rmsc/genreg.html) with knots at the 0.5th, 50th and 99.5th percentiles spans a straight line and one bend. These two terms detect a broad trend or a turn. A narrow change can escape this test. We estimate the detailed [shape](#estimating-the-shape) separately.
4. Fit $Y=f(A)+g(X)+\varepsilon$ for time lived $Y$. Project the outcome and both measurement columns off the age terms. Expanding the measurement into curve columns **before** that projection keeps its horizontal scale fixed. The model assumes that the same two readings differ by the same number of months at every age. It cannot detect an effect that reverses with age.

The intercept and all age terms belong to this association study. The clock takes no age input.

## Testing the curve

Write $Z$ for the two age-adjusted columns, $u$ for the age-only residuals in months and $h=Z^\top u$. A positive trend, a negative trend or a peak in survival can count. A trough in survival would give both extremes an advantage over the middle. We exclude that shape. This is an assumption about which relationships to seek.

Scale the span between the outer knots to one. Choose the bend with slope zero at the left and one at the right. For coefficients $w=(a,b)$ the two end slopes are $a$ and $a+b$. A trough requires $a<0$ and $a+b>0$. The score maximizes the squared positive part of a standardized projection over the remaining directions.

$$
Q=\max_{{w\ne0,\ a\ge0\ \mathrm{{or}}\ a+b\le0}}\frac{{\max(0,w^\top h)^2}}{{w^\top Vw}}.
$$

When $V^{{-1}}h$ is allowed, the answer is $h^\top V^{{-1}}h$. Otherwise the best direction has a zero slope at one end. Evaluate both signs of $(0,1)$ and $(-1,1)$ and keep the largest value. The same rule applies to every shuffled dataset.

To estimate $V$, sum the two score contributions within each sampling unit. Use survey strata within waves. Center sums within strata with $m>1$ units and multiply by $\sqrt{{m/(m-1)}}$. Retain zero contributions from unsampled domains of the same design. Two-unit strata reduce to one signed difference. Units without a partner contribute their uncentered sum. Add the outer products of these vectors. This accounts for people sampled together who may have similar outcomes. It cannot recover unavailable design information.

Use the largest untransformed $Q$ across all estimable months. We select the first month in the event of a tie. At month {w["month"]} for men’s grip, the two entries of $h$ were {m["cross"][0]:.3f} and {m["cross"][1]:.3f}. The estimated covariance was

$$
V=\begin{{pmatrix}}
{m["variance"][0][0]:.3f}&{m["variance"][0][1]:.3f}\\
{m["variance"][1][0]:.3f}&{m["variance"][1][1]:.3f}
\end{{pmatrix}}.
$$

This gives $Q={w["stat"]:.3f}$. The [monthly table](grip.md) shows all the competing results.

We skip months where two of the three measurement knots coincide. A month also needs residual variation in time lived, separate measurement terms and a nonsingular sampling covariance. A perfect fit gives no residual uncertainty and is also excluded. We set no minimum R², death count or fraction of the original sample. Tiny samples can give erratic results. A high statistic in a sparse month has to compete with the entire search in the shuffled data.

### Shuffling the readings

Our null hypothesis is that the biomarker carries no information about time lived beyond age. A difference between populations can carry that information. We therefore allow exchanges between studies and waves. Age, dates, follow-up, deaths and the sampling design stay with the recipient.

1. For each biomarker and sex, take everyone who could have been followed for at least one full month, before dropping anyone for early loss of contact. Fit the age curve to the biomarker alone. To keep the spread of readings at each age, estimate the local root mean square of the residuals at the age knots. Each person contributes linearly to the two neighboring knots according to distance. Interpolate the resulting scales between knots. Subtract the fitted mean and divide by this scale. A zero-spread residual stays zero.
2. Order people within each sampling unit by age, breaking age ties randomly once. Exchange entire vectors of standardized deviations between units of the same size. Each donor group goes to exactly one recipient group. People without a recorded dependency form units of one. Group size is determined once, before the monthly search. There is no restriction by cohort, wave, hospital, survey stratum or mortality outcome.
3. Restore each recipient’s age-specific scale and mean. The resulting values are artificial readings for a statistical test. They never enter a clinical record or either clock.
4. Use that same assignment across all months. Start each monthly calculation with the eligible people for that month. Rebuild the age spline and both terms of the reconstructed measurement, including the knots, and recalculate the sampling covariance and $Q$. Keep the largest $Q$ for that shuffle. An empty search ranks below any estimable one.
5. Repeat {raw["draws"]:,} times, or enumerate the possible assignments if there are fewer. Include the observed assignment once in both numerator and denominator. Count ties in the upper tail. This accounts for seeing the strongest duration, even though the same participants appear at many durations.

This application of [residual permutation](https://pmc.ncbi.nlm.nih.gov/articles/PMC4010955/) and [whole-block exchange](https://pmc.ncbi.nlm.nih.gov/articles/PMC4644991/) is approximate. Fitting age trends and scales does not guarantee that the remaining deviations have the same distribution. Differences in instruments, the shape of the distribution, household composition, cluster dependence or follow-up can break the assumption. We preserve documented sampling units, including the [public survey design](https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx). We cannot recover links the source does not identify.

Groups of a unique size stay put. When every eligible group is unique, there is no test. Otherwise we use every possible exchange route. Study names never determine whether a test qualifies. If the studies have no group sizes in common, the fitted curve still uses everyone but the shuffle cannot test a difference between those studies. The [exchange table](exchanges.md) shows exactly where this limitation applies.

### Correcting for the other biomarkers

Apply [Benjamini–Hochberg](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) separately in men and women. We retain a measurement at $q\leq0.05$. Unestimable tests count as 1 for this calculation only. Within sex, relative fat mass is a reversible transformation of waist-to-height ratio in the same people. We use the ratio scale once. Both names have their own medical review.

The 5% target concerns the expected share of false discoveries across the list under suitable dependence assumptions. Correlations between biomarkers and imperfect exchangeability limit that interpretation.

### Estimating the shape

We fit a more flexible curve for every biomarker with an estimable month, regardless of its p-value. At the selected month we regress months lived on the age spline and a cubic smoothing spline of the measurement $X$. There is a knot at every distinct reading. In the men’s grip example {w["n"]:,} measurements give {m["smooth"]["knots"]:,} such positions. A knot is a place where the curve can bend. It need not do so.

For numerical stability, subtract one sample median from all readings and divide by the interquartile range, using its standard deviation if the middle half has no spread. Round the scaled readings to eleven decimal places to combine numerical ties. Minimize mean squared error plus $\lambda$ times the integral of the squared second derivative. To choose $\lambda$, fit an unrestricted pilot on four fifths of the sampling groups and predict the other fifth. Rotate the omitted groups, rebuilding the age terms and scale in training each time. Use fewer folds if there are fewer than five groups. Choose the smallest pooled squared prediction error among $10^{{-6}},10^{{-5.5}},\ldots,10^4$. The grip penalty was {m["smooth"]["penalty"]:g}.

We then refit at that penalty using all eligible readings. First approximate the pilot by an increasing sequence followed by a decreasing one. The split with the smallest squared error proposes a peak. Fit the cubic with nonnegative derivative coefficients before that split and nonpositive ones after it. Compare its penalized loss with the two monotone fits. We keep the best of those candidates. This search need not find the best possible turning point. The derivative is a quadratic B-spline, so the sign restriction permits at most one turn and allows flat stretches. An extreme reading can mark the end of the observed range without locating a biological optimum.

Only the two-term score determines the month and p-value. The flexible curve and its smoothing choice never enter that search. The [monthly tables](grip.md) report the auxiliary two-term regression for comparison across durations. The worked example and Step 13 use the smooth.

### Scoring uncertain estimates

Suppose two readings predict the same small average loss of time. We know one average precisely. The other could include a much larger loss. The score gives extra weight to that possibility.

For each reading $x$, estimate months lived as $f(A_i)+g(x)$ for every age $A_i$ in the sample at the selected duration $T$. Average those predictions, giving each participant equal weight, and subtract the average from $T$ to get the estimated loss $L(x)$. The same ages enter every average. This can include combinations of age and reading that were rare or absent. A personal age is never required.

Estimate the sampling error $s$ of the full mean using the unrestricted pilot with the selected smoothing penalty. We propagate the joint age fit, sum influences within sampling units and center within survey strata. This describes uncertainty in the estimate of the average.

For scoring, suppose a normal distribution with mean $L$ and standard deviation $s$. Keep only losses between 0 and $T$ and renormalize the probabilities. If the resulting mean and variance are $\mu$ and $V$, the root mean square loss is $\sqrt{{\mu^2+V}}$. When $s=0$ we use the limit as the uncertainty approaches zero. A larger uncertainty can raise the score even where the estimated loss falls. Close to the upper bound, truncation can also lower it.

We evaluate this rule at 2,049 equally spaced readings between the lowest and highest quantified readings. We try every split of this grid. We fit a nonincreasing sequence on the left and a nondecreasing sequence on the right by least squares, keeping the split with the smallest total error. Either side can be empty. Shape-preserving cubic interpolation connects the resulting scores. We check the derivative on every interval.

**Extrapolation.** Outside the quantified range we can extend the tangent at the boundary. Its sampling variance includes uncertainty in the slope and the level and their covariance. It would be too optimistic to assume the true curve has to follow that line. We add $\tau^2 d^3/3$ to the tangent variance at distance $d$ from the boundary. This is the variance of an integrated Wiener process whose slope changes have variance $\tau^2$ per measurement unit. The added term is zero throughout the quantified range.

We estimate $\tau^2$ separately for each measurement, sex and selected duration by [restricted maximum likelihood](reproduce.md#recreate-the-loss-score). The estimate can be zero. The continuation assumes that variation in slope inside the data remains informative beyond them. That assumption cannot be checked in the unobserved range. The extra variance influences the score through the same bounded calculation. It need not make an extrapolation score worse than the measured edge.

We hold all measured scores fixed when drawing a continuation. We permit another decline outside only if the measured curve reaches its minimum at that edge. No continuation can introduce a second minimum. Extrapolations never determine a reported minimum or a medical comparison.

The [scores and assay limits](rms.md) are descriptive. The normal distribution is a scoring assumption. Neither the score nor its minimum enters the monthly tests, the comparison with recommendations or the calculation of anyone’s biological age. The joint clock fits its terms separately. The score cannot establish a treatment target.

### How much variation did the curve explain?

Let $E_0$ be the sum of squared errors for age alone and $E_1$ for age plus the curve. Total R² uses the variation around the overall mean as the denominator, giving $1-E_1/\sum_i(Y_i-\bar Y)^2$. Partial R² is $1-E_1/E_0$. For grip in men this is $1-{m["sse"]:.2f}/{m["sse0"]:.2f}$, or {percent(w["partial"], 3)}. These describe the people used to fit the curve. Searching for a strong result can exaggerate the apparent fit.

### Reading the two sides

At the selected month we subtract the two fitted survival times. The age terms cancel because both predictions use the same ages. For relative fat mass we fit the shared waist-to-height ratio and convert the example readings back using $64+12I_{{\rm female}}-20/(\mathrm{{waist}}/\mathrm{{height}})$.

Forcing a curve to be flat can make an estimated difference zero even when there is little evidence about that part of the curve. We estimate uncertainty from the unrestricted pilot. We use the derivative of the joint fit with respect to each participant’s time lived, multiply by the residual and sum within sampling units. We combine units within strata as above. We evaluate this covariance at 33 evenly spaced readings and 33 percentiles over the central 99%, adding the reference and any fitted peak and merging ties.

We simulate {m["smooth"]["simulations"]:,} Gaussian vectors with that covariance. In each draw we keep the largest absolute standardized difference over pairs of grid positions. The 95th percentile gives a multiplier of {m["smooth"]["multiplier"]:.3f} for men’s grip. Between grid positions we interpolate pilot values and their influence vectors. We include both the resulting pilot interval and the constrained estimate in the reported range.

These approximate 95% intervals are conditional on the chosen duration, age adjustment and smoothing penalty. They do not account for selecting those quantities, smoothing bias or testing many biomarkers. The measurement grid itself includes the fitted turn. The intervals describe uncertainty along the curve and cannot certify the location of its best point. The [permutation test](#shuffling-the-readings) separately accounts for the duration search when deciding whether a biomarker passes. See [simulation precision](checks.md#precision-of-the-simulation).

### Translating the curve into readings

We use the central 99% of measurements among everyone included at the selected duration, from the 0.5th to the 99.5th percentile. We restrict the examples further to the lowest and highest quantified readings. Each example is a fitted comparison. Nobody needs to have had exactly that reading. Records with known or possible laboratory reporting codes still inform the fit, but cannot independently support a numerical endpoint. We report the [codes and affected surveys](rms.md#assay-resolution).

The comparison grid includes both ends, the sample median, the seven interior divisions of the fitted percentile range, quarter intervals on the illustrated scale and any fitted turn inside the range. We omit points outside the overlap and collapse duplicate display values. For integer scores we use attainable whole points. We show the overall difference, differences on each side of a turn, and differences between neighbors. Small increments show where a curve flattens.

For each side of a turn, take the two endpoints and an intermediate reading. To keep the middle example close to observed values even when the data have a long tail, take the median of the interior grid percentiles on that side. Use the midpoint when none falls inside. Round to a convenient value inside the interval. The rounding increment is the smallest 1, 2 or 5 times a power of ten at least one sixth of the span. If rounding leaves the interval, keep the original interior reading. A discrete score needs a whole point between the endpoints. For a one-way curve we use the same rule on the entire range.

The review describes an association once when the trend is the same in both sexes. We give the rounded endpoint of a one-way relationship or the location of a turn inside the illustrated range. We compare each end with the turn, or one end with the other for a one-way relationship. We also test each part on either side of the intermediate reading. Only comparisons whose approximate intervals exclude zero appear in the list of supported directions. A difference between endpoints need not hold at every intermediate reading. No test locates an exact peak. The [reader]({e.url}#step-13/judgments) shows the separate contrasts and their intervals.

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

Partial R² here describes the two-term regression at each month. The [detailed curve](../docs/screen.md#fit-a-spline) uses a smoothing spline at the selected month.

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
    lines = [f"**[{e.name(k)}]({ref})**", first["description"]]
    if k == 6636:
        lines.append(
            "NICE gives a waist-to-height ratio. A ratio of 0.5 corresponds to 24% in men "
            "and 36% in women under this equation. Those percentages are our conversion."
        )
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
            name = f"[{e.name(k)}]({e.url}{audience(k, s)})"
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
                        e.mark(r["metric"], sex=sex)
                        for r in sorted(keep, key=lambda x: e.name(x["metric"]).casefold())
                    )
                    or "None.",
                    "",
                ]
            )
    part.extend(["## Evidence for each measurement", ""])
    order = sorted(e.set(12), key=lambda k: e.name(k).casefold())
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

**How stable are the intervals?** The curve band uses the 95th percentile of the largest standardized difference in 4,999 simulated curves. As a check on simulation noise, we repeated the comparisons at the 94.3rd and 95.7th percentiles. We flagged cases where a difference switched between excluding and including zero. This check holds the data, follow-up month and smoothness fixed.

{("At least one comparison could change its interpretation for " + sensitive + ".") if sensitive else "The same comparisons excluded zero throughout these ranges."} The flag concerns the statistical evidence. It does not automatically change the medical judgment.

## Independent arithmetic

We rebuilt the monthly test with cubic interpolation through the knots and a single least-squares regression. This checks the projection calculation with a different basis. We also recalculated the sampling covariance directly from uncompressed sampling groups and checked the slope constraint in the new coordinates.

We checked the joint influence calculation against the full prediction and an explicit sampling-unit calculation. We compared the extrapolation variance calculation with an independent dense covariance calculation on synthetic data, including duplicate readings and unit conversions. We checked the [bounded second moment and the final shape](../tests/test_rms.py) against separate numerical integration and direct fits at every split on small examples.

For the displayed curve we [tested the smoothing solver](../tests/test_smoothing.py) against an independent implementation and perturbed the outcomes to check the uncertainty calculation. We checked the sign of the slope on every exported cubic segment. During fitting we compared the exported curve with the full fit at the original knot positions and at quarter intervals between them. The permitted discrepancy was 0.00005 months.

We reconciled {check["entered"]} biomarker and sex combinations with their development records. We separately checked the sample size and observed range behind all {check["examples"]} sex-specific descriptions. The independent calculation reproduced the two-term tests at {check["fits"]} selected durations and all {check["grip_months"]} estimable months for men’s grip. The largest difference, divided by the larger of one and the absolute reference value, was {max(check["maximum_scaled_disagreement"].values()):.2g}. This checks arithmetic on the same people.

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
