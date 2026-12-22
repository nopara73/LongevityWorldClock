"""Median age profiles for visual review, without cross-validation outcomes.

The weighted median fit uses the dual of least absolute deviations. Grouping
only exact duplicates of (survey, age, value) leaves the objective unchanged.
"""

import argparse
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import OptimizeWarning, linprog
from scipy.sparse import csc_matrix

from .catalogue import lookup, replay
from .files import EVIDENCE, RESULTS, read_json, write_json
from .names import RENAME, UNITS
from .splits import sample

EXTERNAL = read_json(EVIDENCE / "external.json")
HORIZON = 180
# Use strictly positive responses on the log scale when skew is marked.
LOG = {
    85,
    93,
    97,
    109,
    117,
    118,
    119,
    120,
    121,
    123,
    125,
    126,
    130,
    131,
    132,
    135,
    911,
    1097,
    1224,
    136,
    138,
    139,
    506,
    570,
    815,
    816,
    966,
    987,
    1326,
    1425,
    1426,
    1586,
    2235,
    2489,
    6705,
    792,
    847,
    848,
    951,
    953,
    958,
    960,
    961,
    1093,
    1098,
    1099,
    1100,
    1104,
    1125,
    1215,
    1216,
    1235,
    1239,
    1275,
    1276,
    1512,
    1517,
    1534,
    1539,
    2097,
    2125,
    2145,
    2168,
    2231,
    2475,
    2655,
    2719,
    6603,
    6610,
    6644,
    6640,
    6888,
    7075,
    7076,
    7079,
    7080,
    7086,
    7087,
}


def quantiles(y, w, probs):
    order = np.argsort(y, kind="stable")
    a = y[order]
    cw = np.cumsum(w[order])
    if not len(cw) or cw[-1] <= 0:
        raise ValueError("Empty distribution")
    t = np.asarray(probs) * cw[-1]
    i = np.searchsorted(cw, t)
    i = np.minimum(i, len(a) - 1)
    return np.where(
        abs(cw[i] - t) < 1.0e-10 * cw[-1], (a[i] + a[np.minimum(i + 1, len(a) - 1)]) / 2, a[i]
    )


def median_fit(y, w, idx, design, predict):
    center = np.median(y)
    scale = np.median(np.abs(y - center)) or np.std(y) or 1
    y = (y - center) / scale
    if len(y) > 3000 and len(np.unique(y[:3000])) < 500:
        _, keep, back = np.unique(
            np.rec.fromarrays([idx, y]), return_index=True, return_inverse=True
        )
        y, w, idx = y[keep], np.bincount(back, weights=w), idx[keep]
    w = w / w.mean()
    with warnings.catch_warnings():
        warnings.filterwarnings(
            "ignore", message="Unrecognized options.*threads", category=OptimizeWarning
        )
        res = linprog(
            y,
            A_eq=csc_matrix(design[idx].T),
            b_eq=np.zeros(design.shape[1]),
            bounds=np.column_stack([-w, w]),
            method="highs-ds",
            options={"presolve": False, "threads": 1},
        )
    if not res.success:
        raise ArithmeticError(res.message)
    b = res.eqlin.marginals
    loss = np.dot(w, abs(y - (design @ b)[idx]))
    if abs(loss + res.fun) > 1.0e-5 * (1 + loss):
        raise ArithmeticError("Quantile-fit duality gap")
    return (predict @ b) * scale + center


def curve(y, w, cycles, age, log):
    if not len(y):
        return None
    # Do not extend a line into sparsely represented boundary years.
    lo, hi = age.min(), age.max()
    freq = np.bincount(age)
    while hi > lo and freq[hi] < 4:
        hi -= 1
    while lo < hi and freq[lo] < 4:
        lo += 1
    if hi - lo < 12:
        return None
    keep = (age >= lo) & (age <= hi)
    y, w, cycles, age = [t[keep] for t in (y, w, cycles, age)]
    grid = np.arange(lo, hi + 1)
    step = max(3, round((hi - lo) / 12))
    basis = CubicSpline(np.linspace(lo, hi, step + 1), np.eye(step + 1), bc_type="natural")(grid)
    _, wave = np.unique(cycles, return_inverse=True)
    masses = np.bincount(wave, weights=w)
    masses /= masses.sum()
    keys, idx = np.unique(wave * len(grid) + age - lo, return_inverse=True)
    design = np.c_[np.eye(len(masses))[keys // len(grid)], basis[keys % len(grid), 1:]]
    predict = np.c_[np.tile(masses, (len(grid), 1)), basis[:, 1:]]
    if np.linalg.matrix_rank(design) < design.shape[1]:
        return None
    log = log and y.min() > 0
    result = median_fit(np.log(y) if log else y, w, idx, design, predict)
    if log:
        result = np.exp(result)
    bands = []
    for a in range((lo // 5) * 5, hi + 1, 5):
        m = (age >= a) & (age < a + 5)
        if not m.any():
            continue
        bands.append(
            [
                int(age[m].min()),
                int(age[m].max()),
                int(m.sum()),
                *np.round(quantiles(y[m], w[m], [0.25, 0.5, 0.75]), 7).tolist(),
            ]
        )
    return dict(
        start=int(lo),
        end=int(hi),
        log=bool(log),
        n=len(y),
        values=np.round(result, 8).tolist(),
        bands=bands,
    )


def profiles(args):
    k, sex, y, w, wave, age, time, dead, eligible15 = args
    # Different survey weights sum to different populations, sometimes to
    # merely the sample size. Retain within-survey relative weighting.
    _, group = np.unique(wave, return_inverse=True)
    w = w / (np.bincount(group, weights=w) / np.bincount(group))[group]
    ext = EXTERNAL.get(str(k), {}).get("bands", {}).get(str(sex))
    out = dict(
        metric=k,
        sex=sex,
        n=len(y),
        linked=int(np.isfinite(dead).sum()),
        waves=sorted(set(wave)),
        external=ext,
    )
    if not len(y) or not np.isfinite(dead).any():
        return dict(out, status="No development linkage")
    if age.min() >= 30 and not ext:
        return dict(out, status="No young reference")
    prof = curve(y, w, wave, age, k in LOG)
    if not prof or (prof["start"] >= 30 or prof["end"] < 45) and not ext:
        return dict(out, status="Insufficient age coverage")
    early = eligible15 & np.isfinite(time)
    survived = (time > HORIZON) | ((time == HORIZON) & (dead == 0))

    def fitted(mask):
        return curve(y[mask], w[mask], wave[mask], age[mask], k in LOG) if mask.any() else None

    same = prof if early.all() else fitted(early)
    survivors = fitted(early & survived)
    if k == 570:
        for fit in (prof, same, survivors):
            if fit:
                fit["values"] = [max(6.0, v) for v in fit["values"]]
    return dict(out, status="Review", reference=prof, early=same, survivors=survivors)


def tasks(frame, x, w):
    for sex in (1, 2):
        subset = frame.sex.to_numpy() == sex
        for k in sorted(x):
            m = subset & x[k].notna().to_numpy()
            yield (
                k,
                sex,
                x[k].to_numpy()[m],
                w[k].to_numpy()[m],
                frame.wave.to_numpy()[m].astype(str),
                frame.age.to_numpy(int)[m],
                frame.months.to_numpy(float)[m],
                frame.dead.to_numpy(float)[m],
                frame.can15.to_numpy(bool)[m],
            )


def run(workers=3):
    frame, x, w = sample()
    primary, stages, _ = replay()
    searches = lookup("linkage")
    route = []
    for k in sorted(stages[7]):
        detail = searches[k]
        status = "Measured" if k in x else "No matched data"
        if k == 6537:
            status = "Separate protocol without medians"
        route.append(
            dict(
                metric=k,
                name=RENAME.get(k, primary[k]["name"]),
                unit=UNITS.get(k, primary[k]["unit"]),
                status=status,
                source=detail.get("source") if k not in x else None,
                note=detail.get("detail", detail.get("search")) if k not in x else None,
            )
        )
    write_json(RESULTS / "availability.json", route)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = []
        for j, record in enumerate(pool.map(profiles, tasks(frame, x, w)), 1):
            rows.append(record)
            if j % 20 == 0:
                print("Completed", j, flush=True)
    write_json(RESULTS / "profiles.json", rows)
    print("Eligible", len({r["metric"] for r in rows if r["status"] == "Review"}))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=3)
    run(**vars(parser.parse_args()))
