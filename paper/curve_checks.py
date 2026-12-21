"""Readable tables for the post-release paired comparisons."""

from lwc.score import evaluate

from .metadata import BASE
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
    m, w = (values[k]["unsmoothed"] for k in SIDES)
    return (
        f"Dropping the curvature penalty recovered {m['j']} and {w['j']} strong J curves "
        f"but created false turns on {m['plateau_turns']} and {w['plateau_turns']} of "
        f"{sim['repeats']} true plateaus with the men’s and women’s settings, respectively."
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


def examples(male):
    """Use the same observed counts and both grip terms in every publication."""
    c = male["curves"]
    j, k = c["ids"].index(7), c["ids"].index(53)
    pressure, grip = c["shapes"][j], c["shapes"][k]
    low = c["settings"][j]["by_band"][0]
    refits = c["stability"]
    turns = sum(bool(fold["shapes"][k]["turns"]) for fold in refits)
    sbp = male["audit"]["extremes"]["7"]["example"]
    later = male["later"]["extremes"]["7"]["example"]
    extra = male["audit"]["extremes"]["53"]["high"]
    if not (pressure["flat"][0] and len(grip["turns"]) == 1 and extra["deaths"] == 1):
        raise ValueError("Revisit the two worked examples for the new fit")

    def age(force):
        row = {**male["example"], "grip": force, "mass": 80}
        return male["scale"](evaluate(male["formula"], row)["score"])

    return (
        f"Below about {pressure['knots'][0]:.1f} mmHg the pressure contribution is constant. "
        f"On {c['settings'][j]['pairs'][0]:,} low versus middle development pairs the full score "
        f"ranked {low[0]:.1%} correctly with the original smoothing and {max(low[1:]):.1%} "
        "with the best more flexible pressure curve.",
        f"Only {sbp['edge_contributors']} men below 90 mmHg had a matched partner at 110 to under "
        f"130 in the internal holdout and {later['edge_contributors']} in later waves. "
        "The equation gives no further reward below the flat point. These records cannot "
        "establish whether very low pressure is safe.",
        f"The direct grip term turned in {turns} of {len(refits)} overlapping refits. Its final "
        f"rise from the minimum near {grip['turns'][0]['at']:.2f} kgf was only "
        f"{grip['smaller_rise']:.5f} score units. Of {extra['n']} men at or above "
        f"{grip['knots'][1]:g} kgf in the internal holdout, {extra['edge_contributors']} "
        f"contributed {extra['pairs']} comparisons with the middle. The high group had one death.",
        f"With the example measurements and body mass set to 80 kg, increasing grip from 60 to "
        f"80 kgf changes the reading from {age(60):.3f} to {age(80):.3f} years. "
        "Both grip terms change. The extra decimals show how little the formula moves.",
    )


def comparison_guide(study):
    baseline = study.reference["previous_release"]
    low, edge, grip, profile = examples(study["men"])
    sections = [
        "# When does a fitted curve turn?",
        f"The [earlier release]({BASE}/releases/tag/{baseline}) used one smoothing setting "
        "per sex. We kept the input lists and let each curve choose how much to bend. "
        "Four terms selected less smoothing. The full scores showed **no clear gain in "
        "mortality prediction**. We had seen both holdouts before proposing this revision. "
        "These paired checks are exploratory.",
        "## The two examples that prompted the check",
        f"**Men’s systolic pressure.** {low} {edge}",
        "**Men’s grip.** Grip appears on its own and divided by body weight. "
        f"{grip} The later surveys lack this measurement. The turn gives no basis for a training target.",
        f"{profile} [Fictional example](../examples/men.json)",
        "## Same people, same age and survey, same follow-up",
        performance(study),
        "Change means revised minus shared. The first two rows of each period can use estimated "
        "terms. An outer pair has at least one observed term strictly beyond an outer knot for "
        "either person. Counts of people and deaths refer to the eligible sample before pair "
        "restriction. See [the age comparison](years.md) for changes in reference years.",
        "## How the choices were made",
        "A smaller penalty allows more bending. We tried 10, 1, 0.1, 0.01 and 0.001. "
        "Each row compares the panel when only that term’s smoothing setting changes. "
        "The C columns average three comparisons with equal weight, using only development "
        "folds and measured values of that term. The final column describes the joint refit. "
        "Turn counts describe overlapping training samples with settings held fixed. "
        "See [the selection rule](model.md) and [original budget search](performance.md).",
    ]
    for side in SIDES:
        data = study[side]
        sections.extend(
            [
                f"### {side.title()}",
                settings_table(data["curves"]),
                f"[All grid and fold results](../results/curvature-{side}.json) · "
                f"[Previous equation](../results/formula-shared-{side}.json) · "
                f"[Revised equation]({side}.md) · [Holdout audit](../results/audit-{side}.json)",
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
    sbp = study["men"]["audit"]["extremes"]["7"]
    ends = [sbp[key] for key in ("low", "high")]
    swapped = sum(band["deltas"]["one"]["changed_pairs"] for band in ends)
    joint = sum(band["deltas"]["small"]["changed_pairs"] for band in ends)
    pairs = sum(band["pairs"] for band in ends)
    sections.extend(
        [
            "## What if we change just one curve?",
            "Replace one term of the previous equation with its revised contribution. Leave "
            "every other contribution fixed, including related ratios. Reuse exactly the same "
            "pairs as above. The changed count includes ties gained or lost. This isolates "
            "the effect of replacing a term, without retraining or changing anyone’s measurements.",
            f"For example, replacing systolic pressure alone changed {swapped:,} of {pairs:,} "
            f"internal comparisons at the two ends. Replacing all the curves changed {joint:,} "
            "of those same comparisons. A change in the whole panel can come from other tests.",
        ]
    )
    for side in SIDES:
        for which, label in [("audit", "Internal"), ("later", "Later")]:
            sections.append(
                f"<details>\n<summary>{side.title()} · {label} · One curve at a time</summary>\n\n"
                + bands_table(study[side], which, isolated=True)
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
            "differences** despite the many false turns. With the modest signal it gave larger "
            "differences. This check can miss bends between the two endpoints.",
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
