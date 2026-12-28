"""Observed survival associations. Use the same text for the reviewer and the reader."""

from decimal import ROUND_HALF_UP, Decimal

from .context import COUNTS, names

# Display labels for the browser. The sentence itself identifies the measurement.
LABELS = {
    9: "Resting heart rate (pulse)",
    545: "Corrected QT interval (Bazett)",
    682: "PR interval on resting ECG",
    690: "QRS duration on resting ECG",
    691: "Uncorrected QT interval on resting ECG",
    692: "Frontal QRS axis on resting ECG",
    12: "Blood oxygen saturation at hospital admission",
    36: "Fat-free mass index estimated from waist, height and weight",
    53: "Best handgrip strength",
    75: "Sleep Regularity Index (100 means perfectly regular sleep)",
    83: "FEV₁/FVC before a bronchodilator",
    109: "Serum creatinine",
    111: "Serum sodium",
    112: "Serum potassium",
    113: "Serum chloride",
    115: "Total serum calcium",
    118: "Spot urine albumin-to-creatinine ratio",
    123: "Serum albumin",
    124: "Total serum protein",
    132: "Serum folate",
    133: "Serum magnesium",
    136: "Thyroid-stimulating hormone (TSH)",
    142: "Spot urine specific gravity",
    165: "Visual reaction time",
    864: "Serum urate",
    866: "Animals named in one minute",
    867: "Delayed recall (out of 10 words)",
    868: "Immediate recall (three lists of 10 words)",
    884: "Mini-Mental State Examination (out of 30)",
    958: "Serum glucose without a fasting requirement",
    1091: "Urine white blood cells on microscopy",
    1226: "Total cholesterol divided by HDL cholesterol",
    1235: "Serum triglycerides without a fasting requirement",
    1275: "First-morning urine albumin concentration",
    1561: "Spot urine protein-to-creatinine ratio",
    6636: "Relative fat mass estimated from waist and height",
    6641: "Grip strength divided by body weight",
    7074: "Combined grip strength (best left plus best right)",
    7077: "Fatty Liver Index (0–100)",
    7152: "Onodera nutritional index (albumin and lymphocytes)",
    7234: "International normalized ratio (INR), anticoagulation status unknown",
    7483: "CONUT score (lower albumin, lymphocytes or cholesterol add points)",
}
UNITS = {
    "ratio": "",
    "Ratio": "",
    "index": "",
    "percent": "%",
    "% estimate": "%",
    "% of successive pairs": "%",
    "1000 cells/uL": "cells/µL",
    "10³/µL": "cells/µL",
    "million cells/uL": "million cells/µL",
    "m^(11/6)·kg^(−2/3)": "m¹¹⁄⁶/kg²⁄³",
    "ug/dL": "µg/dL",
    "sec": "s",
}
# Include the protocol in the sentence when it changes the interpretation.
NOUN = {
    7: "resting systolic blood pressure",
    8: "resting diastolic blood pressure",
    9: "resting heart rate",
    10: "oral temperature",
    12: "oxygen saturation at admission",
    13: "resting heart rate variability (SDNN over five minutes)",
    19: "body weight",
    20: "waist circumference",
    21: "hip circumference",
    27: "body mass index",
    28: "upper arm circumference",
    29: "thigh circumference",
    30: "calf circumference",
    31: "waist-to-height ratio",
    32: "waist-to-hip ratio",
    36: "estimated fat-free mass index",
    53: "grip strength",
    75: "Sleep Regularity Index",
    81: "baseline FEV₁",
    82: "baseline forced vital capacity",
    83: "pre-bronchodilator FEV₁/FVC",
    84: "peak expiratory flow",
    85: "fasting glucose",
    87: "HbA1c",
    93: "LDL cholesterol estimated by the Friedewald equation",
    94: "HDL cholesterol",
    95: "total cholesterol",
    96: "non-HDL cholesterol",
    97: "fasting triglyceride concentration",
    98: "apolipoprotein B",
    100: "hemoglobin",
    101: "hematocrit",
    102: "red cell count",
    103: "mean cell volume",
    104: "mean cell hemoglobin",
    105: "mean cell hemoglobin concentration",
    106: "red cell distribution width",
    107: "platelet count",
    108: "white blood cell count",
    109: "serum creatinine",
    110: "blood urea nitrogen",
    111: "serum sodium",
    112: "serum potassium",
    113: "serum chloride",
    114: "bicarbonate",
    115: "serum calcium",
    118: "spot urine albumin-to-creatinine ratio",
    119: "ALT",
    120: "AST",
    121: "alkaline phosphatase",
    122: "bilirubin",
    123: "serum albumin",
    124: "total protein",
    125: "gamma-glutamyl transferase (GGT)",
    126: "ferritin",
    127: "serum iron",
    128: "total iron-binding capacity",
    129: "transferrin saturation",
    130: "25-hydroxyvitamin D",
    131: "vitamin B12",
    132: "serum folate",
    133: "magnesium",
    135: "erythrocyte sedimentation rate",
    136: "TSH",
    137: "free thyroxine",
    138: "testosterone",
    139: "estradiol",
    142: "urine specific gravity",
    154: "intraocular pressure",
    165: "visual reaction time",
    438: "subscapular skinfold thickness",
    447: "suprailiac skinfold thickness",
    474: "triceps skinfold thickness",
    506: "total prostate-specific antigen",
    545: "Bazett-corrected QT interval",
    682: "PR interval",
    690: "QRS duration",
    691: "uncorrected QT interval",
    692: "frontal QRS axis",
    792: "serum creatine kinase activity",
    847: "serum C-peptide",
    848: "serum follicle-stimulating hormone",
    850: "serum phosphorus",
    864: "serum urate",
    866: "animal fluency score",
    867: "delayed word recall score",
    868: "immediate word recall score",
    884: "Mini-Mental State Examination score",
    911: "time to stand from a chair five times",
    951: "fasting insulin",
    958: "serum glucose without a fasting requirement",
    960: "homocysteine",
    965: "lactate dehydrogenase",
    966: "two-hour glucose after an oral glucose load",
    967: "absolute basophil count",
    971: "absolute eosinophil count",
    972: "lymphocyte count",
    973: "monocyte count",
    974: "neutrophil count",
    975: "activated partial thromboplastin time at admission",
    994: "eosinophil percentage",
    1022: "lymphocyte percentage",
    1040: "monocyte percentage",
    1064: "prothrombin time",
    1096: "serum cortisol at admission",
    1098: "luteinizing hormone",
    1099: "parathyroid hormone",
    1100: "serum progesterone",
    1101: "serum prolactin at admission",
    1104: "sex hormone-binding globulin",
    1113: "free triiodothyronine (T3)",
    1125: "C-reactive protein",
    1208: "total serum IgE",
    1222: "apolipoprotein A-I",
    1224: "directly measured LDL cholesterol",
    1226: "total-to-HDL cholesterol ratio",
    1229: "LDL cholesterol estimated by the Martin–Hopkins equation",
    1230: "LDL cholesterol estimated by the Sampson equation",
    1235: "triglyceride concentration measured without a fasting requirement",
    1239: "spot urine albumin concentration",
    1254: "direct bilirubin at admission",
    1275: "first-morning urine albumin concentration",
    1276: "first-morning urine albumin-to-creatinine ratio",
    1454: "transferrin",
    1561: "spot urine protein-to-creatinine ratio",
    1594: "mid-expiratory flow (FEF₂₅–₇₅)",
    2719: "VLDL cholesterol estimated from fasting triglycerides",
    6462: "resting heart rate variability (RMSSD over five minutes)",
    6463: "resting heart rate variability (pNN50 over five minutes)",
    6465: "high-frequency power of resting heart rate variability",
    6466: "low-frequency power of resting heart rate variability",
    6472: "six-minute walk distance",
    6603: "HOMA-IR",
    6610: "AST-to-platelet ratio index (APRI)",
    6626: "triglyceride–glucose index",
    6628: "skinfold-corrected mid-arm muscle circumference",
    6629: "FEV₁/FEV₆",
    6636: "relative fat mass estimated from waist and height",
    6638: "ABSI (A Body Shape Index)",
    6639: "conicity index",
    6640: "visceral adiposity index",
    6641: "grip strength relative to body weight",
    6705: "timed urine creatinine clearance",
    6860: "fast walking speed over 20 metres",
    6888: "calculated free testosterone",
    7048: "waist-to-thigh ratio",
    7052: "weight-adjusted waist index",
    7074: "combined grip strength (sum of each hand’s best effort)",
    7075: "AST-to-ALT ratio",
    7077: "Fatty Liver Index",
    7079: "lipid accumulation product",
    7080: "fasting triglyceride-to-HDL cholesterol ratio",
    7082: "metabolic score for insulin resistance (METS-IR)",
    7083: "TyG-BMI",
    7084: "TyG-WC",
    7085: "TyG-WHtR",
    7088: "body adiposity index",
    7113: "resting low-to-high frequency power ratio",
    7152: "Onodera nutritional index",
    7205: "occiput-to-wall distance",
    7234: "INR (anticoagulation status unknown)",
    7235: "albumin-adjusted serum calcium",
    7414: "pulse pressure",
    7479: "variability in visual reaction time",
    7482: "Geriatric Nutritional Risk Index",
    7483: "CONUT score",
    7569: "Geriatric Nutritional Risk Index (BMI 22 reference)",
}


def heading(k):
    return LABELS.get(k, names()[k][0])


def measurement(k, unit, x):
    """One plotted endpoint or fitted turn. Do not print spurious fractional beats or counts."""
    units = {"beats/min": "bpm", "degrees": "°", **UNITS}
    u = units.get(unit, unit)
    if unit in {"1000 cells/uL", "10³/µL"}:
        x *= 1000
    if x == 1 and u == "points":
        u = "point"
    n = Decimal(str(x))
    # Keep three significant figures for common laboratory ranges, two for small
    # values and four for urine specific gravity. Count scales use whole points.
    places = (
        0
        if k in COUNTS or k in {7, 8, 9, 84, 545, 682, 690, 691, 692} or n == 0
        else n.adjusted() - (3 if k == 142 else 2 if abs(n) >= 10 else 1)
    )
    q = n.quantize(Decimal(1).scaleb(places), rounding=ROUND_HALF_UP)
    t = format(q, f",.{max(0, -places)}f")
    if "." in t:
        t = t.rstrip("0").rstrip(".")
    return t.replace("-", "−") + ("" if not u or u in {"%", "°"} else " ") + u


def profile(k, facts):
    """Translate the time ordering of the endpoints and the evidence on each side of a turn."""
    arms = facts["changes"]
    flags = tuple(a["resolved"] for a in arms)

    def endpoint(v):
        return measurement(k, facts["unit"], v)

    if len(arms) == 1:
        x = arms[0]["readings"]
        kind = "flat" if arms[0]["flat"] else "higher" if x[-1] > x[0] else "lower"
        tip = x[-1]
    else:
        a, b = [arm["readings"] for arm in arms]
        if a[-1] == b[-1]:
            kind, tip = "peak", a[-1]
        elif a[0] == b[0]:
            kind, tip = "trough", a[0]
        else:
            raise ValueError("Inconsistent turning point")
    return dict(kind=kind, resolved=list(flags), point=endpoint(tip), setting=facts["setting"])


def statement(k, parts):
    """Summarize like curves together. Never pool their estimated bounds or support."""
    p = parts[0]["profile"]
    flags = p["resolved"]
    kind = p["kind"]
    name = NOUN[k]
    sexes = {1: "men", 2: "women"}

    def group(a):
        population = sexes[a["sex"]]
        setting = a["profile"]["setting"]
        if "community" in setting:
            return population
        if setting == ["hospital admission"]:
            return "hospitalized " + population
        if setting == ["dialysis"]:
            return population + " on dialysis"
        return population + " with " + " and ".join(setting)

    def stops_short(arm):
        return bool(arm.get("supported")) and not any(
            b == arm["readings"][-1] for _, b in arm["supported"]
        )

    # An intermediate contrast can be resolved even when the endpoint is
    # not. In that case give the actual comparisons rather than a peak.
    if any(stops_short(arm) for part in parts for arm in part["changes"]):
        if len(parts) > 1:
            return " ".join(statement(k, [part]) for part in parts)
        case = parts[0]

        def reading(x):
            return measurement(k, case["comparison_unit"], x)

        comparisons = []
        for arm in case["changes"]:
            if arm["supported"]:
                a, b = arm["supported"][0]
                comparisons.append(f"longer survival at {reading(b)} than at {reading(a)}")
        return (
            f"For {name} in {group(case)}, we found "
            + " and ".join(comparisons)
            + ". The evidence was uncertain beyond that range."
        )

    values = " and ".join(a["profile"]["point"] + " in " + group(a) for a in parts)
    who = " and ".join(group(a) for a in parts)
    same = len({a["profile"]["point"] for a in parts}) == 1
    if same:
        values = p["point"] + " in " + who
    extreme = kind in {"peak", "trough"}
    if kind == "flat":
        return f"Survival did not vary with {name} in {who}."
    if extreme and flags[0] == flags[1]:
        best = kind == "peak"
        position = "longest" if best else "shortest"
        other = "shorter" if best else "longer"
        if not any(flags):
            return f"For {name}, survival appeared {position} near {values}. The differences on both sides were uncertain."
        return f"For {name}, survival was {position} near {values}. Both lower and higher readings were associated with {other} survival."
    # When only one side is supported, describe it first and explicitly qualify the other.
    higher = flags[0] if extreme else kind == "higher"
    adj = "Higher" if higher else "Lower"
    if k in {20, 21, 28, 29, 30, 6628}:
        adj = "Larger" if higher else "Smaller"
    if k in {165, 545, 682, 690, 691, 911, 975, 1064, 6472, 7205}:
        adj = "Longer" if higher else "Shorter"
    effect = "shorter" if kind == "trough" else "longer"
    extent = "up to" if higher else "down to"
    verb = "was associated" if any(flags) else "appeared to be associated"
    claim = f"{adj} {name} {verb} with {effect} survival, {extent} {values}."
    uncertain = [a for a in parts if a["profile"]["kind"] in {"peak", "trough"}]
    if uncertain:
        side = "above" if higher else "below"
        change = "increase" if kind == "trough" else "decrease"
        reading = "that value" if same else "those values"
        if len(uncertain) < len(parts):
            reading = uncertain[0]["profile"]["point"] + " in " + group(uncertain[0])
        claim += f" The apparent {change} in survival {side} {reading} was uncertain."
    elif not any(flags):
        claim += " The difference between the extremes was uncertain."
    return claim


def description(k, cases):
    def trend(p):
        signs = p["resolved"]
        if p["kind"] == "peak" and signs[0] != signs[1]:
            return ("higher" if signs[0] else "lower", True)
        if p["kind"] in {"higher", "lower"}:
            return p["kind"], signs[0]
        return p["kind"], tuple(signs)

    if len({trend(c["profile"]) for c in cases}) == 1:
        return statement(k, cases)
    return " ".join(statement(k, [c]) for c in cases)
