"""Evaluate a bounded uncertainty score. This API never computes biological age."""

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicHermiteSpline, PchipInterpolator

from lwc.files import read_json, write_json

from .bounded import bounded_rms, interpolate, one_valley
from .smoothing import age_mat

POINTS = 2049


def age_row(m, age):
    if not m["age_knots"][0] - 1e-6 <= age <= m["age_knots"][-1] + 1e-6:
        raise ValueError("Reference age outside the fitted range")
    return age_mat([age], m["age_knots"])[0]


def domain(m, age):
    """Fitted deviation support intersected with quantifiable observed values."""
    row = age_row(m, age)
    mu = float(row @ m["age_marker"])
    r = m["rms"]
    a, b = r["bounds"]
    return max(a, r["grid"][0] + mu), min(b, r["grid"][-1] + mu)


def illustration(m):
    """Support near the reference age. Use only a subset when drawing the graph."""
    r = m["rms"]
    ctx = r["illustration"]
    lo, hi = domain(m, ctx["age"])
    if r["local"] is None:
        return None
    a, b = ctx["bounds"]
    low = max(a, lo, r["local"][0])
    high = min(b, hi, r["local"][1])
    return (low, high) if low < high else None


def mean_se(m, readings, *, age):
    """Estimated months lost and the sampling error of this *full mean*."""
    row = age_row(m, age)
    x = np.asarray(readings, float)
    lo, hi = domain(m, age)
    tol = 1e-12 * max(abs(lo), abs(hi), 1)
    if not np.isfinite(x).all() or (x < lo - tol).any() or (x > hi + tol).any():
        raise ValueError("Reading outside quantifiable or fitted support")
    r = m["rms"]
    c = m["smooth"]
    z = np.clip(x - row @ m["age_marker"], r["grid"][0], r["grid"][-1])
    mu = row @ r["origin"] - CubicHermiteSpline(c["x"], c["y"], c["slope"])(z)
    design = np.array(r["influence"])
    design[:, 1:] += np.asarray(r["rotation"]) @ row
    se = np.linalg.norm(design, axis=1)
    return mu, PchipInterpolator(r["grid"], se, extrapolate=False)(z)


@dataclass
class Score:
    x: np.ndarray
    loss: np.ndarray
    se: np.ndarray
    raw: np.ndarray
    y: np.ndarray
    split: int
    spline: PchipInterpolator

    def at(self, readings):
        values = self.spline(readings)
        if not np.isfinite(values).all():
            raise ValueError("Reading outside quantifiable or fitted support")
        return values

    def minimum(self, limits=None):
        lo, hi = limits or (self.x[0], self.x[-1])
        a, b = self.x[np.flatnonzero(self.y == self.y.min())[[0, -1]]]
        return [float(np.clip(v, lo, hi)) for v in (a, b)]


def curve(m, *, age, points=POINTS):
    """Project before zooming. Never choose a split using the displayed window."""
    a, b = domain(m, age)
    if a >= b or points < 2:
        raise ValueError("No estimable score interval at this age")
    x = np.linspace(a, b, points)
    loss, se = mean_se(m, x, age=age)
    raw = bounded_rms(loss, se, m["rms"]["month"])
    y, split = one_valley(raw)
    return Score(x, loss, se, raw, y, split, interpolate(x, y))


def summary(m):
    r = m["rms"]
    span = illustration(m)
    if span is None:
        return dict(unavailable="No interval with quantifiable readings near this age.")
    score = curve(m, age=r["illustration"]["age"])
    best = score.minimum(span)
    kind = (
        "flat"
        if best == list(span)
        else "low"
        if best[0] == span[0]
        else "high"
        if best[-1] == span[1]
        else "interior"
    )
    return dict(
        bounds=list(span),
        best=best,
        kind=kind,
        score=float(score.at(best[0])),
        grid=len(score.x),
        split=score.split,
        movement=float(max(abs(score.y - score.raw))),
        error=float((score.y - score.raw) @ (score.y - score.raw)),
    )


def attach(root, k, s, r):
    if not r.get("model"):
        return
    from .rms_fit import load

    m = r["model"]
    raw = m["rms"] = load(root, k, s)
    if (
        raw["month"] != r["winning"]["month"]
        or raw["quantified"] + raw["assay"]["flagged"] != r["winning"]["n"]
    ):
        raise ValueError("RMS and monthly samples do not match")
    raw["summary"] = summary(m)


def prepare(root):
    from .cohort import Study
    from .implications import local_context
    from .run import checkpoint, output_path

    root = checkpoint(root)
    folder = root / "illustrations"
    folder.mkdir(exist_ok=True)
    study = Study()
    for r in study.rows:
        k, s = r["metric"], r["sex"]
        obs = read_json(output_path(root, "primary", k, s))
        if obs.get("model"):
            context = local_context(obs, study.frame(k, s))
            write_json(folder / f"{k}-{s}.json", context)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    prepare(parser.parse_args().root)
