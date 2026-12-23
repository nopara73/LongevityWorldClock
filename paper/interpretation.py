"""Why a high reading can be a poor description of a person's health."""

from .study import LABELS, SIDES, interval

STATUS = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DEMO_J.htm#RIDEXPRG"


def median(row, key="median"):
    lo, hi = row[key + "_ci"]
    return f"{row[key]:.1f} ({lo:.1f} to {hi:.1f})"


def contrast(title, result, link):
    rows = [
        "<details>",
        f"<summary>{title}</summary>",
        "",
        "| Term | Measured part | Estimated part | Difference in mean score |",
        "|---|---:|---:|---:|",
    ]
    for term in sorted(result["contributions"], key=lambda t: -abs(t["gap"])):
        k = term["metric"]
        label = link(f"test/{k}", LABELS[k][0])
        total = term["gap"]
        estimated = term["estimated"]
        rows.append(f"| {label} | {total - estimated:+.4f} | {estimated:+.4f} | {total:+.4f} |")
    gap = result["gap"]
    estimated = result["estimated_gap"]
    rows.extend(
        [
            f"| **Total** | **{gap - estimated:+.4f}** | **{estimated:+.4f}** | **{gap:+.4f}** |",
            "",
            "</details>",
        ]
    )
    return "\n".join(rows)


def notes(study, link):
    results = study.limits
    p = results["pregnancy"]
    overall = p["total"]
    yes, no = overall["positive"], overall["negative"]
    joint = p["contrast"]
    by_term = {a["metric"]: a["gap"] for a in joint["contributions"]}
    if not {123, 7482} <= by_term.keys() or yes["complete"] or no["complete"]:
        raise ValueError(
            "Revisit which terms, if any, explain the pregnancy contrast and its measured coverage."
        )
    share = (by_term[123] + by_term[7482]) / joint["gap"]
    rows = [
        "# When the clock gives an unexpectedly high reading",
        "",
        "## Pregnancy",
        "",
        "The women’s equation gives unusually high readings during pregnancy. **We would not use it during pregnancy.**",
        "",
        f"Among {yes['n']:,} pregnant women aged 20–44, the median reading was **{yes['median']:.1f} years**. "
        f"Among {no['n']:,} women who were not pregnant, it was **{no['median']:.1f}**. The difference was large even within narrower age groups.",
        "",
        "| Exam age | Pregnant · n | Median years (95% CI) | Not pregnant · n | Median years (95% CI) | Difference (95% CI) |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for title, tag in (("20–29", "twenties"), ("30–44", "older"), ("20–44", "total")):
        row = p[tag]
        a, b = row["positive"], row["negative"]
        rows.append(
            f"| {title} | {a['n']:,} | {median(a)} | {b['n']:,} | {median(b)} | {median(row, 'median_gap')} |"
        )
    rows.extend(
        [
            "",
            f"We checked the US National Health and Nutrition Examination Survey (NHANES) from 1999 to 2018. "
            f"Of {p['examined']:,} women aged 20–44 at examination, we set aside {p['unknown']:,} without a definite "
            f"[pregnancy classification]({STATUS}). We used the public codes for pregnancy at examination, restricting this comparison to women also aged 20–44 at interview. "
            f"No woman had a complete panel. We estimated {yes['missing_term_fraction']:.1%} of the terms for pregnant women and {no['missing_term_fraction']:.1%} for the other women.",
            "",
            f"Two terms in the women’s equation use blood albumin. One uses the concentration directly. The [Geriatric Nutritional Risk Index](women.md) also combines it with weight and height. "
            f"Together those terms accounted for {share:.1%} of the difference in **mean score**. The conversion to years is nonlinear, so that fraction does not apply to the difference in median years.",
            "",
            "These were different people, with different ages and circumstances. We did not follow the same women through pregnancy. "
            "This comparison cannot tell us what pregnancy did to mortality risk or how any one person aged.",
            "",
            "## Ages 18–19",
            "",
            "Some young adults scored above 80. To see what pushed those readings so high we compared their scores with those of the other 18–19-year-olds of the same sex in NHANES III and 1999–2018.",
            "",
            "| Ages 18–19 | Examined | Above 80 | Weighted share | All terms measured | Deaths | Mortality C-index at 18–19 (95% CI) |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for side in SIDES:
        r = results[side]
        a = study.reference[side]["checks"]["young"]
        if a["n"] != r["n"]:
            raise ValueError(
                "Score decomposition and reference checks cover different participants"
            )
        rows.append(
            f"| {side.title()} | {r['n']:,} | {r['upper']:,} | {a['over_80']:.1%} | {a['complete']:,} | {a['survival']['deaths']:,} | {interval(a['survival']['estimates']['score'])} |"
        )
    young = study.reference["men"]["checks"]["young"]
    verified = young["supported_distribution"]
    if study.reference["women"]["checks"]["young"]["complete"] or not verified:
        raise ValueError("Recheck measured coverage at 18–19")
    rows.extend(
        [
            "",
            f"A high reading was possible even without missing tests. Among the {verified['n']:,} men with every reading measured and within the fitting ranges, "
            f"{verified['over_80']:.1%} scored above 80. Their mortality C-index was {interval(young['supported_survival']['estimates']['score'])}. "
            "No woman this age had every reading measured. The populations differ, so we cannot attribute the gap to estimation.",
            "",
            "The largest contribution in men came from resting pulse. In women, upper arm circumference and the two terms using albumin stood out. "
            "We grouped people by the score itself. That can explain the arithmetic of a high reading, but it provides no independent evidence that any term predicted death. "
            "All three intervals for mortality ranking include chance. We also lack consistent public pregnancy data at 18–19, so the comparison above cannot explain these results.",
            "",
            "## Which measurements made the difference?",
            "",
            "For each fitted term we subtracted the second group’s weighted mean contribution from the first group’s. "
            "The measured column counts contributions where the term was available and assigns zero to the rest. The estimated column does the reverse. "
            "Both use the whole group as the denominator, so the columns add up to the score difference before rounding. "
            "Differences in measurement coverage affect both columns. A negative entry narrows the gap.",
            "",
            contrast("Pregnant minus not pregnant · ages 20–44", joint, link),
            "",
        ]
    )
    for side in SIDES:
        rows.extend(
            [
                contrast(
                    f"{side.title()} · clock reading above 80 minus 80 or below · ages 18–19",
                    results[side],
                    link,
                ),
                "",
            ]
        )
    rows.extend(
        [
            "## How we checked the estimates",
            "",
            "We investigated these subgroups after seeing high readings among young adults. We kept the equations, missing-test predictions and conversion to years fixed. "
            "Each missing term contributes one estimate here. The simulated profiles used to build the reference scale play a different role. "
            "We used examination weights rescaled to average one among participants aged 20–79 within each sex and survey. Counts are unweighted.",
            "",
            f"For the pregnancy comparison we resampled primary sampling units within strata {p['resamples']:,} times, using the same draws for both groups. "
            "The 95% intervals span the 2.5th to 97.5th percentiles. They omit uncertainty from estimating missing tests, fitting the clock, choosing these comparisons and calibrating the scale. "
            "The mortality intervals use the [matched-pair method](fitting.md).",
            "",
            "[How scores become years](years.md) · [Input definitions](measurements.md) · [Validation](performance.md)",
        ]
    )
    return "\n".join(rows)
