"""Evaluate a bounded uncertainty score. This API never computes biological age."""

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicHermiteSpline, PchipInterpolator
from scipy.optimize import isotonic_regression

from lwc.files import read_json, write_json

from .bounded import bounded_rms, interpolate, one_valley

POINTS = 2049


def domain(m):
    """Range of quantified readings at the selected follow-up."""
    return tuple(m["rms"]["bounds"])


def illustration(m):
    """Only the data-supported central range enters medical comparisons."""
    lo, hi = domain(m)
    a, b = m["rms"]["illustration"]["bounds"]
    low, high = max(a, lo), min(b, hi)
    return (low, high) if low < high else None


def mean_se(m, readings, *, extrapolate=False):
    """Standardized months lost and uncertainty. Outside support requires opt-in.

    Continue the fitted mean along the tangent at the last quantified
    reading. The variance of that line includes the covariance of its level
    and slope. The additional uncertainty from unknown curvature grows with
    the cube of the distance from the boundary, in original units.
    """
    x = np.asarray(readings, float)
    lo, hi = domain(m)
    tol = 1e-12 * max(abs(lo), abs(hi), 1)
    if not np.isfinite(x).all():
        raise ValueError("Expected finite readings")
    if not extrapolate and ((x < lo - tol).any() or (x > hi + tol).any()):
        raise ValueError("Reading outside quantified support")
    r, c = m["rms"], m["smooth"]
    z = np.clip(x, lo, hi)
    mu = r["origin"] - CubicHermiteSpline(c["x"], c["y"], c["slope"])(z)
    se = PchipInterpolator(r["grid"], r["se"], extrapolate=False)(z)
    if extrapolate:
        for j, boundary in enumerate((lo, hi)):
            d = np.where(x < lo if j == 0 else x > hi, x - boundary, 0.0)
            cov = np.asarray(r["covariance"][j])
            tangent = cov[0, 0] + d * (2 * cov[0, 1] + cov[1, 1] * d)
            extra = r["diffusion"]["tau2"] * abs(d) ** 3 / 3
            mu = mu + d * r["slopes"][j]
            se = np.where(d != 0, np.sqrt(np.maximum(0.0, tangent) + extra), se)
    return mu, se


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


def tail(raw, anchor, can_fall):
    """Project outward from an immovable measured endpoint."""
    if can_fall:
        y, _ = one_valley(raw)
        mid = int(np.argmin(y))
        if y[mid] < anchor:
            y[: mid + 1] = np.minimum(y[: mid + 1], anchor)
            return y
    return np.maximum(anchor, isotonic_regression(raw).x)


def curve(m, *, points=POINTS, extend=None):
    """One score per reading. A plot extension cannot alter any measured score.

    Always project the measured grid first. Extrapolations are optional.
    A further decline can only continue a decline to a boundary. When the
    measured optimum is interior, both outward continuations must rise or
    stay flat. Interpolate each part separately to preserve the measured fit.
    """
    a, b = domain(m)
    if a >= b or points < 2:
        raise ValueError("No estimable score interval")
    x = np.linspace(a, b, points)
    loss, se = mean_se(m, x)
    raw = bounded_rms(loss, se, m["rms"]["month"])
    y, split = one_valley(raw)
    spline = interpolate(x, y)
    if extend is not None:
        low, high = extend
        if not np.isfinite([low, high]).all() or low > a or high < b:
            raise ValueError("Extension must include the quantified interval")
        left = np.linspace(low, a, points)[:-1] if low < a else np.array([])
        right = np.linspace(b, high, points)[1:] if high > b else np.array([])
        enlarged = np.r_[left, x, right]
        loss, se = mean_se(m, enlarged, extrapolate=True)
        raw = bounded_rms(loss, se, m["rms"]["month"])
        j = len(left)
        if len(left):
            v = tail(raw[:j][::-1], y[0], y[0] < y[-1] and y[0] == y.min())
            y = np.r_[v[::-1], y]
        if len(right):
            v = tail(raw[j + points :], y[-1], y[-1] < y[j] and y[-1] == y.min())
            y = np.r_[y, v]
        out = interpolate(enlarged, y)
        out.c[:, j : j + points - 1] = spline.c
        x, spline, split = enlarged, out, int(np.argmin(y))
    return Score(x, loss, se, raw, y, split, spline)


def summary(m):
    span = domain(m)
    score = curve(m)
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
