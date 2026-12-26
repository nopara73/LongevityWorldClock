"""First-order propagation in smooth derived quantities.

Each slope multiplies a *relative* input error. Estimates use zero correlation
as a visible scenario. The two limiting standard deviations require no choice
of correlation matrix. Neither an input's CV nor the scenario is clinical truth.
"""

from dataclasses import asdict

import numpy as np
from scipy.special import expit, logit

from lwc.inputs import DIRECT, ingredients, lorentz

from .evidence import Scale, scales

DERIVED = {
    31,
    32,
    36,
    118,
    129,
    1226,
    6603,
    6610,
    6626,
    6628,
    6636,
    6638,
    6639,
    6640,
    7048,
    7052,
    7075,
    7077,
    7082,
    7083,
    7084,
    7085,
    7088,
    7152,
    7235,
    7482,
}
KEYS = {
    DIRECT[k]: k
    for k in (
        19,
        20,
        21,
        28,
        29,
        474,
        85,
        94,
        95,
        97,
        107,
        115,
        119,
        120,
        123,
        125,
        127,
        128,
        951,
        972,
        1239,
    )
}
SPECIAL = {
    "mass": Scale("tape", "SD", 0.17),
    "height": Scale("tape", "SD", 0.38),
    "urine_creatinine": Scale("urine_creatinine", "CV%", np.median([4.5, 1.6, 1.7, 1.8])),
}


def inputs(k, v):
    """Recover the measured size in cm without estimating it from age or sex."""
    needed = ingredients(k)
    x = {name: v[KEYS[name]].to_numpy(float) for name in needed if name in KEYS}
    if "height" in needed:
        if "waist" in x:
            x["height"] = x["waist"] / v[31].to_numpy(float)
        elif k == 7088:
            x["height"] = 100 * (x["hip"] / (v[k].to_numpy(float) + 18)) ** (2 / 3)
        else:
            x["height"] = 100 * np.sqrt(x["mass"] / v[27].to_numpy(float))
    # Relative errors of the two urine assays enter log ACR directly.
    # Neither raw urine creatinine nor a guessed denominator is needed.
    return x


def slopes(k, sex, x):
    """Derivative of the named output scale w.r.t. log inputs, in ingredient order."""
    if k in (31, 32, 118, 129, 1226, 6610, 7048, 7075):
        return "log", (1, -1)
    if k == 6603:
        return "log", (1, 1)
    if k == 6626:
        return "raw", (1, 1)
    if k == 6628:
        return "raw", (x["arm"], -np.pi * x["triceps"] / 10)
    if k == 36:
        h = 20 * x["height"] / x["waist"]
        a = h / (36 - 12 * (sex - 1) + h)
        return "log", (-a, 1, a - 2)
    if k == 6638:
        return "log", (1, -2 / 3, 5 / 6)
    if k == 6639:
        return "log", (1, -0.5, 0.5)
    if k == 6640:
        bmi = x["mass"] / (x["height"] / 100) ** 2
        intercept, slope = (39.68, 1.88) if sex == 1 else (36.58, 1.89)
        fraction = slope * bmi / (intercept + slope * bmi)
        return "log", (1, -fraction, 2 * fraction, 1, -1)
    if k == 7052:
        return "log", (1, -0.5)
    if k == 7077:
        d = 0.139 * x["mass"] / (x["height"] / 100) ** 2
        return "logit", (0.053 * x["waist"], d, -2 * d, 0.953, 0.718)
    if k == 7082:
        total = 2 * x["fpg"] + x["tg"]
        a = total * np.log(total)
        return "log", (1, -2, 2 * x["fpg"] / a, x["tg"] / a, -1 / np.log(x["hdl"]))
    if k in (7083, 7084, 7085):
        prefix = {7083: (1, -2), 7084: (1,), 7085: (1, -1)}[k]
        d = 1 / np.log(x["tg"] * x["fpg"] / 2)
        return "log", (*prefix, d, d)
    if k == 7088:
        return "offset log", (1, -1.5)
    if k == 7152:
        return "raw", (10 * x["albumin"], 5 * x["lymphocytes"])
    if k == 7235:
        return "raw", (x["calcium"], -0.8 * x["albumin"])
    if k == 7482:
        reference = lorentz(x["height"], sex)
        ratio = x["mass"] / reference
        d = 41.7 * ratio * (ratio < 1)
        elasticity = (1 - 1 / (2.5 + 1.5 * (sex == 1))) * x["height"] / reference
        return "raw", (14.89 * x["albumin"], d, -d * elasticity)
    raise KeyError(k)


def spread(parts):
    """Lengths of sums of vectors with given lengths, with independence for comparison."""
    a = np.abs(np.stack(np.broadcast_arrays(*parts)))
    high = a.sum(axis=0)
    return np.maximum(2 * a.max(axis=0) - high, 0), np.sqrt((a * a).sum(axis=0)), high


def endpoints(value, kind, sd, z):
    d = sd * z / np.sqrt(2)
    if kind == "logit":
        original = logit(value / 100)
        a, b = 100 * expit(original - d), 100 * expit(original + d)
    elif kind == "raw":
        a, b = value - d, value + d
    else:
        offset = {"log": 0, "offset log": 18}[kind]
        a, b = (value + offset) * np.exp(-d) - offset, (value + offset) * np.exp(d) - offset
    # Avoid round-off inducing rank changes when component errors cancel.
    return np.where(d == 0, value, a), np.where(d == 0, value, b)


def propagate(c, v, field, integrate, nodes):
    k, sex = c.row["metric"], c.row["sex"]
    if k not in DERIVED:
        return None
    # The screening release shares the waist / height fit with RFM.
    k = 31 if k == 6636 else k
    x = inputs(k, v)
    transform, gradient = slopes(k, sex, x)
    sources = {}
    parts = []
    for name, slope in zip(ingredients(k), gradient, strict=True):
        if name in SPECIAL:
            scale = SPECIAL[name] if field == "analytical" else None
        else:
            scale = scales(KEYS[name], sex)[int(field == "analytical")]
        if scale is None:
            return None
        sources[name] = asdict(scale)
        if scale.unit == "SD":
            relative = scale.magnitude / x[name]
        else:
            relative = np.sqrt(np.log1p((scale.magnitude / 100) ** 2))
        parts.append(relative * slope)
    low, mid, high = spread(parts)

    def evaluate(sd):
        result = integrate(c, nodes, lambda z: endpoints(c.values, transform, sd, z))
        return dict(**result, median_sd=float(np.median(sd)))

    return dict(
        source="propagated",
        unit=transform,
        inputs=sources,
        **evaluate(mid),
        min_sd=evaluate(low),
        max_sd=evaluate(high),
    )
