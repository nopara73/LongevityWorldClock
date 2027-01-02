"""Publish only the fit parameters, nonidentifying lookup tables and aggregate checks."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from studies.reconstruction.frozen import HERE as BASELINE

from .combined import HERE, SEL, SIDES, curves
from .combined_study import save
from .files import read_json, sha256
from .inputs import bill, ingredients

ESTIMATORS = {
    "1": "mean",
    "12": "observed",
    "4": "rms",
    "3": "discount",
    "15": "calibrated",
    "17": "overlap",
    "18": "individual",
    "19": "year_stability",
    "16": "score",
}


def equation(out, sex, weights):
    from .deployment import projection

    side = SIDES[sex - 1]
    fit = read_json(out / f"calibration-{sex}.json")
    keys = fit["metrics"]
    approved = [k for k, s in read_json(SEL / "results.json")["steps"]["14"]["pairs"] if s == sex]
    terms_by_id = {t["metric"]: t for t in weights[side]}
    if approved != keys:
        raise ValueError("Panel differs from selection")
    labels = {r["metric"]: r["name"] for r in read_json(SEL / "retests.json")["rows"]}
    weights[side] = [terms_by_id.get(k, dict(metric=k, name=labels[k])) for k in keys]
    discount = 1 / (np.asarray(fit["overlap"]) ** 2).sum(1)
    terms = []
    for i, k in enumerate(keys):
        t = weights[side][i]
        t.update(
            multiplier=fit["multipliers"][i],
            calibration_pairs=fit["calibration_pairs"][i],
            discount=float(discount[i]),
            repeatability=fit["repeatability"][i],
            individual_factor=fit["repeatability"][i] / fit["scale_r"],
            stability_factor=fit["stability"][i],
            spread_factor=fit["spread"]["factors"][i],
            gap_count=fit["spread"]["measured"][i],
            mean_gap=fit["spread"]["measured_gaps"][i],
            influence_before=fit["spread"]["before"]["influence"][i],
            influence_after=fit["spread"]["after"]["influence"][i],
            retest_pairs=fit["retests"][i]["all"]["n"],
            final_coefficient=fit["coefficients"][i],
        )
        c = curves()[k, sex]
        terms.append(
            dict(
                **t,
                inputs=ingredients(k),
                month=c["month"],
                bounds=c["limits"],
                minimum=c["minimum"],
                capacity=c["capacity"],
            )
        )
    active = projection(fit)
    if active != read_json(out / f"fit-{sex}.json"):
        raise ValueError("Deployment must use the frozen positive weights")
    fields = bill(active["metrics"])
    portable = read_json(out / f"portable-{sex}.json")
    if not set(portable["fields"]) <= set(fields):
        raise ValueError("Unexpected reconstruction predictor")
    result = dict(
        side=side,
        terms=terms,
        fields=fields,
        score_fields=fields,
        ignored_fields=sorted(set(bill(keys)) - set(fields)),
        training=fit["training"],
        measured=fit["measured"],
        overlap=fit["overlap"],
        reconstruction=portable,
        **read_json(out / f"reference-{sex}.json"),
    )
    save(HERE / f"{side}.json", result)
    save(HERE / f"calibration-{side}.json", fit)
    for filename in ("people", "grid"):
        data = pd.read_csv(out / f"{filename}-{sex}.csv")
        data.to_csv(HERE / f"{filename}-{side}.csv", index=False, lineterminator="\n")


def compare(report):
    result = {}
    for stage in ("audit", "later"):
        row = report[stage]

        def delta(key, row=row):
            return [row["deltas"][key][k] for k in ("diff", "lo", "hi")]

        models = {}
        for i, label in ESTIMATORS.items():
            estimate = row["estimates"][label]
            change = [0.0, 0.0, 0.0] if i == "1" else delta(label + "-mean")
            models[i] = [estimate[k] for k in ("c", "lo", "hi")] + change
        result[stage] = dict(
            n=row["n"],
            deaths=row["deaths"],
            pairs=row["pairs"],
            contributors=row["contributors"],
            models=models,
            vs_calibrated=delta("score-calibrated"),
        )
    return result


def uncertainty(masks):
    lines = [
        "# What changed when we restored hidden measurements?",
        "",
        "We hid half the available groups of readings in each eligible 2015–18 US survey record. We kept shared ingredients together. Each comparison uses the same people before and after restoring the readings. Nobody had a complete panel, even after the reveal.",
        "",
        "The local version borrows from other sampling units’ visible readings. The second version uses the development reference procedures without a local comparison sample. The calculator has to work under that second condition. Neither check establishes performance for a new assay.",
        "",
        "## Hidden contributions to the mortality score",
        "",
        "We can calculate the contribution of each hidden result directly. Coverage counts how often the middle 95% of the model’s possible contributions contained that value. The error is the mean absolute difference in mortality score units for the sum of the hidden terms.",
        "",
        "| Available data | Panel | Usable / attempted | Hidden terms | Error | Coverage |",
        "|---|---|---:|---:|---:|---:|",
    ]

    def label(m):
        return (
            ("Local sample" if m["sample"] == "combined" else "No local sample")
            + " | "
            + m["sex"].title()
        )

    for m in masks:
        lines.append(
            f"| {label(m)} | {m['n']:,} / {m['attempted']:,} | {m['hidden']:,} | {m['mae']:.5f} | {m['coverage']:.1%} |"
        )
    lines.extend(
        [
            "",
            "## Reference years",
            "",
            "The clock converts each possible score to years and averages those ages. We also tried converting the mean score just once. Both columns measure absolute error against the richer record’s mean age. The last columns give the coverage and average width of the clock’s central 90% range. A wide range can cover most results while leaving a large error for one person.",
            "",
            "| Available data | Panel | Average ages | Convert once | Coverage | Width in years |",
            "|---|---|---:|---:|---:|---:|",
        ]
    )
    for m in masks:
        a = m["years"]["all"]
        lines.append(
            f"| {label(m)} | {a['mae']:.2f} | {a['other_mae']:.2f} | {a['coverage']:.1%} | {a['width']:.1f} |"
        )
    lines.extend(
        [
            "",
            "## Where bias remains",
            "",
            "A positive change means the estimate rose after we restored readings. Groups are defined by each version’s initial estimate. Their membership can differ. A small overall shift can hide substantial errors at the extremes. Results over 79 rely on extrapolation.",
            "",
            "| Available data | Panel | All | Lowest tenth | 35 to under 45 | Highest tenth |",
            "|---|---|---:|---:|---:|---:|",
        ]
    )
    for m in masks:
        row = " | ".join(
            f"{m['years'][k]['shift']:+.2f}" for k in ("all", "lowest", "middle", "highest")
        )
        lines.append(f"| {label(m)} | {row} |")
    lines.extend(
        [
            "",
            "A profile needs a valid value for every term. If no compatible profile exists before or after the reveal, we count the attempt and omit the comparison. [All results](masking.json) · [Methods](README.md#score-a-partial-record) · [Mortality validation](../../docs/performance.md)",
            "",
        ]
    )
    return "\n".join(lines)


def panel(weights, key):
    kept, omitted = [], []
    for sex, side in enumerate(SIDES, 1):
        for t in weights[side]:
            if t[key] < 0 or not np.isfinite(t[key]):
                raise ValueError("Invalid term weight")
            rows = kept if t[key] > 0 else omitted
            rows.append([t["metric"], sex])
    return dict(
        pairs=sorted(kept),
        zero=sorted(omitted),
        count=[sum(s == i for _, s in kept) for i in (1, 2)] + [len({k for k, _ in kept})],
        readings={side: bill(k for k, s in kept if s == i) for i, side in enumerate(SIDES, 1)},
    )


def finalists(weights):
    """Separate the Step 15 repeatability screen and the Step 21 final weights."""
    earlier = panel(weights, "stability_factor")
    final = panel(weights, "final_coefficient")
    if any(p not in earlier["pairs"] for p in final["pairs"]):
        raise ValueError("Step 21 reinstated an excluded term")
    later = [p for p in earlier["pairs"] if p not in final["pairs"]]
    return dict(**final, repeatability=earlier, spread_zero=later)


def publish(out, *, equations_only=False):
    weights = read_json(BASELINE / "weights.json")
    weights["method"] = (
        "Measured-pair calibration, overlap discount, repeatability in biological years and distributed influence"
    )
    weights["sha256"] = {name: sha256(SEL / name) for name in weights["sha256"]}
    for sex in (1, 2):
        equation(out, sex, weights)
    (HERE / "weights.json").write_text(
        json.dumps(weights, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf8",
        newline="\n",
    )
    save(HERE / "finalists.json", finalists(weights))
    if equations_only:
        return
    comparison = dict(source=read_json(BASELINE / "comparison.json")["source"])
    comparison["source"].update(weights["sha256"])
    masks = []
    for sex, side in enumerate(SIDES, 1):
        report = read_json(out / f"performance-{sex}.json")
        save(HERE / f"performance-{side}.json", report)
        save(HERE / f"visits-{side}.json", read_json(out / f"visits-{sex}.json"))
        comparison[side] = compare(report)
        for mode, label in (("masked", "combined"), ("offline", "offline")):
            data = read_json(out / f"{mode}-{sex}.json")
            masks.append(data | dict(sample=label, sex=side, people=data["n"]))
    save(HERE / "masking.json", dict(coverage=masks))
    (HERE / "uncertainty.md").write_text(uncertainty(masks), encoding="utf8", newline="\n")
    save(HERE / "comparison.json", comparison)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--equations-only", action="store_true")
    a = parser.parse_args()
    publish(a.out, equations_only=a.equations_only)
