"""Labels shared by the equations, calculator, charts and measurement guide."""

from lwc.display import FIELDS as FIELDS
from lwc.display import NAMES
from lwc.names import LABELS as TERMS

# Scoring keys, codes and units come from the original protocol. Keep useful
# short forms on charts and use the complete measurement name in the guide.
_SHORT = {
    10: "Oral temperature",
    11: "Awake respiratory rate",
    28: "Mid-upper arm circumference",
    29: "Mid-thigh circumference",
    53: "Maximum handgrip strength",
    81: "Baseline FEV1",
    84: "Baseline peak flow",
    85: "Fasting plasma glucose",
    106: "RDW-CV",
    111: "Serum sodium",
    112: "Serum potassium",
    114: "Serum total CO₂",
    115: "Total serum calcium",
    118: "Spot urine ACR",
    124: "Total serum protein",
    154: "Right-eye pressure",
    165: "Simple visual reaction time",
    958: "Random blood glucose",
    972: "Lymphocyte count",
    973: "Monocyte count",
    1022: "Lymphocyte percentage",
    1040: "Monocyte percentage",
    1226: "Total / HDL cholesterol",
    7074: "Combined grip strength",
}
# Keep the equation narrow enough to read on a phone. The full testing
# protocol is linked from each sex-specific equation.
_COMPACT = {
    13: "Resting five-minute SDNN",
    73: "Wrist-estimated wake after sleep onset",
    81: "Forced expiratory volume in one second",
    83: "Baseline FEV1/FVC ratio",
    84: "Baseline peak expiratory flow",
    106: "Red cell distribution width (CV)",
    545: "Heart rate–corrected QT interval (Bazett)",
    966: "Two-hour glucose after a 75 g load",
    1235: "Random serum triglycerides",
    6462: "Resting five-minute RMSSD",
    6463: "Resting five-minute pNN50",
    6603: "Insulin resistance (HOMA-IR)",
    7074: "Combined handgrip strength",
}

LABELS = {
    k: (_COMPACT.get(k, NAMES.get(k, name)), _SHORT.get(k, brief), unit)
    for k, (name, brief, unit) in TERMS.items()
}


def expressions(sex):
    """Arithmetic shown for calculated terms in the guide, reader and calculator."""
    return {
        **{k: "{0} ÷ {1}" for k in (32, 1226, 2489, 6629, 7075)},
        36: "{1} × (1 − ("
        + ("64" if sex == 1 else "76")
        + " − 20 × {2} ÷ {0}) ÷ 100) ÷ ({2} ÷ 100)²",
        545: "{0} ÷ √(60 ÷ {1})",
        105: "100 × {0} ÷ {1}",
        129: "100 × {0} ÷ {1}",
        1276: "100 × {0} ÷ {1}",
        93: "{0} − {1} − {2} ÷ 5 (fasting triglycerides below 400 mg/dL)",
        1230: "{0} ÷ 0.948 − {1} ÷ 0.971 − ({2} ÷ 8.56 + {2} × ({0} − {1}) ÷ 2140 − {2}² ÷ 16100) − 9.44 (fasting triglycerides below 800 mg/dL)",
        2719: "{0} ÷ 5 (below 400 mg/dL)",
        6603: "{0} × {1} ÷ 405",
        6610: "100 × ({0} ÷ 40) ÷ {1}",
        6626: "ln({0} × {1} ÷ 2)",
        6628: "{0} − π × {1} ÷ 10",
        6640: "{0} ÷ ("
        + ("39.68 + 1.88" if sex == 1 else "36.58 + 1.89")
        + " × {1} ÷ ({2} ÷ 100)²) × "
        + ("1.31 ÷ 1.03" if sex == 1 else "1.52 ÷ 0.81")
        + " × (0.01129 × {3}) ÷ (0.02586 × {4})",
        7074: "{0} + {1}",
        7077: "100 ÷ (1 + exp(15.745 − 0.953 ln({3}) − 0.139 × {1} ÷ ({2} ÷ 100)² − 0.718 ln({4}) − 0.053 × {0}))",
        7079: "({0} − " + ("65" if sex == 1 else "58") + " if positive, else 1) × 0.01129 × {1}",
        7082: "{0} ÷ ({1} ÷ 100)² × ln(2 × {2} + {3}) ÷ ln({4})",
        7083: "ln({2} × {3} ÷ 2) × {0} ÷ ({1} ÷ 100)²",
        7084: "{0} × ln({1} × {2} ÷ 2)",
        7085: "ln({2} × {3} ÷ 2) × {0} ÷ {1}",
        7088: "{0} ÷ ({1} ÷ 100)^1.5 − 18",
        7152: "10 × {0} + 5 × {1}",
        7483: "Add 2 points per threshold above {0} (3.5, 3, 2.5), plus 1 each above {1} (1.6, 1.2, 0.8) and above {2} (180, 140, 100).",
        27: "{0} ÷ ({1} ÷ 100)²",
        31: "{0} ÷ {1}",
        6638: "({0} ÷ 100) ÷ (({1} ÷ ({2} ÷ 100)²)^(2/3) × √({2} ÷ 100))",
        6639: "({0} ÷ 100) ÷ (0.109 × √(100 × {1} ÷ {2}))",
        7482: "14.89 × {0} + 41.7 × min(1, {1} ÷ ({2} − 100 − ({2} − 150) ÷ "
        + ("4" if sex == 1 else "2.5")
        + "))",
        7569: "14.89 × {0} + 41.7 × min(1, {1} ÷ (22 × ({2} ÷ 100)²))",
        83: "{0} ÷ {1}",
        103: "10 × {0} ÷ {1}",
        104: "10 × {0} ÷ {1}",
        118: "100 × {0} ÷ {1}",
        6641: "{0} ÷ {1}",
        7048: "{0} ÷ {1}",
        7052: "{0} ÷ √{1}",
        7235: "{0} + 0.8 × (4 − {1})",
        7414: "{0} − {1}",
    }
