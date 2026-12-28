"""Public measurement interface. The budget counts distinct reported quantities.

Only the standard library is required to score a complete panel. No age, date,
participant ID, survey wave or substitute value is an input to this module.
"""

import math

# Key, display name, conventional unit, mathematical symbol. A report can require
# multiple attempts to achieve a single usable field, for instance grip strength.
FIELDS = {
    "specific_gravity": ("Urine concentration (specific gravity)", "ratio", "SG"),
    "c_peptide": ("Serum C-peptide", "nmol/L", "Cpep"),
    "lymph_pct": ("Lymphocyte percentage", "%", "LymPct"),
    "mono_pct": ("Monocyte percentage", "%", "MonPct"),
    "pt": ("Prothrombin time", "s", "PT"),
    "inr": ("International normalized ratio", "ratio", "INR"),
    "head_gap": ("Occiput-to-wall distance", "cm", "OWD"),
    "temp": ("Body temperature", "°C", "Temp"),
    "resp": ("Breathing rate", "breaths/min", "RR"),
    "spo2": ("Peripheral oxygen saturation", "%", "SpO2"),
    "sdnn": ("Resting five-minute SDNN", "ms", "SDNN"),
    "sleep": ("Sleep duration", "minutes", "Sleep"),
    "waso": ("Wake after sleep onset", "minutes", "WASO"),
    "alt": ("Alanine aminotransferase", "U/L", "ALT"),
    "bili": ("Total bilirubin", "mg/dL", "Bili"),
    "ferritin": ("Ferritin", "ng/mL", "Ferr"),
    "b12": ("Vitamin B12", "pg/mL", "B12"),
    "ft4": ("Free thyroxine", "ng/dL", "FT4"),
    "iop": ("Intraocular pressure", "mmHg", "IOP"),
    "subscapular": ("Subscapular skinfold", "mm", "SS"),
    "suprailiac": ("Suprailiac skinfold", "mm", "SI"),
    "psa": ("Total prostate-specific antigen", "ng/mL", "PSA"),
    "qt": ("QT interval on a resting ECG", "ms", "QT"),
    "ecg_rate": ("Heart rate on the same ECG", "beats/min", "ECG"),
    "pr": ("PR interval on a resting ECG", "ms", "PR"),
    "qrs": ("QRS duration on a resting ECG", "ms", "QRS"),
    "ck": ("Creatine kinase", "U/L", "CK"),
    "animals": ("Animals named in one minute", "words", "AFT"),
    "basophils": ("Absolute basophil count", "10³/µL", "Baso"),
    "eosinophils": ("Absolute eosinophil count", "10³/µL", "Eos"),
    "pyuria": ("Urinary white blood cells per high-power field", "cells/HPF", "UW"),
    "direct_bili": ("Direct bilirubin", "mg/dL", "DB"),
    "transferrin": ("Transferrin", "mg/dL", "Tf"),
    "rmssd": ("Resting five-minute RMSSD", "ms", "RMSSD"),
    "pnn50": ("Resting five-minute pNN50", "%", "pNN50"),
    "walk6": ("Six-minute walk distance", "m", "6MWD"),
    "serum_tg": ("Serum triglycerides without a verified fast", "mg/dL", "STG"),
    "urine_protein": ("Spot urine total protein", "mg/dL", "UPr"),
    "timed_uc": ("Timed urine creatinine", "mg/dL", "TUCr"),
    "timed_ml": ("Total timed urine volume", "mL", "Vol"),
    "timed_min": ("Collection duration", "min", "Time"),
    "prior_grip": ("Prior best handgrip strength", "kgf", "G1"),
    "grip_time": ("Time between tests", "years", "dt"),
    "response": ("Reaction time", "ms", "RT"),
    "axis": ("Frontal QRS axis", "degrees", "Axis"),
    "recall": ("CERAD delayed word recall", "words", "Recall"),
    "learning": ("CERAD immediate word recall", "words", "Learn"),
    "hf": ("Heart rate variability (high-frequency power)", "ms²", "HF"),
    "lf": ("Heart rate variability (low-frequency power)", "ms²", "LF"),
    "duration_sd": ("Night-to-night sleep duration variability", "min", "DurSD"),
    "onset_sd": ("Sleep onset variability", "min", "OnsetSD"),
    "midpoint_sd": ("Sleep midpoint variability", "min", "MidSD"),
    "response_sd": ("Simple reaction time variability", "ms", "RTsd"),
    "pulse": ("Resting pulse", "beats/min", "HR"),
    "calf": ("Maximum calf circumference", "cm", "Calf"),
    "fast_walk": ("Fast walking speed on a straight course", "m/s", "Fast"),
    "tc": ("Total cholesterol", "mg/dL", "TC"),
    "hb": ("Hemoglobin", "g/dL", "Hb"),
    "hct": ("Hematocrit", "%", "Hct"),
    "rbc": ("Red cell count", "million/µL", "RBC"),
    "chloride": ("Serum chloride", "mmol/L", "Cl"),
    "bicarb": ("Serum total CO₂", "mmol/L", "CO2"),
    "iron": ("Serum iron", "µg/dL", "Fe"),
    "tibc": ("Total iron-binding capacity", "µg/dL", "TIBC"),
    "vitd": ("Total 25-hydroxyvitamin D", "nmol/L", "D25"),
    "magnesium": ("Serum magnesium", "mg/dL", "Mg"),
    "urate": ("Serum uric acid", "mg/dL", "UAcr"),
    "mmse": ("Mini-Mental State Examination", "points", "MMSE"),
    "ldh": ("Lactate dehydrogenase", "U/L", "LDH"),
    "pth": ("Intact parathyroid hormone", "pg/mL", "PTH"),
    "ft3": ("Free triiodothyronine", "pg/mL", "FT3"),
    "sri": ("Sleep Regularity Index", "points", "SRI"),
    "morning_albumin": ("First morning urine albumin", "mg/L", "UA2"),
    "morning_creatinine": ("First morning urine creatinine", "mg/dL", "UC2"),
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
    "ogtt": ("Two-hour plasma glucose after 75 g", "mg/dL", "OGTT"),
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
    "alp": ("Alkaline phosphatase", "U/L", "ALP"),
    "phosphorus": ("Phosphorus", "mg/dL", "Phos"),
    "potassium": ("Potassium", "mmol/L", "Kp"),
    "total_protein": ("Total protein", "g/dL", "TP"),
    "sodium": ("Sodium", "mmol/L", "Na"),
    "bun": ("Blood urea nitrogen", "mg/dL", "BUN"),
    "lymphocytes": ("Absolute lymphocyte count", "10³/µL", "Lym"),
    "monocytes": ("Absolute monocyte count", "10³/µL", "Mon"),
    "neutrophils": ("Absolute neutrophil count", "10³/µL", "Neu"),
    "platelets": ("Platelet count", "10³/µL", "Plt"),
    "wbc": ("White cell count", "10³/µL", "WBC"),
    "folate": ("Serum folate", "nmol/L", "Fol"),
    "tsh": ("Thyroid-stimulating hormone", "mIU/L", "TSH"),
}

DIRECT = {
    19: "mass",
    21: "hip",
    142: "specific_gravity",
    691: "qt",
    847: "c_peptide",
    951: "insulin",
    1022: "lymph_pct",
    1040: "mono_pct",
    1064: "pt",
    7234: "inr",
    7205: "head_gap",
    10: "temp",
    11: "resp",
    12: "spo2",
    13: "sdnn",
    71: "sleep",
    73: "waso",
    119: "alt",
    122: "bili",
    126: "ferritin",
    131: "b12",
    137: "ft4",
    154: "iop",
    438: "subscapular",
    447: "suprailiac",
    506: "psa",
    682: "pr",
    690: "qrs",
    792: "ck",
    866: "animals",
    967: "basophils",
    971: "eosinophils",
    1091: "pyuria",
    1254: "direct_bili",
    1275: "morning_albumin",
    1454: "transferrin",
    6462: "rmssd",
    6463: "pnn50",
    6472: "walk6",
    1235: "serum_tg",
    165: "response",
    692: "axis",
    867: "recall",
    868: "learning",
    6465: "hf",
    6466: "lf",
    6480: "duration_sd",
    6481: "onset_sd",
    7066: "midpoint_sd",
    7479: "response_sd",
    9: "pulse",
    28: "arm",
    29: "thigh",
    30: "calf",
    6860: "fast_walk",
    94: "hdl",
    95: "tc",
    100: "hb",
    101: "hct",
    102: "rbc",
    113: "chloride",
    114: "bicarb",
    127: "iron",
    128: "tibc",
    130: "vitd",
    133: "magnesium",
    474: "triceps",
    864: "urate",
    884: "mmse",
    965: "ldh",
    1099: "pth",
    1113: "ft3",
    1239: "urine_albumin",
    7: "sbp",
    8: "dbp",
    20: "waist",
    53: "grip",
    75: "sri",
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
    121: "alp",
    850: "phosphorus",
    112: "potassium",
    124: "total_protein",
    111: "sodium",
    110: "bun",
    107: "platelets",
    972: "lymphocytes",
    973: "monocytes",
    974: "neutrophils",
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
    7075: ("ast alt", "AST / ALT"),
    93: ("tc hdl tg", "TC − HDL − TG / 5"),
    1230: (
        "tc hdl tg",
        "TC / 0.948 − HDL / 0.971 − (TG / 8.56 + TG × (TC − HDL) / 2140 − TG² / 16100) − 9.44",
    ),
    96: ("tc hdl", "TC − HDL"),
    545: ("qt ecg_rate", "QT / √(60 / ECG)"),
    1561: ("urine_protein urine_creatinine", "UPr / UC"),
    2719: ("tg", "TG / 5"),
    6610: ("ast platelets", "100 × (AST / 40) / Plt"),
    6636: ("waist height", "64 − 20 H / W + 12 if female"),
    6637: ("waist height", "364.2 − 365.5 √(1 − (W / (π H))²)"),
    6645: ("fpg insulin", "1 / (log₁₀ FPG + log₁₀ Ins)"),
    6705: ("timed_uc timed_ml timed_min creatinine", "TUCr × Vol / (Time × Cr)"),
    6915: ("prior_grip grip grip_time", "(G1 − G) / dt"),
    7088: ("hip height", "P / (H / 100)^1.5 − 18"),
    7113: ("lf hf", "LF / HF"),
    7482: ("albumin mass height", "14.89 Alb + 41.7 × min(1, M / reference mass)"),
    7569: ("albumin mass height", "14.89 Alb + 41.7 × min(1, M / (22 × (H / 100)²))"),
    7483: ("albumin lymphocytes tc", "CONUT point sum"),
    27: ("mass height", "M / (H/100)²"),
    103: ("hct rbc", "10 Hct / RBC"),
    104: ("hb rbc", "10 Hb / RBC"),
    105: ("hb hct", "100 Hb / Hct"),
    129: ("iron tibc", "100 Fe / TIBC"),
    1226: ("tc hdl", "TC / HDL"),
    7235: ("calcium albumin", "Ca + 0.8 × (4 − Alb)"),
    7414: ("sbp dbp", "S − D"),
    36: ("waist mass height", "RFM-derived fat-free kg / height in m²"),
    6702: ("waist mass height", "500 + 22 × RFM-derived fat-free kg"),
    6669: ("neutrophils lymphocytes", "Neu / Lym"),
    6670: ("platelets lymphocytes", "Plt / Lym"),
    6671: ("platelets neutrophils lymphocytes", "Plt × Neu / Lym"),
    7149: ("monocytes lymphocytes", "Mon / Lym"),
    7150: ("neutrophils monocytes lymphocytes", "Neu × Mon / Lym"),
    7152: ("albumin lymphocytes", "10 Alb + 5 Lym"),
    7153: ("crp albumin", "CRP / (10 Alb)"),
    7154: ("albumin total_protein", "Alb / (TP − Alb)"),
    2489: ("apob apoa1", "ApoB / ApoA1"),
    31: ("waist height", "W / H"),
    32: ("waist hip", "W / P"),
    83: ("fev1 fvc", "FEV1 / FVC"),
    1276: ("morning_albumin morning_creatinine", "100 UA2 / UC2"),
    118: ("urine_albumin urine_creatinine", "100 UA / UC"),
    6603: ("fpg insulin", "FPG × Ins / 405"),
    6615: (
        " ".join(DIRECT[k] if k != 103 else "hct rbc" for k in FI_BOUNDS),
        "Fraction outside 17 fixed ranges",
    ),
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

# These are exclusions from the joint fit only. Keep all individual test results.
REPLACED = {
    1235: (97, "Use a single triglyceride protocol with a verified fast."),
    2719: (97, "Estimated VLDL is one fifth of triglycerides on its valid domain."),
    6636: (31, "Relative fat mass is monotone in waist divided by height at fixed sex."),
}


def ingredients(k):
    if k in DIRECT:
        return (DIRECT[k],)
    return tuple(DERIVED[k][0].split())


def bill(ids):
    return sorted({name for i in ids for name in ingredients(i)})


def panel_ids(tests, sex):
    available = sorted(
        r["metric"] for r in tests if r["sex"] == sex and r["pass"] and not r.get("separate")
    )
    # Collapse a redundancy only when its actual representative cleared
    # both tests in this sex. A failed representative is never promoted.
    keys = [k for k in available if k not in REPLACED or REPLACED[k][0] not in available]
    for k in keys:
        ingredients(k)
    return keys


def report_troponin(value):
    """Gen 5 US report. Tie readings at or below 6, then use whole ng/L."""
    return max(6, math.floor(value + 0.5))


def lorentz(height, sex):
    """Lorentz reference kg. Accept either one person or a same-index series."""
    divisor = 2.5 + 1.5 * (sex == 1)
    return height - 100 - (height - 150) / divisor


def conut(albumin, lymphocytes, tc):
    """Thresholds use g/dL, thousands of lymphocytes/µL and mg/dL."""
    return (
        2 * sum(albumin < x for x in (3.5, 3.0, 2.5))
        + sum(lymphocytes < x for x in (1.6, 1.2, 0.8))
        + sum(tc < x for x in (180, 140, 100))
    )


def compute(k, x, sex):
    if k == 570:
        return report_troponin(x["tnt"])
    if k in DIRECT:
        return x[DIRECT[k]]
    if k == 6615:
        return sum(not lo <= compute(i, x, sex) <= hi for i, (lo, hi) in FI_BOUNDS.items()) / len(
            FI_BOUNDS
        )
    args = [x[name] for name in ingredients(k)]
    if k in (93, 2719):
        if args[-1] >= 400:
            raise ValueError(
                "Friedewald calculation requires fasting triglycerides below 400 mg/dL"
            )
        v = args[-1] / 5
        if k == 2719:
            return v
        if args[0] - args[1] <= v:
            raise ValueError("Friedewald LDL must be positive")
        return args[0] - args[1] - v
    if k == 1230:
        tc, hdl, tg = args
        if tg >= 800:
            raise ValueError("Sampson LDL requires fasting triglycerides below 800 mg/dL")
        ldl = tc / 0.948 - hdl / 0.971 - (tg / 8.56 + tg * (tc - hdl) / 2140 - tg**2 / 16100) - 9.44
        if ldl <= 0:
            raise ValueError("Sampson LDL must be positive")
        return ldl
    if k == 96:
        return args[0] - args[1]
    if k == 545:
        return args[0] / math.sqrt(60 / args[1])
    if k == 1561:
        return args[0] / args[1]
    if k == 6610:
        return 100 * (args[0] / 40) / args[1]
    if k == 6636:
        return 64 - 20 * args[1] / args[0] + 12 * (sex == 2)
    if k == 6637:
        return 364.2 - 365.5 * math.sqrt(1 - (args[0] / (math.pi * args[1])) ** 2)
    if k == 6645:
        return 1 / (math.log10(args[0]) + math.log10(args[1]))
    if k == 6705:
        return args[0] * args[1] / (args[2] * args[3])
    if k == 6915:
        return (args[0] - args[1]) / args[2]
    if k == 7088:
        return args[0] / (args[1] / 100) ** 1.5 - 18
    if k == 7113:
        return args[0] / args[1]
    if k in (7482, 7569):
        ref = lorentz(args[2], sex) if k == 7482 else 22 * (args[2] / 100) ** 2
        if ref <= 0:
            raise ValueError("Nonpositive reference weight")
        return 14.89 * args[0] + 41.7 * min(1.0, args[1] / ref)
    if k == 7483:
        return conut(*args)
    if k == 27:
        return args[0] / (args[1] / 100) ** 2
    if k in (103, 104):
        return 10 * args[0] / args[1]
    if k in (105, 129):
        return 100 * args[0] / args[1]
    if k == 7235:
        return args[0] + 0.8 * (4 - args[1])
    if k == 7414:
        if args[0] <= args[1]:
            raise ValueError("Systolic pressure must exceed diastolic pressure")
        return args[0] - args[1]
    if k in (6671, 7150):
        return args[0] * args[1] / args[2]
    if k == 7152:
        return 10 * args[0] + 5 * args[1]
    if k == 7153:
        return args[0] / (10 * args[1])
    if k == 7154:
        if args[1] <= args[0]:
            raise ValueError("Total protein must exceed albumin")
        return args[0] / (args[1] - args[0])
    if k in (31, 32, 83, 1226, 2489, 6629, 6641, 7048, 7075, 6669, 6670, 7149):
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
    if k in (118, 1276):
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
    if k in (36, 6702):
        rfm = 64 - 20 * cm / waist + 12 * (sex == 2)
        if not 0 < rfm < 100:
            raise ValueError("Estimated body fat must lie between 0% and 100%")
        kg = mass * (1 - rfm / 100)
        return kg / (cm / 100) ** 2 if k == 36 else 500 + 22 * kg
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
