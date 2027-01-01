"""Generate the code-free selection report from the same decisions as the charts."""

from collections import Counter

from research.guidelines import BOOK

from . import guide, rwapob
from .corpus import BEACHBODY, BHF, HERE, profiles, rows
from .reviewer import read

SITE = "https://nopara73.github.io/LongevityWorldClock/curves/"


def table(header, records):
    return [
        "| " + " | ".join(header) + " |",
        "|" + "---|" * len(header),
        *["| " + " | ".join(str(v) for v in row) + " |" for row in records],
        "",
    ]


def lipid_evidence(early):
    data = read("rwapob.json")
    urls = data["sources"]
    results = {d["result"]["metric"]: d["result"] for d in early["new"]}

    def link(k):
        return f"[{results[k]['name']}]({SITE}#m{k})"

    review = data["review"]
    participants = sum(review["participants"].values())
    phases = data["linkage"]["nhanes_iii"]["by_phase"]
    cohorts = [
        "UK Biobank",
        "MESA",
        "Framingham Offspring",
        "SCAPIS",
        "ARIC",
        "CARDIA",
        "China Kadoorie Biobank",
    ]
    access = " · ".join(f"[{study}]({urls[study]})" for study in cohorts)
    rows = []
    for row in data["estimates"] + data["related"]:
        k = row["metric"]
        rows.append([f"[{row['raw']}]({SITE}#raw{row['raw']})", link(k), results[k]["exit"] + 1])
    return [
        "## Risk-weighted ApoB",
        "",
        f"Could we test whether {link(7605)} predicts how long people live? The published studies report coronary events. For our own test we needed each person’s blood results, age, sex, vital status and follow-up time. We could not obtain that combination for either sex.",
        "",
        f"**Two equations.** Use measured [ApoB]({SITE}#m98) in mg/dL, [lipoprotein(a), or Lp(a)]({SITE}#m99) in nmol/L and [triglycerides (TG)]({SITE}#m1235) in mmol/L from the same draw. Both scores have nominal units of mg/dL.",
        "",
        f"- [Rehman et al. (2026)]({urls['2026']}) calculate **{rwapob.FORMULA[2026]}**. They developed the equation on nonfasting samples and also applied it to fasting samples.",
        f"- [Rehman and Tudrej (2024)]({urls['2024_text']}) calculate **{rwapob.FORMULA[2024]}**. Their conversion assumes 20 nmol/L of ApoB per mg/dL. The two inputs cannot identify a difference in triglycerides.",
        "",
        "For example, take two people with Lp(a) of 50 nmol/L. The first has ApoB of 80 mg/dL and triglycerides of 2 mmol/L. The second has ApoB of 85 mg/dL and triglycerides of 1 mmol/L. The earlier equation gives 95 and 100. The later one reverses their order, giving 92.93 and 84.96.",
        "",
        f"**What we could measure.** With Lp(a) fixed, [changes in ApoB and triglycerides]({urls['change']}) can still change the score. A [sample report]({urls['panel']}) shows all three to the nearest whole unit. [Multiply triglycerides in mg/dL by 0.01129]({urls['tg_units']}) to get mmol/L. ApoB and Lp(a) may need separate orders. Local access to an Lp(a) particle assay varies.",
        "",
        f"An [Lp(a) mass result]({urls['mass_panel']}) in mg/dL has [no universal conversion]({urls['lp_units']}) to nmol/L. The 2026 paper used a factor of 2.2 in Framingham and SCAPIS. The [China Health and Nutrition Survey analysis]({urls['chns']}) tried 2.0, 2.2 and 2.5 in both equations. These assumptions change the relative weight of Lp(a). We screened each variant separately.",
        "",
        f"**Step 9.** Of the {len(early['active_sources'])} accessible sources, only [Longevity Tools]({urls['profile']}) advised calculating risk-weighted ApoB (source 78, S-ApoB, line 62). We used the [linked calculator]({urls['calculator']}) to identify the three inputs. It specifies Lp(a) in nmol/L and leaves fasting status open. We found no advice to use the two-input equation, a fixed multiplier for Lp(a) mass or the separate component calculations and ratios below.",
        "",
        f"**Step 10.** [Rehman and Björnson]({urls['meta']}) pooled associations with coronary events across five cohorts using random effects ({participants:,} participants, {review['coronary_events']:,} events). The [abstract]({urls['meta_abstract']}) and supplementary Tables S1 and S5 identify the three-input score and the pooling method. The full article required access. We could not recheck the numerical coefficients there or verify a pooled result specific to a fasting-only protocol.",
        "",
        f"**Step 11.** In [NHANES III]({urls['nhanes']}), {phases[0][0]:,} people had ApoB (ABP, phase 1) and {phases[1][1]:,} had Lp(a) mass (LPP, phase 2). No one had both, even before age and follow-up restrictions. We found no matching combination in the other [study files](../../docs/surveys.md#databases) or the [continuous NHANES laboratory catalogue]({urls['continuous']}).",
        "",
        "Other cohorts did measure all three together. The original study and the meta-analysis overlap in MESA and Framingham. Individual access requires a request or approval. We did not request restricted data.",
        "",
        access,
        "",
        f"The [Singapore hospital cohort]({urls['Singapore']}) recorded deaths but published group results and a recruitment diagram. The [GAELp(a) registry report]({urls['registry']}) compared rankings. Neither supplied linked individual follow-up. Searches of Dryad, Figshare, PhysioNet and Zenodo also yielded no usable file. This leaves the all-cause mortality question open.",
        "",
        *table(["Inventory ID", "Calculation", "First exclusion"], rows),
        f"We linked fixed multiples of [routine]({SITE}#raw12044) and [fasting]({SITE}#raw12045) triglycerides to their respective inputs. [Lp(a)-ApoB]({SITE}#raw12046) counts one ApoB per particle. The two [2024 risk shares]({SITE}#raw12047) determine each other exactly. Each pair counts once. [Source and search record](rwapob.json) · [Reproduce the checks](reproduce.md#risk-weighted-apob)",
        "",
    ]


def report(data):
    res = read("results.json")
    early = read("entry.json")
    idx = {r["k"]: r for r in data["items"]}
    merged = {d["previous"]: d for d in early["merges"]}

    def link(k):
        if k in merged:
            raw = merged[k]["raw"]
            name = next(row[1] for row in data["guide"]["raw"] if row[0] == raw)
            return f"[{name}]({SITE}#raw{raw})"
        return f"[{idx[k]['name']}]({SITE}#m{k})"

    def retained(i):
        return set(tuple(t) for t in res["steps"][str(i)]["pairs"])

    keep = retained(14)
    bykey = {x["metric"]: x for x in res["tests"]["rows"] + res["tests"]["auxiliary"]}
    names = ["Men", "Women", "Either sex"]
    gs = res["agreement"]
    t = res["steps"]
    counts = early["counts"]
    reports = [d for d in early["new"] if "device_protocol" in d["raw"]]
    leads = [d for d in reports if "availability" in d["result"]]
    curves = [s for r in idx.values() for s in r["sexes"] if s.get("x")]
    hazards = [s["hr"] for r in idx.values() for s in r["sexes"] if "hr" in s]
    estimated = [h for h in hazards if "beta" in h]
    examined = sum("q" in h for h in estimated)
    changed = sum(h.get("q", 1) < 0.05 for h in estimated)
    decisions = Counter(x["decision"] for x in res["tests"]["rows"])
    previous = read("prior.json")
    comparison = (
        "https://github.com/nopara73/LongevityWorldClock/tree/"
        + previous["commit"]
        + "/research/selection"
    )
    roster = len(early["active_sources"])
    groups = {key: set(map(tuple, pairs)) for key, pairs in previous["steps"].items()}

    def difference(step, direction):
        base = groups[str(step)]
        selected = retained(step)
        return sorted((selected - base) if direction == "added" else (base - selected))

    def total(pairs):
        return [sum(s == j for _, s in pairs) for j in (1, 2)] + [len({k for k, _ in pairs})]

    def value(k, s):
        return idx[k]["sexes"][s - 1]["best"][0]

    counts13 = gs["all"]
    combinations = [
        (k, i + 1, a)
        for k, item in idx.items()
        for i, a in enumerate(item["sexes"])
        if a.get("checks")
    ]
    newly_out = {
        (k, s) for k, s, a in combinations if a["whole"] != "opposite" and a["review"] == "opposite"
    }
    ncomb = len({k for k, s, a in combinations})
    ninputs = sum(len(a["checks"]) for _, _, a in combinations)
    regrouped = {(k, s) for k, s in groups["13"] if k in merged}
    assert regrouped == {(2719, 2)}
    assert newly_out | regrouped == set(difference(13, "lost"))
    assert retained(14) == groups["14"] - newly_out - regrouped
    assert all(a["checks"] for _, _, a in combinations)
    assert all(
        idx[k]["sexes"][s - 1]["review"] == "opposite"
        for k in (93, 1229, 1230, 1226)
        for s in (1, 2)
    )
    assert idx[447]["sexes"][0]["review"] == "opposite" and idx[447]["sexes"][1]["stage"] == 12
    assert all(x in keep for x in [(85, 2), (1125, 1), (87, 1), (1235, 2)])
    lines = [
        "# Biomarker curves before clock fitting",
        "",
        f"**[Find a biomarker]({SITE}#guide)** · [All {t['14']['count'][2]} finalists]({SITE}#step-14/kept) · [Every decision](decisions.md) · [Methods](methods.md) · [Sources](sources.md)",
        "",
        f"{t['14']['count'][0]} biomarkers qualify for men and {t['14']['count'][1]} for women. [How we combine their curves](../../docs/model.md) · [Equations and calculator](../../README.md)",
        "",
        "## Which results can we use?",
        "",
        "A score can improve when a measurement moves in a direction we would hesitate to recommend. For instance, the men’s [waist-to-height ratio]("
        + SITE
        + f"#m31) scores better as it rises from 0.50 to {value(31, 1):.2f}. [NICE](https://www.nice.org.uk/guidance/ng246/chapter/Identifying-and-assessing-overweight-obesity-and-central-adiposity) advises keeping waist circumference below half of height.",
        "",
        f"**Step 13 · [Exclude conflicts with recommendations]({SITE}#step-13/conflicts).** Under rule G, direct advice against the change is enough to exclude the curve. A personal preference or a proposed healthy range needs a second finding on the same change. That can be a risk or classification boundary, a threshold for action, a laboratory limit or evidence from an intervention. One source can supply both findings.",
        "",
        f"**[Each input must also pass]({SITE}#step-13/combined).** Hold FEV₁ at 3 L and let forced vital capacity fall from 4.5 to 4 L. The ratio rises from 67% to 75% and scores better in both sexes. Losing lung capacity should never improve the score, so we excluded [FEV₁/FVC]({SITE}#m83).",
        "",
        f"We ran {ninputs} input checks across {len(combinations)} sex-specific curves for {ncomb} combined biomarkers. For each participant, we varied one input across its measured range and held the others fixed. One conflict anywhere on the measured curve is enough. This eliminated [another {len(newly_out)} curves]({SITE}#step-13/inputs). [Explore the checks](decisions.md#one-input-at-a-time).",
        "",
        f"- **Excluded.** The men’s [suprailiac skinfold]({SITE}#m447) score improves from 18–19 to 30–31 mm and reaches its minimum at {value(447, 1):.1f} mm. [Siim Land](https://podcasts.apple.com/in/podcast/471-ranking-100-health-biomarkers-most-to-least-important/id1294115422?i=1000727632959) prefers less subcutaneous fat in men. [Beachbody’s caliper chart]({BEACHBODY}) places the higher reading in its “overfat” band at every male age. This is a consumer classification, and the survey used a slightly different measurement protocol. Women’s skinfold fell out at Step 12.",
        f"- **Kept.** Women’s [fasting glucose]({SITE}#m85) reaches its minimum at {value(85, 2):.2f} mmol/L. [Longevity Tools](https://www.longevity-tools.com/biomarker/S-glucose) proposes an upper limit of 4.88. We found no corroborating evidence against that increase.",
        "",
        f"We checked {counts13['examined']} sex-specific curves. {counts13['opposite']} failed the direction check. Among those retained, {counts13['aligned']} showed agreement, {counts13['unconfirmed']} went against a preference without corroboration and {counts13['silent']} had no applicable direction. The remaining Step 12 result, men’s [prothrombin time]({SITE}#m1064), had no stable curve to check. **[{t['13']['count'][2]} distinct biomarkers remain]({SITE}#step-13/kept).**",
        "",
        f"**Step 14 · [Eliminate unreliable measurements](decisions.md#step-14-input-checks).** A previous measurement must predict a repeat better than the population median does. A calculation must pass along with every input. We assessed {len(res['tests']['rows'])} candidates and separately checked {len(res['tests']['auxiliary'])} additional inputs. **[{t['14']['count'][2]} distinct biomarkers remain]({SITE}#step-14/kept).**",
        "",
        "### Which combinations remain?",
        "",
    ]
    combined_ids = sorted(
        {k for k, s, a in combinations if (k, s) in keep}, key=lambda k: idx[k]["name"].casefold()
    )
    lines += table(
        ["Combination", "Men", "Women"],
        [
            [
                link(k),
                *[
                    "Kept"
                    if (k, i) in keep
                    else "Out at Step " + str(idx[k]["sexes"][i - 1]["stage"])
                    for i in (1, 2)
                ],
            ]
            for k in combined_ids
        ],
    )
    lines += [
        "## Which formulas count once?",
        "",
        f"[Estimated VLDL cholesterol]({SITE}#raw9134) divides [fasting triglycerides]({SITE}#m97) by five below 400 mg/dL. The cutoff changes who enters the comparison. Dividing by five preserves everyone’s order. We tested the full fasting range once. It fell out at Step 12 in both sexes. [Routine serum triglycerides]({SITE}#m1235) use a different collection protocol and passed in women.",
        "",
        f"[FEV₁ quotient]({SITE}#raw8928) rescales [FEV₁]({SITE}#m81) by a constant within each sex. [Uncorrected arm muscle area]({SITE}#raw8893) squares [mid-arm muscle circumference]({SITE}#m6628) and divides by 4π. Both formulas preserve the order of the original readings. We grouped each with its source at Step 2.",
        "",
        "## From data to the pool",
        "",
        "A biomarker counts once in the last column if it qualifies in either sex. The same biomarker can fail at different steps in men and women.",
        "",
    ]
    lines += table(
        ["Step", *names],
        [
            [desc, *t[str(k)]["count"]]
            for k, desc in (
                (11, "11 · Linked data"),
                (12, "12 · Mortality association"),
                (13, "13 · No conflict under G"),
                (14, "14 · Repeatable, including inputs"),
            )
        ],
    )
    lines += [
        f"Of {len(retained(11))} sex-specific entries, {len(curves)} have fitted scores. Only improvements within measured values count. A capacity such as [grip strength]({SITE}#m53) stops earning credit at the plateau ({value(53, 1):.1f} kgf in men and {value(53, 2):.1f} kgf in women). The plateau continues beyond the strongest grip. A fitted minimum is not a treatment target.",
        "",
        f"**[Supplementary hazard ratios and 95% confidence intervals]({SITE}#hazards).** We attempted all {len(idx)} biomarkers entering Step 12. We could estimate {len(estimated)} of {len(hazards)} sex-specific curves. The guide gives the reason for each missing estimate. Of the {examined} curves we could compare across halves of follow-up, {changed} differed after multiple testing. These [comparisons](methods.md#hazard-ratios) play no part in selection.",
        "",
        "### Painful losses",
        "",
        f"- **[Pulse pressure]({SITE}#m7414).** With systolic pressure fixed at 135 mmHg, raising diastolic pressure from 80 to 85 narrows the gap. Both scores improve.",
        f"- **[Albumin-adjusted calcium]({SITE}#m7235).** At the same total calcium, both scores can improve as albumin rises past the upper reference limit.",
        f"- **[Waist-to-hip ratio]({SITE}#m32).** At a 100 cm hip circumference, the women’s score improves when waist circumference rises from 70 to 75 cm. The men’s result fell out at Step 12.",
        f"- **Blood lipids.** All three [LDL calculations]({SITE}#m93) and the [total cholesterol to HDL ratio]({SITE}#m1226) would give better scores for increases that run against direct advice. They fail for both sexes.",
        f"- **Women’s resting heart rate.** The score improves from 50 to {value(9, 2):.1f} bpm. The first reading accepted a healthy example below 50 bpm alongside a risk association. The [repeat]({SITE}#m9) questioned whether that example applied without knowing heart rate variability.",
        f"- **Men’s white blood cell count.** Two proposed ranges end at 6 thousand cells/µL. The source also reports higher mortality in a band starting at 6. The score improves up to [{value(108, 1):.2f}]({SITE}#m108). Even this small overlap counts.",
        f"- **Repeatability.** {decisions['untested']} biomarkers lacked comparable retests, including [heart rate variability]({SITE}#m13), [magnesium]({SITE}#m133) and the [timed chair test]({SITE}#m911). For [sodium]({SITE}#m111) and [bicarbonate]({SITE}#m114) the median did better. [Total calcium]({SITE}#m115) reduced error by {bykey[115]['pooled']['reduction']:.1%}, short of statistical significance after correction (q = {bykey[115]['q']:.3f}).",
        "",
        "[All Step 13 conflicts with the evidence for each](decisions.md#step-13-conflicts) · [Every retest](decisions.md#step-14-input-checks)",
        "",
        "## Independent repeat",
        "",
        "Two independent readings checked what each passage said. We applied the same rule to each set of answers. The first determined selection. The repeat measures consistency among the curves we could check.",
        "",
    ]
    lines += table(
        ["Group", "Same interpretation", "Same keep or exclude decision"],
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
        "Only women’s resting heart rate changed selection. The interpretations also differed for men’s resting heart rate and a measure of heart rate variability in men. [See both readings](decisions.md#independent-readings).",
        "",
        "## Sources",
        "",
        f"Steps 9 and 13 use the same [{roster} sources](sources.md). We chose additional sources after seeing the curves. In particular, we sought guidance on suprailiac skinfold after seeing the high minimum in men. These checks are exploratory. Agreement between readings cannot establish that a classification is medically correct.",
        "",
        f"We checked the recommendations against the {counts[7]} accessible measurements. The raw skinfold already qualified. Beachbody’s separate body-fat estimate uses age and leaves at Step 3. [The full inventory counts](sources.md#screening-counts) include it.",
        "",
        f"Of {counts[9]} measurements that reached the data search, {t['11']['count'][2]} had usable individual follow-up. We could not obtain that link for [risk-weighted ApoB](sources.md#risk-weighted-apob) or for {len(leads)} [InBody estimates of body fat](sources.md#inbody).",
        "",
        "## Screening history",
        "",
        f"Each arrow compares the [earlier screening]({comparison}) with the results after grouping equivalent formulas and checking each ingredient.",
        "",
    ]
    lines += table(
        ["Step", *names],
        [
            [
                k,
                *[
                    f"{b} → {v}"
                    for b, v in zip(total(groups[str(k)]), t[str(k)]["count"], strict=True)
                ],
            ]
            for k in (13, 14)
        ],
    )
    lines += ["[Which measurements changed](decisions.md#screening-changes)", ""]

    details = [
        "# Decisions by biomarker",
        "",
        "Each link opens the fitted curves and both decisions. A dash means this sex did not enter the association test. Step 13 also retains preferences without corroboration. Step 14 checks both the measurement and any ingredients.",
        "",
    ]

    def stage(a):
        if a["stage"] == 11:
            return "—"
        if "gap" in a and a["gap"].startswith("The fit"):
            return "13 · No stable fit" if a["stage"] == 13 else "12 · No stable fit"
        if a["stage"] == 12:
            return (
                "12 · Unavailable"
                if a["reason"].startswith("Insufficient")
                else "12 · Insufficient evidence"
            )
        if a["stage"] == 13:
            tag = "Input conflict" if a.get("whole", "opposite") != "opposite" else "Conflict"
            return f"13 · {tag} " + (
                ", ".join("#" + str(n) for n in a["docs"]) or "· lost capacity"
            )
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
        return (
            "Kept · "
            + {"silent": "no direction", "unconfirmed": "preference alone", "aligned": "agreement"}[
                a["review"]
            ]
        )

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
        "## Step 13 conflicts",
        "",
        "The score improves in the direction shown. Follow a biomarker link for its curve and all the passages we checked. Each row gives one sufficient reason for exclusion. The examples that hold inputs fixed use invented readings within the measured ranges. A proposed optimum alone never suffices.",
        "",
    ]
    conflicts = []
    readings = []
    unresolved = []
    labels = {
        "opposite": "Exclude",
        "unconfirmed": "Preference alone",
        "silent": "No direction",
        "aligned": "Agreement",
        "unavailable": "No stable fit",
    }
    for k in keys:
        for i, a in enumerate(idx[k]["sexes"]):
            if "review" not in a:
                continue
            decision = a["review"]
            if decision == "opposite":
                cited = [e for e in a["evidence"] if e["focus"]]
                sources = (
                    " ".join(dict.fromkeys(f"[#{e['source']}]({e['url']})" for e in cited))
                    or "Capacity"
                )
                reason = a["example"]
                if k != 447 and cited:
                    reason += " " + " ".join(dict.fromkeys(e["fact"] for e in cited))
                conflicts.append([link(k), names[i], reason.replace("|", "&#124;"), sources])
            if decision == "unconfirmed":
                unresolved.append(
                    [
                        link(k),
                        names[i],
                        ", ".join(
                            f"[#{n}]({next(e['url'] for e in a['evidence'] if e['source'] == n and e['used'])})"
                            for n in a["docs"]
                        ),
                    ]
                )
            for e in a["evidence"]:
                if e.get("ingredient"):
                    continue
                if e["accepted"][0] != e["accepted"][1]:
                    verdicts = [labels[decision], labels[a["repeat"] or decision]]
                    readings.append(
                        [
                            link(k),
                            names[i],
                            f"[#{e['source']}]({e['url']}) " + e["fact"].replace("|", "&#124;"),
                            *[
                                ("Accepted" if v else "Declined") + " · " + name
                                for v, name in zip(e["accepted"], verdicts, strict=True)
                            ],
                        ]
                    )
    assert len(conflicts) == counts13["opposite"]
    details += table(["Measurement", "Sex", "Conflict", "Sources"], conflicts)
    details += [
        "## One input at a time",
        "",
        "Each row asks whether the score could improve as that input moves against a recommendation or physical capacity falls. The count shows how many of the available profiles permit such a change somewhere in the measured range. It does not count observed changes or imply everyone could make that change. The numbers after # identify sources. Open a curve’s evidence for the passages.",
        "",
    ]
    details += table(
        [
            "Combination",
            "Sex",
            "Input",
            "Profiles with a conflict",
            "Direction of improvement that fails",
        ],
        [
            [link(k), names[s - 1], p["name"], f"{p['conflicts']:,} / {p['n']:,}", p["summary"]]
            for k, s, a in sorted(combinations, key=lambda r: (idx[r[0]]["name"].casefold(), r[1]))
            for p in a["checks"]
        ],
    )
    details += [
        "## Uncorroborated preferences",
        "",
        "The curve goes against a preference or suggested range, but no second qualifying finding opposes the same movement. These pass Step 13. Their retest outcomes appear above.",
        "",
    ]
    assert len(unresolved) == counts13["unconfirmed"]
    details += table(["Measurement", "Sex", "Sources"], unresolved)
    details += [
        "## Independent readings",
        "",
        f"The readings differed on {len(readings)} of {sum(not e.get('ingredient') for item in idx.values() for a in item['sexes'] for e in a.get('evidence', ()))} proposed interpretations of whole measurements counted separately by sex. Both readings agreed on every interpretation used to check ingredients. Accepted means the passage supports the proposed interpretation. The text after it gives the outcome for the whole curve. Only the first reading determined selection.",
        "",
    ]
    details += table(["Biomarker", "Sex", "Passage in question", "First", "Repeat"], readings)
    details += [
        "## Screening changes",
        "",
        f"Compared with the [earlier screening]({comparison}), the shared curves are unchanged. We grouped estimated VLDL with fasting triglycerides at Step 2 and checked each input of the combined biomarkers at Step 13. Recalculating the Step 12 and Step 14 corrections changed no other eligibility decisions.",
        "",
    ]
    details += table(
        ["Step", "Group", "Added", "Removed"],
        [
            [
                j,
                names[i - 1],
                *[
                    ", ".join(link(k) for k, s in difference(j, side) if s == i) or "None"
                    for side in ("added", "lost")
                ],
            ]
            for j in (13, 14)
            for i in (1, 2)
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
        f"[Original register](../sources.md) · [British Heart Foundation, source 101]({BHF}) · [Beachbody, source 102]({BEACHBODY}) · [Archive record](archive.json)",
        "",
        f"Steps 9 and 13 use {roster} documents. The original register excludes retired source 13. Source 78 includes the individual profiles below. We also used the British Heart Foundation cholesterol page and the Beachbody Personal Body Fat Tester instructions (revision of 30 November 2015).",
        "",
        "## Reading the skinfold chart",
        "",
        f"[Beachbody]({BEACHBODY}) tells users to average three readings about one inch above the right hip bone. The [NHANES III protocol](https://wwwn.cdc.gov/Nchs/data/nhanes3/manuals/anthro.pdf#page=35) specifies a diagonal fold at the right iliac crest. The locations are comparable but the instructions differ. We used the chart only for that site.",
        "",
        "For a man aged 41–45, the chart places 18–19 mm in its ideal band and 30–31 mm in its “overfat” band. The higher bin lies in that band in every male age group. We compared the two bins directly. The chart classifies estimated body fat and establishes no universal clinical threshold at 30 mm. We applied none of its percentages to other formulas.",
        "",
        "## New measurements",
        "",
        "Each name links to its source. The step is the first exclusion. All preceding filters passed. The second TyG-BMI formula can rank people differently even though either TyG formula alone gives the same ordering.",
        "",
    ]
    pages = {d["metric"]: d for d in profiles()}
    pages[7592] = dict(url=BEACHBODY)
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
    source += lipid_evidence(early)
    devices = read("inbody.json")
    clinic = guide.current().catalogue["docs"][24]["url"]
    source += [
        "## InBody",
        "",
        f"A triceps skinfold measures thickness at one site in millimetres. InBody estimates the fraction of body weight that is fat from a [segmental impedance scan]({devices['technology']}). We screened the percentage printed on each model’s [report]({devices['report']}). Entering age for a comparison chart need not change that percentage.",
        "",
        f"A reader suggested InBody. Our [consumer scale entry]({SITE}#m33) covered a foot-to-foot device with a user profile. The [NHANES equation]({SITE}#m234) uses wrist-to-ankle resistance. Neither represents an InBody scan.",
        "",
        "We checked the 570 and 770 already cited for impedance, the H20N named in source 73 and the variants we encountered in the device specifications, review and cohorts. The frequencies below are in kHz. Even models with matching frequencies can use different equations. We found no exact conversion between their estimates.",
        "",
        f"**InBody Dial (Home)** refers to [a range of home scales]({devices['dial']}). We screened the [H20N]({SITE}#m7601) (sold as H20), [H30]({SITE}#m7602) and [H40]({SITE}#m7603) separately. All three passed the access check. We found [a validation study](https://pubmed.ncbi.nlm.nih.gov/36404739/) for the H20N, but no qualifying systematic review of the body fat percentage from any of the three. They left at Step 10.",
        "",
        "We kept borderline access cases where we found a way to obtain the reading at home, a gym or a clinic. The links document examples. They do not establish that every model is as easy to find as routine bloodwork in most countries.",
        "",
        f"We checked the same {roster} sources. [Source 73]({BOOK}) describes using the H20N to monitor muscle and body fat. [Source 24]({clinic}) calls for bioimpedance in a body composition assessment and [source 78]({pages[33]['url']}) gives a target for total body fat percentage. These uses do not establish that the estimates agree.",
        "",
        f"We searched for systematic reviews of body fat percentage by model, including comparisons with DXA and four-compartment models. [Table 2 of the systematic review]({devices['review']}) reports the percentage separately for the 320, 570, 720 and 770. Only measurements that passed the earlier steps could qualify. We also checked the H20N muscle estimate separately.",
        "",
        "For Step 11 we checked our [study files](../../docs/surveys.md#databases), the cohort reports below and public repositories including Dryad, Figshare, Zenodo and PhysioNet. A published association cannot supply the individual values and follow-up needed for our own tests. We did not request restricted records.",
        "",
    ]
    device_rows = []
    for d in reports:
        item = d["result"]
        protocol = d["raw"]["device_protocol"]
        access = item["decisions"]["7"]
        if not access["allow"]:
            reason, url = access["reason"], access["source"]
        elif "availability" in item:
            a = item["availability"]
            reason, url = a["note"], a["source"]
        else:
            gate = item["decisions"][str(item["exit"])]
            reason, url = gate["reason"], gate.get("reference") or gate["source"]
        device_rows.append(
            [
                d["raw"]["raw"],
                f"[{item['name']}]({SITE}#m{item['metric']})",
                "[" + ", ".join(map(str, protocol["khz"])) + "](" + d["raw"]["urls"][0] + ")",
                f"[Example]({access['source']})" if access["allow"] else "Unverified",
                item["exit"] + 1,
                f"{reason} [Evidence]({url})",
            ]
        )
    source += table(
        ["Inventory ID", "Reading", "Frequencies", "Access", "Step", "Reason"], device_rows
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
    pages = {
        file: "\n".join(text).rstrip() + "\n"
        for file, text in (("README.md", lines), ("decisions.md", details), ("sources.md", source))
    }

    if (HERE / "hold.json").exists():
        from paper.chapters import selection_chapters
        from paper.text import selection_readme

        pages["../../README.md"] = selection_readme(
            (HERE.parents[1] / "README.md").read_text("utf8"), res, SITE, guide.current()
        )
        pages.update({"../../" + k: v for k, v in guide.chapters().items()})
        pages.update({"../../" + k: v for k, v in selection_chapters(res, SITE, roster).items()})
        # Preserve the underlying tables used to build the published clocks.
        # Readers reaching a release table directly need the active totals too.
        for page in (
            "research/README.md",
            "research/retained-13.md",
            "research/medical.md",
            "research/decisions.md",
            "research/agreement.md",
            "studies/variation/README.md",
            "studies/variation/step-14.md",
            "studies/variation/decisions-14.md",
            "docs/model.md",
            "docs/eligibility.md",
            "docs/estimates.md",
        ):
            original = (HERE.parents[1] / page).read_text("utf8")
            title, body = original.split("\n\n", 1)
            if body.startswith("> **Published clock · "):
                body = body.split("\n\n", 1)[1]
            link_root = "../" * page.count("/")
            note = (
                f"> **Published clock · {res['edition']}**. This page documents the fitted clocks. "
                f"The [current screening]({link_root}research/selection/README.md) retains "
                f"[{t['13']['count'][2]} biomarkers at Step 13]({SITE}#step-13/kept) and "
                f"[{t['14']['count'][2]} at Step 14]({SITE}#step-14/kept)."
            )
            for slug in ("direction", "repeatability"):
                body = body.replace(
                    f"]({link_root}docs/{slug}.md)",
                    f"](https://github.com/nopara73/LongevityWorldClock/blob/{res['edition']}/docs/{slug}.md)",
                )
            if page == "docs/estimates.md":
                note += " [InBody estimates by model](../research/selection/sources.md#inbody)"
            if page == "docs/model.md":
                body = body.replace(
                    "](repeatability.md)",
                    f"](https://github.com/nopara73/LongevityWorldClock/blob/{res['edition']}/docs/repeatability.md)",
                )
            pages["../../" + page] = f"{title}\n\n{note}\n\n{body}"
    return pages


def save(data):
    for name, text in report(data).items():
        (HERE / name).write_text(text, "utf8", newline="\n")
