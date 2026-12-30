"""Score a full or partial profile with the fixed mortality curves.

Run python -m lwc.score --sex men --fields to see the exact input units.
For Python use lwc.combined.score(lwc.combined.instrument(sex), readings).
The functions below preserve the complete-panel interface for the archived
primary and common comparisons, selected explicitly with --family on the CLI.
"""

import argparse
import bisect
import json
import math
import sys
import warnings
from pathlib import Path

from .display import FIELDS
from .inputs import bill, compute
from .years import scale_for

BASE = Path(__file__).resolve().parent.parent / "results"


def formula(sex, family="primary"):
    if sex not in ("men", "women") or family not in ("primary", "common"):
        raise ValueError("Unknown sex or panel")
    path = BASE / f"formula-{family}-{sex}.json"
    model = json.loads(path.read_text(encoding="utf8"))
    if model["sex"] != ({"men": 1, "women": 2}[sex]) or model["family"] != family:
        raise ValueError("Formula header mismatch")
    if sorted(model["fields"]) != bill([term["metric"] for term in model["terms"]]):
        raise ValueError("Incomplete formula")
    return model


def input_limits(key):
    """Mathematical domain and gross unit checks, independent of training extrema.

    The tuple gives a lower bound, whether it is inclusive, and an inclusive upper bound.
    The ten-metre tape check catches unit errors. It is not a reference range.
    """
    if key.startswith(("hear", "ac_")) or key in {"axis", "temp"}:
        return None, True, None
    if key in {"pnn50", "sri", "mono_pct", "lymph_pct"}:
        return 0, True, 100
    if key == "spo2":
        return 0, False, 100
    if key in {
        "esr",
        "head_gap",
        "tnt",
        "animals",
        "mmse",
        "recall",
        "learning",
        "pyuria",
        "basophils",
        "eosinophils",
        "waso",
        "onset_sd",
        "duration_sd",
        "midpoint_sd",
        "response_sd",
    }:
        return 0, True, None
    if key in ("a1c", "hct"):
        return 0, False, 100
    if FIELDS[key][1] == "cm":
        return 0, False, 1000
    return 0, False, None


def contribution(term, value):
    """Use the same bounded continuation as the research fit, even beyond support."""
    if term["log"] and term["metric"] == 135 and value == 0:
        # Zero mm in one hour can be an exact result. Use the right-hand
        # limit of this bounded tail, without inventing a positive reading.
        return term["heights"][0] + term["outward"][0] * term["taper"]
    if not math.isfinite(value) or (term["log"] and value <= 0):
        raise ValueError(f"Invalid value for metric {term['metric']}")
    v = math.log(value) if term["log"] else value
    z = (v - term["center"]) / term["scale"]
    if not math.isfinite(z):
        raise ValueError(f"Cannot standardize metric {term['metric']}")
    t = term["knots"]
    if z < t[0] or z > t[-1]:
        side = 0 if z < t[0] else -1
        d = abs(z - t[side])
        scale = term["taper"]
        return term["heights"][side] + term["outward"][side] * scale * math.tanh(d / scale)
    pos = min(len(t) - 2, bisect.bisect_right(t, z) - 1)
    dx = z - t[pos]
    a, b, c, d = term["pieces"][pos]
    return ((a * dx + b) * dx + c) * dx + d


def evaluate(model, values):
    """Return the score, all contributions and any training ranges exceeded."""
    if not isinstance(values, dict) or set(values) != set(model["fields"]):
        raise ValueError(
            "Supply exactly these measurements in the documented units: "
            + ", ".join(model["fields"])
        )
    for key, x in values.items():
        if type(x) not in (int, float) or not abs(x) <= sys.float_info.max:
            raise ValueError(f"Expected a finite number for {key}")
        low, inclusive, high = input_limits(key)
        if (low is not None and (x < low or (x == low and not inclusive))) or (
            high is not None and x > high
        ):
            raise ValueError(f"Invalid measurement for {key}")
    if "fev1" in values and any(values["fev1"] > values.get(k, math.inf) for k in ("fev6", "fvc")):
        raise ValueError("FEV1 exceeds the supplied expiratory volume")
    if "fev6" in values and values["fev6"] > values.get("fvc", math.inf):
        raise ValueError("FEV6 exceeds the supplied vital capacity")
    if values.get("other_grip", 0) > values.get("grip", math.inf):
        raise ValueError("Other hand maximum cannot exceed best grip")
    if "sbp" in values and values["sbp"] <= values.get("dbp", 0):
        raise ValueError("Inconsistent blood pressures")
    if values.get("total_protein", math.inf) <= values.get("albumin", 0):
        raise ValueError("Total protein must exceed albumin")
    if values.get("lymphocytes", 0) > values.get("wbc", math.inf):
        raise ValueError("Lymphocytes exceed total white cell count")
    if values.get("mono_pct", 0) + values.get("lymph_pct", 0) > 100:
        raise ValueError("White cell percentages cannot total more than 100%")
    effects = {}
    extrapolated = []
    for term in model["terms"]:
        k = term["metric"]
        try:
            value = compute(k, values, model["sex"])
            effects[k] = contribution(term, value)
        except ArithmeticError as error:
            raise ValueError(f"Undefined measurement for metric {k}") from error
        lo, hi = term["support"]
        if not lo <= value <= hi:
            extrapolated.append({"metric": k, "value": value, "support": [lo, hi]})
    return {
        "score": math.fsum(effects.values()),
        "contributions": effects,
        "extrapolated": extrapolated,
    }


def score(sex, values, family="primary"):
    result = evaluate(formula(sex, family), values)
    if result["extrapolated"]:
        ids = ", ".join(str(e["metric"]) for e in result["extrapolated"])
        warnings.warn(f"Extrapolated beyond training data for metric(s) {ids}", stacklevel=2)
    return result["score"]


def biological_age(sex, values):
    """Return unrounded reference years for a complete primary panel."""
    return scale_for(sex)(score(sex, values))


def parse_values(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"Repeated measurement {k}")
        out[k] = v
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sex", choices=("men", "women"), required=True)
    parser.add_argument("--family", choices=("combined", "primary", "common"), default="combined")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--fields", action="store_true")
    group.add_argument("--input", type=Path, help="Path to a JSON object of measurements")
    args = parser.parse_args()
    if args.family == "combined":
        from . import combined

        model = combined.instrument(args.sex)
    else:
        model = formula(args.sex, args.family)
    if args.fields:
        for key in model["fields"]:
            label, unit, _ = FIELDS[key]
            print(f"{key:20} {label} ({unit})")
        return
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8-sig"), object_pairs_hook=parse_values)
        result = combined.score(model, raw) if args.family == "combined" else evaluate(model, raw)
        if args.family == "primary":
            result["biological_age_years"] = scale_for(args.sex)(result["score"])
    except (OSError, ValueError, OverflowError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
