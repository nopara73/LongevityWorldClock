"""Finite collection of reported human contrasts, not a bound on manipulation."""

from dataclasses import dataclass

from scipy.special import expit, logit

SOURCES = {
    "arm": (
        "ARMS crossover trial. Arm support vs desk, difference in mean changes. Pulse pressure derived by subtracting simultaneous contrasts, no direct test of that difference.",
        "https://pubmed.ncbi.nlm.nih.gov/39373998/",
    ),
    "pulse": (
        "Resting ECG posture study. Transient initial response on moving from sitting to lying. This departs from a settled resting protocol.",
        "https://pubmed.ncbi.nlm.nih.gov/12974297/",
    ),
    "lung_position": (
        "Patel & Thakar, Tables 2–3. 45 young adults, sitting vs standing or supine. Position changes can violate the test protocol.",
        "https://medcraveonline.com/JLPRR/JLPRR-02-00026.pdf#page=2",
    ),
    "hydration": (
        "Paired means in 50 adults, one hour after oral hydration. Single arm. A shift in concentration is bounded below by the water reference.",
        "https://pubmed.ncbi.nlm.nih.gov/42513538/",
    ),
    "breath": (
        "Mori et al., Table 2. Normotensive participants, breathing vs seated rest. Pulse pressure derived from the BP changes. Pulse uses additional rest alone, without a time control.",
        "https://pubmed.ncbi.nlm.nih.gov/16231755/",
    ),
    "drink": (
        "Shah et al., Table 3. Crossover, placebo-adjusted differences in peak changes over 4 h. Peaks need not coincide.",
        "https://doi.org/10.1161/JAHA.118.011318",
    ),
    "axis": (
        "Respiratory phase and electrical axis. Tables 1–2, supine inspiration vs quiet breathing.",
        "https://www.jcdr.net/ReadXMLFile.aspx?id=12721",
    ),
    "grip": (
        "Visual feedback in young adults. Difference in three-trial means transferred to peak grip.",
        "https://www.sciencedirect.com/science/article/abs/pii/S0894113011000111",
    ),
    "waist": (
        "Voluntary abdominal contraction, umbilical site. Published range of decreases, two endpoints tested. Protocol deviation.",
        "https://pubmed.ncbi.nlm.nih.gov/18283863/",
    ),
    "lung": (
        "Exercise and spirometry, Table 2. Sex-specific ordinary FEV1 and FEV1/FVC changes. Exercise main effect.",
        "https://doi.org/10.1152/japplphysiol.00829.2024",
    ),
    "acr": (
        "Heathcote et al., immediate exercise response in 30 healthy volunteers. Large dispersion.",
        "https://cimonline.ca/index.php/cim/article/download/6616/3639",
    ),
}

# Meal tables use the source's flagged time contrasts. No assumption that
# the change can be reversed. Effects applied separately, never stacked.
LIGHT = {
    123: (45.9, 46.6, 46.6, 47.5),
    110: (15.6, 15, 15, None),
    109: (0.84, None, None, 0.82),
    864: (4.21, 4.28, 4.14, 3.98),
    121: (61.8, 63.5, None, None),
    965: (283, None, None, 294),
    122: (0.58, None, 0.52, 0.49),
    850: (3.9, 3.6, 3.7, 4.1),
    115: (9.1, 9.3, 9.4, 9.4),
    133: (2.15, None, None, 2.22),
    127: (77, 83, 85, 82),
    111: (138.8, 140.4, 139.7, 139.4),
    112: (4.2, None, None, 4.46),
}
ANDEAN = {
    124: (72, 73, 74, 76),
    123: (45, None, None, 47),
    110: (3.7, 3.9, 4.3, 4.5),
    109: (66, 77, 88, 88),
    864: (280, 290, None, 270),
    121: (73, 74, 72, 72),
    965: (176, 171, 178, 172),
    122: (10.8, None, 9.58, 7.70),
    850: (1.11, 1.08, 1.19, 1.25),
    115: (2.30, 2.37, 2.38, 2.39),
    133: (0.79, None, 0.83, 0.86),
    127: (17, None, 15, 11),
}
WATER = {124: 2.2, 110: 2.9, 122: 5.2, 864: 2.2, 125: 2.6, 965: 5.3}
POSTURE = {
    102: (2.2, 6.8),
    100: (2.3, 7.1),
    101: (1.7, 6.9),
    108: (5.1, 17.1),
    974: (4.3, 15.2),
    972: (6.9, 23.4),
    107: (4.1, 10.9),
}
WAIST = {20, 31, 32, 36, 6636, 6638, 6639, 6640, 7048, 7052, 7077, 7084, 7085}


@dataclass(frozen=True)
class Challenge:
    source: str
    detail: str
    kind: str
    size: float
    other: float | None = None


def options(k, sex):
    for study, table in [("meal", LIGHT), ("breakfast", ANDEAN)]:
        if k == 7235:
            # Transfer both reported shifts at the very same blood draw.
            # No direct significance test of the derived contrast.
            for i, hours in enumerate((1, 2, 4), 1):
                if table[123][i] is not None and table[115][i] is not None:
                    yield Challenge(
                        study,
                        f"{hours} h",
                        "calcium",
                        table[115][i] / table[115][0],
                        table[123][i] / table[123][0],
                    )
        if k in table:
            base, *values = table[k]
            for hours, target in zip([1, 2, 4], values, strict=True):
                if target is not None:
                    yield Challenge(study, f"{hours} h", "factor", target / base)
    if k in WATER and sex == 2:
        yield Challenge("water", "1 h", "factor", 1 + WATER[k] / 100)
    if k in POSTURE:
        for posture, pct in zip(["sitting", "standing"], POSTURE[k], strict=True):
            yield Challenge("posture", posture, "factor", 1 + pct / 100)
    if k == 1022:
        # A ratio of two simultaneously reported group effects. This is a
        # sensitivity calculation, not the average of individual ratios.
        for i, posture in enumerate(("sitting", "standing")):
            yield Challenge(
                "posture",
                posture + " (derived)",
                "factor",
                (100 + POSTURE[972][i]) / (100 + POSTURE[108][i]),
            )
    if k in WAIST:
        for change in (-2.0, -8.1):
            yield Challenge("waist", f"{change:g} cm", "waist", change)
    if k in (7, 8, 7414):
        for source, detail, systolic, diastolic in [
            ("breath", "seated", -6.4 + 3.0, -2.3 + 1.0),
            ("arm", "lap", 3.9, 4.0),
            ("arm", "side", 6.5, 4.4),
        ]:
            size = {7: systolic, 8: diastolic, 7414: systolic - diastolic}[k]
            yield Challenge(source, detail, "add", size)
    if k == 9:
        yield Challenge("breath", "extra rest", "add", 71.0 - 71.8)
        yield Challenge("pulse", "position change", "add", 85.2 - 70.6)
    for kind, changes in [
        ("A", {7: 15.9 - 9.8, 8: 9.6 - 6.1, 545: 17.9 - 11.9, 691: 18.4 - 10.2}),
        ("B", {7: 14.4 - 9.8, 8: 9.6 - 6.1, 545: 19.6 - 11.9}),
    ]:
        if k in changes:
            yield Challenge("drink", kind, "add", changes[k])
    if k == 692:
        yield Challenge("axis", "inspiration", "add", 70.18 - 55.84)
    if k == 53:
        yield Challenge("grip", "feedback", "add", 1.74 * 0.45359237)
    if k in (81, 83):
        sizes = {81: (0.23, 0.15), 83: (0.032, 0.045)}
        yield Challenge("lung", "post-exercise", "add", sizes[k][sex - 1])
    if k in (81, 82, 84, 1594):
        # PEF is in L/min in the screen, L/s in these tables. Relative
        # contrasts avoid assigning negative values to small lung volumes.
        for posture, ratios in [
            ("standing", {81: 3.48 / 3.60, 82: 3.90 / 4.04, 84: 7.78 / 8.33}),
            (
                "supine",
                {81: 3.255 / 3.604, 82: 3.727 / 4.043, 84: 7.352 / 8.330, 1594: 3.906 / 4.456},
            ),
        ]:
            if k in ratios:
                yield Challenge("lung_position", posture, "factor", ratios[k])
    if k == 142:
        yield Challenge("hydration", "1 h", "add", 1.006 - 1.016)
    if k == 118:
        # 1 mmol of creatinine weighs 0.11312 g. Transfer an absolute
        # increase, not a 19-fold multiplier to people with elevated ACR.
        yield Challenge(
            "acr", "post-exercise", "add", (7.6 - 0.4 if sex == 1 else 5.6 - 0.5) / 0.11312
        )


def move_waist(k, sex, value, waist, delta, ratio=None):
    """Exact one-input substitutions from lwc.measure.common. RFM shares the ratio fit."""
    factor = 1 + delta / waist
    if k == 7077:
        return 100 * expit(logit(value / 100) + 0.053 * delta)
    if k == 36:
        base = 36 - 12 * (sex - 1)
        return value * (base + 20 / (ratio * factor)) / (base + 20 / ratio)
    if k not in WAIST:
        raise ValueError(k)
    return value * factor
