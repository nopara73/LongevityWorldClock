"""Private regeneration of the aggregate Step 13 input comparisons. No individual rows leave memory."""

from collections import Counter

import numpy as np

from lwc.assays import _martin_factors
from lwc.inputs import compute, lorentz
from lwc.observations import readings
from research.cohort import Study
from research.fit import limits
from research.resolution import resolution
from research.review import digest

from .atlas import curves
from .conflicts import review
from .input_review import capacity, combined, fields, input_rules
from .parts import cuts, weight_advice
from .reviewer import intervals, read, write


def weights(k, s):
    return (
        (s == 1 and 39.68 or 36.58),
        (s == 1 and 1.88 or 1.89),
        (1.31 / 1.03 if s == 1 else 1.52 / 0.81) * 0.01129 / 0.02586,
    )


def measure(k, s, X):
    z = [X[v] for v in fields(k)]
    a, b = z[:2]
    if k == 27:
        return a / (b / 100) ** 2
    if k == 31:
        return a / b
    if k == 6636:
        return 64 + 12 * (s == 2) - 20 * b / a
    if k == 93:
        return a - b - z[2] / 5
    if k == 96:
        return a - b
    if k == 1226:
        return a / b
    if k == 1230:
        t = z[2]
        return a / 0.948 - b / 0.971 - (t / 8.56 + t * (a - b) / 2140 - t**2 / 16100) - 9.44
    if k == 545:
        return a / np.sqrt(60 / b)
    if k == 6705:
        return a * b / (z[2] * z[3])
    if k == 7235:
        return a + 0.8 * (4 - b)
    if k == 7077:
        return 100 / (
            1
            + np.exp(
                -(
                    0.953 * np.log(z[3])
                    + 0.139 * b / (z[2] / 100) ** 2
                    + 0.718 * np.log(z[4])
                    + 0.053 * a
                    - 15.745
                )
            )
        )
    if k in (32, 83, 103, 104, 105, 118, 129, 6610, 7048, 7075, 7080):
        return {103: 10, 104: 10, 105: 100, 118: 100, 129: 100, 6610: 2.5}.get(k, 1) * a / b
    if k == 6603:
        return a * b / 405
    if k == 6626:
        return np.log(a * b / 2)
    if k == 6628:
        return a - np.pi * b / 10
    if k == 7052:
        return a / np.sqrt(b)
    if k == 7074:
        return a + b
    if k == 7088:
        return a / (b / 100) ** 1.5 - 18
    if k == 7152:
        return a * 10 + b * 5
    if k == 7414:
        return a - b
    if k in [7482, 7569]:
        ref = lorentz(z[2], s) if k == 7482 else 22 * (z[2] / 100) ** 2
        return 14.89 * a + 41.7 * np.minimum(b / ref, 1)
    if k == 7082:
        return a / (b / 100) ** 2 * np.log(2 * z[2] + z[3]) / np.log(z[4])
    if k in [7083, 7084, 7085]:
        return np.log(z[-1] * z[-2] / 2) * (
            a / (b / 100) ** 2 if k == 7083 else a if k == 7084 else a / b
        )
    h = z[2]
    bmi = b / (h / 100) ** 2
    if k == 36:
        return bmi * (0.36 - 0.12 * (s == 2) + 0.2 * h / a)
    if k == 6638:
        return a / 100 / (bmi ** (2 / 3) * np.sqrt(h / 100))
    if k == 6639:
        return (a / 100) / (0.109 * np.sqrt(100 * b / h))
    if k == 6640:
        x, y, w = weights(k, s)
        return a / (x + y * bmi) * w * z[3] / z[4]
    raise ValueError(k)


def bounds(k, s, v, X, lo, hi):
    if k == 83:
        if v == "fvc":
            lo = np.maximum(X["fev1"], lo)
        else:
            hi = np.minimum(X["fvc"], hi)
    if k == 7414:
        if v == "sbp":
            lo = np.maximum(X["dbp"], lo)
        else:
            hi = np.minimum(X["sbp"], hi)
    if k == 7074:
        if v == "grip":
            lo = np.maximum(X["other_grip"], lo)
        else:
            hi = np.minimum(X["grip"], hi)
    if k == 36:
        if v == "waist":
            lo = np.maximum(lo, 20 * X["height"] / (64 + 12 * (s == 2)))
        if v == "height":
            hi = np.minimum(hi, X["waist"] * (64 + 12 * (s == 2)) / 20)
    if k in (7482, 7569):
        if v == "mass":
            hi = np.minimum(
                hi, lorentz(X["height"], s) if k == 7482 else 22 * (X["height"] / 100) ** 2
            )
        if v == "height":
            c = 4 if s == 1 else 2.5
            lo = np.maximum(
                lo,
                (X["mass"] + 100 - 150 / c) / (1 - 1 / c)
                if k == 7482
                else np.sqrt(X["mass"] / 22) * 100,
            )
    if k in (93, 96, 1226, 1230):
        if v == "tc":
            lo = np.maximum(lo, X["hdl"])
        if v == "hdl":
            hi = np.minimum(hi, X["tc"])
    return lo, hi


def continuous(k, s, v, X, curve, edges, healthy, patterns):
    # After removing capped regions each formula is monotone in each input.
    # Intersect the image of each band with each strict arm of the *score*.
    # There is no grid, minimum effect or extrapolation in this test.
    vals = X[v]
    lo, hi = bounds(k, s, v, X, np.full_like(vals, vals.min()), np.full_like(vals, vals.max()))
    # First record the full movement. WCRF's advice only applies to a
    # within-range movement, evaluated below on the clipped interval.
    if v == "mass" and healthy.all():
        h2 = (X["height"] / 100) ** 2
        lo = np.maximum(lo, 18.5 * h2)
        hi = np.minimum(hi, 24.9 * h2)
    valid = hi > lo
    grid = [lo, *[np.clip(b, lo, hi) for b in edges], hi]
    images = np.stack([measure(k, s, {**X, v: t}) for t in grid])
    slope = np.sign(images[-1] - images[0])
    assert np.isfinite(images[:, valid]).all()
    assert (np.diff(images[:, valid], axis=0) * slope[valid] >= 0).all(), (k, v)
    left = np.minimum(images[:-1], images[1:])
    right = np.maximum(images[:-1], images[1:])
    for start, end in intervals(curve):
        a, b = sorted((start, end))
        # Ignore mere contact at a boundary, including a one-ULP rounding difference.
        overlap = (np.nextafter(np.maximum(left, a), np.inf) < np.minimum(right, b)) & valid
        first = overlap.argmax(axis=0)
        last = len(edges) - overlap[::-1].argmax(axis=0)
        sign = np.sign(end - start) * slope
        for i in np.flatnonzero(overlap.any(axis=0)):
            patterns[i].add((int(sign[i]), int(first[i]), int(last[i]), int(healthy[i])))


def rounded(X):
    # Martin–Hopkins is a table and a rounded report. Preserve the jumps.
    non = X["tc"] - X["hdl"]
    tg = X["tg"]
    t, n, factors = _martin_factors()
    value = non - tg / factors[np.searchsorted(t, tg), np.searchsorted(n, non)]
    return np.where(
        (tg >= 7) & (tg < 400) & (non >= 0) & (value > 0), np.floor(value + 0.5 + 1e-10), np.nan
    )


def discrete(v, X, curve, edges, patterns):
    # Compare consecutive reportable inputs. Do not invent intermediate LDL
    # values between two table cells. Ties and invalid gaps split the run.
    levels = np.unique(X[v])
    a, b = curve["measured"]
    x, y = curve["x"][a:b], curve["score"][a:b]
    lower = np.searchsorted(edges, levels, side="right")
    upper = np.searchsorted(edges, levels, side="left")
    for off in range(0, len(patterns), 128):
        group = {w: r[off : off + 128, None] for w, r in X.items()}
        ldl = rounded({**group, v: levels})
        scores = np.interp(ldl, x, y, left=np.nan, right=np.nan)
        dy = np.diff(scores, axis=1)
        for sign in (1, -1):
            flips = np.diff(np.pad(sign * dy < 0, ((0, 0), (1, 1))), axis=1)
            ii, jj = np.nonzero(flips)
            assert (ii[::2] == ii[1::2]).all()
            for i, lo, hi in set(zip(ii[::2], lower[jj[::2]], upper[jj[1::2]], strict=True)):
                patterns[off + i].add((sign, int(lo), int(hi), 0))


def sweep(k, s, X, bmi, curve, v, rr):
    edges = cuts(rr)
    n = len(bmi)
    patterns = [set() for _ in range(n)]
    healthy = np.zeros(n, dtype=int)
    if v == "mass":
        assert rr and all(weight_advice(r) for r in rr)
    elif v == "waist":
        healthy = bmi.between(18.5, 24.9).fillna(False).to_numpy(int)
    else:
        assert not any(weight_advice(r) for r in rr)
    if k == 1229:
        discrete(v, X, curve, edges, patterns)
    else:
        continuous(k, s, v, X, curve, edges, healthy, patterns)
        if v == "mass":
            continuous(k, s, v, X, curve, edges, np.ones(n, dtype=int), patterns)
    counts = Counter(tuple(sorted(z)) for z in patterns)
    return dict(
        metric=k,
        sex=s,
        input=v,
        n=n,
        range=[float(X[v].min()), float(X[v].max())],
        limits=edges,
        capacity=capacity(v),
        patterns=[[n, list(key)] for key, n in sorted(counts.items())],
    )


def main(*, additional=False):
    from .additional import EXTRA

    rules = input_rules(review(read("cases.json")))
    cc = curves()
    study = Study()
    x = study.values
    raw = readings(study.people, x)
    rows = []
    cases = EXTRA if additional else combined()
    for (k, s), vs in sorted(cases.items()):
        c = cc[k, s]
        j = 31 if k == 6636 else k
        f = study.frame(j, s)
        use = limits(f)[1] >= c["month"]
        ids = study.records(j)[0]
        ids = ids.index[ids.sex.eq(s)]
        mask, _ = resolution(study, j, s, f, use)
        ok = ids[use][mask]
        obs = x.loc[ok, k].to_numpy(float)
        assert len(ok) == c["n"] and np.allclose([obs.min(), obs.max()], c["limits"])
        X = {v: raw.loc[ok, v].to_numpy(float) for v in vs}
        assert all(np.isfinite(z).all() for z in X.values()), (k, s)
        if k == 1229:
            result = rounded(X)
        else:
            result = measure(k, s, X)
            check = [
                compute(k, dict(zip(vs, z, strict=True)), s) for z in zip(*X.values(), strict=True)
            ]
            assert np.allclose(result, check, atol=1e-10, rtol=1e-10), (k, s)
        assert np.allclose(result, obs, atol=1e-10, rtol=1e-10), (k, s)
        if "mass" in vs and "height" not in vs:
            X["height"] = raw.loc[ok, "height"].to_numpy(float)
        for v in vs:
            rows.append(sweep(k, s, X, x.loc[ok, 27], c, v, rules[v, s]))
    write(
        "additional-sweeps.json" if additional else "sweeps.json",
        dict(plan=digest(read("input-lock.json")), rows=rows),
    )


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--additional", action="store_true")
    main(additional=ap.parse_args().additional)
