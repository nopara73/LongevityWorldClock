"""Account for every Step 2 identity, keeping earlier exclusions in place."""

import csv
import io
from collections import Counter
from pathlib import Path

from lwc.files import lines
from lwc.inputs import DERIVED
from lwc.profiles.protocols import PARENTS
from studies.reconstruction.domains import CALCULATIONS, EXCLUSIONS, READINGS, panel_ids

from .guide import current
from .results import repeat
from .reviewer import read

REGISTER = Path(__file__).with_name("calculation-domains.csv")

# These are checks on the named procedure. They say nothing about accuracy,
# clinical usefulness, availability of the examination or a participant's risk.
FAIL = {
    **EXCLUSIONS,
    93: "Friedewald LDL requires triglycerides below 400 mg/dL.",
    1229: "The Martin–Hopkins table only accepts triglycerides from 7 to below 400 mg/dL.",
    1230: "The Sampson implementation requires triglycerides below 800 mg/dL.",
    6644: "HOMA1 beta divides by fasting glucose minus 3.5 mmol/L.",
    6655: "Peak minus resting heart rate can be zero.",
    6658: "A high FEV1 can give a negative age in the linear prediction.",
    6693: "The Cooper equation gives negative oxygen uptake below 504.9 metres.",
    6622: "The specimen can have zero reads for the denominator phylum.",
    6932: "A week of constant beat intervals can give zero mean RMSSD.",
    990: "The CD8 count can be zero.",
    **dict.fromkeys(
        (80, 1875, 1880, 6485, 6659, 6660, 7127, 7128),
        "A whole night can be recorded with zero minutes of sleep.",
    ),
    6938: "No stage N2 sleep gives zero N2 minutes.",
    1164: "A sample can contain no neutrophils to stimulate.",
    1210: "The unstimulated sample can show zero proliferation.",
    **dict.fromkeys(
        (1106, 1107, 1108, 1109),
        "A semen specimen can contain no sperm to classify.",
    ),
    **dict.fromkeys(
        (1869, 1870),
        "The sampled area can have no hair shafts to count or average.",
    ),
    **dict.fromkeys(
        (978, 979, 982, 988, 991, 992, 994, 1019, 1040, 1047, 1049, 1079, 7155, 7252),
        "A differential percentage has no denominator when there are no cells to classify.",
    ),
    **dict.fromkeys(
        (1017, 1020, 1034, 1077),
        "A reticulocyte fraction or mean is undefined in a specimen with no reticulocytes.",
    ),
    **dict.fromkeys(
        (1033, 1056),
        "A platelet size summary requires at least one platelet in the specimen.",
    ),
    6695: "Peak minus resting heart rate can be zero.",
    6673: "Peak minus resting oxygen uptake can be zero.",
    6874: "A recording can contain zero eligible active epochs.",
    6906: "With one observed taxon the logarithm of richness is zero.",
    7045: "A recording can contain no active bouts.",
    7102: "The stronger peak torque is zero when both legs produce zero torque.",
    7132: "Zero activity throughout makes M10 and L5 both zero.",
    **dict.fromkeys((7133, 7134), "A constant activity series has zero variance."),
    883: "No correctly identified matches leaves an empty mean.",
    7082: "Log HDL in the denominator vanishes at 1 mg/dL.",
    7089: "A measured zero for the weaker hand makes the ratio undefined.",
    7113: "High-frequency power can vanish for a constant sequence of intervals.",
    7482: "The Lorentz reference mass can be nonpositive at very short adult heights.",
    7504: "The carbohydrate-weighted mean has no denominator on a zero-carbohydrate day.",
    **dict.fromkeys(
        (36, 237, 6635, 6636, 6702, 7221),
        "Relative fat mass can be nonpositive, invalidating its dependent estimates.",
    ),
    **dict.fromkeys(
        (6669, 6670, 6671, 7149, 7150, 7151),
        "A zero lymphocyte count makes the denominator vanish.",
    ),
    **dict.fromkeys((6608, 6610, 7148), "A zero platelet count makes the denominator vanish."),
    **dict.fromkeys((7434, 7435), "The HOMA2 calculator restricts the range of glucose inputs."),
    **dict.fromkeys((6668, 6675, 7499, 7501), "An intake period can have zero energy intake."),
    **dict.fromkeys(
        (7616, 7617, 7618),
        "The estimated triglyceride particle component can exceed total ApoB particles.",
    ),
}

# Distinguish a reported assay from an estimate with an undisclosed equation,
# an unknown denominator or a fit we cannot guarantee across the entire range.
# fmt: off
UNCERTAIN = {
    43, 45, 151, 157, 557, 1836, 1879, 6494, 6495, 6507, 6541, 6542, 6545, 6546,
    6547, 6611, 6633, 6634, 6649, 6674, 7161, 7170, 7177, 7557, 7558,
}
# fmt: on


def rules():
    # Explicit reasoning for all implemented calculations, including ones
    # that left before Step 11. Unknown algorithms cannot inherit a pass.
    # fmt: off
    groups = [
        (
            "Positive height, girth or mass",
            {
                27, 31, 32, 454, 494, 526, 530, 6551, 6625, 6630, 6631, 6638, 6639, 6641, 6642,
                6651, 6652, 6701, 7047, 7048, 7049, 7050, 7051, 7052, 7054, 7059, 7060, 7061,
                7062, 7091, 7192, 7426, 7431, 7473, 7494, 7496, 7498, 7500, 7569, 7571,
            },
        ),
        (
            "Positive volume, interval or reference in the specified procedure",
            {
                83, 512, 522, 545, 773, 1624, 6306, 6482, 6629, 6705, 6878, 6879, 6915,
                7090, 7100, 7118, 7119, 7171, 7174, 7215,
                7223, 7227, 7234, 7237, 7240, 7242, 7243, 7245, 7246, 7262, 7263, 7268, 7269,
                7282, 7283, 7284, 7285, 7420, 7550,
            },
        ),
        (
            "Positive duration, distance, signal or reference in the completed test",
            {
                14, 46, 64, 66, 74, 142, 143, 163, 915, 933, 1833, 1834, 1872, 1874,
                6496, 6497, 6498, 6504, 6505, 6539, 6548, 6549, 6561, 6843, 6860, 6862,
                6867, 6884, 6928, 6933, 6934, 6935, 6936, 6943, 6944, 6956, 7176,
                7203, 7484, 7566,
            },
        ),
        ("Positive measured mass", {6511, 6624, 6632, 6869, 7182, 7183, 7516, 7517}),
        (
            "Positive amount of the measured reference in a quantified sample",
            {
                1007, 1009, 1285, 2028, 2315, 2318, 2377, 2570, 2609, 2611, 2613, 2616,
                2653, 2657, 6899, 6900, 7063, 7167, 7168, 7169, 7328,
            },
        ),
        (
            "Positive trial, reading or event count in the specified summary",
            {158, 164, 6463, 6470, 6471, 6501, 6555, 6556, 6707, 6945, 7099, 7101, 7130, 7131},
        ),
        ("Positive frequencies of observed categories in a qualified sample", {6896, 6904, 6905}),
        ("Logarithm of a nonnegative calcium score plus one", {6708}),
        (
            "Fixed arithmetic on reported quantities or test items",
            {
                153, 161, 544, 868, 884, 885, 999, 2661, 2662, 6502, 6508, 6543, 6544, 6617,
                6618, 6619, 6621, 6672, 6873, 7044, 7046, 7117, 7146, 7147, 7190, 7208, 7209, 7236,
                7444, 7449, 7450, 7451, 7452, 7471, 7472, 7474, 7556, 7570,
            },
        ),
        (
            "Positive count of observations, sites, reads or intervals",
            {
                75, 88, 89, 90, 91, 160, 165, 6486, 6487, 6488, 6826, 7124, 7188,
            },
        ),
        ("Positive glucose mean", {92, 6930}),
        ("A fixed reference standard deviation", {242, 249, 252, 255, 258, 279, 310, 459}),
        ("Positive filtration marker and age in the adult equation", {116, 6607, 6648, 6922, 7583}),
        (
            "Count or weighted sum over called variants",
            {
                6709, 6710, 6714, 6718, 6720, 6721, 6723, 6728, 6744, 6745, 6750, 6751, 6752,
                6760, 6762, 6798, *range(6801, 6826), 7164, 7165,
            },
        ),
        (
            "Variation or change over the required series of observations",
            {
                13, 148, 6462, 6480, 6481, 6924, 6925, 6926, 6927, 6929, 6931, 7067,
            },
        ),
        ("The denominator is twice the doubleton count plus two", {6907}),
        ("Positive red cell count or packed cell volume", {103, 104, 105, 106, 1426}),
        (
            "Positive quantified concentration or scale in the denominator",
            {
                118, 129, 221, 236, 508, 1226, 1276, 1561, 2489, 2615, 2652, 2702, 6640, 6646,
                6706, 7064, 7075, 7076, 7078, 7080, 7087, 7138, 7153, 7154, 7428, 7429, 7430,
                7576, 7578, 7581, 7584, 7585, 7591, 7615, 7619,
            },
        ),
        ("Positive quantified inputs to logarithms", {6626, 7077, 7083, 7084, 7085, 7582, 7590}),
        (
            "Products, sums, differences or bounded counts",
            {
                7, 8, 53, 96, 128, 533, 735, 779, 967, 971, 972, 973, 974, 1055, 2655, 6603,
                6615, 6623, 6647, 6654, 6694, 6700, 7074, 7152, 7191, 7193, 7202, 7204, 7206,
                7207, 7211, 7214, 7235, 7238, 7239, 7241, 7244, 7247, 7248, 7249, 7250, 7251,
                7260, 7281, 7327, 7344, 7370, 7371, 7414, 7422, 7423, 7232, 7424, 7425, 7427,
                7432, 7436, 7479, 7483, 7495, 7503, 7505, 7509, 7497, 7502, 7514, 7519, 7559,
                7560, 7561, 7562, 7563, 7575, *range(7605, 7614),
            },
        ),
        ("Same-arm circumference and skinfold geometry", {6628, 7055, 7056}),
        ("Elapsed time between birth and examination", {6947}),
        ("Protocol defines the low-waist branch", {7079}),
        ("Positive binding constants and nonnegative discriminant", {6888}),
    ]
    # fmt: on
    result = {}
    for reason, ids in groups:
        if result.keys() & ids or FAIL.keys() & ids or UNCERTAIN & ids:
            raise ValueError("Conflicting calculation reviews")
        result.update(dict.fromkeys(ids, reason))
    return result


def unavailable(k):
    if k in {157, 1836, 6633, 7557, 7558}:
        return "A fitted threshold or slope is not guaranteed across all responses"
    if k in {43, 45, 151, 6541, 6542, 6545, 6546, 6547, 6611}:
        return "The instrument or scoring model has no verified full input domain"
    if k in {1879, 6507, 6634, 7170, 7177}:
        return "No guaranteed positive denominator, signal or variation for this procedure"
    if k in {231, 232, 234, 6696, 6697, 7194, 7219, 7220}:
        return "No guarantee that predicted tissue mass lies between zero and body weight"
    if k in {6627, 6698, 6699, 7572, 7573, 7592}:
        return "No established bound on predicted fat percentage across body shapes"
    if k in {7216, 7224}:
        return "A unique fitted histogram triangle is not established for tied intervals"
    if k in {557, 6494, 6495}:
        return "Need a nonzero Doppler wave in the denominator"
    if k in {7058, 7614}:
        return "No established positive lower bound on the corrected estimate"
    if k in {7577, 7579, 7580, 7586, 7587, 7588, 7589}:
        return "All formula branches and reportable assay limits have not been verified"
    if k in range(7593, 7605):
        return "The device prediction is not available for a full domain check"
    return "No total calculation established for this protocol"


def outcome(k, sex, last, steps, admitted):
    if (k, sex) in admitted:
        return "keep"
    if (k, sex) in steps[14]:
        return "drop"
    stop = last + 1 if last < 10 else next(j for j in sorted(steps) if (k, sex) not in steps[j])
    return f"out at {stop}"


def register():
    study = current()
    metrics = {k: m for k, m in study.catalogue["metrics"].items() if m["exit"] >= 2}
    if len(metrics) != study.survivors[1]:
        raise ValueError("Incomplete Step 2 inventory")
    result = read("results.json")
    steps = {int(n): set(map(tuple, step["pairs"])) for n, step in result["steps"].items()}
    # The rule follows repeatability. Replay both original correction families
    # including every failed candidate and every additional ingredient.
    tests, reliable = repeat({k for k, _ in steps[13]}, result["tests"])
    if tests != result["tests"] or {(k, s) for k, s in steps[13] if k in reliable} != steps[14]:
        raise ValueError("Changed repeatability tests or intersection")
    admitted = {(k, s) for s, keys in enumerate(panel_ids(), 1) for k in keys}
    if admitted != {(k, s) for k, s in steps[14] if k not in FAIL}:
        raise ValueError("Different calculated panel")
    source = {r["metric"]: r["age"] for r in lines("decisions")}
    classified = rules()
    if (classified.keys() | FAIL.keys() | UNCERTAIN) - metrics.keys() or FAIL.keys() & UNCERTAIN:
        raise ValueError("Unknown measurement in calculation review")
    table = io.StringIO()
    writer = csv.writer(table, lineterminator="\n")
    writer.writerow(
        ("metric", "measurement", "domain", "basis", "men", "women", "unit", "definition")
    )
    counts = Counter()
    for k, m in sorted(metrics.items()):
        route = source.get(k)
        if k in FAIL:
            decision, reason = "fails", FAIL[k]
        elif k in classified:
            decision, reason = "defined", classified[k]
        elif k in UNCERTAIN:
            decision, reason = "unverified", unavailable(k)
        elif k in READINGS or (
            (route in {"reading", "historical"} or 7564 <= k <= 7568)
            and k not in DERIVED
            and k not in PARENTS
        ):
            decision, reason = "reported", "Use the qualified result as reported"
        elif route == "time_elapsed":
            decision, reason = "defined", "Difference or rate over a positive elapsed time"
        else:
            decision, reason = "unverified", unavailable(k)
        if decision == "unverified" and (k in CALCULATIONS or k in READINGS or m["exit"] >= 11):
            raise ValueError(f"Unverified linked measurement {k}")

        status = [outcome(k, sex, m["exit"], steps, admitted) for sex in (1, 2)]
        writer.writerow(
            (k, m["name"], decision, reason, *status, m.get("unit", ""), m.get("definition", ""))
        )
        counts[decision] += 1
    return table.getvalue(), counts


if __name__ == "__main__":
    table, counts = register()
    REGISTER.write_text(table, encoding="utf8", newline="")
    print(counts)
