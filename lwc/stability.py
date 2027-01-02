"""Fit score stability, then repeatability in years, then distribute influence.

All quantities passed to fit() come from development participants only.
A native accumulator reproduces the original candidate search. Always
verify the final concordance with the independent Pairs implementation.
"""

import ctypes as ct
import os
import time
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from .balance import AgeBalance
from .combined_study import save
from .files import read_json
from .rank import pairs


def apply(fit, weights, training):
    """Apply one whole-score adjustment to the pre-repeatability coefficients."""
    if "stability" in fit or len(weights) != len(fit["metrics"]):
        raise ValueError("Unexpected stability panel")
    w = np.asarray(weights, float)
    if not np.isfinite(w).all() or w.min() < 0 or abs(w.mean() - 1) > 1e-12:
        raise ValueError("Invalid whole-score weights")
    if training["achieved"] < training["target"]:
        raise ValueError("Mortality constraint failed")
    if "score_constraint" in training:
        if training["spread"] < training["spread_target"]:
            raise ValueError("Between-person spread constraint failed")
        if training["optimized"] > training["original"]:
            raise ValueError("Repeatability in years deteriorated")
        if training["target"] != training["score_constraint"]["achieved"]:
            raise ValueError("Mortality floor must match the score benchmark")
    d = 1 / (np.asarray(fit["overlap"]) ** 2).sum(1)
    base = np.asarray(fit["base_coefficients"])
    np.testing.assert_allclose(
        base, np.asarray(fit["multipliers"]) * d / d.sum(), rtol=1e-12, atol=0
    )
    np.testing.assert_allclose(
        base * np.asarray(fit["repeatability"]) / fit["scale_r"],
        fit["coefficients"],
        rtol=1e-12,
        atol=0,
    )
    fit.update(
        stability=w.tolist(),
        constraint=training,
        individual_coefficients=fit["coefficients"],
        coefficients=(base * w).tolist(),
    )


def matrices(a, b):
    x = np.vstack((a, b))
    c = np.cov(x, rowvar=False, ddof=0)
    n = (b - a).T @ (b - a) / (2 * len(a))
    return c, n


def ranker(ps):
    lib = os.environ.get("LWC_CONCORDANCE")
    if not lib:
        return ps.c
    fast = ct.CDLL(str(Path(lib).resolve())).exact_mass
    ip = np.ctypeslib.ndpointer(np.int32, 1, flags="C_CONTIGUOUS")
    dp = np.ctypeslib.ndpointer(np.float64, 1, flags="C_CONTIGUOUS")
    fast.argtypes = [ct.c_int64, ip, ip, dp, dp]
    fast.restype = ct.c_double
    i, j, w = [
        np.ascontiguousarray(a, dtype=t)
        for a, t in zip((ps.earlier, ps.later, ps.w), (np.int32, np.int32, float), strict=True)
    ]
    if len(w) and max(i.max(), j.max()) >= ps.n:
        raise ValueError("Invalid comparison")
    total = w.sum()

    def calc(z):
        if z.shape != (ps.n,) or not np.isfinite(z).all():
            raise ValueError("Invalid score")
        return fast(len(i), i, j, w, np.round(z, 12)) / total

    return calc


def solve(c, n, ps, q, start, attempted):
    """Use the first constrained COBYLA search, including its feasible starting point."""
    score = ranker(ps)
    target = ps.c(q @ start)
    assert abs(score(q @ start) - target) < 1e-10

    def objective(w):
        variance = w @ c @ w
        return (w @ n @ w) / variance if variance > 0 else np.inf

    best = [objective(start), start.copy(), target]
    count = 0
    t = time.perf_counter()
    print("constraint", len(q), len(ps.w), target, best[0], flush=True)

    def accept(x):
        nonlocal count
        w = np.maximum(x, 0)
        if w.mean() == 0:
            return -1.0
        w /= w.mean()
        fitted = score(q @ w)
        obj = objective(w)
        count += 1
        if fitted >= target + 1.0e-10 and obj < best[0]:
            best[:] = [obj, w.copy(), fitted]
        if count % 100 == 0:
            print(count, round(time.perf_counter() - t, 2), best[0], best[2], flush=True)
        return 25 * (fitted - target)

    def fun(x):
        w = np.maximum(x, 0)
        return objective(w) if w.mean() > 0 else 100.0

    opt = minimize(
        fun,
        start,
        method="COBYLA",
        constraints=[dict(type="ineq", fun=accept)],
        options={"maxiter": 1500, "tol": 5.0e-4, "catol": 1.0e-10, "rhobeg": 0.4},
    )
    exact = ps.c(q @ best[1])
    assert exact >= target and abs(exact - best[2]) < 1.0e-10
    return best[1], dict(
        target=target,
        achieved=exact,
        calls=count,
        status=str(opt.message),
        original=objective(start),
        optimized=best[0],
        n=len(q),
        attempted=attempted,
        pairs=len(ps.w),
    )


def development(fit_data, people, visits, frame, estimates):
    if not frame.partition.eq("development").all():
        raise ValueError("Nondevelopment mortality data")
    keys = fit_data["metrics"]
    if keys != visits["keys"].tolist() or estimates.shape != (len(frame), len(keys)):
        raise ValueError("Mismatched measurements")
    sel = people.partition.eq("development").to_numpy()
    if not people.index.is_unique or not sel.any():
        raise ValueError("Invalid visit pairs")
    a, b = visits["parts"][:, sel]
    c, n = matrices(a, b)
    ok = np.isfinite(estimates).all(1)
    ps = pairs(frame[ok], weighted=False, adjustment=AgeBalance.fit(frame))
    start = np.array(fit_data["coefficients"]) / fit_data["base_coefficients"]
    np.testing.assert_allclose(start, np.asarray(fit_data["repeatability"]) / fit_data["scale_r"])
    return c, n, ps, estimates[ok], start, len(frame)


def fit_files(out, sex, frame, estimates, people, visits, population, readings):
    from .spread import apply_spread, fit_spread, measured_gaps
    from .year_stability import AgeObjective, solve_years, training_profiles

    files = [out / f"{name}-{sex}.json" for name in ("calibration", "fit")]
    full, small = [read_json(path) for path in files]
    c, n, ps, q, start, attempted = development(full, people, visits, frame, estimates)
    benchmark, previous = solve(c, n, ps, q, start, attempted)
    ages = AgeObjective(*training_profiles(out, sex, population, full, people, visits))
    means = visits["parts"][:, people.partition.eq("development").to_numpy()]
    factors, training = solve_years(ages, ps, q, benchmark, previous, means)
    gaps, counts = measured_gaps(population, readings, sex, full)
    info = fit_spread(ps, q, c, n, gaps, factors, ages)
    info["measured"] = counts
    for row, path in zip([full, small], files, strict=True):
        apply(row, factors, training)
        apply_spread(row, info)
        save(path, row)
    return np.asarray(info["factors"]), info
