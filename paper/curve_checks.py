"""Readable tables for the post-release paired comparisons."""

from lwc.inputs import compute, ingredients
from lwc.score import contribution

from .study import LABELS, SIDES, dataset, interval, signed, term_name


def difference(r):
    if r["lo"] is None:
        return signed(r["diff"], 4) + " (CI unavailable)"
    return interval(r, "diff", 4)


def performance(study):
    rows = [
        "| Sex | Check | People | Deaths | Pairs | Shared C | Revised C | Paired change (95% CI) |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for side in SIDES:
        for split, name in [("audit", "Internal"), ("later", "Later")]:
            for key, label in [
                ("all", ""),
                ("tail_pairs", ", any outer value"),
                ("measured", ", all inputs measured"),
                ("measured_tail_pairs", ", measured with outer value"),
            ]:
                v = study[side][split][key]
                old, new, delta = ["—"] * 3
                if v["pairs"]:
                    old, new = [f"{v['estimates'][k]['c']:.4f}" for k in ("shared", "small")]
                    delta = difference(v["deltas"]["shared"])
                rows.append(
                    f"| {side.title()} | {name}{label} | {v['n']:,} | {v['deaths']:,} | "
                    f"{v['pairs']:,} | {old} | {new} | {delta} |"
                )
    return "\n".join(rows)


def settings_table(info):
    rows = [
        "| Measurement | Penalty | Low pairs | Middle pairs | High pairs | Shared C | Chosen C | Turns in 5 refits | Final shape |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for j, (s, shape) in enumerate(zip(info["settings"], info["shapes"], strict=True)):
        key = s["metric"]
        turns = sum(bool(z["shapes"][j]["turns"]) for z in info["stability"])
        if shape["turns"]:
            label = ", ".join(
                f"{q['kind']} at {q['at']:.2f} {LABELS[key][2]}" for q in shape["turns"]
            )
        else:
            label = {
                (True, False): "Flat at low end",
                (False, True): "Flat at high end",
                (True, True): "Flat at both ends",
                (False, False): "No turn detected",
            }[tuple(shape["flat"])]
        low, mid, high = s["pairs"]
        a, b = "—", "—"
        if s["supported"]:
            a = f"{s['balanced'][0]:.4f}"
            b = f"{s['balanced'][s['chosen']]:.4f}"
        rows.append(
            f"| {term_name(key)} | {s['rho']:g} | {low:,} | {mid:,} | {high:,} | "
            f"{a} | {b} | {turns}/5 | {label} |"
        )
    return "\n".join(rows)


def bands_table(doc, which, isolated=False):
    if isolated:
        rows = [
            "| Term | Band | Pairs | Ranks changed | Shared C | One curve replaced | Change (95% CI) |",
            "|---|---|---:|---:|---:|---:|---:|",
        ]
    else:
        rows = [
            "| Term | Band | Edge people | Edge deaths | Edge contributors | Pairs | Shared C | Revised C | Change (95% CI) |",
            "|---|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
    model = "one" if isolated else "small"
    for k, shape in zip(doc["curves"]["ids"], doc["curves"]["shapes"], strict=True):
        for i, name in enumerate(["low", "high"]):
            v = doc[which]["extremes"][str(k)][name]
            threshold = shape["knots"][i]
            bound = "≤" if not i else "≥"
            unit = LABELS[k][2]
            old, new, diff, changes = ["—"] * 4
            if v["pairs"]:
                old, new = [f"{v['estimates'][t]['c']:.4f}" for t in ("shared", model)]
                diff = difference(v["deltas"][model])
                changes = f"{v['deltas'][model]['changed_pairs']:,}"
            sample = (
                f"{v['pairs']:,} | {changes}"
                if isolated
                else f"{v['n']:,} | {v['deaths']:,} | {v['edge_contributors']:,} | {v['pairs']:,}"
            )
            rows.append(
                f"| {term_name(k)} | {bound} {threshold:.5g} {unit} | {sample} | {old} | "
                f"{new} | {diff} |"
            )
    return "\n".join(rows)


def synthetic_rows(sim, variant):
    for scenario in sim["scenarios"].values():
        if scenario["variant"] != variant:
            continue
        for key, group in scenario["summary"].items():
            a, b = group["shared"], group["revised"]
            yield [
                scenario["label"].title(),
                key.title(),
                *[f"{a[k]} → {b[k]}" for k in ("u", variant, "plateau_turns")],
                f"{a['mean_c']:.3f} → {b['mean_c']:.3f}",
            ]


def penalty_check(sim):
    """Compare against a fit with only the curvature penalty switched off."""
    values = sim["scenarios"]["j_strong"]["summary"]
    runs = sim["repeats"]
    m, w = (values[k]["unsmoothed"] for k in SIDES)
    if (m["j"], m["plateau_turns"]) == (w["j"], w["plateau_turns"]):
        return (
            f"With the curvature penalty removed, both settings recovered {m['j']} of {runs} "
            f"strong J curves and produced a false turn on {m['plateau_turns']} of {runs} true plateaus."
        )
    return " ".join(
        f"Without the curvature penalty the {side}’s settings recovered {v['j']} of {runs} "
        f"strong J curves and produced a false turn on {v['plateau_turns']} of {runs} true plateaus."
        for side, v in zip(SIDES, (m, w), strict=True)
    )


def penalty_table(sim):
    rows = [
        "| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for experiment in sim["scenarios"].values():
        if experiment["variant"] == "j":
            for side, fits in experiment["summary"].items():
                fit = fits["unsmoothed"]
                rows.append(
                    f"| {experiment['label'].title()} | {side.title()} | {fit['u']} | {fit['j']} | "
                    f"{fit['plateau_turns']} | {fit['mean_c']:.3f} |"
                )
    return "\n".join(rows)


def plateau_table(sim):
    """A tiny reversal counts as a turn, even on an almost flat curve."""
    rows = [
        "| Signal | Settings | Shared | Revised | No curvature penalty |",
        "|---|---|---:|---:|---:|",
    ]
    for experiment in sim["scenarios"].values():
        if experiment["variant"] != "j":
            continue
        for side, fits in experiment["summary"].items():
            cells = [experiment["label"].title(), side.title()]
            for method in ("shared", "revised", "unsmoothed"):
                cells.append(f"{fits[method]['median_plateau_drift']:.3f}")
            rows.append("| " + " | ".join(cells) + " |")
    return "\n".join(rows)


def waist_effects(profile, cm, thigh=45):
    f = profile["formula"]
    values = dict(profile["example"], waist=cm, thigh=thigh)
    terms = {t["metric"]: t for t in f["terms"] if "waist" in ingredients(t["metric"])}
    parts = {k: contribution(t, compute(k, values, f["sex"])) for k, t in terms.items()}
    return parts[20], sum(parts.values())


def examples(study):
    """Recalculate all affected terms whenever a raw measurement changes."""
    female = study["women"]
    a, b = waist_effects(female, 70), waist_effects(female, 80)
    if not (a[0] > b[0] and a[1] < b[1]):
        raise ValueError("The waist illustration no longer reverses the ordering")
    x = female["example"]
    deps = [t["metric"] for t in female["formula"]["terms"] if "waist" in ingredients(t["metric"])]
    if set(deps) != {20, 7048, 7079, 7084}:
        raise ValueError("Revisit the waist illustration after a panel change")
    curves = female["curves"]
    index = curves["ids"].index(6626)
    extrema = curves["shapes"][index]["turns"]
    if [t["kind"] for t in extrema] != ["max", "min"]:
        raise ValueError("Review the triglyceride–glucose example")
    changed = {
        side: [entry["metric"] for entry in study[side]["curves"]["settings"] if entry["chosen"]]
        for side in SIDES
    }
    if changed != {"men": [], "women": [118, 135, 6626]}:
        raise ValueError("Review the selected smoothing settings")
    return (
        f"For a waist of 70 versus 80 cm, the waist term falls from {signed(a[0], 4)} to "
        f"{signed(b[0], 4)}. The sum of all {len(deps)} affected terms rises from {signed(a[1], 4)} "
        f"to {signed(b[1], 4)}. We fixed thigh at 45 cm, fasting glucose at {x['fpg']} mg/dL "
        f"and triglycerides at {x['tg']} mg/dL.",
        f"The triglyceride–glucose index has a fitted maximum at {extrema[0]['at']:.2f} and a "
        f"minimum at {extrema[1]['at']:.2f}. Changing either blood reading alters other terms too.",
        "In development we gave low, middle and high comparisons equal weight. The smoothest "
        "setting within one standard error of the best kept all men’s penalties unchanged. "
        "In women, allowing more curvature for the urine ratio, sedimentation rate and "
        f"triglyceride–glucose index changed internal test C by {difference(female['audit']['all']['deltas']['shared'])} (95% CI).",
    )


def comparison_guide(study):
    waist, protein, change = examples(study)
    count = sum(len(study[side]["formula"]["terms"]) for side in SIDES)
    nturns = sum(bool(row["turns"]) for side in SIDES for row in study[side]["curves"]["shapes"])
    sections = [
        "# What do the curves say?",
        f"{nturns} of {count} fitted terms change direction within the measured range. A turning point "
        "in one term need not be the lowest point in the score. It can also move when we repeat the fit.",
        "## Two ways an isolated curve can mislead",
        f"**Women’s waist.** {waist} The [other terms](women.md) are the waist-to-thigh ratio, the lipid accumulation product and the triglyceride–glucose index multiplied by waist.",
        f"**Women’s triglyceride–glucose index.** {protein} See the [women’s terms](women.md).",
        "## What changed when we allowed more bending?",
        change
        + " The [previous release](behavior-review.md) used different inputs. We keep that comparison separate.",
        performance(study),
        "The settings tables count how many of five development refits show any turn. A high count "
        "does not establish the location or importance of a minimum. The refits use overlapping data.",
        "## How the choices were made",
        "A smaller penalty allows more bending. We tried the shared penalty and four successive "
        "tenfold reductions. Each row compares models where only that term's penalty changes. "
        "We averaged concordance over three regions with equal weight, using only development "
        "folds and measured values for the term. The last column describes the joint fit. "
        "See [the selection rule](risk-curves.md) and [panel sizes](panel.md).",
    ]
    for side in SIDES:
        data = study[side]
        sections.extend(
            [
                f"### {side.title()}",
                settings_table(data["curves"]),
                f"[All grid and fold results](../results/curvature-{side}.json) · "
                f"[Shared smoothing](../results/formula-shared-{side}.json) · "
                f"[Tuned equation]({side}.md) · [Holdout audit](../results/audit-{side}.json)",
            ]
        )
    sections.extend(
        [
            "## Measured outer values against the middle",
            "For each term, compare a person at or beyond the stated knot with someone strictly "
            "between that term’s two outer knots. Both must have that term measured. The other "
            "tests can include estimates. Each C scores the whole equation. The counts give "
            "people and deaths in the outer band, then those with at least one valid comparison. "
            "The same participant can enter many pairs. Cutoffs are rounded for display.",
            "The survey-based paired intervals are pointwise. There is no multiplicity correction "
            "or adjustment for fit selection. A dash means there were no comparable pairs. "
            "We omit intervals when sampling variation cannot be estimated. A difference of zero "
            "can occur when no pair changed rank. The audit files also report the fraction of "
            "pairs in which the outer participant died first.",
        ]
    )
    for side in SIDES:
        for which, label in [("audit", "Internal"), ("later", "Later")]:
            sections.append(
                f"<details>\n<summary>{side.title()} · {label}</summary>\n\n"
                + bands_table(study[side], which)
                + "\n\n</details>"
            )
    sim = dataset("known-shapes")
    sections.extend(
        [
            "## Can this procedure detect a known shape?",
            "These are [separate simulations](../lwc/known_shapes.py). We ran "
            f"{sim['repeats']} independent repeats for each shape and signal strength, with "
            f"{sim['n']:,} synthetic training records and {sim['test_n']:,} new test records each. "
            "We applied the two penalty settings to the same synthetic records. The labels "
            "identify settings only. They do not describe sex differences in biology.",
            "We generated independent standard normal inputs x, y and z. The time to an event "
            "was exponential with rate exp(h) / 200 and administrative censoring at 50. "
            "Ages 20–79 and five waves were drawn uniformly. Inputs were complete. "
            "For the strong case h = 0.75x² + q(y) + 1.3 max(0.3 − z, 0) − 2. "
            "For the modest case we divided h by four.",
            "The first test follows a centered U. The second follows one of the two curves "
            "below. Recovery counts runs that ranked the true bottom below both points one population "
            "standard deviation away. For the true plateau we count any spurious turn, however "
            "small. The final column gives mean C on new synthetic records. Each arrow shows "
            "shared → revised.",
            "### Asymmetric J",
            "Here q(y) = 0.15(y + 0.7)² below −0.7 and 0.6(y + 0.7)² above it. At equal "
            "distances from the minimum the right side rises four times as far as the left.",
            "| Signal | Settings | U recovered | J recovered | False turns on plateau | Test C |\n"
            "|---|---|---:|---:|---:|---:|\n"
            + "\n".join("| " + " | ".join(row) + " |" for row in synthetic_rows(sim, "j")),
            "### What if we let all the curves bend freely?",
            "We then refitted the same synthetic samples with all curvature penalties set to zero. "
            "We kept the penalties on effect size, the spline knots and the endpoint constraints. "
            + penalty_check(sim),
            penalty_table(sim),
            "### How close was the plateau to flat?",
            "A tiny reversal counts as a turn. A smooth decline can miss the plateau entirely "
            "without turning. To check the size of the error, compare the fitted contribution at "
            "the start of the true plateau (z = 0.3) and well inside it (z = 2). The true "
            "difference is zero. These are median absolute differences in score units in the "
            "same J simulations.",
            plateau_table(sim),
            "With the strong signal, removing the curvature penalty gave **smaller endpoint "
            "differences** despite the many false turns. The ordering with the modest signal "
            "depended on the settings. This check can miss bends between the two endpoints.",
            "### Offset U",
            "Here q(y) = 0.6(y + 0.7)² on both sides. This was the first experiment. The "
            "minimum is off-center, but the rises are symmetric. We added the J experiment "
            "after recognizing that difference. Neither experiment affected the fitted equations.",
            "| Signal | Settings | U recovered | Offset U recovered | False turns on plateau | Test C |\n"
            "|---|---|---:|---:|---:|---:|\n"
            + "\n".join("| " + " | ".join(row) + " |" for row in synthetic_rows(sim, "offset_u")),
            "These [simulations](../results/known-shapes.json) with three independent, fully "
            "observed variables cannot establish whether any particular survey curve turns.",
            "[Return to the equations](../README.md)",
        ]
    )
    return "\n\n".join(sections) + "\n"
