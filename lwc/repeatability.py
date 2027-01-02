"""Measure reproducibility of a fixed mortality-curve contribution on independent visits."""

from pathlib import Path
from types import SimpleNamespace

import numpy as np

from studies.variation import files, grip
from studies.variation.pairs import repeated

from .combined import grid
from .profiles.retests import qualified


def reliability(a, b):
    """Visits have equal mass. Keep the signed estimate for the evidence."""
    x, y = np.asarray(a, float), np.asarray(b, float)
    if x.shape != y.shape or x.ndim != 1 or not np.isfinite([x, y]).all():
        raise ValueError("Invalid retest pairs")
    if len(x) < 2:
        return None
    v = np.var(np.r_[x, y])
    return float(1 - np.mean((x - y) ** 2) / (2 * v)) if v > 0 else None


def vitamin_d(x):
    # CDC analytical note, original 1988–94 RIA (nmol/L) to LC-MS/MS equivalent.
    # The first visit is already standardized by VID_NH3. 8.7 codes a lower limit.
    x = x.where(x > 8.7)
    return (1.57548 + 0.8429 * x).where(x <= 102.2074, 59.2296 + 0.2788 * x)


def retests(
    p, raw, keys, sex, directory=Path(".artifacts/variation"), external=Path(".artifacts/retests")
):
    if not p.partition.eq("development").all() or not p.sex.eq(sex).all():
        raise ValueError("Only development participants of this sex")
    files.verify(directory)
    second, days = repeated(directory, SimpleNamespace(people=p))
    clean = qualified(second)
    if 130 in keys:
        clean[130] = vitamin_d(second[130])
    # The external data are disjoint from all folds. Only the survivors file
    # identifies each participant's sex. Do not infer sex from strength.
    women = grip.bilateral(grip.matching_hands(external)["survivors"])
    out = {}
    for k in keys:
        if k in (grip.BEST, grip.SUM):
            a, b = women[k].T if sex == 2 else (np.array([]), np.array([]))
            t = np.full(len(a), 7)  # entire 3–7 day window belongs to the early group
            folds = np.full(len(a), -1)
        else:
            idx = clean[k].dropna().index.intersection(raw[k].dropna().index)
            a, b = raw.loc[idx, k], clean.loc[idx, k]
            t = days.loc[idx].to_numpy()
            folds = p.loc[idx, "fold"].to_numpy()
        xs, ys = grid(k, sex)
        out[k] = (np.interp(a, xs, ys), np.interp(b, xs, ys), t, folds)
    return out


def factors(data, fold=None):
    checks = []
    for k, (a, b, days, folds) in data.items():
        use = np.ones(len(a), bool) if fold is None else folds != fold
        row = dict(metric=k)
        for label, m in (("all", use), ("early", use & (days <= 16)), ("late", use & (days > 16))):
            row[label] = dict(n=int(m.sum()), r=reliability(a[m], b[m]))
        checks.append(row)
    estimates = np.array([r["all"]["r"] for r in checks], float)
    if not np.isfinite(estimates).any():
        raise ValueError("No estimable retest weights")
    # No reversals. A missing sex-specific estimate gets the typical multiplier,
    # explicitly labelled as a substitution, never represented as measured.
    r = np.maximum(0, np.where(np.isfinite(estimates), estimates, np.nanmedian(estimates)))
    if not r.mean() > 0:
        raise ValueError("All contributions have nonpositive repeatability")
    return dict(retests=checks, repeatability=r.tolist(), scale_r=float(r.mean()))


def adjust(row, data, fold=None):
    if "repeatability" in row:
        raise ValueError("Repeatability already applied")
    row.update(factors(data, fold))
    row["base_coefficients"] = row["coefficients"]
    row["coefficients"] = (
        np.asarray(row["coefficients"]) * np.asarray(row["repeatability"]) / row["scale_r"]
    ).tolist()
