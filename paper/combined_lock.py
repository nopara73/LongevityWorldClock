"""Bind aggregate outputs to the exact selection, numerical methods and evidence."""

from lwc.combined import HERE, SEL, SIDES, eligible
from lwc.dependencies import method
from lwc.files import RESULTS, ROOT, read_json, sha256
from lwc.inputs import bill, ingredients
from studies.variation.step14 import INPUT_IDS

LOCK = HERE / "lock.json"
NUMERICAL = (
    "lwc/combined",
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
    parents = [k for k, s in selection["steps"]["13"]["pairs"] if s == sex]
    ids = [k for k in parents if rows[k]["decision"] == "retain"]
    for key in ids:
        r = rows[key]
        inputs = {INPUT_IDS[v] for v in ingredients(key)}
        if inputs != set(r.get("inputs", [key])) or any(
            all_tests[i]["decision"] != "retain" for i in inputs
        ):
            raise ValueError(f"Unverified ingredient for {key}")
    if sorted(ids) != [v["metric"] for v in eligible(SIDES[sex - 1])]:
        raise ValueError("Step 13 and repeatability do not reproduce the exact terms")
    return {"ids": sorted(ids), "fields": bill(ids)}


def manifest():
    selection = read_json(SEL / "results.json")
    needed = [HERE / p for p in ("comparison.json", "weights.json", "masking.json")]
    needed += [
        HERE / f"{prefix}{side}.json"
        for prefix in ("calibration-", "performance-", "")
        for side in SIDES
    ]
    needed += [SEL / name for name in ("curves.jsonl", "results.json")] + [ROOT / "lwc/calibrate.c"]
    source = read_json(HERE / "comparison.json")["source"]
    for name in ("age-adjustment.json", "formula-primary-men.json", "formula-primary-women.json"):
        assert source[name] == sha256(RESULTS / name)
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
    print("Verified every active term and underlying reading against Steps 13 and 14.")


if __name__ == "__main__":
    verify()
