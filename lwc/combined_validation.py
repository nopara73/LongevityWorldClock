"""Recheck the locked mortality score on the same people."""

import argparse
import json

import numpy as np

from .balance import AgeBalance
from .combined import HERE, SIDES, read_json
from .combined_study import fit, save
from .measure import load
from .rank import compare, pairs


def comparison_rows(report):
    """Report the two calibration variants against the same simple average."""
    rows = {}
    for key, number in (("calibrated", "15"), ("score", "16")):
        estimate = report["estimates"][key]
        delta = report["deltas"][key + "-mean"]
        rows[number] = [
            estimate["c"],
            estimate["lo"],
            estimate["hi"],
            delta["diff"],
            delta["lo"],
            delta["hi"],
        ]
    return rows


def validate(sex, refresh=False):
    f, x, part, _, q, coef, model = fit(sex)
    side = SIDES[sex - 1]
    tr = part == "development"
    adjustment = AgeBalance.fit(f[tr])
    path = HERE / "comparison.json"
    comparison = read_json(path)
    reference = comparison[side]
    result = dict(
        waves={str(w): int(n) for w, n in f[tr].wave.value_counts().items()},
        complete=int(x[tr].notna().all(axis=1).sum()),
    )
    for name in ("audit", "later"):
        a = part == name
        g = f[a]
        scores = dict(
            score=q[a] @ coef,
            mean=q[a].mean(1),
            calibrated=q[a] @ np.array([v["multiplier"] for v in model["terms"]]),
            age=g.exam_age.to_numpy(),
        )
        contrasts = [("score", b) for b in ("mean", "calibrated")]
        report = compare(g, load()[0], scores, [*contrasts, ("calibrated", "mean")])
        report["refitted_age_adjustment"] = pairs(g, adjustment=adjustment).c(scores["score"])
        ref = reference[name]
        assert all(report[k] == ref[k] for k in ("n", "deaths", "pairs", "contributors"))
        np.testing.assert_allclose(
            report["estimates"]["mean"]["c"], ref["models"]["1"][0], atol=1e-10, rtol=0
        )
        rows = comparison_rows(report)
        report["deltas"].pop("calibrated-mean")
        contrast = [report["deltas"]["score-calibrated"][k] for k in ("diff", "lo", "hi")]
        if refresh:
            ref["models"].update(rows)
            ref["vs_calibrated"] = contrast
        else:
            for number, row in rows.items():
                np.testing.assert_allclose(row, ref["models"][number], atol=1e-10, rtol=0)
            np.testing.assert_allclose(contrast, ref["vs_calibrated"], atol=1e-10, rtol=0)
        report.update(
            complete=int(x[a].notna().all(axis=1).sum()),
            observed=float(x[a].notna().mean().mean()),
        )
        print(
            side,
            name,
            report["n"],
            report["estimates"]["score"]["c"],
            reference[name]["models"]["16"][0],
            flush=True,
        )
        result[name] = report
    save(HERE / f"performance-{side}.json", result)
    if refresh:
        path.write_text(json.dumps(comparison, indent=1, allow_nan=False) + "\n", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh-calibration", action="store_true")
    parser.add_argument("sex", nargs="*", type=int)
    args = parser.parse_args()
    for s in args.sex or [1, 2]:
        validate(s, args.refresh_calibration)
