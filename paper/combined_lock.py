"""Bind aggregate outputs to the exact selection, numerical methods and evidence."""

from lwc.combined import HERE, SEL, SIDES, eligible
from lwc.dependencies import method
from lwc.files import RESULTS, ROOT, read_json, sha256
from lwc.inputs import bill, ingredients
from studies.variation.step14 import INPUT_IDS

LOCK = HERE / "lock.json"
NUMERICAL = (
    "lwc/combined",
    "lwc/production",
    "lwc/repeatability",
    "lwc/stability",
    "lwc/year_stability",
    "lwc/spread",
    "lwc/visit_scores",
    "lwc/visit_audit",
    "lwc/profiles/retests:qualified",
    "studies/variation/pairs:repeated",
    "studies/variation/grip:matching_hands bilateral maxima",
    "lwc/profile_reference",
    "lwc/clock_results",
    "lwc/clock_export",
    "lwc/deployment",
    "lwc/personal",
    "studies/reconstruction/alternatives",
    "studies/reconstruction/components",
    "studies/reconstruction/clock",
    "studies/reconstruction/checks",
    "studies/reconstruction/inputs",
    "studies/reconstruction/unified",
    "studies/reconstruction/profiles",
    "studies/reconstruction/paired",
    "studies/reconstruction/database",
    "studies/reconstruction/export",
    "studies/reconstruction/scoring",
    "studies/reconstruction/overlap",
    "studies/reconstruction/validation",
    "studies/reconstruction/age_bias:conceal years ticks",
    "lwc/combined_study",
    "lwc/combined_calibration",
    "lwc/combined_validation",
    "lwc/inputs",
    "lwc/reconstruct",
    "lwc/reference_draws",
    "lwc/reference_map",
    "lwc/reference_ci",
    "lwc/reference:extra_ages exact_older_ages check_survival survival_checks",
    "lwc/shapes",
    "lwc/rank",
    "lwc/splits",
    "lwc/balance",
    "lwc/years",
    "research/resolution",
)


def projection(selection, sex):
    rows = {t["metric"]: t for t in selection["tests"]["rows"]}
    all_tests = rows | {t["metric"]: t for t in selection["tests"]["auxiliary"]}
    parents = [k for k, s in selection["steps"]["14"]["pairs"] if s == sex]
    ids = [k for k in parents if rows[k]["available"]]
    for key in ids:
        r = rows[key]
        inputs = {INPUT_IDS[v] for v in ingredients(key)}
        if inputs != set(r["inputs"] or [key]) or any(
            not all_tests[i]["available"] for i in inputs
        ):
            raise ValueError(f"Unverified ingredient for {key}")
    if sorted(ids) != [v["metric"] for v in eligible(SIDES[sex - 1])]:
        raise ValueError("Steps 12 to 14 do not reproduce the exact terms")
    direct = [t["metric"] for t in eligible(SIDES[sex - 1]) if t["final_coefficient"] > 0]
    from .explorer import input_groups

    fields = bill(direct)
    return {
        "ids": sorted(ids),
        "fields": fields,
        "scored": direct,
        "score_fields": bill(direct),
        "blood_fields": input_groups(fields)["blood"],
    }


def manifest():
    selection = read_json(SEL / "results.json")
    needed = [
        HERE / p for p in ("comparison.json", "weights.json", "masking.json", "finalists.json")
    ]
    needed += [
        HERE / f"{prefix}{side}.json"
        for prefix in ("calibration-", "performance-", "visits-", "")
        for side in SIDES
    ]
    needed += [SEL / name for name in ("curves.jsonl", "results.json", "retests.json")] + [
        ROOT / "lwc/calibrate.c",
        ROOT / "lwc/concordance.c",
    ]
    needed += [HERE / f"{name}-{side}.csv" for name in ("people", "grid") for side in SIDES]
    needed += [HERE.parent / "reconstruction/baseline" / f"{side}.json" for side in SIDES]
    source = read_json(HERE / "comparison.json")["source"]
    for name in ("age-adjustment.json", "formula-primary-men.json", "formula-primary-women.json"):
        assert source[name] == sha256(RESULTS / name)
    from lwc.clock_export import finalists

    if finalists(read_json(HERE / "weights.json")) != read_json(HERE / "finalists.json"):
        raise ValueError("Inconsistent Step 15 or 21 selection")
    return dict(
        method=method(*NUMERICAL),
        sexes={side: projection(selection, i) for i, side in enumerate(SIDES, 1)},
        aggregates={p.relative_to(ROOT).as_posix(): sha256(p) for p in needed},
    )


def verify():
    if read_json(LOCK) != manifest():
        raise ValueError(
            "Different effective methods, selection or outputs. Review the affected calculations."
        )
    print("Verified every active term and underlying reading against Steps 12 to 15 and 21.")


if __name__ == "__main__":
    verify()
