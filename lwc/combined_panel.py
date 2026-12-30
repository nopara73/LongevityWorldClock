"""Step 19. Reduce the number of supplied readings, never the scope of the score."""

import ctypes as ct
import os
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import expit

from .combined import HERE, SIDES
from .combined_study import correlations, fixed, sample, save
from .inputs import bill, ingredients
from .rank import pairs, weights
from .shapes import Training
from .splits import folds


def gradient_function():
    if not os.environ.get("LWC_CALIBRATE"):
        return None
    fn = ct.CDLL(os.environ["LWC_CALIBRATE"]).gradient

    def arr(t):
        return np.ctypeslib.ndpointer(t, ndim=1, flags="C_CONTIGUOUS")

    f, i = arr(np.float64), arr(np.int32)
    fn.argtypes = [ct.c_int64, i, i, f, f, ct.c_double, f, f, ct.c_int]
    fn.restype = None
    return fn


def calibrate(p, values, fn=None):
    """Solve a nonnegative, no-intercept pairwise logistic regression."""
    x = np.ascontiguousarray(values, dtype=float)
    if not np.isfinite(x).all():
        raise ValueError("Invalid curve")
    if np.ptp(x) == 0:
        return 0.0
    n = 262144
    step = n / np.ptp(x)
    hist = np.zeros(n + 1)
    sums = np.zeros(3)

    def calc(b, init):
        if fn:
            fn(len(p.w), p.earlier, p.later, p.w, x, b, sums, hist, init)
            return sums
        d = x[p.earlier] - x[p.later]
        a = np.abs(d)
        mass = p.w * a
        if init:
            hist[:] = np.bincount((a * b + 0.5).astype(int), mass, minlength=n + 1)
            return mass[d < 0].sum(), 0, mass.sum()
        q = expit(-a * b)
        return mass @ ((d < 0) - q), mass @ (a * q * (1 - q)), mass.sum()

    neg, _, total = calc(step, 1)
    if total == 0:
        return 0.0
    t = np.flatnonzero(hist)
    h = hist[t]
    delta = t / step

    def loss(b):
        return neg - h @ expit(-b * delta)

    upper = 1.0
    while loss(upper) < 0 and upper < 1e6:
        upper *= 2
    b = 0 if loss(0) >= 0 else brentq(loss, 0, upper)
    for _ in range(16):
        g, hess, norm = calc(b, 0)
        if abs(min(0.0, g) if b == 0 else g) / norm < 1e-8:
            return float(b)
        b = max(0.0, b - g / hess)
    raise ArithmeticError("Calibration did not converge")


def order(keys, shares, frame):
    """Choose one additional field by variance of the score recoverable linearly."""
    required = [set(ingredients(k)) for k in keys]
    w = weights(frame)
    cov = np.cov(shares, rowvar=False, aweights=w)
    cross = cov.sum(axis=0)

    def information(fields):
        use = [i for i, a in enumerate(required) if a <= fields]
        if not use:
            return 0
        return cross[use] @ np.linalg.lstsq(cov[np.ix_(use, use)], cross[use], rcond=1e-12)[0]

    path = []
    rest = set(bill(keys))
    while rest:
        field = max(sorted(rest), key=lambda x: information(set(path) | {x}))
        path.append(field)
        rest.remove(field)
    return path


def measure(f, x, sex, tr, va, fn, lock=None):
    from .combined import eligible

    shape = Training.fit(f[tr], x[tr], list(x))
    q = fixed(shape, x[tr], sex)
    p = pairs(f[tr], adjustment="train")
    beta = np.array([calibrate(p, v, fn) for v in q.T])
    adj = p.adjustment
    del p
    r = correlations(f[tr], q)
    d = 1 / (r * r).sum(1)
    coeff = beta * d / d.sum()
    path = order(list(x), q * coeff, f[tr])
    if lock:
        locked = eligible(SIDES[sex - 1])
        np.testing.assert_allclose(beta, [v["multiplier"] for v in locked], atol=2e-8, rtol=2e-6)
        np.testing.assert_allclose(
            coeff, [v["final_coefficient"] for v in locked], atol=2e-9, rtol=2e-6
        )
        return dict(
            order=path,
            training=int(tr.sum()),
            max_multiplier_diff=float(
                max(abs(b - t["multiplier"]) for b, t in zip(beta, locked, strict=True))
            ),
        )
    p = pairs(f[va], adjustment=adj)
    result = []
    for i in range(1, len(path) + 1):
        keep = set(path[:i])
        partial = x[va].copy()
        for k in x:
            if not set(ingredients(k)) <= keep:
                partial[k] = np.nan
        pred = fixed(shape, partial, sex) @ coeff
        result.append(p.c(pred))
    return dict(order=path, people=int(va.sum()), mass=float(p.w.sum()), pairs=len(p.w), c=result)


def analyze(sex):
    frame, raw, part = sample(sex)
    tr = part == "development"
    f, x = frame[tr], raw[tr]
    code = folds(f)
    fn = gradient_function()

    def cycle(i):
        print(sex, "fold", i, flush=True)
        return measure(f, x, sex, code != i, code == i, fn, i == 5)

    # The same upstream curves are under study in every fold.
    final = cycle(5)
    splits = [cycle(i) for i in range(5)]
    c = np.average([g["c"] for g in splits], axis=0, weights=[g["mass"] for g in splits])
    targets = {
        str(j): int(np.flatnonzero(c >= 0.5 + (c[-1] - 0.5) * j / 100)[0]) + 1 for j in (90, 95, 99)
    }
    print(sex, targets, c[-1], flush=True)
    save(
        HERE / f"budget-{SIDES[sex - 1]}.json",
        dict(**final, folds=splits, c=c.tolist(), targets=targets),
    )


if __name__ == "__main__":
    for s in sys.argv[1:] or ["1", "2"]:
        analyze(int(s))
