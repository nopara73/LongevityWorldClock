"""Build a self-contained, network-independent view of both frozen scores."""

import json
from dataclasses import asdict
from pathlib import Path

from lwc.inputs import DIRECT, FIELDS, ingredients
from lwc.score import input_limits

from .metadata import BASE, TOOL, reader, validate
from .study import LABELS, SIDES

DIR = Path(__file__).resolve().parent
OPERATIONS = {
    31: "ratio",
    83: "ratio",
    570: "troponin",
    2489: "ratio",
    6638: "absi",
    6639: "conicity",
    7052: "wwi",
    118: "acr",
    6626: "tyg",
    6628: "arm",
    7048: "ratio",
    7079: "lap",
    7084: "tyg_waist",
}
GROUPS = {
    "Examination": "height mass waist sbp thigh arm triceps",
    "Spirometry": "fev1 fvc pef fef",
    "Blood": "fpg tg glucose a1c rdw albumin cystatin crp esr tnt apob apoa1",
    "Spot urine": "urine_albumin urine_creatinine",
}


# Render help from the actual inputs, never from assumptions about a sex-specific panel.
TIPS = {
    "sbp": "Use the average of two or more seated systolic readings from one visit.",
    "fev1": "Best one-second volume before bronchodilator. Enter the volume, not a percentage of the predicted value.",
    "crp": "Choose the unit on your CRP report. The calculator converts mg/dL to mg/L.",
    "esr": "Use the one-hour sedimentation rate in mm/h. The clock uses historical measurements. Modern assays may differ.",
    "glucose": "Serum glucose from a chemistry panel. Fasting is optional.",
    "waist": "Measure level with the top of the right hip bone after a normal breath out.",
    "thigh": "Measure the right thigh halfway from the groin crease to just above the kneecap, with most weight on the left leg.",
    "pef": "Best flow before bronchodilator. Check whether your report uses L/min or L/s.",
    "fef": "FEF₂₅–₇₅ is the average flow over the middle half of the exhalation.",
    "fpg": "Use fasting plasma glucose from the same draw as triglycerides.",
    "tg": "Use fasting triglycerides from the same draw as glucose.",
    "arm": "Measure around the middle of the relaxed right upper arm, halfway between shoulder and elbow.",
    "triceps": "Use skinfold calipers on a vertical fold at the back of the same arm, level with the tape measurement. Enter millimetres.",
    "a1c": "Use HbA1c in percent.",
    "height": "Stand straight without shoes.",
    "mass": "Weigh yourself in light clothing on a firm surface.",
    "tnt": "Use high-sensitivity cardiac troponin T in ng/L. Readings below 6 share the same value.",
    "apob": "Use apolipoprotein B in mg/dL.",
    "apoa1": "Use apolipoprotein A-I in mg/dL.",
    "rdw": "Use RDW-CV in percent. RDW-SD in fL measures something different.",
    "albumin": "Enter the concentration from your blood chemistry panel.",
    "urine_albumin": "Enter the concentration. A ratio in mg/g won’t work here.",
    "urine_creatinine": "Use the same urine sample as for albumin. The calculator computes the ratio.",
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
                    "op": OPERATIONS[k] if k in OPERATIONS or k not in DIRECT else "identity",
                    **({"offset": 65 if side == "men" else 58} if k == 7079 else {}),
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


def supplies(models):
    """Show equipment shared by the two panels separately from any extras."""
    by_kit = {
        "spirometer": ("Spirometry", GROUPS["Spirometry"]),
        "blood": ("Blood tests", GROUPS["Blood"]),
        "urine": ("Urine tests", GROUPS["Spot urine"]),
        "pressure": ("Blood pressure", "sbp"),
        "tape": ("Tape measure", "height waist thigh arm"),
        "scale": ("Body scale", "mass"),
        "calipers": ("Skinfold calipers", "triceps"),
    }
    owners = {"both": [], "men": [], "women": []}
    for icon, (title, inputs) in by_kit.items():
        using = [side for side in SIDES if set(inputs.split()).intersection(models[side]["fields"])]
        if not using:
            continue
        key = "both" if len(using) == 2 else using[0]
        owners[key].append(
            f'<li><svg aria-hidden="true"><use href="#icon-{icon}"/></svg><span>{title}</span></li>'
        )
    for model in models.values():
        if set(model["fields"]) - {k for _, group in by_kit.values() for k in group.split()}:
            raise ValueError("Missing equipment on the calculator welcome screen")
    groups = []
    for key, items in owners.items():
        if items:
            heading = "For everyone" if key == "both" else f"{key.title()} also need"
            groups.append(
                f'<section class="{key}" style="--items:{len(items)}"><h2>{heading}</h2>'
                f"<ul>{''.join(items)}</ul></section>"
            )
    return "".join(groups)


def render(out, info, study):
    validate(info)
    models = payload(study)
    data = json.dumps(models, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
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
        "@@SUPPLIES@@": supplies(models),
    }.items():
        if token not in body:
            raise ValueError(f"Missing placeholder {token}")
        body = body.replace(token, replacement)
    out.mkdir(parents=True, exist_ok=True)
    path = out / TOOL
    path.write_text(body, encoding="utf-8", newline="\n")
    return path
