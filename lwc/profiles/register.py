"""Measurement register. Field names refer to the original files pinned in evidence/files.json."""

from functools import cache

from ..clinical import ADMISSION
from ..files import lines, read_json
from ..music import LABS
from ..names import LABELS, RENAME, UNITS
from .bridges import uri
from .database import key
from .protocols import CONTINUOUS, leaves, method


@cache
def labels():
    table = {
        r["metric"]: (r["name"], r["unit"])
        for r in lines("quantification")
        if r["decision"] == "retain"
    }
    table.update({k: (a, u) for k, (a, _, u) in LABELS.items()})
    table.update(
        {
            528: ("First seated systolic pressure", "mmHg"),
            529: ("Second seated systolic pressure", "mmHg"),
            556: ("Oscillometric diastolic pressure", "mmHg"),
            742: ("Oscillometric systolic pressure", "mmHg"),
            687: ("Oscillometric pulse", "bpm"),
            558: ("ECG heart rate", "bpm"),
            718: ("Mean normal RR interval", "ms"),
            7195: ("Impedance fat to lean mass ratio", "ratio"),
            953: ("First plasma glucose", "mg/dL"),
            7081: ("Atherogenic index of plasma", "log10 molar ratio"),
            7086: ("Non-HDL to HDL cholesterol", "ratio"),
            7222: ("Lymphocyte to monocyte ratio", "ratio"),
            1277: ("Second urine creatinine", "mg/dL"),
            1599: ("Forced expiratory volume at 6 seconds", "L"),
            "fast_hours": ("Recorded fast", "h"),
            "panel_tg": ("Triglycerides before time restriction", "mg/dL"),
            "basophils_pct": ("Basophils", "%"),
            "neutrophils_pct": ("Neutrophils", "%"),
            "refrigerated_iron": ("Refrigerated serum iron", "µg/dL"),
            "refrigerated_cholesterol": ("Refrigerated serum cholesterol", "mg/dL"),
            "uibc": ("Unsaturated iron binding capacity", "µg/dL"),
            "timed_ml": ("Complete void volume", "mL"),
            "timed_min": ("Complete void time", "min"),
            "timed_uc": ("Timed urine creatinine", "mg/dL"),
            "icf": ("Intracellular water", "L"),
            "ecf": ("Extracellular water", "L"),
            "resistance": ("Resistance", "Ω"),
            "reactance": ("Reactance", "Ω"),
        }
    )
    return {k: (RENAME.get(k, label), UNITS.get(k, unit)) for k, (label, unit) in table.items()}


def tape(name, cols):
    return {k: f"{name}.{c}" for k, c in cols.items()}


ECG = {
    558: "ECPRATE",
    678: "ECPAXIS1",
    679: "ECPP2",
    682: "ECPPR",
    690: "ECPQRS",
    691: "ECPQT",
    692: "ECPAXIS2",
}

FIRST = {
    **tape("nh1ecg", ECG),
    **tape(
        "DU4800",
        {
            124: "227 231",
            123: "232 236",
            95: "237 241",
            100: "247 251",
            101: "252 255",
            127: "256 260",
            128: "261 265",
            111: 271,
            112: 274,
            864: 463,
            115: 466,
            850: 469,
            110: 472,
            109: 475,
            102: 526,
            108: 529,
            133: "242 246",
            135: 280,
            140: 503,
        },
    ),
    **tape("DU4111", {28: "217 220", 474: "224 227", 438: "231 234", 19: "260 265", 26: "266 273"}),
    **tape("DU4161", {154: "268 272 276"}),
    **tape("DU4233", {7: "228 718", 8: "231 721", 528: 228, 529: 718, 10: 362}),
}
SECOND = {
    **tape("nh2ecg", ECG),
    **tape(
        "DU5411",
        {
            102: 365,
            108: 368,
            127: 381,
            128: 384,
            123: 390,
            1435: 393,
            1461: 396,
            1432: 399,
            1512: 409,
            94: "434 437",
            126: 475,
            131: 487,
            109: 511,
            140: 514,
            1426: 479,
            132: 483,
            101: "357 360",
            100: "361 364",
            95: "421 424",
            "fast_hours": "430 433",
            "panel_tg": 426,
            953: 466,
            966: "472 430 433 445 448 457 459 464",
            994: 503,
            1022: 507,
            1040: 509,
            "basophils_pct": 505,
            "neutrophils_pct": "499 501",
        },
    ),
    **tape("DU5301", {19: "412 417", 26: "418 425", 28: "368 371", 474: "384 387", 438: "391 394"}),
    **tape("DU5302", {9: 408, 7: "411 771", 8: "414 774", 528: 411, 529: 771}),
}

CRELES = {
    7: "c138a h28a",
    8: "c138b h28b",
    528: "c138a",
    529: "h28a",
    474: "k10",
    438: "k11",
    911: "l3a l3b l3c l3e",
    95: "colesttot",
}
BODY = {19: [3], 26: [4], 20: [6], 21: [7], 30: [8], 28: [9], 53: [13, 14]}
OTHER = {
    "I-1971": FIRST,
    "II-1976": SECOND,
    "CRELES-2005": {
        **CRELES,
        **{k: " ".join(f"k{i}b k{i}c" for i in ids) for k, ids in BODY.items()},
        84: "k16a k16b k16c",
        94: "hdl hdlaju",
        87: "hbac1 hbsaju",
        1125: "pcrhsjd pcrcenahc pcraju",
        109: "crs",
        1097: "dheas",
        1235: "tgs tgsaju",
        97: "tgs tgsaju",
        "panel_tg": "tgs tgsaju",
        958: "glucosa glucaju",
    },
    "CRELES-2010": {
        **CRELES,
        **{k: " ".join(f"k{i}" for i in ids) for k, ids in BODY.items()},
        94: "hdl",
        87: "hba1c",
        1125: "crp",
    },
    "Nomura-2014": {
        19: "Waight",
        26: "Bodyhigh",
        20: "Waist",
        21: "Hip",
        7: "SsystolicBP",
        8: "DiastolicBP",
        94: "ＨＤＬＣ",
        1224: "ＬＤＬ",
        864: "SUA",
        87: "exp(LnHbA1c)",
        1235: "exp(LnTG)",
    },
    "Hidaka-1993": {
        27: "BMI",
        87: "HbA1c",
        94: "HDLC",
        95: "TC",
        109: "Cr",
        110: "BUN",
        1235: "TG",
    },
    "Flanders-HD": {19: "Weight", 26: "Length", 53: "HGF_kg", 6472: "MWT6_m"},
    "Shinshu-IMPACT": {26: "HIght(m)", 19: "Weight(kg)", 100: "Hb (g/dl)"},
    "Boston-MIMIC": {
        **{k: f"labevents.itemid={item} {unit}" for k, (item, unit) in ADMISSION.items()},
        11: "triage.resprate",
        12: "triage.o2sat",
    },
    "HealthABC-EE1": {53: "maxgrprl_y1"},
    "HealthABC-EE2": {
        19: "y2wtk eewtk",
        27: "bmi23ee",
        53: "b3rtr1 b3rtr2 b3ltr1 b3ltr2 maxgrprl_y2",
        7191: "b3rtr1 b3rtr2 b3ltr1 b3ltr2",
        6860: "y2r20msd yeer20msd",
    },
    "HealthABC-EE3": {19: "y3wtk eewtk", 27: "bmi23ee", 6860: "y3r20msd yeer20msd"},
    "Kitano-2013": {27: "BMI"},
    "Birmingham-CKD": {27: "BMI", 1125: "CRP"},
    "Houston-ADMDC": {884: "MMSE1"},
    "Utano-PD": {884: "S1.MMSE", 1125: "S1.CRP mg/L", 123: "Table1.Albumin"},
    "Goiania-2008": {19: "pesmed08", 26: "alturame08", 7: "pas108 pas208", 8: "pad108 pad208"},
    "MUSIC-2003": {
        **{k: a for k, (a, _) in LABS.items()},
        19: "Weight (kg)",
        26: "Height (cm)",
        558: "Average RR (ms) [trailing space]",
        545: "QT corrected",
        682: "PR interval (ms)",
        690: "QRS duration (ms)",
        691: "QT interval (ms)",
        **{k: "sinus high-resolution ECG via lwc.pulse" for k in [13, 718, 6462, 6463, 6465, 6466]},
    },
    "Swiss-CAP": {101: "InitHte", 108: "InitLeuc", 111: "InitNa", 11: "InitFR"},
    "Wuhan": {
        11: "Respiratory rate, bpm",
        12: "Pulse oxygen saturation",
        108: "White blood cell, ×109/L",
        972: "Lymphocyte, ×109/L",
        974: "Neutrophil, ×109/L",
        100: "Hemoglobin, g/dL",
        107: "Platelet, ×109/L",
        119: "ALT, U/L",
        120: "AST, U/L",
        123: "Albumin, g/L",
        109: "Creatinine, μmol/L",
        110: "Blood urea nitrogen, mmol/L",
        965: "Lactate dehydrogenase, U/L",
    },
    "Mayo-PBC": {122: "bili", 123: "albumin", 95: "chol", 1235: "trig"},
}
for wave in ["CRELES-2005", "CRELES-2010", "Nomura-2014", "Goiania-2008"]:
    OTHER[wave].update({742: OTHER[wave][7], 556: OTHER[wave][8]})


def fields(folder, wave):
    if wave.startswith("Olmsted-"):
        return {109: ["creatinine sample.yr"]}
    if wave in OTHER:
        return {k: [v] for k, v in OTHER[wave].items()}
    return {key(k): v for k, v in read_json(folder / f"{wave}.json")["fields"].items()}


def describe(wave, k, mapping):
    name, unit = labels()[k]
    inputs = leaves(wave, k)
    source_fields = sorted(
        {f for i in inputs | ({k} if k in mapping else set()) for f in mapping[i]}
    )
    docs = set()
    if wave in CONTINUOUS:
        for f in source_fields:
            if "." in f and ".." not in f and ".csv" not in f:
                docs.add(uri(f.split(".")[0]))
    reasons = {method(wave, i)[1] for i in inputs}
    if wave == "II-1976":
        if 94 in inputs:
            reasons.add("Only serum marked frozen once on tape 5411.")
        if 966 in inputs:
            reasons.add(
                "Morning fast, completed 75 g challenge and non-imputed 105–135 minute draw."
            )
        if inputs.intersection({994, 1022, 1040, "basophils_pct", "neutrophils_pct"}):
            reasons.add(
                "Manual smear. Require all ten percentages on tape 5411 columns 491–509 summing to 100."
            )
    if wave == "III" and 130 in inputs:
        reasons.add("VID_NH3 standardized total only. No RIA fallback.")
    if wave == "III" and 1435 in inputs:
        reasons.add("L06VIT_C applied in µmol/L. Historical specimens kept separate.")
    if wave == "Boston-MIMIC" and k == 1561:
        source_fields.extend(["labevents.51102", "labevents.51082"])
        reasons.add(
            "Validate Ratio units against protein and creatinine in the same urine specimen."
        )
    if wave == "G" and any(f.startswith("CBC_G.") for f in source_fields):
        reasons.add("Mixed analyzers, retained for audit only.")
    if wave == "H" and (101 in inputs or k == 104):
        reasons.add("Hematocrit or analyzer-dependent index withheld.")
    if wave == "Boston-MIMIC" and len(inputs) > 1:
        reasons.add("Exact same specimen required.")
    return dict(
        metric=k,
        name=name,
        unit=unit,
        fields=" | ".join(source_fields),
        inputs=" ".join(sorted(map(str, inputs))),
        reason=" ".join(sorted(reasons)),
        notes=" ".join(sorted(docs)),
    )
