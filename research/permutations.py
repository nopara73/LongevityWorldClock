"""Pooled age-residual block randomization for the common-duration test."""

import ctypes
import itertools
import os
from functools import lru_cache
from pathlib import Path

import numpy as np
from numpy.ctypeslib import ndpointer

from .fit import Unsupported, limits, projectors


def exchange_sets(f, ix, seed):
    """Whole primary sampling units of equal measured size, regardless of origin.

    The within-unit order uses age and independent, fixed tie breakers. A
    donor contributes its entire vector, once. No selection on exit times.
    """
    unit = f.unit[ix]
    order = np.lexsort((np.random.default_rng(seed).random(len(ix)), f.age[ix], unit))
    _, first, counts = np.unique(unit[order], return_index=True, return_counts=True)
    return [order[first[counts == k, None] + np.arange(k)] for k in np.unique(counts)]


def allocation(groups, draws):
    """Enumerate all assignments when that is cheaper. No factorial overflow."""
    count = 1
    for g in groups:
        for n in range(2, len(g) + 1):
            count *= n
            if count > draws + 1:
                return draws, False
    return count - 1, True


def randomizations(groups, n, draws, seed, batch=256):
    """Yield the observed ordering first, then independent draws (or all)."""
    rng = np.random.default_rng(seed)
    work = [g for g in groups if len(g) > 1]
    b, exact = allocation(groups, draws)
    order = np.arange(n, dtype=np.int32)
    if exact:
        rows = np.tile(order, (b + 1, 1))
        for i, a in enumerate(
            itertools.product(*(itertools.permutations(range(len(g))) for g in work))
        ):
            for g, seq in zip(work, a, strict=True):
                rows[i, g] = g[list(seq)]
        yield rows
        return
    for start in range(0, b + 1, batch):
        rows = np.tile(order, (min(batch, b + 1 - start), 1))
        part = rows[int(start == 0) :]
        for g in work:
            ids = rng.permuted(np.broadcast_to(np.arange(len(g)), (len(part), len(g))), axis=1)
            part[:, g] = g[ids]
        yield rows


def age_residuals(age, value):
    """Age-only location and scale. The mortality record is never used here.

    Estimate the residual RMS at age quartiles using linear hat weights.
    Interpolate continuously. For a single age the common scale cancels.
    """
    q, _, knots = projectors(age)
    mean = q @ (q.T @ value)
    r = value - mean
    weights = np.column_stack([np.interp(age, knots, c) for c in np.eye(len(knots))])
    df = weights.sum(axis=0)
    use = df > 0
    rms = np.sqrt((weights[:, use].T @ (r * r)) / df[use])
    scale = np.interp(age, knots[use], rms)
    standardized = np.divide(r, scale, out=np.zeros_like(r), where=scale > 0)
    return mean, scale, standardized


def studies(waves):
    # A conservative count of cross-study exchanges. Keep all rounds of
    # NHANES together and both CRELES cohorts together for this audit.
    unique, codes = np.unique(waves, return_inverse=True)

    def program(s):
        if s in ("I-1971", "II-1976", "III", *list("ABCDEFGHIJ")):
            return "NHANES"
        return s.split("-")[0]

    return np.unique([program(str(s)) for s in unique], return_inverse=True)[1][codes]


def shuffled(f, ix, draws, seed):
    groups = exchange_sets(f, ix, [seed, 1])
    count, exact = allocation(groups, draws)
    origin = np.unique(f.wave[ix], return_inverse=True)[1]
    opportunities = sum(g.size for g in groups if len(g) > 1)
    study = studies(f.wave[ix])
    abroad = sum(g.size for g in groups if np.unique(study[g[:, 0]]).size > 1)
    across = sum(g.size for g in groups if np.unique(origin[g[:, 0]]).size > 1)
    mean, scale, z = age_residuals(f.age[ix], f.value[ix])
    values = np.empty((count + 1, len(ix)))
    between = 0
    cross = 0
    moved = 0
    i = 0
    for order in randomizations(groups, len(ix), draws, [seed, 2]):
        j = i + len(order)
        values[i:j] = mean + scale * z[order]
        moved += int((order != np.arange(len(ix))).sum())
        between += int((study[order] != study).sum())
        cross += int((origin[order] != origin).sum())
        i = j
    assert i == count + 1
    values[0] = f.value[ix]
    return values, dict(
        n=len(ix),
        units=sum(map(len, groups)),
        waves=int(origin.max() + 1),
        movable=opportunities,
        crossable=across,
        studies=int(study.max() + 1),
        across_study=abroad,
        between=between,
        moved=moved,
        cross=cross,
        exact=exact,
        draws=count,
        spread=[float(scale.min()), float(scale.max())],
    )


@lru_cache(maxsize=1)
def native():
    f = ctypes.CDLL(str(Path(os.environ["LWC_REFIT"]).resolve(strict=True))).scan
    d = ndpointer(dtype=np.float64, flags=("C_CONTIGUOUS", "ALIGNED"))
    i = ndpointer(dtype=np.int32, flags=("C_CONTIGUOUS", "ALIGNED"))
    f.argtypes = [ctypes.c_int] * 6 + [d, i, d, d, d, i, i, i, d]
    f.restype = ctypes.c_int
    return f


def layouts(f, ix):
    """For each unchanged eligible set, reuse only biomarker-free calculations."""
    observed = limits(f)[1][ix]
    # Every stratum retains its original total number of design units.
    u = f.unit[ix]
    g = f.stratum[u]
    total = np.bincount(f.stratum)
    order = np.lexsort((u, g))
    last = 0
    for t in np.unique(observed[observed > 0]):
        horizons = np.arange(last + 1, t + 1)
        last = t
        pick = order[observed[order] >= t]
        local = ix[pick]
        if len(local) < 4:
            continue
        try:
            q = projectors(f.age[local])[0]
        except Unsupported:
            continue
        y = np.minimum(f.time[local] - horizons[:, None], 0.0)
        y0 = y - (y @ q) @ q.T
        sse = np.einsum("ij,ij->i", y0, y0)
        y -= y.mean(axis=1)[:, None]
        ss = np.einsum("ij,ij->i", y, y)
        keep = (ss > 0) & (sse >= 1e-12 * ss)
        if not keep.any():
            continue
        ue = np.r_[np.flatnonzero(np.diff(u[pick])) + 1, len(pick)]
        strata = g[pick[ue - 1]]
        se = np.r_[np.flatnonzero(np.diff(strata)) + 1, len(strata)]
        sizes = total[strata[se - 1]]
        yield (
            horizons[keep],
            np.ascontiguousarray(q.T),
            np.ascontiguousarray(y0[keep]),
            sse[keep],
            [np.ascontiguousarray(v, dtype=np.int32) for v in (pick, ue, se, sizes)],
        )


def refit(f, ix, values):
    """Recompute the full raw statistic surface, including the observed row."""
    scan = native()
    out = np.full((len(values), int(f.limit[ix].max(initial=0))), -1.0)
    for months, qt, y, yy, (pick, ue, se, sizes) in layouts(f, ix):
        raw = np.full((len(values), len(months)), -1.0)
        code = scan(
            len(values),
            len(ix),
            len(pick),
            len(qt),
            len(months),
            len(se),
            values,
            pick,
            qt,
            y,
            yy,
            ue,
            se,
            sizes,
            raw,
        )
        if code or not np.isfinite(raw).all():
            raise RuntimeError(f"Native duration fit failed ({code})")
        out[:, months - 1] = raw
    return out
