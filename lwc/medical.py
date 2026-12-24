"""Step 13. Compare the winning mortality shape to an external expectation.

Never rescue a rejected result by picking another direction, bend or sample.
The cited evidence states which interpretation is credible, not an optimal value.
"""

from .age import counts
from .files import RESULTS, lines, read_json, write_json


def expectations():
    records = lines("medicine")
    rules = {r["metric"]: r for r in records}
    if len(rules) != len(records):
        raise ValueError("Duplicate clinical expectation")
    for k, r in rules.items():
        if r["expected"] not in (
            ["unclear"],
            ["range"],
            ["high"],
            ["low"],
            ["high", "tails"],
            ["low", "tails"],
        ):
            raise ValueError(f"Unknown expectation {k}")
        if (
            not r["sources"]
            or not all(x.startswith("https://") for x in r["sources"])
            or not r["reason"]
        ):
            raise ValueError(f"Unsourced expectation {k}")
    return rules


def interpretation(row, rule, *, strict=False):
    if not row["predicts"]:
        return False, "Step 12 did not establish a mortality signal."
    expected = rule["expected"]
    actual = row["direction"]
    if expected == ["unclear"]:
        return False, "No general direction or range could be justified for this protocol."
    if actual in ("high", "low"):
        if expected == ["range"]:
            lo, hi = row["plateaus"]
            if (actual == "high" and lo >= row["median"]) or (
                actual == "low" and hi <= row["median"]
            ):
                return (
                    True,
                    "Only one side worsened. The best score is shared with the middle of the distribution.",
                )
            return False, "The score favors an extreme where the evidence calls for a range."
        if actual not in expected:
            return False, "The observed direction conflicts with the external evidence."
        return True, "The overall ordering agrees with the expected adverse direction."
    if actual not in ("tails", "middle"):
        return False, "No interpretable ordering."
    # Distinguish a turn with evidence on both sides from a small or
    # poorly supported hook. Never move the turn to rescue a result.
    left, right = row["arms"]
    supported = [bool(a and a["supported"]) for a in (left, right)]
    if all(supported):
        if actual == "middle":
            return False, "Both sides favor the extremes over the middle."
        if "tails" not in expected and "range" not in expected:
            return (
                False,
                "The two observed adverse extremes conflict with a one-direction expectation.",
            )
        return (
            True,
            "Both sides support higher risk away from the trough. Its location is uncertain.",
        )
    if strict:
        return False, "The stricter check requires clear evidence on both sides of a turn."
    if not any(supported):
        return False, "Neither side of the fitted turn has a clear ordering on its own."
    # A single supported direction can stand only on its own clinical
    # merits. Check the end-to-end ordering and the extent of the arm.
    # A range-only expectation cannot be met with only one supported arm.
    j = supported.index(True)
    arm = row["arms"][j]
    if arm["adverse"] not in expected:
        return (
            False,
            "The supported side alone does not match the expected direction or establish a range.",
        )
    if (j == 0 and row["bend"] < row["median"]) or (j == 1 and row["bend"] > row["median"]):
        return False, "The supported direction covers only an outer part of the distribution."
    low, high = row["curve"]["coefficients"][0], row["curve"]["coefficients"][-1]
    if (low - high) * (1 if arm["adverse"] == "low" else -1) <= 0:
        return False, "The other end of the curve reverses the overall ordering."
    return True, (
        "The supported side spans the median and agrees with the expected ordering. "
        "The other tail is unresolved. The bend is not a target."
    )


def adjudicate(tests, rules, *, strict=False):
    screened = []
    for r in tests:
        k = r["metric"]
        if k not in rules:
            raise ValueError(f"Missing clinical rationale for {k}")
        passed, reason = interpretation(r, rules[k], strict=strict)
        screened.append({**r, "pass": passed, "medical_reason": reason})
    return {"summary": counts(screened, lambda r: r["pass"]), "tests": screened}


def connected(tests, frame, x):
    """Mark unconnected components, without looking at mortality comparisons.

    Apply the common-protocol decisions first. A cohort need not participate
    elsewhere. Its measurements do need an observed path to other predictors
    to estimate joint correlations. Never invent an edge for an isolated test.
    """
    import numpy as np
    from scipy.sparse.csgraph import connected_components

    from .inputs import REPLACED, panel_ids

    groups = []
    for sex in (1, 2):
        keys = panel_ids(tests, sex)
        seen = x.loc[frame.sex.eq(sex), keys].notna().to_numpy(dtype=np.int64)
        overlap = seen.T @ seen
        n, labels = connected_components(overlap >= 2, directed=False)
        if (overlap.diagonal() < 2).any():
            raise ValueError("Winner lacks development observations")
        components = [sorted(k for j, k in enumerate(keys) if labels[j] == g) for g in range(n)]
        components.sort(key=lambda indices: (-len(indices), indices))
        main = set(components[0])
        if len(components) > 1 and len(main) == len(components[1]):
            raise ValueError("Separate panels of the same size need review")
        for row in tests:
            if row["sex"] == sex and row["pass"]:
                k = row["metric"]
                row["separate"] = k not in main and REPLACED.get(k, [k])[0] not in main
        groups.append(dict(sex=sex, main=components[0], separate=components[1:]))
    return groups


def run():
    from .splits import sample

    evidence = read_json(RESULTS / "mortality.json")
    rules = expectations()
    result = adjudicate(evidence["tests"], rules)
    result["overlap"] = connected(result["tests"], *sample("development", joint=True)[:2])
    write_json(RESULTS / "screening.json", result)
    print(result["summary"])


if __name__ == "__main__":
    run()
