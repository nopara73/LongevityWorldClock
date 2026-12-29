"""Decision lists, methods and the offline Step 14 reader. Only aggregates are exported."""

import json
from collections import Counter
from zipfile import ZIP_DEFLATED, ZipFile

from . import grip, step14
from .curves import HERE
from .report import write_csv

LABELS = {
    "retain": "Retained",
    "inputs": "Excluded by an input",
    "insufficient": "Improvement with insufficient evidence",
    "below": "No improvement",
    "untested": "Untested",
}
SOURCES = {
    "young": ("Kozinc", "workbook units"),
    "survivors": ("Santos and colleagues", "kgf"),
}
COLUMNS = (
    "n",
    "population_mae",
    "personal_mae",
    "reduction",
    "mean_margin",
    "sd_margin",
    "statistic",
    "p",
    "q",
)


def counts(rows):
    totals = Counter(r["decision"] for r in rows)
    return dict(
        total=len(rows),
        tested=sum(r["q"] is not None for r in rows),
        above=sum((r.get("pooled", {}).get("reduction") or 0) > step14.TARGET for r in rows),
        nominal=sum(r["q"] is not None and r["pooled"]["p"] <= step14.FDR for r in rows),
        supported=sum(step14.outcome(r) == "retain" for r in rows),
        **{key: totals[key] for key in LABELS},
    )


def retained(data):
    return dict(
        screening=data["screening"],
        screen_sha256=data["screen_sha256"],
        step=14,
        retained=sorted(r["metric"] for r in data["rows"] if r["decision"] == "retain"),
    )


def reason(r):
    if r["decision"] == "inputs":
        return "The combination passed its own test. At least one required reading did not pass."
    if r["decision"] == "untested":
        return r["gap"]
    if r["decision"] == "retain":
        return "The first reading reduced the average error, with statistical support after correction."
    if r["decision"] == "below":
        if r["pooled"]["reduction"] < 0:
            return "The first reading gave a larger average error than the population median."
        return "The two predictions had the same average error."
    if r["pooled"]["p"] <= step14.FDR:
        return "The test passed before correction and missed after correction."
    return "The average error fell, but the paired test was inconclusive."


def record(row):
    fields = (
        "metric",
        "name",
        "unit",
        "decision",
        "reference_n",
        "median",
        "minimum_days",
        "median_days",
        "maximum_days",
    )
    out = {k: row.get(k) for k in fields}
    out["reason"] = reason(row)
    for field in ("inputs", "blocked_by"):
        out[field] = " ".join(map(str, row.get(field, [])))
    for key in COLUMNS:
        out[key] = row["q"] if key == "q" else row.get("pooled", {}).get(key)
    out["other_median"] = row.get("other_median")
    for period in step14.CHECKS:
        for key in COLUMNS:
            out[period + "_" + key] = (row.get(period) or {}).get(key)
    return out


def studies(data):
    for r in [*data["rows"], *data["auxiliary"]]:
        for name, values in r.get("studies", {}).items():
            label, unit = SOURCES[name]
            yield dict(
                metric=r["metric"],
                name=r["name"],
                study=label,
                source=grip.FILES[name][1],
                unit=unit,
                **values,
            )


def number(x):
    return "—" if x is None else f"{x:.5g}"


def percent(x, digits=1):
    return "—" if x is None else f"{x:.{digits}%}"


def prob(x):
    return "—" if x is None else f"{x:.4g}"


def ordered(rows):
    return sorted(
        rows, key=lambda r: (-(r.get("pooled", {}).get("reduction") or 0), r["name"].casefold())
    )


def decisions(data):
    rows = data["rows"]
    url = "https://nopara73.github.io/LongevityWorldClock/research/#test/"
    lines = [
        f"# Step 14 · {len(retained(data)['retained'])} biomarkers retained",
        "",
        "[Method and findings](step-14.md) · [Step 13 candidates](../../research/retained-13.md) · [Retained IDs](retained-14.json)",
        "",
        "Each row links to the preceding evidence. The two error columns give mean absolute errors on the same repeat visits. For grip we express the errors in units of each study’s first-visit interquartile range. Adjusted p refers to the biomarker’s own test, corrected across the candidate list. See the [required readings](#required-readings) for each combination. Decisions use unrounded results.",
    ]
    for key, label in LABELS.items():
        group = ordered([r for r in rows if r["decision"] == key])
        if not group:
            continue
        lines += ["", f"## {label} ({len(group)})", ""]
        if key == "untested":
            lines += ["| Biomarker | Missing evidence |", "|---|---|"]
        else:
            lines += [
                "| Biomarker | Pairs | Unit | MAE using median | MAE using first reading | Reduction | p | Adjusted p |",
                "|---|---:|---|---:|---:|---:|---:|---:|",
            ]
        for r in group:
            link = f"[{r['name']}]({url}{r['metric']})"
            if key == "untested":
                cells = [link, r["gap"]]
            else:
                fit = r["pooled"]
                cells = [
                    link,
                    str(fit["n"]),
                    r["unit"],
                    number(fit["population_mae"]),
                    number(fit["personal_mae"]),
                    percent(fit["reduction"], 2),
                    prob(fit["p"]),
                    prob(r["q"]),
                ]
            lines.append("| " + " | ".join(cells) + " |")
    by_id = {r["metric"]: r for r in [*rows, *data["auxiliary"]]}
    lines += [
        "",
        "## Required readings",
        "",
        "A combination must pass its own test and every reading in its formula must pass. "
        "Bold readings failed or lacked a comparable retest. We count each exclusion only once, "
        "starting with the combination’s own test.",
        "",
        "| Combination | Required readings | Decision |",
        "|---|---|---|",
    ]
    for r in rows:
        if "inputs" in r:
            fields = [
                f"**{by_id[k]['name']}**" if k in r["blocked_by"] else by_id[k]["name"]
                for k in r["inputs"]
            ]
            lines.append(f"| {r['name']} | {', '.join(fields)} | {LABELS[r['decision']]} |")
    lines += [
        "",
        "## Additional input tests",
        "",
        "These readings enter only as ingredients. We evaluated each once and corrected for "
        "multiple comparisons separately within this group. The other inputs appear above.",
        "",
        "| Reading | Pairs | Unit | Error using median | Error using first reading | Reduction | p | Adjusted p | Result |",
        "|---|---:|---|---:|---:|---:|---:|---:|---|",
    ]
    for r in ordered(data["auxiliary"]):
        fit = r.get("pooled", {})
        status = r.get("gap") or ("Pass" if r["decision"] == "retain" else LABELS[r["decision"]])
        cells = [
            r["name"],
            str(fit.get("n", "—")),
            r["unit"],
            number(fit.get("population_mae")),
            number(fit.get("personal_mae")),
            percent(fit.get("reduction"), 2),
            prob(fit.get("p")),
            prob(r["q"]),
            status,
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def findings(data):
    rows = data["rows"]
    by_id = {r["metric"]: r for r in [*rows, *data["auxiliary"]]}
    n = counts(rows)
    extra = len(data["auxiliary"])
    combined = [r for r in rows if "inputs" in r]
    blocked = [r for r in rows if r["decision"] == "inputs"]

    def value(k, key="reduction", period="pooled"):
        return by_id[k][period][key]

    def gain(k, digits=1, period="pooled"):
        return percent(value(k, period=period), digits)

    def adjusted(k):
        return prob(by_id[k]["q"])

    def study(k, cohort):
        return by_id[k]["studies"][cohort]

    def examples(ids):
        return "\n".join(
            f"| {by_id[k]['name']} | {gain(k, 2)} | {prob(value(k, 'p'))} | {adjusted(k)} |"
            for k in ids
        )

    def hands(k):
        return (
            f"| {by_id[k]['name']} | {percent(study(k, 'survivors')['reduction'])} | "
            f"{percent(study(k, 'young')['reduction'])} | {gain(k)} | {adjusted(k)} |"
        )

    split = data["split"]
    selected = step14.selected(data)
    survey = selected - set(step14.HANDS)
    early, late, other = (step14.selected(data, w) for w in step14.CHECKS)
    misses = [r["metric"] for r in ordered(rows) if r["decision"] == "insufficient"]
    worse = [r["metric"] for r in ordered(rows) if r["decision"] == "below"]
    if (
        misses != [115, 7235]
        or worse != [111, 114]
        or [k for k in misses if value(k, "p") <= data["fdr"]] != [115]
    ):
        raise ValueError("Revisit the reasons for the repeatability exclusions")
    if (selected - early, survey - late, early - selected, late - selected, other) != (
        {118, 127, 129},
        {113, 127, 129, 165},
        set(),
        set(),
        selected,
    ) or not all(by_id[129][key]["q"] <= data["fdr"] for key in ("early", "late")):
        raise ValueError("Update the interpretation of the sensitivity checks")
    input_check = (
        f"Of the {n['supported']} biomarkers that passed their own test, {len(blocked)} failed the input check."
        if blocked
        else f"All {n['supported']} biomarkers that passed their own test also passed the input check."
    )
    protocol = []
    if 165 in by_id:
        rt = by_id[165]
        protocol.append(
            f"For simple visual reaction time, {rt['pooled']['n']:,} of {rt['reference_n']:,} "
            "people had a matching second test. At the "
            "[first](https://wwwn.cdc.gov/nchs/data/nhanes3/1a/exam-acc.pdf#page=804) and "
            "[second](https://wwwn.cdc.gov/nchs/data/nhanes3/3a/EXAMSE-acc.pdf#page=806) "
            "visits, we discarded the first ten trials and kept responses strictly between 50 and 750 ms. "
            "We required at least 20 valid trials out of the remaining 40. We checked each reported "
            f"average against the trial times. The previous test reduced error by {gain(165)}."
        )
    if 1235 in by_id:
        protocol.append(
            "We kept two triglyceride tests separate. For the routine chemistry panel, "
            f"{by_id[1235]['pooled']['n']:,} people had the same assay at both visits "
            "(TRP and TRR), regardless of fasting. For fasting triglycerides and the derived "
            "VLDL estimate we required a verified fast and the reference assay (TGP and TGR). "
            "The [laboratory manual](https://wwwn.cdc.gov/nchs/data/nhanes3/3a/LABSE-acc.pdf#page=80) "
            "generally recommends the reference assay. Substituting it at the second visit "
            "would change the test we are evaluating."
        )
    if 93 in by_id and 1230 in by_id:
        protocol.append(
            "The Friedewald and Sampson equations use the same total cholesterol, HDL and fasting "
            "triglyceride measurements. We calculated each estimate separately at both exams. "
            "Fasting triglycerides had to be below 400 mg/dL for Friedewald and below 800 mg/dL "
            "for Sampson. Both equations required positive LDL estimates."
        )
    if 6705 in by_id:
        protocol.append(
            "Timed creatinine clearance needs a complete timed collection, its volume and duration, "
            "and a corresponding blood measurement. The repeat visit supplied only spot urine. "
            "Those pairs can test spot urine creatinine but cannot establish repeatability for timed clearance."
        )
    if 911 in by_id:
        protocol.append(
            "The [chair test instructions](https://wwwn.cdc.gov/nchs/data/nhanes3/manuals/physical.pdf#page=20) "
            "asked people to stand up five times at their usual pace. This cannot tell us how "
            "repeatable their fastest time would be."
        )
    extra_protocols = "".join(p + "\n\n" for p in protocol)
    return f"""# {step14.TITLE}

**Step 14 · Short-term repeatability**

[All {n["total"]} decisions](decisions-14.md) · [Retained biomarkers](decisions-14.md#retained-{n["retain"]}) · [Reproduce Step 14](README.md#reproduce-step-14)

Does a reading tell us something about the person that we can observe again? For everyone who returned we made two predictions of the same second reading. One used the population median. The other used that person’s first reading.

**{n["retain"]} of {n["total"]} biomarkers qualify.** We required evidence that knowing the first result reduces the average absolute error. Even a small improvement can show that a measurement carries reproducible information about an individual.

| Requirement | Biomarkers remaining |
|---|---:|
| [13 · Medical direction](../../research/retained-13.md) | {n["total"]} |
| Comparable repeat readings | {n["tested"]} |
| Smaller mean absolute error using the first reading | {n["above"]} |
| One-sided p ≤ 0.05 for an improvement | {n["nominal"]} |
| Adjusted p ≤ 0.05 for the biomarker itself | {n["supported"]} |
| [14 · All required readings also pass](decisions-14.md#required-readings) | **{n["retain"]}** |

### A worked example

Of the {by_id[106]["reference_n"]:,} people who had their **red cell distribution width (RDW)** measured, {value(106, "n"):,} had it measured again. We used all {by_id[106]["reference_n"]:,} first readings to find the median ({by_id[106]["median"]:.2f}%). We checked both predictions against the same {value(106, "n"):,} second readings.

Predicting the median for everyone gave an average absolute error of {value(106, "population_mae"):.3f} percentage points. Predicting each person’s own first result reduced this to {value(106, "personal_mae"):.3f} points. The reduction was **{gain(106)}**, with adjusted p = {adjusted(106)}.

The average improvement was {value(106, "population_mae"):.3f} − {value(106, "personal_mae"):.3f} = **{value(106, "population_mae") - value(106, "personal_mae"):.3f}** percentage points. For each person, we subtracted the error of their own prediction from the error of the median. We tested whether the average of these differences was above zero.

This comparison works even when results occupy a narrow range. A change of measurement units rescales both errors together. The mix of people still matters. Persistent differences between age groups or sexes can make the population median a weaker predictor.

### Combined biomarkers

A formula can give repeatable results even when one of its inputs varies considerably. We require both the formula and every measurement it uses to beat the median. For example, a person’s previous Fatty Liver Index reduced error by {gain(7077)}. All five inputs passed too, including fasting triglycerides at {gain(97)}.

We checked [**{len(combined)} combinations**](decisions-14.md#required-readings). {input_check} We checked [**{extra} additional readings**](decisions-14.md#additional-input-tests) only as inputs.

### Grip strength

At each visit we took the best effort across both hands for grip strength. For combined handgrip strength we added each hand’s maximum, following the [NHANES protocol](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm). Each person contributes one pair per biomarker.

| Reduction in error | {study(53, "survivors")["n"]} people, 3–7 days | {study(53, "young")["n"]} people, 10–14 days | All {value(53, "n")} people | Adjusted p |
|---|---:|---:|---:|---:|
{hands(53)}
{hands(step14.OTHER_HAND)}
{hands(7074)}

The [Santos workbook](https://doi.org/10.7717/peerj.17576/supp-3) covers women who had breast cancer. We verified all {4 * study(53, "survivors")["n"]} hand maxima against the three stored readings per hand and visit. The [article](https://peerj.com/articles/17576/) also mentions selecting the best three of five efforts. That leaves some uncertainty about how many attempts participants made. The [Kozinc workbook](https://zenodo.org/records/15846498) covers healthy young adults who made three efforts per hand and visit. The datasets are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The stronger and weaker hand maxima each passed, as did their sum. The combined evidence covers at most two weeks. The [search for later measurements](keep.md#grip-strength-remains-open) found different protocols, including a dominant-hand test that cannot supply the maximum across both hands.

## Breakdown of exclusions

**{n["insufficient"]} improvements were inconclusive.** Total serum calcium met the statistical criterion on its own but fell short after correction for testing multiple biomarkers. Adjusting calcium for albumin yielded a smaller improvement. That combination also depended on the unqualified calcium reading.

**{n["below"]} readings made predictions worse.** The median beat the previous reading for serum sodium and total CO₂. Negative reductions show how much the error increased.

| Biomarker | Error reduction | p | Adjusted p |
|---|---:|---:|---:|
{examples(misses + worse)}

**{n["untested"]} biomarkers could not be tested.** These include the ECG measurements, two-hour glucose, first-morning urine albumin and calf circumference. The [calf data](keep.md#calf-circumference) come from a different anatomical site or supply only summary correlations. We cannot reconstruct the two errors for each participant. The [full list](decisions-14.md#untested-{n["untested"]}) explains each gap. Missing evidence cannot qualify a biomarker.

## How the test works

Use the union of the verified [Step 13 candidates](../../research/retained-13.md). Test each name once across all eligible participants. Preserve the original measurement definitions, including sex where a formula requires it. There is no adjustment for age or sex, no percentile ranking and no mortality or clock input. Relative fat mass and waist-to-height ratio are distinct on their original scales. They reduce error by {gain(6636)} and {gain(31)}, respectively.

For [NHANES III](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx), start with {data["development_n"]:,} development participants. For each biomarker use the median $M$ of all eligible first readings, including people who never returned. The paired comparison uses only people with both readings under the [matching protocol](pairs.py). Give each pair equal weight. For grip, calculate $M$ and the interquartile range separately for each study and biomarker from the first visit. Subtract that median and divide both visits by that same range before pooling people. This expresses the two errors in comparable units.

{extra_protocols}For each pair let $B_i=|X_{{2i}}-M|$ be the error from using the median and $A_i=|X_{{2i}}-X_{{1i}}|$ the error from using the first reading. Report the reduction in mean absolute error

$$
1-\\frac{{\\operatorname{{mean}}(A)}}{{\\operatorname{{mean}}(B)}}.
$$

Average each error across people before taking the ratio. Large errors contribute more to the means. A person whose second reading equals the median contributes a zero to the baseline mean and stays in the analysis.

Compute $D_i=B_i-A_i$. Under the null hypothesis, the first reading is no better than the population median on average ($\\mathbb{{E}}[D]\\leq 0$). The one-sided paired t-test asks whether $\\mathbb{{E}}[D]>0$. With $n$ pairs the statistic is $\\bar D\\sqrt{{n}}/s_D$ with $n-1$ degrees of freedom. Treat the estimated population medians and grip scales as fixed. The test assumes independent participants. Asymmetry and influential readings can matter, especially in small samples.

Apply Benjamini–Hochberg at 5% across the {n["total"]} candidates. Reuse each input’s result wherever it appears. Test the {extra} additional inputs together as a separate family using the same correction, so checking them leaves the candidate tests unchanged. In each family enter 1 for a missing test for correction alone. Report missing results separately with blank probabilities.

Require a positive reduction and an adjusted p-value at most 0.05 for the biomarker and each base reading. An untested input cannot qualify. Use all eligible pairs for each reading, including people without the other inputs. Repeat the same rule within each timing and reference check.

## Does the interval matter?

The decision pools every eligible short-term pair. The {data["returners"]} returning NHANES participants came back after {data["first_day"]}–{data["last_day"]} days. As a separate check we split participants at their median return time of {split} days. We used the same population medians and repeated the correction in each period.

| Retest period | NHANES participants | NHANES biomarkers passing | Grip measures passing |
|---|---:|---:|---:|
| All dates | {data["returners"]} | {len(survey)} | {len(selected & set(step14.HANDS))} |
| Days 1–{split} | {data["early_n"]} | {len(early - set(step14.HANDS))} | {len(early & set(step14.HANDS))} |
| Days {split + 1}–{data["last_day"]} | {data["returners"] - data["early_n"]} | {len(late)} | No comparable pairs |

**{len(survey & early & late)} of the {len(survey)} retained NHANES biomarkers qualified in both periods.** Serum iron qualified only when we pooled the two periods. Transferrin saturation passed its own test in each period but requires serum iron. The urine albumin-to-creatinine ratio missed in the earlier period. Serum chloride and reaction time missed in the later one. For reaction time we had {by_id[165]["early"]["n"]} pairs in the first period and {by_id[165]["late"]["n"]} in the second. Different people returned at different times, so these comparisons cannot isolate the effect of waiting longer.

We also recomputed each NHANES median using only people outside that biomarker’s paired sample. The grip studies stayed fixed. The same {n["retain"]} biomarkers qualified.

This step measures the predictive value of a reading under ordinary retest conditions. A predictable measurement can still be easy to manipulate. Repeat readings alone cannot establish that changing a biomarker improves health or survival.
"""


def overview(data):
    c = counts(data["rows"])
    heading = "## Reproduce Step 14"
    _, marker, instructions = (HERE / "README.md").read_text(encoding="utf8").partition(heading)
    if not marker:
        raise ValueError("Missing Step 14 reproduction instructions")
    return f"""# How well does your first reading predict your next one?

**[Step 14 · {step14.TITLE}](step-14.md)**

We test whether a measurement carries reproducible information about the individual. For each person we predict the same follow-up result twice, once with their first reading and once with the population median. We pool both sexes and test whether the first reading reduces mean absolute error, correcting for multiple tests.

**{c["retain"]} of {c["total"]} qualify.** Every [required reading](decisions-14.md#required-readings) must also pass. For {c["insufficient"]} biomarkers the improvement was uncertain, for {c["below"]} the median did better and for {c["untested"]} we lacked comparable pairs.

[All {c["total"]} decisions](decisions-14.md) · [Retained IDs](retained-14.json) · [Grip strength](step-14.md#grip-strength) · [Breakdown of exclusions](step-14.md#breakdown-of-exclusions) · [Timing check](step-14.md#does-the-interval-matter)

We applied these results to the [Step 13 lists](../../research/decisions.md). Only biomarkers that passed this test along with every input were eligible for [panel selection](../../docs/model.md).

{heading}{instructions}"""


def tables(data):
    return {
        "README.md": overview(data),
        "step-14.md": findings(data),
        "decisions-14.md": decisions(data),
        "retained-14.json": json.dumps(retained(data), indent=2) + "\n",
    }


def write_tables(data):
    for file, text in tables(data).items():
        (HERE / file).write_text(text, encoding="utf8", newline="\n")


def portable(text):
    repo = "https://github.com/nopara73/LongevityWorldClock/blob/master/"
    text = text.replace("](../../", "](" + repo)
    for page in ("pairs.py", "README.md", "keep.md"):
        text = text.replace("](" + page, "](" + repo + "studies/variation/" + page)
    return text


def render(data, folder):
    rows = step14.validate(data)
    folder.mkdir(parents=True, exist_ok=True)
    write_csv(folder / "step-14.csv", map(record, rows))
    write_csv(folder / "step-14-inputs.csv", map(record, data["auxiliary"]))
    write_csv(folder / "step-14-grip.csv", studies(data))
    files = tables(data)
    (folder / "retained-14.json").write_text(files["retained-14.json"], encoding="utf8")
    template = (HERE / "prediction.html").read_text(encoding="utf8")
    payload = dict(data, grip=list(studies(data)))
    for key in ("rows", "auxiliary"):
        payload[key] = [dict(r, reason=reason(r)) for r in data[key]]
    html = template.replace("@@TITLE@@", step14.TITLE).replace(
        "@@DATA@@",
        json.dumps(payload, ensure_ascii=False, allow_nan=False, separators=(",", ":")).replace(
            "<", "\\u003c"
        ),
    )
    (folder / "step-14.html").write_text(html, encoding="utf8")
    with ZipFile(folder / "step-14.zip", "w", ZIP_DEFLATED) as z:
        for page in (
            "step-14.html",
            "step-14.csv",
            "step-14-inputs.csv",
            "step-14-grip.csv",
            "retained-14.json",
        ):
            z.write(folder / page, page)
        for page in ("step-14.md", "decisions-14.md"):
            z.writestr(page, portable(files[page]))
