"""Admission to the next reconstruction, before looking at any person's readings.

The released Step 14 families and their fitted equations stay replayable. A
failure here applies to the measurement ID in both sexes, for all procedures.
"""

from lwc.combined import SIDES, eligible
from lwc.inputs import DIRECT, ingredients
from lwc.profiles.protocols import CONTINUOUS

from .inputs import FORMULAS, parents

# A reported quantity can also be calculated by a particular laboratory.
# Those routes need their own check, even when the calculator asks for the
# report directly. Collection requirements (e.g. fasting) precede the reading.
# fmt: off
READINGS = frozenset(
    {
        7, 8, 9, 21, 28, 29, 53, 81, 82, 84, 85, 87, 94, 100, 101, 102, 106, 107, 108, 109,
        110, 112, 113, 121, 122, 123, 124, 125, 126, 127, 130, 131, 132, 165, 474, 847, 850,
        864, 951, 958, 960, 1125, 1235, 1239,
    }
)
# fmt: on
CALCULATIONS = {
    118: (1239, 1253),
    128: (),  # J and KOMPAS below
    129: (127, 128),
    972: (),  # Differential counts below
    1022: (),  # Wuhan supplies both counts. Its inverse is not a forward parent of 972.
    2719: (97,),
    6628: (28, 474),
    7074: (53, 7191),
    7088: (21, 26),
}
ROUTES = {
    ("J", 128): (127, "uibc"),
    ("KOMPAS", 128): ("transferrin",),
    **{(w, 972): (108, 1022) for w in (*CONTINUOUS, "II-1976")},
}
INPUTS = {26, 97, 1253, 7191, "uibc", "transferrin"}
EXCLUSIONS = {
    1022: "A zero white cell count makes the lymphocyte fraction 0/0.",
    2719: "Friedewald VLDL requires fasting triglycerides below 400 mg/dL.",
    7088: "The body fat percentage estimate can exceed 100% at positive height and hip girth.",
}
# These are readings, not evaluations of an excluded score. In particular,
# a measured differential is a valid input to the *forward* absolute count.
REPORTED_INPUTS = {(w, 972, 1022) for w in (*CONTINUOUS, "II-1976")}


def review(panels, waves):
    """Fail closed on an unreviewed identity, source calculation or ingredient."""
    metrics = set().union(*panels)
    if (
        metrics != READINGS | CALCULATIONS.keys()
        or any(len(keys) != len(set(keys)) for keys in panels)
        or FORMULAS.keys() != CALCULATIONS.keys() - {1022}
        or not READINGS <= DIRECT.keys()
        or not EXCLUSIONS.keys() <= CALCULATIONS.keys()
    ):
        raise ValueError("Changed biomarker inventory requires a calculation review")
    for wave in set(waves) | {w for w, _ in ROUTES}:
        for k in metrics:
            required = parents(wave, k)
            if required != ROUTES.get((wave, k), CALCULATIONS.get(k, ())):
                raise ValueError(f"Unreviewed calculation for {k} in {wave}")
            rejected = EXCLUSIONS.keys() & set(required)
            if set(required) - metrics - INPUTS or any(
                (wave, k, b) not in REPORTED_INPUTS or parents(wave, b) for b in rejected
            ):
                raise ValueError(f"Unapproved ingredient of {k} in {wave}")
    return [[k for k in keys if k not in EXCLUSIONS] for keys in panels]


def panel_ids(*, released=False):
    """Use the verified, sex-specific intersection and retain its order."""
    from lwc.profiles.database import COVERAGE
    from studies.variation.step14 import INPUT_IDS

    panels = [[t["metric"] for t in eligible(side)] for side in SIDES]
    if released:
        return panels
    for k, required in CALCULATIONS.items():
        if required and tuple(INPUT_IDS[name] for name in ingredients(k)) != required:
            raise ValueError(f"Changed scoring inputs for {k}")
    return review(panels, COVERAGE)
