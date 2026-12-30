"""Recheck the locked mortality score and reading budgets on the same people."""

import sys

import numpy as np

from .balance import AgeBalance
from .combined import HERE, SIDES, read_json
from .combined_study import fit, fixed, save
from .inputs import ingredients
from .measure import load
from .rank import compare, pairs


def validate(sex):
    f, x, part, shape, q, coef, model = fit(sex)
    side = SIDES[sex - 1]
    tr = part == "development"
    adjustment = AgeBalance.fit(f[tr])
    budget = read_json(HERE / f"budget-{side}.json")
    reference = read_json(HERE / "comparison.json")[side]
    fields = set(budget["order"][: budget["targets"]["95"]])
    result = dict(
        waves={str(w): int(n) for w, n in f[tr].wave.value_counts().items()},
        complete=int(x[tr].notna().all(axis=1).sum()),
    )
    for name in ("audit", "later"):
        a = part == name
        g = f[a]
        reduced = x[a].copy()
        for k in x:
            if not set(ingredients(k)) <= fields:
                reduced[k] = np.nan
        scores = dict(
            score=q[a] @ coef,
            mean=q[a].mean(1),
            short=fixed(shape, reduced, sex) @ coef,
            calibrated=q[a] @ np.array([v["multiplier"] for v in model["terms"]]),
            age=g.exam_age.to_numpy(),
        )
        report = compare(
            g, load()[0], scores, [("score", b) for b in ("mean", "short", "calibrated")]
        )
        report["refitted_age_adjustment"] = pairs(g, adjustment=adjustment).c(scores["score"])
        for key, n in [("score", "16"), ("mean", "1"), ("calibrated", "15")]:
            np.testing.assert_allclose(
                report["estimates"][key]["c"], reference[name]["models"][n][0], atol=1e-10, rtol=0
            )
        report.update(
            complete=int(x[a].notna().all(axis=1).sum()),
            observed=float(x[a].notna().mean().mean()),
            empty_short=int(reduced.isna().all(axis=1).sum()),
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


if __name__ == "__main__":
    for s in sys.argv[1:] or ["1", "2"]:
        validate(int(s))
