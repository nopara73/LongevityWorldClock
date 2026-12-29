"""Generate the code-free selection report from the same decisions as the charts."""

from collections import Counter

from .corpus import BHF, HERE, profiles, rows
from .reviewer import read

SITE = "https://nopara73.github.io/LongevityWorldClock/curves/"


def table(header, records):
    return [
        "| " + " | ".join(header) + " |",
        "|" + "---|" * len(header),
        *["| " + " | ".join(str(v) for v in row) + " |" for row in records],
        "",
    ]


def report(data):
    res = read("results.json")
    early = read("entry.json")
    idx = {r["k"]: r for r in data["items"]}

    def link(k):
        return f"[{idx[k]['name']}]({SITE}#m{k})"

    def retained(i):
        return set(tuple(t) for t in res["steps"][str(i)]["pairs"])

    pre = retained(13)
    keep = retained(14)
    bykey = {x["metric"]: x for x in res["tests"]["rows"] + res["tests"]["auxiliary"]}
    names = ["Men", "Women", "Either sex"]
    gs = res["agreement"]
    t = res["steps"]
    counts = early["counts"]
    curves = [s for r in idx.values() for s in r["sexes"] if s.get("x")]
    decisions = Counter(x["decision"] for x in res["tests"]["rows"])
    lines = [
        "# Biomarker curves before clock fitting",
        "",
        f"**[Explore all {t['14']['count'][2]} finalists →]({SITE})** · [All decisions](decisions.md) · [Methods](methods.md) · [Source ranges](sources.md)",
        "",
        f"The proposed pool contains {t['14']['count'][0]} biomarkers for men and {t['14']['count'][1]} for women. The [published clocks](../../README.md) still use {res['edition']}. This analysis ends at Step 14.",
        "",
        f"On the [grip curves]({SITE}#m53), a stronger effort stops changing the score at about {idx[53]['sexes'][0]['best'][0]:.1f} kgf for men and {idx[53]['sexes'][1]['best'][0]:.1f} kgf for women. The plateau continues beyond the strongest measured grip. The same principle applies to every capacity test, including timed tasks where faster is better.",
        "",
        f"On the [LDL curves]({SITE}#m93), the score improves as LDL rises through part of the range where the recommendations call for a reduction. All three LDL calculations fail for both sexes. The [cholesterol ratio]({SITE}#m1226) also fails in both sexes.",
        "",
        "## What changed",
        "",
        f"Each arrow runs from {res['edition']} to this review. Either sex counts a biomarker once when it passes in one or both groups.",
        "",
    ]
    lines += table(
        ["Step", *names],
        [
            [
                title,
                *[
                    f"{a} → {b}"
                    for a, b in zip(res["changes"][str(k)]["was"], t[str(k)]["count"], strict=True)
                ],
            ]
            for k, title in ((13, "13 · Recommendations"), (14, "14 · Repeatability"))
        ],
    )
    lines += [
        "Women's ferritin entered the pool. Three examples show why the size of a conflict matters when interpreting these results.",
        "",
        f"- [Fasting glucose]({SITE}#m85) in women reaches its lowest score at {idx[85]['sexes'][1]['best'][0]:.2f} mmol/L. The proposed range ends at 4.88 mmol/L. Men's fasting glucose fell out at Step 12.",
        f"- [CRP]({SITE}#m1125) in men reaches its lowest score near {idx[1125]['sexes'][0]['best'][0]:.2f} mg/L. The source proposes below 0.6 mg/L. Women's CRP stays.",
        f"- [HbA1c]({SITE}#m87) in men reaches its lowest score at {idx[87]['sexes'][0]['best'][0]:.2f}%. The source's upper boundary is 5.3%. Women's HbA1c stays.",
        "",
        "The rule counts any opposing interval. Small disagreements can therefore eliminate a biomarker. A narrow gap here does not show that a change of that size matters medically.",
        "",
        "## Sources",
        "",
        f"We kept the [registered sources and access limits](../sources.md), expanded source 78 to [all {len(profiles())} individual profiles](sources.md) and added the [British Heart Foundation’s cholesterol guide]({BHF}) as source 101. Source 13 remains retired, giving {len(set(range(1, 102)) - {13})} active sources. We chose these additions after inspecting curves. Longevity Tools gives its own proposed ranges. They carry the same veto as a clinical guideline in this experiment.",
        "",
        f"All {len(early['assessments'])} existing Step 9 decisions stand. We added [every distinct calculation](sources.md#new-measurements) to the inventory and screened it from the beginning. None passed Step 10. The same {counts[-1]} measurements reached the data search.",
        "",
        "## From data to the pool",
        "",
    ]
    lines += table(
        ["Step", *names],
        [
            [desc, *t[str(k)]["count"]]
            for k, desc in (
                (11, "11 · Linked data"),
                (12, "12 · Mortality association"),
                (13, "13 · No opposing recommendation"),
                (14, "14 · Repeatable, including inputs"),
            )
        ],
    )
    lines += [
        f"Of {len(retained(11))} sex-specific entries, {len(curves)} have fitted scores. The [decision table](decisions.md) distinguishes missing follow-up or an unstable fit from a failed association test. Dashed sections extend beyond observed readings. Neither extrapolations nor score minima set treatment targets.",
        "",
        "### Painful losses",
        "",
        f"Across {len(pre)} sex-specific passes of Step 13, {gs['all']['aligned']} have a recommendation in agreement and {gs['all']['silent']} have no applicable direction. The [full list](decisions.md) links each loss to its curve, reason and source. A measurement can still supply a repeatable ingredient to a distinct calculation. For example, fasting glucose contributes to HOMA-IR even though its own curve is out.",
        "",
        f"At Step 14, {decisions['untested']} lacked comparable repeats, including [heart rate variability]({SITE}#m13), [magnesium]({SITE}#m133) and the [timed chair test]({SITE}#m911). A previous [sodium]({SITE}#m111) or [bicarbonate]({SITE}#m114) reading predicted the next one worse than the population median. [Total calcium]({SITE}#m115) improved prediction by {bykey[115]['pooled']['reduction']:.1%}, but fell short after correction (q = {bykey[115]['q']:.3f}). [Albumin-adjusted calcium]({SITE}#m7235) failed both its own test and the calcium input check.",
        "",
        "## Independent repeat",
        "",
        "Two fresh readings used identical questions, settings and passages. The first determined selection. The repeat measures consistency.",
        "",
    ]
    lines += table(
        ["Group", "Matching verdict", "Matching pass or exclude"],
        [
            [
                label,
                *[
                    f"{z[k]}/{z['examined']} ({z[k] / z['examined']:.1%})"
                    for k in ("exact", "same_selection")
                ],
            ]
            for label, z in zip(
                ["Men", "Women", "Both"], [gs["men"], gs["women"], gs["all"]], strict=True
            )
        ],
    )
    lines += [
        f"The two disagreements were [Body Adiposity Index]({SITE}#m7088) in men and women. The first reading applied body-fat percentage targets to the estimate and excluded it. The second questioned whether the proxy was accurate enough to apply those limits. No readings were missing.",
        "",
    ]
    details = [
        "# Decisions by biomarker",
        "",
        "Each link opens the fitted curves and both decisions. A dash means this sex did not enter the association test. Step 13 passes on either agreement or silence. Step 14 checks both the measurement and any ingredients.",
        "",
    ]

    def stage(a):
        if a["stage"] == 11:
            return "—"
        if "gap" in a and a["gap"].startswith("The fit"):
            return "14 · No stable fit or retest" if a["stage"] == 14 else "12 · No stable fit"
        if a["stage"] == 12:
            return (
                "12 · Unavailable"
                if a["reason"].startswith("Insufficient")
                else "12 · Insufficient evidence"
            )
        if a["stage"] == 13:
            return f"13 · Conflict with #{a['doc']}"
        if a["stage"] == 14:
            return (
                "14 · "
                + dict(
                    untested="No retest",
                    below="No improvement",
                    insufficient="Inconclusive",
                    inputs="Input failed",
                )[a["decision"]]
            )
        return "Kept · " + ("agreement" if a["review"] == "aligned" else "silence")

    keys = sorted(idx, key=lambda k: idx[k]["name"].casefold())
    for ok, title in ((True, "Finalists"), (False, "Excluded in both groups")):
        details += ["## " + title, ""]
        details += table(
            ["Biomarker", "Men", "Women"],
            [
                [link(k), *map(stage, idx[k]["sexes"])]
                for k in keys
                if any((k, s) in keep for s in (1, 2)) == ok
            ],
        )
    details += [
        "## Step 14 input checks",
        "",
        "The two families receive separate multiplicity corrections. A missing pair cannot qualify. Percentages show the reduction in mean absolute prediction error.",
        "",
    ]
    for f in ("rows", "auxiliary"):
        details += table(
            [
                "Candidate" if f == "rows" else "Ingredient only",
                "Pairs",
                "Improvement",
                "Adjusted p",
                "Failed inputs",
            ],
            [
                [
                    x["name"],
                    (x.get("pooled") or {}).get("n", "—"),
                    f"{x['pooled']['reduction']:.1%}" if x.get("pooled") else "—",
                    f"{x['q']:.4g}" if x.get("q") is not None else "—",
                    ", ".join(bykey[i]["name"] for i in x.get("blocked_by", [])) or "—",
                ]
                for x in res["tests"][f]
            ],
        )
    details += ["## Changes since " + res["edition"], ""]
    for j, change in res["changes"].items():
        details += ["### Step " + j, ""]
        for field in ("lost", "added"):
            for i, s in enumerate(names[:2], 1):
                details += [
                    f"**{s} · {field}** "
                    + (", ".join(link(k) for k, sex in change[field] if sex == i) or "None"),
                    "",
                ]
    source = [
        "# Recommendation sources",
        "",
        f"[Original register](../sources.md) · [British Heart Foundation, source 101]({BHF}) · [Archive record](archive.json)",
        "",
        "## New measurements",
        "",
        "Each name links to the definition at source 78. The step is the first exclusion. All preceding filters passed. The second TyG-BMI formula can rank people differently even though either TyG formula alone gives the same ordering.",
        "",
    ]
    pages = {d["metric"]: d for d in profiles()}
    source += table(
        ["Inventory ID", "Biomarker", "Step", "Reason"],
        [
            [
                d["raw"],
                f"[{d['name']}]({pages[d['metric']]['url']})",
                d["loss"],
                d["reason"] + (f" [Evidence]({d['review']})" if "review" in d else ""),
            ]
            for d in rows(HERE / "discoveries.jsonl")
        ],
    )
    source += [
        "## Screening counts",
        "",
        "Inventory entries become distinct quantities at Step 2. Counts here include the additions.",
        "",
    ]
    source += table(["Step", "Remaining"], [[j, n] for j, n in enumerate(counts, 1)])
    source += [
        "## Longevity Tools profiles",
        "",
        "We transcribed the site’s own proposed ranges. A dash means no range used. Diagnostic distinctions alone supply no direction. The links go to the calculator or biomarker page, where available with a sex selector. The ranges here are study inputs, not advice.",
        "",
    ]
    source += table(
        ["ID", "Page", "Men", "Women"],
        [
            [
                d["metric"],
                f"[{d['profile']}]({d['url']})",
                d.get("both", d.get("men", "—")),
                d.get("both", d.get("women", "—")),
            ]
            for d in profiles()
        ],
    )
    return {
        file: "\n".join(text).rstrip() + "\n"
        for file, text in (("README.md", lines), ("decisions.md", details), ("sources.md", source))
    }


def save(data):
    for name, text in report(data).items():
        (HERE / name).write_text(text, "utf8", newline="\n")
