"""The fixed Step 14 panel. No participant data or ages needed for personal scores."""

import json
from functools import lru_cache

import numpy as np

from .files import ROOT, read_json, sha256
from .inputs import bill, compute, ingredients
from .reference_draws import conditional
from .shapes import GRID, QUAD
from .years import Scale

HERE = ROOT / "studies/scoring"
SEL = ROOT / "research/selection"
SIDES = ("men", "women")


@lru_cache(maxsize=1)
def curves():
    return {
        (c["metric"], c["sex"]): c
        for c in map(json.loads, (SEL / "curves.jsonl").read_text("utf8").splitlines())
    }


def eligible(side):
    sex = SIDES.index(side) + 1
    frozen = read_json(HERE / "weights.json")
    for name, digest in frozen["sha256"].items():
        if sha256(SEL / name) != digest:
            raise ValueError("Different selection or curve grid")
    terms = frozen[side]
    r = read_json(SEL / "results.json")
    approved = [k for k, s in r["steps"]["14"]["pairs"] if s == sex]
    if approved != [v["metric"] for v in terms]:
        raise ValueError("Ineligible panel")
    return terms


def grid(metric, sex):
    curve = curves()[metric, sex]
    x = np.array(curve["x"])
    s = np.array(curve["score"])
    a, b = curve["measured"]
    return x, (s - min(s[a:b])) * 365.25 / curve["month"]


def export(side, shape, corr):
    sex = SIDES.index(side) + 1
    terms = []
    terms_in = eligible(side)
    for t, f in zip(terms_in, shape.features, strict=True):
        k = t["metric"]
        assert k == f.key
        c = curves()[k, sex]
        terms.append(
            dict(
                **t,
                inputs=ingredients(k),
                month=c["month"],
                bounds=c["limits"],
                minimum=c["minimum"],
                capacity=c["capacity"],
                center=f.center,
                scale=f.scale,
                log=f.log,
                robust=f.robust.tolist(),
                support=f.limits.tolist(),
            )
        )
    return dict(
        side=side,
        terms=terms,
        fields=bill(shape.keys),
        correlation=shape.geometry.raw.tolist(),
        overlap=corr.tolist(),
    )


def instrument(side, folder=HERE):
    obj = read_json(folder / f"{side}.json")
    for t in obj["terms"]:
        x, y = grid(t["metric"], SIDES.index(side) + 1)
        t.update(x=x.tolist(), y=(y * t["final_coefficient"]).tolist())
    return obj


def scale(model):
    return Scale(**model["scale"])


def permitted(model, readings):
    """Project legacy submissions before range, consistency or completeness checks."""
    if not isinstance(readings, dict):
        raise ValueError("Expected a set of measurements")
    ignored = model.get("ignored_fields", ())
    return {k: v for k, v in readings.items() if k not in ignored}


def observations(model, readings):
    from .score import input_limits

    readings = permitted(model, readings)
    if set(readings) - set(model["fields"]):
        raise ValueError("Unknown reading")
    for key, x in readings.items():
        lo, inclusive, hi = input_limits(key)
        if (
            type(x) not in (int, float)
            or not np.isfinite(float(x))
            or (lo is not None and (x < lo or (x == lo and not inclusive)))
            or (hi is not None and x > hi)
        ):
            raise ValueError(f"Invalid {key}")
    for a, b in (
        ("other_grip", "grip"),
        ("fev1", "fvc"),
        ("lymphocytes", "wbc"),
        ("albumin", "total_protein"),
        ("dbp", "sbp"),
    ):
        if (
            a in readings
            and b in readings
            and (
                readings[a] > readings[b]
                or (a in ("dbp", "albumin") and readings[a] == readings[b])
            )
        ):
            raise ValueError(f"Inconsistent {a} and {b}")
    values = []
    for t in model["terms"]:
        if t.get("final_coefficient") == 0 or not all(k in readings for k in t["inputs"]):
            values.append(np.nan)
            continue
        v = compute(t["metric"], readings, 1 + SIDES.index(model["side"]))
        if not np.isfinite(v) or (len(t["inputs"]) > 1 and v <= 0):
            raise ValueError("Check the inputs for " + t["name"])
        values.append(v)
    return np.array(values)


def standard(t, v):
    return np.clip(((np.log(v) if t["log"] else v) - t["center"]) / t["scale"], *t["robust"])


def missing(t, z):
    x = t["center"] + t["scale"] * z
    return np.interp(np.clip(np.exp(x) if t["log"] else x, *t["support"]), t["x"], t["y"])


def score(model, readings, *, draws=10000):
    readings = permitted(model, readings)
    values = observations(model, readings)
    seen = np.isfinite(values)
    if not seen.any():
        raise ValueError("No complete measurement")
    if "reconstruction" in model:
        from .personal import personal

        return personal(model, readings, values)
    terms = model["terms"]
    z = np.array([standard(t, v) for t, v in zip(terms, values, strict=True) if np.isfinite(v)])
    lost = np.flatnonzero(~seen)
    contrib = np.array(
        [
            np.interp(v, t["x"], t["y"]) if np.isfinite(v) else 0.0
            for t, v in zip(terms, values, strict=True)
        ]
    )
    spread = 0.0
    if lost.size:
        b, fac, sd = conditional(np.asarray(model["correlation"]), seen, lost)
        mu = z @ b
        sim = np.zeros(draws)
        if draws:
            cloud = np.random.default_rng(116720).standard_normal((draws, len(lost))) @ fac + mu
        for j, k in enumerate(lost):
            contrib[k] = missing(terms[k], mu[j] + sd[j] * GRID) @ QUAD
            if draws:
                sim += missing(terms[k], cloud[:, j])
        spread = float(sim.std()) if draws else None
    total = float(contrib.sum())
    return dict(
        score=total,
        sd=spread,
        known=int(seen.sum()),
        years=scale(model)(total),
        contributions=contrib.tolist(),
    )
