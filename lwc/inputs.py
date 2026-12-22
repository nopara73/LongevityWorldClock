"""Public measurement interface. The budget counts distinct reported quantities.

Only the standard library is required to score a complete panel. No age, date,
participant ID, survey wave or substitute value is an input to this module.
"""

import math

# Key, display name, conventional unit, mathematical symbol. A report can require
# multiple attempts to achieve a single usable field, for instance grip strength.
FIELDS = {
    "sbp": ("Mean seated systolic pressure", "mmHg", "S"),
    "dbp": ("Mean seated diastolic pressure", "mmHg", "D"),
    "waist": ("Waist circumference", "cm", "W"),
    "height": ("Standing height", "cm", "H"),
    "mass": ("Body weight", "kg", "M"),
    "hip": ("Hip circumference", "cm", "P"),
    "thigh": ("Thigh circumference", "cm", "T"),
    "arm": ("Upper arm circumference", "cm", "A"),
    "triceps": ("Triceps skinfold", "mm", "K"),
    "grip": ("Best hand grip", "kgf", "G"),
    "other_grip": ("Other hand maximum", "kgf", "G2"),
    "fev1": ("Forced expiratory volume in 1 second", "L", "FEV1"),
    "fev6": ("Forced expiratory volume in 6 seconds", "L", "FEV6"),
    "fvc": ("Forced vital capacity", "L", "FVC"),
    "pef": ("Peak expiratory flow", "L/min", "PEF"),
    "fef": ("Mid-expiratory flow", "L/s", "FEF"),
    "fpg": ("Fasting plasma glucose", "mg/dL", "FPG"),
    "a1c": ("Glycated hemoglobin", "%", "A1c"),
    "tg": ("Fasting triglycerides", "mg/dL", "TG"),
    "phase": ("Whole-body phase angle at 50 kHz", "degrees", "PhA"),
    "tnt": ("High-sensitivity cardiac troponin T", "ng/L", "TnT"),
    "ogtt": ("Two-hour plasma glucose after 75 g", "mg/dL", "G2"),
    "mma": ("Methylmalonic acid", "nmol/L", "MMA"),
    "apoa1": ("Apolipoprotein A-I", "mg/dL", "ApoA1"),
    "apob": ("Apolipoprotein B", "mg/dL", "ApoB"),
    "hdl": ("HDL cholesterol", "mg/dL", "HDL"),
    "insulin": ("Fasting insulin", "µIU/mL", "Ins"),
    "rdw": ("Red cell distribution width, CV", "%", "RDW"),
    "cystatin": ("Cystatin C", "mg/L", "Cys"),
    "urine_albumin": ("Spot urine albumin", "mg/L", "UA"),
    "urine_creatinine": ("Spot urine creatinine", "mg/dL", "UC"),
    "albumin": ("Serum albumin", "g/dL", "Alb"),
    "esr": ("Erythrocyte sedimentation rate", "mm/h", "ESR"),
    "glucose": ("Serum glucose", "mg/dL", "Glu"),
    "hcy": ("Total homocysteine", "µmol/L", "Hcy"),
    "fibrinogen": ("Plasma fibrinogen", "g/L", "Fib"),
    "crp": ("C-reactive protein", "mg/L", "CRP"),
    "lead": ("Blood lead", "µg/dL", "Pb"),
    "cadmium": ("Blood cadmium", "µg/L", "Cd"),
    "chair": ("Five fast chair rises", "s", "STS5"),
    "ac_initial": ("Presenting right-eye acuity", "logMAR", "VAi"),
    "hear500": ("Right ear, 500 Hz", "dB HL", "H500"),
    "hear1000": ("Right ear, 1000 Hz", "dB HL", "H1k"),
    "hear2000": ("Right ear, 2000 Hz", "dB HL", "H2k"),
    "hear4000": ("Right ear, 4000 Hz", "dB HL", "H4k"),
    "ggt": ("Gamma-glutamyltransferase", "U/L", "GGT"),
    "ast": ("Aspartate aminotransferase", "U/L", "AST"),
    "calcium": ("Total calcium", "mg/dL", "Ca"),
    "creatinine": ("Serum creatinine", "mg/dL", "Cr"),
    "mcv": ("Mean corpuscular volume", "fL", "MCV"),
    "alp": ("Alkaline phosphatase", "U/L", "ALP"),
    "phosphorus": ("Phosphorus", "mg/dL", "Phos"),
    "potassium": ("Potassium", "mmol/L", "Kp"),
    "total_protein": ("Total protein", "g/dL", "TP"),
    "sodium": ("Sodium", "mmol/L", "Na"),
    "bun": ("Blood urea nitrogen", "mg/dL", "BUN"),
    "wbc": ("White cell count", "10³/µL", "WBC"),
    "folate": ("Serum folate", "nmol/L", "Fol"),
    "tsh": ("Thyroid-stimulating hormone", "mIU/L", "TSH"),
}

DIRECT = {
    7: "sbp",
    8: "dbp",
    20: "waist",
    53: "grip",
    81: "fev1",
    82: "fvc",
    84: "pef",
    85: "fpg",
    87: "a1c",
    97: "tg",
    98: "apob",
    106: "rdw",
    221: "phase",
    570: "tnt",
    966: "ogtt",
    1222: "apoa1",
    2235: "mma",
    117: "cystatin",
    123: "albumin",
    135: "esr",
    156: "hear1000",
    911: "chair",
    958: "glucose",
    960: "hcy",
    999: "fibrinogen",
    1125: "crp",
    1512: "lead",
    2125: "cadmium",
    1594: "fef",
    1770: "ac_initial",
    125: "ggt",
    120: "ast",
    115: "calcium",
    109: "creatinine",
    103: "mcv",
    121: "alp",
    850: "phosphorus",
    112: "potassium",
    124: "total_protein",
    111: "sodium",
    110: "bun",
    108: "wbc",
    132: "folate",
    136: "tsh",
}
FI_BOUNDS = {
    123: (3.2, 4.5),
    120: (8, 33),
    7: (90, 140),
    8: (60, 90),
    115: (9, 10.85),
    109: (0.6, 1.2),
    87: (0, 6.499),
    103: (80, 96),
    121: (20, 130),
    850: (2.3, 4.71),
    112: (3.8, 5),
    124: (6, 7.8),
    111: (136, 142),
    110: (8, 23),
    108: (1.8, 7.8),
    132: (11, 57),
    136: (0.5, 5),
}
DERIVED = {
    2489: ("apob apoa1", "ApoB / ApoA1"),
    31: ("waist height", "W / H"),
    32: ("waist hip", "W / P"),
    83: ("fev1 fvc", "FEV1 / FVC"),
    118: ("urine_albumin urine_creatinine", "100 UA / UC"),
    6603: ("fpg insulin", "FPG × Ins / 405"),
    6615: (" ".join(DIRECT[k] for k in FI_BOUNDS), "Fraction outside 17 fixed ranges"),
    6623: ("hear500 hear1000 hear2000 hear4000", "(H500 + H1k + H2k + H4k) / 4"),
    6626: ("tg fpg", "ln(TG × FPG / 2)"),
    6628: ("arm triceps", "A − πK / 10"),
    6629: ("fev1 fev6", "FEV1 / FEV6"),
    6638: ("waist mass height", "(W/100) / (BMI^(2/3) × √(H/100))"),
    6639: ("waist mass height", "(W/100) / (0.109 × √(100 M/H))"),
    6640: ("waist mass height tg hdl", "Visceral adiposity index"),
    6641: ("grip mass", "G / M"),
    7048: ("waist thigh", "W / T"),
    7052: ("waist mass", "W / √M"),
    7074: ("grip other_grip", "G + G2"),
    7076: ("creatinine cystatin", "100 Cr / Cys"),
    7077: ("waist mass height tg ggt", "Fatty Liver Index"),
    7079: ("waist tg", "Lipid accumulation product"),
    7080: ("tg hdl", "TG / HDL"),
    7082: ("mass height fpg tg hdl", "BMI × ln(2 FPG + TG) / ln(HDL)"),
    7083: ("mass height tg fpg", "BMI × ln(TG × FPG / 2)"),
    7084: ("waist tg fpg", "W × ln(TG × FPG / 2)"),
    7085: ("waist height tg fpg", "(W / H) × ln(TG × FPG / 2)"),
}

# These are exclusions from the joint fit only. Keep all individual tests in R11.
REPLACED = {
    528: (7, "Use the visit average in place of the first cuff reading."),
    529: (7, "Use the visit average in place of the second cuff reading."),
    953: (85, "The fasting subset reuses the first plasma sample. Prefer a reproducible fast."),
    1235: (97, "Use a single triglyceride protocol with a verified fast."),
    2655: (97, "Friedewald remnant is one fifth of triglycerides on its valid domain."),
    2719: (97, "Estimated VLDL is one fifth of triglycerides on its valid domain."),
    6636: (31, "Relative fat mass is monotone in waist divided by height at fixed sex."),
    6637: (31, "Body roundness is monotone in waist divided by height."),
    6645: (6603, "QUICKI reverses the ordering of the product used in HOMA-IR."),
    7081: (
        7080,
        "The atherogenic index is a log transform of the fasting triglyceride-to-HDL ratio with a unit conversion. Both rank exactly the same observations.",
    ),
    7086: (1226, "Non-HDL divided by HDL is total divided by HDL minus one."),
}


def ingredients(k):
    if k in DIRECT:
        return (DIRECT[k],)
    return tuple(DERIVED[k][0].split())


def bill(ids):
    return sorted({name for i in ids for name in ingredients(i)})


def panel_ids(tests, sex):
    available = sorted(r["metric"] for r in tests if r["sex"] == sex and r["pass"])
    for k in available:
        if k in REPLACED:
            primary, _ = REPLACED[k]
            if primary not in available:
                raise ValueError(f"Review primary {primary} for {k} before excluding it")
        else:
            ingredients(k)
    return [k for k in available if k not in REPLACED]


def report_troponin(value):
    """Gen 5 US report. Tie readings at or below 6, then use whole ng/L."""
    return max(6, math.floor(value + 0.5))


def compute(k, x, sex):
    if k == 570:
        return report_troponin(x["tnt"])
    if k in DIRECT:
        return x[DIRECT[k]]
    if k == 6615:
        return sum(not lo <= x[DIRECT[i]] <= hi for i, (lo, hi) in FI_BOUNDS.items()) / len(
            FI_BOUNDS
        )
    args = [x[name] for name in ingredients(k)]
    if k in (31, 32, 83, 2489, 6629, 6641, 7048):
        return args[0] / args[1]
    if k == 7074:
        return args[0] + args[1]
    if k == 7076:
        return 100 * args[0] / args[1]
    if k == 7077:
        waist, mass, height, tg, ggt = args
        z = (
            0.953 * math.log(tg)
            + 0.139 * mass / (height / 100) ** 2
            + 0.718 * math.log(ggt)
            + 0.053 * waist
            - 15.745
        )
        return 100 / (1 + math.exp(-z))
    if k == 7079:
        delta = args[0] - (65 if sex == 1 else 58)
        return (delta if delta > 0 else 1.0) * (0.01129 * args[1])
    if k == 7080:
        return args[0] / args[1]
    if k == 7082:
        mass, height, fpg, tg, hdl = args
        if hdl <= 1:
            raise ValueError("METS-IR requires HDL greater than 1 mg/dL")
        return (mass / (height / 100) ** 2) * math.log(2 * fpg + tg) / math.log(hdl)
    if k in (7083, 7084, 7085):
        ty = math.log(args[-2] * args[-1] / 2)
        if k == 7083:
            return ty * args[0] / (args[1] / 100) ** 2
        if k == 7084:
            return ty * args[0]
        return ty * args[0] / args[1]
    if k == 118:
        return 100 * args[0] / args[1]
    if k == 6603:
        return args[0] * args[1] / 405
    if k == 6623:
        return sum(args) / 4
    if k == 6626:
        return math.log(args[0] * args[1] / 2)
    if k == 6628:
        return args[0] - math.pi * args[1] / 10
    if k == 7052:
        return args[0] / math.sqrt(args[1])
    waist, mass, cm = args[:3]
    bmi = mass / (cm / 100) ** 2
    if k == 6638:
        return (waist / 100) / (bmi ** (2 / 3) * math.sqrt(cm / 100))
    if k == 6639:
        return (waist / 100) / (0.109 * math.sqrt(100 * mass / cm))
    if k == 6640:
        tg, hdl = args[3:]
        z = (
            waist / (39.68 + 1.88 * bmi) * 1.31 / 1.03
            if sex == 1
            else waist / (36.58 + 1.89 * bmi) * 1.52 / 0.81
        )
        return z * (0.01129 * tg) / (0.02586 * hdl)
    raise KeyError(k)
