"""Build a self-contained, network-independent view of both frozen scores."""

import json
from dataclasses import asdict
from pathlib import Path

from lwc.inputs import DIRECT, FIELDS, ingredients
from lwc.score import input_limits
from lwc.years import Scale

from .metadata import BASE, TOOL, validate
from .study import LABELS, SIDES, dataset, interval

DIR = Path(__file__).resolve().parent
OPERATIONS = {118: "acr", 6641: "ratio", 7048: "ratio", 7052: "scaled"}
GROUPS = {
    "Examination": "sbp waist thigh mass grip sri fev1 pef attachment",
    "Blood": "fpg a1c rdw albumin cystatin crp",
    "Spot urine": "urine_albumin urine_creatinine",
}


def payload(study):
    result = {}
    for side in SIDES:
        rec = study[side]
        terms = []
        levels = {}
        f = rec["formula"]
        older = dataset("years-shared-" + side)
        if older.pop("sex") != side:
            raise ValueError("Previous reference sex mismatch")
        for t, old in zip(f["terms"], rec["baseline"]["terms"], strict=True):
            k = t["metric"]
            for attr in ("metric", "support", "knots", "scale", "center", "log"):
                if t[attr] != old[attr]:
                    raise ValueError("Overlay requires identical term coordinates")
            name, unit = LABELS[k][1:]
            checks = rec["audit"]["extremes"][str(k)]
            terms.append(
                {
                    **t,
                    "name": name,
                    "unit": unit,
                    "fields": ingredients(k),
                    "op": "identity" if k in DIRECT else OPERATIONS[k],
                    "previous": old,
                    "tail_counts": {edge: checks[edge]["pairs"] for edge in ("low", "high")},
                    "contributors": {
                        edge: checks[edge]["edge_contributors"] for edge in ("low", "high")
                    },
                    "below90": checks["example"]["edge_contributors"] if k == 7 else None,
                }
            )
        for group, keys in GROUPS.items():
            subset = [key for key in keys.split() if key in f["fields"]]
            if subset:
                levels[group] = subset
        if sorted(k for keys in levels.values() for k in keys) != sorted(f["fields"]):
            raise ValueError("Define each displayed field in exactly one group")
        n = rec["audit"]["verified"]["complete"]
        if n:
            estimate = interval(rec["audit"]["measured"]["estimates"]["small"])
            note = f"All inputs measured in {n:,} holdout participants. C-index {estimate} with 95% CI."
        else:
            note = (
                "No man in this study had all the inputs measured together. "
                "The accuracy of the full equation is unknown."
            )
        result[side] = dict(
            fields={k: FIELDS[k][:2] for k in f["fields"]},
            limits={k: input_limits(k) for k in f["fields"]},
            terms=terms,
            example=rec["example"],
            groups=levels,
            note=note,
            previous_version=rec["curves"]["baseline"],
            previous_scale=asdict(Scale(**older)),
            scale=asdict(rec["scale"]),
        )
    return result


def render(out, info, study):
    validate(info)
    data = json.dumps(payload(study), ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    data = data.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    body = (DIR / "explorer.html").read_text(encoding="utf-8")
    for token, replacement in {
        "@@VERSION@@": info["version"],
        "@@BASE@@": BASE,
        "@@KERNEL@@": (DIR / "compute.js").read_text(encoding="utf-8"),
        "@@PAYLOAD@@": data,
    }.items():
        if token not in body:
            raise ValueError(f"Missing placeholder {token}")
        body = body.replace(token, replacement)
    out.mkdir(parents=True, exist_ok=True)
    path = out / TOOL
    path.write_text(body, encoding="utf-8", newline="\n")
    return path
