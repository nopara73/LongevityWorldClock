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
    "insufficient": "Above 50% with insufficient support",
    "below": "At or below 50%",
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
        return "Using the first reading more than halved the error with support after correction."
    if r["decision"] == "below":
        if r["pooled"]["reduction"] < 0:
            return "The first reading gave a larger average error than the population median."
        return "The estimated reduction did not exceed half."
    if r["pooled"]["p"] <= step14.FDR:
        return "The test passed before correction and missed after correction."
    return "The estimated reduction exceeded half. The paired test lacked statistical support."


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
    url = f"https://nopara73.github.io/LongevityWorldClock/screening/{data['screening']}/#test/"
    lines = [
        f"# Step 14 · {len(retained(data)['retained'])} biomarkers retained",
        "",
        "[Method and findings](step-14.md) · [Step 13 candidates](../../research/retained-13.md) · [Retained IDs](retained-14.json)",
        "",
        "Each row links to the preceding evidence. The two error columns give mean absolute errors on the same repeat visits. For grip we express the errors in units of each study’s first-visit interquartile range. Adjusted p refers to the biomarker’s own test, corrected across the candidate list. See the [required readings](#required-readings) for each combination. Decisions use unrounded results.",
    ]
    for key, label in LABELS.items():
        group = ordered([r for r in rows if r["decision"] == key])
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
        "These readings enter only as ingredients. We tested each once and corrected for "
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
    if (survey - (early & late), early - selected, late - selected, other) != (
        {132},
        {131},
        {107},
        selected,
    ):
        raise ValueError("Update the interpretation of the sensitivity checks")
    misses = [r["metric"] for r in ordered(rows) if r["decision"] == "insufficient"]
    if [k for k in misses if value(k, "p") <= data["fdr"]] != [107]:
        raise ValueError("Revisit the effect of multiple comparisons")
    return f"""# {step14.TITLE}

**Step 14 · Short-term repeatability**

[All {n["total"]} decisions](decisions-14.md) · [Retained biomarkers](decisions-14.md#retained-{n["retain"]}) · [Reproduce Step 14](README.md#reproduce-step-14)

If we know your first result, how much closer can we get to your next one? We make two predictions for each person who returned. One is their own first reading. The other is the median first reading in the population.

**{n["retain"]} of {n["total"]} biomarkers qualify.** We require the first reading to eliminate more prediction error than it leaves behind. That means a reduction greater than 50%, with statistical support after correction for multiple comparisons.

| Requirement | Biomarkers remaining |
|---|---:|
| [13 · Medical direction](../../research/retained-13.md) | {n["total"]} |
| Comparable repeat readings | {n["tested"]} |
| Estimated error reduction above 50% | {n["above"]} |
| One-sided p ≤ 0.05 for a reduction above 50% | {n["nominal"]} |
| Adjusted p ≤ 0.05 for the biomarker itself | {n["supported"]} |
| [14 · All required readings also pass](decisions-14.md#required-readings) | **{n["retain"]}** |

### A worked example

Of the {by_id[106]["reference_n"]:,} people who had their **red cell distribution width (RDW)** measured, {value(106, "n"):,} had it measured again. We used all {by_id[106]["reference_n"]:,} first readings to find the median ({by_id[106]["median"]:.2f}%). We checked both predictions against the same {value(106, "n"):,} second readings.

Predicting the median for everyone gave an average absolute error of {value(106, "population_mae"):.3f} percentage points. Predicting each person’s own first result reduced this to {value(106, "personal_mae"):.3f} points. The reduction was **{gain(106)}**, with adjusted p = {adjusted(106)}.

The first reading removed {value(106, "population_mae"):.3f} − {value(106, "personal_mae"):.3f} = **{value(106, "population_mae") - value(106, "personal_mae"):.3f}** percentage points of error. That exceeds the **{value(106, "personal_mae"):.3f}** points left over.

This comparison works even when results occupy a narrow range. A change of measurement units rescales both errors together. The mix of people still matters. Persistent differences between age groups or sexes can make the population median a weaker predictor.

### Combined biomarkers

A formula can give repeatable results even when one of its inputs varies considerably. Knowing the previous Fatty Liver Index cut prediction error by {gain(7077)}. Knowing the previous fasting triglyceride level cut its error by only {gain(97)}. We excluded the index because it requires that reading.

We checked all [**{len(combined)} combinations**](decisions-14.md#required-readings) against the readings in their formulas. Of the {n["supported"]} biomarkers that passed their own test, [**{len(blocked)} lost at least one required reading**](decisions-14.md#excluded-by-an-input-{len(blocked)}). We tested [**{extra} additional readings**](decisions-14.md#additional-input-tests) only as inputs.

### Grip strength

At each visit we took the best effort across both hands for grip strength. For combined handgrip strength we added each hand’s maximum, following the [NHANES protocol](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm). Each person contributes one pair per biomarker.

| Reduction in error | {study(53, "survivors")["n"]} people, 3–7 days | {study(53, "young")["n"]} people, 10–14 days | All {value(53, "n")} people | Adjusted p |
|---|---:|---:|---:|---:|
{hands(53)}
{hands(step14.OTHER_HAND)}
{hands(7074)}

The [Santos workbook](https://doi.org/10.7717/peerj.17576/supp-3) covers women who had breast cancer. We verified all {4 * study(53, "survivors")["n"]} hand maxima against the three stored readings per hand and visit. The [article](https://peerj.com/articles/17576/) also mentions selecting the best three of five efforts. That leaves some uncertainty about how many attempts participants made. The [Kozinc workbook](https://zenodo.org/records/15846498) covers healthy young adults who made three efforts per hand and visit. The datasets are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The stronger and weaker hand maxima each passed, as did their sum. In the Santos study alone the reductions for the best hand and the sum exceeded half, but neither one-sided test cleared 0.05 (p = {study(53, "survivors")["p"]:.3f} and {study(7074, "survivors")["p"]:.3f}). The combined evidence covers at most two weeks. The [search for later measurements](keep.md#grip-strength-remains-open) found different protocols, including a dominant-hand test that cannot supply the maximum across both hands.

## Breakdown of exclusions

**{n["insufficient"]} estimates exceeded half without enough evidence to qualify.** Platelet count was the only loss at the correction stage. Fasting glucose had a larger estimated reduction and greater uncertainty. HDL cholesterol barely crossed the numerical boundary.

| Biomarker | Error reduction | p | Adjusted p |
|---|---:|---:|---:|
{examples(misses)}

**{n["below"]} estimates were at or below half.** Several families lost familiar measurements.

- **Glucose metabolism.** Hemoglobin A1c qualified at {gain(87)}. Fasting insulin reached {gain(951)}, HOMA-IR {gain(6603)} and C-peptide {gain(847)}.
- **Blood pressure and pulse.** The systolic and diastolic means reached {gain(7)} and {gain(8)}. Resting heart rate reached {gain(9)}.
- **Kidney and liver measures.** Creatinine qualified at {gain(109)}. The urine albumin-to-creatinine ratio came close at {gain(118, 2)}. Albumin, total bilirubin and blood urea nitrogen reached {gain(123)}, {gain(122)} and {gain(110)}.
- **Blood cells and inflammation.** The absolute lymphocyte count reached {gain(972)}, white blood cell count {gain(108)} and C-reactive protein {gain(1125)}.
- **Nutrition and iron.** Vitamin D reached {gain(130)}, vitamin B12 {gain(131)} and homocysteine {gain(960)}. Ferritin qualified at {gain(126)}, while serum iron reached {gain(127)} and transferrin saturation {gain(129)}.
- **Electrolytes.** For sodium ({gain(111)}) and bicarbonate ({gain(114)}), using the person’s first result increased average prediction error.

**{n["untested"]} biomarkers could not be tested.** These include the ECG measurements, two-hour glucose, first-morning urine albumin and calf circumference. The [calf data](keep.md#calf-circumference) come from a different anatomical site or supply only summary correlations. We cannot reconstruct the two errors for each participant. The [full list](decisions-14.md#untested-{n["untested"]}) explains each gap. Missing evidence cannot qualify a biomarker.

## How the test works

Use the union of the verified [Step 13 candidates](../../research/retained-13.md). Test each name once across all eligible participants. Preserve the original measurement definitions, including sex where a formula requires it. There is no adjustment for age or sex, no percentile ranking and no mortality or clock input. Relative fat mass and waist-to-height ratio are distinct on their original scales. They reduce error by {gain(6636)} and {gain(31)}, respectively.

For [NHANES III](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx), start with {data["development_n"]:,} development participants. For each biomarker use the median $M$ of all eligible first readings, including people who never returned. The paired comparison uses only people with both readings under the [matching protocol](pairs.py). Give each pair equal weight. For grip, calculate $M$ and the interquartile range separately for each study and biomarker from the first visit. Subtract that median and divide both visits by that same range before pooling people. This expresses the two errors in comparable units.

For each pair let $B_i=|X_{{2i}}-M|$ be the error from using the median and $A_i=|X_{{2i}}-X_{{1i}}|$ the error from using the first reading. Report the reduction in mean absolute error

$$
1-\\frac{{\\operatorname{{mean}}(A)}}{{\\operatorname{{mean}}(B)}}.
$$

Average each error across people before taking the ratio. Large errors contribute more to the means. A person whose second reading equals the median contributes a zero to the baseline mean and stays in the analysis.

Compute $D_i=0.5 B_i-A_i$. Use a one-sided paired t-test of whether the mean of $D$ exceeds zero. With $n$ pairs the statistic is $\\bar D\\sqrt{{n}}/s_D$ with $n-1$ degrees of freedom. Treat the estimated population medians and grip scales as fixed. The test assumes independent participants. Asymmetry and influential readings can matter, especially in small samples.

Apply Benjamini–Hochberg at 5% across the {n["total"]} candidates. Reuse each input’s result wherever it appears. Test the {extra} additional inputs together as a separate family using the same correction, so checking them leaves the candidate tests unchanged. In each family enter 1 for a missing test for correction alone. Report missing results separately with blank probabilities.

Require a reduction strictly above 50% and an adjusted p-value at most 0.05 for the biomarker and each base reading. An untested input cannot qualify. Use all eligible pairs for each reading, including people without the other inputs. Repeat the same rule within each timing and reference check.

## Does the interval matter?

The decision pools every eligible short-term pair. The {data["returners"]} returning NHANES participants came back after {data["first_day"]}–{data["last_day"]} days. These data cannot tell us how well a first reading predicts a result 55 days later. As a separate check we split participants at their median return time of {split} days. We used the same population medians and repeated the correction in each period.

| Retest period | NHANES participants | NHANES biomarkers passing | Grip measures passing |
|---|---:|---:|---:|
| All dates | {data["returners"]} | {len(survey)} | {len(selected & set(step14.HANDS))} |
| Days 1–{split} | {data["early_n"]} | {len(early - set(step14.HANDS))} | {len(early & set(step14.HANDS))} |
| Days {split + 1}–{data["last_day"]} | {data["returners"] - data["early_n"]} | {len(late)} | No comparable pairs |

**{len(survey & early & late)} of the {len(survey)} retained NHANES biomarkers qualified in both periods.** Folate went from {gain(132, 1, "early")} to {gain(132, 1, "late")} and lacked support in the later period (adjusted p = {value(132, "q", "late"):.3f}). Vitamin B12 passed only in the earlier check and platelet count only in the later one. Neither passed the pooled test. Different people returned at different times, so these comparisons cannot isolate the effect of waiting longer.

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

We compare each person’s first reading and the population median as predictions for the same repeat visit. We pool the sexes and make one decision per biomarker. **{c["retain"]} of {c["total"]} qualify.** We excluded {c["inputs"]} combinations that passed their own test because at least one [required reading](decisions-14.md#required-readings) did not pass. Another {c["insufficient"]} beat the target without enough statistical support. For {c["below"]}, the first result cut the error by half or less. For {c["untested"]}, we lacked usable pairs.

[All {c["total"]} decisions](decisions-14.md) · [Retained IDs](retained-14.json) · [Grip strength](step-14.md#grip-strength) · [Breakdown of exclusions](step-14.md#breakdown-of-exclusions) · [Timing check](step-14.md#does-the-interval-matter)

The [main study](../../README.md#what-makes-a-longevity-biomarker) reports this test separately. The [published equations](../../docs/model.md) use the sex-specific candidates from [Step 13](../../research/retained-13.md).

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
