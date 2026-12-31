"""Build a self-contained, network-independent view of both frozen scores."""

import json
from dataclasses import asdict
from pathlib import Path

from lwc.inputs import DIRECT, ingredients
from lwc.score import input_limits

from .labels import FIELDS, expressions
from .metadata import BASE, TOOL, reader, validate
from .study import LABELS, SIDES

DIR = Path(__file__).resolve().parent
OPERATIONS = {
    93: "friedewald",
    1230: "sampson",
    2719: "vldl",
    36: "ffmi",
    545: "qtc",
    6603: "homa",
    6610: "apri",
    6640: "vai",
    7075: "ratio",
    7077: "fli",
    7082: "mets",
    7083: "tyg_bmi",
    7085: "tyg_whtr",
    7088: "bai",
    7152: "pni",
    7483: "conut",
    27: "bmi",
    7482: "gnri",
    7569: "gnri22",
    32: "ratio",
    103: "ratio10",
    104: "ratio10",
    105: "ratio100",
    129: "ratio100",
    1226: "ratio",
    1276: "acr",
    6629: "ratio",
    6641: "ratio",
    7074: "sum",
    7235: "corrected_ca",
    7414: "difference",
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
    "Body measurements": "height mass waist hip thigh arm calf triceps suprailiac",
    "Heart and circulation": "sbp dbp pulse",
    "Strength and mobility": "grip other_grip",
    "Spirometry": "fev1 fvc pef fev6 fef",
    "Sleep": "sri",
    "Reaction time": "response",
    "Resting ECG": "ecg_rate pr qrs qt axis",
    "Blood count": "hb hct rbc rdw wbc lymphocytes lymph_pct monocytes mono_pct neutrophils platelets",
    "Blood chemistry": "glucose serum_tg hdl tc creatinine bun urate albumin total_protein alp ggt alt ast bili ldh calcium chloride sodium potassium bicarb magnesium phosphorus iron tibc",
    "Fasting tests": "fpg insulin tg",
    "Other blood tests": "ferritin folate b12 vitd hcy crp esr inr pt pth tsh apoa1 ogtt a1c c_peptide",
    "Urine": "urine_albumin urine_creatinine specific_gravity morning_albumin",
}


# Render help from the actual inputs, never from assumptions about a sex-specific panel.
TIPS = {
    "a1c": "Use HbA1c as a percentage of total hemoglobin.",
    "alt": "Use ALT activity from your blood chemistry panel.",
    "apoa1": "Use apolipoprotein A-I. HDL cholesterol is a different test.",
    "ast": "Use AST activity from your blood chemistry panel.",
    "axis": "Use the QRS axis in degrees from the resting ECG. Negative angles are possible.",
    "b12": "Use the serum vitamin B12 concentration.",
    "bicarb": "Use total carbon dioxide on a chemistry panel, often labeled bicarbonate.",
    "bili": "Use total bilirubin, including both direct and indirect bilirubin.",
    "bun": "Use blood urea nitrogen. A urea report needs conversion.",
    "c_peptide": "Enter serum C-peptide in nmol/L.",
    "ecg_rate": "Use the heart rate from the ECG that supplied the QT interval.",
    "fef": "Use the average flow between 25% and 75% of FVC from baseline spirometry.",
    "ferritin": "Use serum ferritin. The value in µg/L is the same as in ng/mL.",
    "fev6": "Enter the volume expired in the first six seconds of baseline spirometry.",
    "folate": "Use serum folate. Red cell folate is a different test.",
    "fpg": "Use plasma glucose after an overnight fast.",
    "hcy": "Use the total homocysteine concentration.",
    "hip": "Keep the tape level around the widest part of your buttocks.",
    "inr": "Use the normalized ratio on the coagulation report, without units.",
    "insulin": "Use insulin measured after an overnight fast.",
    "ldh": "Use total lactate dehydrogenase activity.",
    "lymph_pct": "Use the percentage of white cells that are lymphocytes.",
    "magnesium": "Use serum magnesium.",
    "mono_pct": "Use the percentage of white cells that are monocytes.",
    "monocytes": "Use the absolute monocyte count from the differential.",
    "morning_albumin": "Use the albumin concentration in your first urine sample on waking.",
    "neutrophils": "Use the absolute neutrophil count from the differential.",
    "ogtt": "Use the two-hour plasma glucose result from a 75 g oral glucose tolerance test.",
    "other_grip": "Use the best valid effort from the other hand in the same grip session.",
    "phosphorus": "Use serum inorganic phosphorus.",
    "platelets": "Use your platelet count in thousands per microlitre.",
    "potassium": "Use the potassium concentration from a chemistry panel.",
    "pr": "Use the PR interval on a resting ECG.",
    "pt": "Use prothrombin time in seconds. INR is a separate result.",
    "pth": "Use an intact parathyroid hormone assay.",
    "qrs": "Use QRS duration in milliseconds from a resting ECG.",
    "qt": "Use the uncorrected QT in milliseconds on a resting ECG. QTc already includes a correction.",
    "sodium": "Use the sodium concentration from a chemistry panel.",
    "specific_gravity": "Enter the unitless urine specific gravity as printed, including the decimal point.",
    "sri": "Use the Sleep Regularity Index from consecutive days of wrist recordings. A general sleep score cannot substitute.",
    "suprailiac": "Use a skinfold caliper just above the iliac crest.",
    "tc": "Use total cholesterol.",
    "tg": "Use triglycerides after an overnight fast.",
    "serum_tg": "Use the triglyceride result on a routine chemistry panel. No verified fast is required for this reading.",
    "response": "Use the mean time to press a key after a visual cue. Skip 10 practice trials. Of the next 40, average at least 20 responses strictly between 50 and 750 ms.",
    "tsh": "Use serum thyroid-stimulating hormone (TSH). One µIU/mL equals one mIU/L.",
    "tibc": "Use total iron-binding capacity.",
    "total_protein": "Use the total protein concentration from your blood chemistry panel.",
    "triceps": "Use calipers on the back of the right upper arm at the midpoint between shoulder and elbow.",
    "vitd": "Use total 25-hydroxyvitamin D in nmol/L.",
    "dbp": "Use the lower number, averaged over the same readings as systolic pressure.",
    "pulse": "While seated at rest, count beats at the wrist for 30 seconds and double the count. Use the pulse count here. The ECG and automated cuff readings can differ.",
    "grip": "Use the strongest valid effort from either hand on a handgrip dynamometer. Test both hands and record the maximum in kg of force.",
    "fvc": "Use the largest valid volume from your baseline spirometry, before a bronchodilator. Use the same test session as FEV₁.",
    "hb": "Use the hemoglobin concentration from your complete blood count.",
    "hct": "Hematocrit is the fraction of blood made up of red cells. For 0.42 L/L, enter 42% or switch to L/L.",
    "rbc": "Use the red blood cell count from the same blood draw as your hematocrit.",
    "wbc": "Use your total white blood cell count.",
    "lymphocytes": "Use the absolute lymphocyte count from the same blood count. A percentage has different units.",
    "iron": "Use serum iron. Ferritin and transferrin saturation are different tests.",
    "chloride": "Use serum chloride. The number is the same in mEq/L and mmol/L.",
    "creatinine": "Use the creatinine concentration in blood serum.",
    "urate": "Look for uric acid or urate on your blood report.",
    "hdl": "Use HDL cholesterol. LDL and total cholesterol have their own values.",
    "ggt": "Look for GGT or gamma-GT in units per litre. If the report gives only a limit, leave this blank.",
    "alp": "Use total ALP activity in serum.",
    "calcium": "Use unadjusted total calcium from the same blood sample as albumin.",
    "sbp": "Average the upper number across two or three seated readings from one visit.",
    "fev1": "Best one-second volume before bronchodilator. Use the actual volume in litres or millilitres.",
    "crp": "Choose the unit on your CRP report. A result like “below 3” gives a limit. You need a measured concentration.",
    "esr": "Use the one-hour sedimentation rate in mm/h. Enter 0 only for a measured zero. Modern assays may differ from the study method.",
    "glucose": "Use the glucose result from a routine serum chemistry panel. No fast is required.",
    "waist": "Measure level with the top of the right hip bone after a normal breath out.",
    "thigh": "Measure the right thigh halfway from the groin crease to just above the kneecap, with most weight on the left leg.",
    "pef": "Use your best peak expiratory flow before bronchodilator, from a peak flow meter or spirometer. Check the units on your report.",
    "calf": "Sit with your feet on the floor. Move the tape up and down the right calf to find the largest circumference. Keep it perpendicular to the lower leg.",
    "arm": "Measure around the middle of the relaxed right upper arm, halfway between shoulder and elbow.",
    "height": "Measure standing height without shoes against a vertical surface. Use the measured height, even for calculations that also use weight.",
    "mass": "Weigh yourself in light clothing on a firm surface.",
    "rdw": "Use RDW-CV in percent. RDW-SD in fL measures something different.",
    "albumin": "Enter the concentration from your blood chemistry panel.",
    "urine_albumin": "Use a measured concentration. A ratio in mg/g or a detection limit won’t work here.",
    "urine_creatinine": "Use the measured creatinine concentration from the same spot sample as urine albumin. Leave this blank if you only know a limit.",
}


def calculation(k, sex):
    fields = ingredients(k)
    op = OPERATIONS[k] if k in OPERATIONS or k not in DIRECT else "identity"
    term = dict(fields=fields, op=op)
    if k not in DIRECT:
        term["expression"] = expressions(sex)[k]
    if k == 7482:
        term["divisor"] = 4 if sex == 1 else 2.5
    if k == 7079:
        term["offset"] = 65 if sex == 1 else 58
    if k == 36:
        term["intercept"] = 64 if sex == 1 else 76
    if k == 6640:
        term["male"] = sex == 1
    return term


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
                    **calculation(k, f["sex"]),
                    "tail_counts": {edge: checks[edge]["pairs"] for edge in ("low", "high")},
                    "contributors": {
                        edge: checks[edge]["edge_contributors"] for edge in ("low", "high")
                    },
                }
            )
        for group, keys in GROUPS.items():
            subset = [key for key in keys.split() if key in f["fields"]]
            if subset:
                label = "Peak flow" if subset == ["pef"] else group
                levels[label] = subset
        if sorted(k for keys in levels.values() for k in keys) != sorted(f["fields"]):
            raise ValueError("Define each displayed field in exactly one group")
        n = rec["audit"]["verified"]["complete"]
        measured = rec["audit"]["measured"]
        if n and measured.get("estimates", {}).get("small", {}).get("lo") is not None:
            estimate = measured["estimates"]["small"]
            note = (
                f"Among {n:,} {side} with every reading, the score ranked "
                f"{estimate['c']:.1%} of comparable pairs correctly "
                f"(95% interval {estimate['lo']:.1%}–{estimate['hi']:.1%})."
            )
        elif n:
            note = f"Only {n:,} complete profiles were available. We could not estimate accuracy with uncertainty."
        else:
            note = (
                "No participant in the internal test had all the inputs measured together. "
                "The accuracy of the full equation is unknown."
            )
        k, count, _ = study.least_observed(side)
        if k == 1064:
            note += f" Only {count} {side} had prothrombin time measured at the training visit."
        if side == "women":
            note += " Do not use this estimate during pregnancy."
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


# Display order for the equations, worked examples and calculator.
EQUIPMENT = {
    "pressure": ("BP cuff", "🩺", "sbp dbp"),
    "watch": ("Pulse timer", "⌚", "pulse"),
    "ecg": ("Resting ECG", "📈", GROUPS["Resting ECG"]),
    "tape": ("Tape measure", "📏", "height waist hip thigh arm calf"),
    "caliper": ("Skinfold calipers", "🗜️", "triceps suprailiac"),
    "scale": ("Body scale", "⚖️", "mass"),
    "grip": ("Grip meter", "✊", "grip other_grip"),
    "spirometer": ("Spirometry", "💨", GROUPS["Spirometry"]),
    "reaction": ("Visual reaction test", "👁️", "response"),
    "sleep": ("Sleep tracker", "💤", "sri"),
    "blood": (
        "Blood tests",
        "🩸",
        " ".join(
            GROUPS[k]
            for k in ("Blood count", "Blood chemistry", "Other blood tests", "Fasting tests")
        ),
    ),
    "urine": ("Urine tests", "🧪", GROUPS["Urine"]),
}


def input_groups(fields):
    """Place every required reading in exactly one equipment group."""
    groups = {}
    for tool, (_, _, members) in EQUIPMENT.items():
        keys = [k for k in members.split() if k in fields]
        if keys:
            groups[tool] = keys
    if sorted(k for keys in groups.values() for k in keys) != sorted(fields):
        raise ValueError("Each input must belong to exactly one equipment group")
    return groups


def supplies(models):
    """Show equipment shared by the two panels separately from any extras."""
    fields = {k for model in models.values() for k in model["fields"]}
    owners = {"both": [], "men": [], "women": []}
    for icon, keys in input_groups(fields).items():
        title = EQUIPMENT[icon][0]
        if keys == ["pef"]:
            title = "Peak flow meter"
        using = [side for side in SIDES if set(keys).intersection(models[side]["fields"])]
        key = "both" if len(using) == 2 else using[0]
        owners[key].append(
            f'<li><svg aria-hidden="true"><use href="#icon-{icon}"/></svg><span>{title}</span></li>'
        )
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
