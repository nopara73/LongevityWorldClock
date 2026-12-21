"""Evaluate the primary clock or a comparison score using only the standard library.

Run python -m lwc.score --sex men --fields to see the exact input units.
"""

import argparse
import bisect
import json
import math
from pathlib import Path

from .inputs import FIELDS, bill, compute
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


def contribution(term, value):
    """Evaluate the learned, centered piecewise function. Extrapolation is not offered."""
    lo, hi = term["support"]
    if not math.isfinite(value) or not lo <= value <= hi:
        raise ValueError(f"Metric {term['metric']} is outside the observed range [{lo:g}, {hi:g}]")
    v = math.log(value) if term["log"] else value
    z = (v - term["center"]) / term["scale"]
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
    if not isinstance(values, dict) or set(values) != set(model["fields"]):
        raise ValueError(
            "Supply exactly these measurements in the documented units: "
            + ", ".join(model["fields"])
        )
    for key, x in values.items():
        if type(x) not in (int, float) or not math.isfinite(x):
            raise ValueError(f"Expected a finite number for {key}")
        if key.startswith(("hear", "ac_")):
            continue
        if key == "sri":
            if not -100 <= x <= 100:
                raise ValueError("SRI must be between -100 and 100")
        elif not (x >= 0 if key == "attachment" else x > 0):
            raise ValueError(f"Invalid measurement for {key}")
    if "fev1" in values and any(values["fev1"] > values.get(k, math.inf) for k in ("fev6", "fvc")):
        raise ValueError("FEV1 exceeds the supplied expiratory volume")
    if "fev6" in values and values["fev6"] > values.get("fvc", math.inf):
        raise ValueError("FEV6 exceeds the supplied vital capacity")
    if "sbp" in values and values["sbp"] <= values.get("dbp", 0):
        raise ValueError("Inconsistent blood pressures")
    effects = {}
    for term in model["terms"]:
        k = term["metric"]
        value = compute(k, values, model["sex"])
        effects[k] = contribution(term, value)
    return {"score": math.fsum(effects.values()), "contributions": effects}


def score(sex, values, family="primary"):
    return evaluate(formula(sex, family), values)["score"]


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
    parser.add_argument("--family", choices=("primary", "common"), default="primary")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--fields", action="store_true")
    group.add_argument("--input", type=Path, help="Path to a JSON object of measurements")
    args = parser.parse_args()
    model = formula(args.sex, args.family)
    if args.fields:
        for key in model["fields"]:
            label, unit, _ = FIELDS[key]
            print(f"{key:20} {label} ({unit})")
        return
    try:
        raw = json.loads(args.input.read_text(encoding="utf-8-sig"), object_pairs_hook=parse_values)
        result = evaluate(model, raw)
        if args.family == "primary":
            result["biological_age_years"] = scale_for(args.sex)(result["score"])
    except (OSError, ValueError, OverflowError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
