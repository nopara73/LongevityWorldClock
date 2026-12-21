"""Build a self-contained, network-independent view of both frozen scores."""

import json
from dataclasses import asdict
from pathlib import Path

from lwc.inputs import DIRECT, FIELDS, ingredients
from lwc.score import input_limits

from .metadata import BASE, TOOL, reader, validate
from .study import LABELS, SIDES

DIR = Path(__file__).resolve().parent
OPERATIONS = {83: "ratio", 118: "acr", 7048: "ratio"}
GROUPS = {
    "Examination": "sbp waist thigh",
    "Spirometry": "fev1 fvc pef fef",
    "Blood": "fpg a1c rdw albumin cystatin crp",
    "Spot urine": "urine_albumin urine_creatinine",
}


# Render help from the actual inputs, never from assumptions about a sex-specific panel.
TIPS = {
    "waist": "Measure level with the top of the right hip bone after a normal breath out.",
    "thigh": "Measure the right thigh halfway from the groin crease to just above the kneecap, with most weight on the left leg.",
    "pef": "Use the baseline peak flow before bronchodilator. Check L/min versus L/s.",
    "fef": "FEF₂₅–₇₅ is the average flow over the middle half of the exhalation.",
    "fpg": "Use fasting plasma glucose.",
    "rdw": "Use RDW-CV in percent. RDW-SD in fL measures something different.",
    "albumin": "Use serum albumin here.",
    "urine_albumin": "Enter both concentrations from the same spot urine sample.",
    "urine_creatinine": "The calculator works out the albumin-to-creatinine ratio.",
}


def payload(study):
    result = {}
    for side in SIDES:
        rec = study[side]
        terms = []
        levels = {}
        f = rec["formula"]
        for t in f["terms"]:
            k = t["metric"]
            name, unit = LABELS[k][1:]
            checks = rec["audit"]["extremes"][str(k)]
            terms.append(
                {
                    **t,
                    "name": name,
                    "unit": unit,
                    "fields": ingredients(k),
                    "op": "identity" if k in DIRECT else OPERATIONS[k],
                    "tail_counts": {edge: checks[edge]["pairs"] for edge in ("low", "high")},
                    "contributors": {
                        edge: checks[edge]["edge_contributors"] for edge in ("low", "high")
                    },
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
            estimate = rec["audit"]["measured"]["estimates"]["small"]
            note = (
                f"Among {n:,} {side} with every reading, the score ranked "
                f"{estimate['c']:.1%} of comparable pairs correctly "
                f"(95% interval {estimate['lo']:.1%}–{estimate['hi']:.1%})."
            )
        else:
            note = (
                "No participant in the internal test had all the inputs measured together. "
                "The accuracy of the full equation is unknown."
            )
        result[side] = dict(
            fields={k: FIELDS[k][:2] for k in f["fields"]},
            limits={k: input_limits(k) for k in f["fields"]},
            terms=terms,
            example=rec["example"],
            groups=levels,
            tips={k: TIPS[k] for k in f["fields"]},
            note=note,
            scale=asdict(rec["scale"]),
        )
    return result


def render(out, info, study):
    validate(info)
    data = json.dumps(payload(study), ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    data = data.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    body = (DIR / "explorer.html").read_text(encoding="utf-8")
    for token, replacement in {
        "@@STYLES@@": (DIR / "calculator.css").read_text(encoding="utf-8"),
        "@@INTERACTION@@": (DIR / "calculator.js").read_text(encoding="utf-8"),
        "@@READER@@": reader(info),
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
