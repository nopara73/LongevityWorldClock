"""Choose curvature separately after fixing the development menus.

The selected panel and shared setting are held fixed. For each target,
change one penalty at a time and jointly refit the whole panel. Compare
models only within a validation fold and only where both targets were
observed. No audit or later records enter these fits.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from .files import RESULTS, read_json, write_json
from .splits import N_FOLDS
from .train import name, prepare, serialize, setting

BASELINE = "Shared smoothing"
MULTIPLIERS = (1.0, 0.1, 0.01, 0.001, 0.0001)
BANDS = ("low", "middle", "high")


def zones(z, knots):
    """Use trained outer knots. NaNs belong to no zone, including the middle."""
    lo, hi = knots[0], knots[-1]
    return (z <= lo, (z > lo) & (z < hi), z >= hi)


def comparisons(p, groups):
    """Low vs interior, interior vs interior, high vs interior, in either order."""
    a, b = p.earlier, p.later
    center = groups[1]
    return [(g[a] & center[b]) | (g[b] & center[a]) for g in groups]


def menu(sex):
    report = read_json(RESULTS / f"path-primary-{name(sex)}.json")
    alpha, base = setting(sex, "primary")["smooth"]["setting"]
    return report["panels"]["small"]["ids"], alpha, [base * x for x in MULTIPLIERS]


def tune_fold(job):
    sex, part = job
    ids, alpha, grid = menu(sex)
    learner, p, test, _ = prepare(sex, "primary", part)
    return sex, part, validate(learner, p, test, ids, alpha, grid)


def validate(learner, p, test, ids, alpha, grid):
    """One validation fold, shared by the real study and the simulation checks."""
    shape = learner.shape
    q = [shape.keys.index(k) for k in ids]
    matrix = test.smooth[:, shape.indices(q)]
    seed = learner.smooth(q, (alpha, grid[0]))
    baseline = p.credits(matrix @ seed)
    result = []
    for pos, j in enumerate(q):
        credit = [baseline]
        rho = np.full(len(q), grid[0])
        for r in grid[1:]:
            rho[pos] = r
            # One coordinate of the penalty changes. All coefficients can respond.
            fit = learner.smooth(q, (alpha, rho), init=seed)
            credit.append(p.credits(matrix @ fit))
        groups = zones(test.raw_z[:, j], shape.features[j].basis.knots)
        row = {}
        for band, mask in zip(BANDS, comparisons(p, groups), strict=True):
            w = p.w[mask]
            row[band] = dict(
                pairs=len(w),
                weight=float(w.sum()),
                correct=[float(w @ v[mask]) for v in credit],
            )
        result.append(row)
    return result


def choose(rows, grid):
    """Maximize equally weighted concordance, erring toward the smoother fit.

    The paired delete-one-validation-fold spread is a tuning heuristic only.
    Omitted folds change the scoring sample here, not the fitted models.
    """
    if len(rows) < 3 or not np.all(np.diff(grid) < 0):
        raise ValueError("Need validation folds and a decreasing smoothing grid")
    w = np.array([[r[k]["weight"] for k in BANDS] for r in rows])
    v = np.array([[r[k]["correct"] for k in BANDS] for r in rows])
    if v.shape != (*w.shape, len(grid)) or np.any((v < 0) | (v > w[..., None] + 1e-8)):
        raise ValueError("Invalid validation records")
    out = dict(
        pairs=[sum(r[k]["pairs"] for r in rows) for k in BANDS],
        folds=(w > 0).sum(axis=0).tolist(),
        chosen=0,
        rho=grid[0],
        supported=False,
    )
    # If all the evidence for a band comes from a single fold, deleting that
    # fold leaves no comparison. Preserve the parent penalty in this case.
    if min(out["folds"]) < 2:
        return out

    def average(keep):
        return v[keep].sum(axis=0) / w[keep].sum(axis=0)[:, None]

    parts = np.arange(len(rows))
    by_band = average(parts)
    c = by_band.mean(axis=0)
    best = int(np.argmax(c))
    loo = np.array([average(parts != i).mean(axis=0) for i in parts])
    diffs = loo[:, best, None] - loo
    se = diffs.std(axis=0) * np.sqrt(len(rows) - 1)
    take = int(np.flatnonzero(c[best] - c <= se + 1e-12)[0])
    out.update(
        supported=True,
        by_band=by_band.tolist(),
        balanced=c.tolist(),
        best=best,
        paired_se=se.tolist(),
        chosen=take,
        rho=grid[take],
    )
    return out


def raw(term, z):
    x = z * term["scale"] + term["center"]
    return float(np.exp(x) if term["log"] else x)


def describe(term):
    """Locate sign changes analytically inside every cubic piece.

    A zero endpoint slope leading into a plateau is not a reversal. Record
    tiny changes too, together with the rise on the weaker side of a trough.
    """
    knots = term["knots"]
    slopes = term["outward"]
    runs = []
    for j, (a, b, c, d) in enumerate(term["pieces"]):
        left, right = knots[j : j + 2]
        width = right - left
        internal = [
            float(x.real)
            for x in np.roots([3 * a, 2 * b, c])
            if np.isreal(x) and 0 < x.real < width
        ]
        cuts = [0, *sorted(internal), width]
        for start, end in zip(cuts[:-1], cuts[1:], strict=True):
            t = (start + end) / 2
            derivative = (3 * a * t + 2 * b) * t + c
            if abs(derivative) < 1.0e-9 or end - start < 1.0e-9:
                continue
            sign = 1 if derivative > 0 else -1
            if not runs or runs[-1][0] != sign:
                value = ((a * start + b) * start + c) * start + d
                runs.append((sign, raw(term, left + start), float(value)))
    turns = [dict(kind="min" if s > 0 else "max", at=x, contribution=y) for s, x, y in runs[1:]]
    small_rise = None
    if len(turns) == 1 and turns[0]["kind"] == "min":
        ends = []
        for i in (0, -1):
            x = term["support"][i]
            z = ((np.log(x) if term["log"] else x) - term["center"]) / term["scale"]
            distance = abs(z - knots[i]) / term["taper"]
            ends.append(term["heights"][i] + slopes[i] * term["taper"] * np.tanh(distance))
        small_rise = float(min(ends) - turns[0]["contribution"])
    return dict(
        turns=turns,
        smaller_rise=small_rise,
        knots=[raw(term, knots[k]) for k in (0, -1)],
        flat=[s == 0 for s in slopes],
    )


def refit(job):
    sex, part, rho = job
    ids, alpha, grid = menu(sex)
    learner, p, test, _ = prepare(sex, "primary", part)
    shape = learner.shape
    q = [shape.keys.index(k) for k in ids]
    beta = learner.smooth(q, (alpha, rho))
    terms = serialize(shape, ids, beta)
    base = learner.smooth(q, (alpha, grid[0]))
    if part is None:
        model = read_json(RESULTS / f"formula-shared-{name(sex)}.json")
        if model["terms"] != serialize(shape, ids, base):
            raise ArithmeticError("Unable to reproduce the shared-penalty formula")
        write_json(RESULTS / f"formula-primary-{name(sex)}.json", dict(model, terms=terms))
        return dict(beta=beta.tolist(), shapes=[describe(t) for t in terms])
    h = test.smooth[:, shape.indices(q)]
    return dict(
        fold=part,
        pairs=len(p.w),
        weight=float(p.w.sum()),
        shared=p.c(h @ base),
        updated=p.c(h @ beta),
        shapes=[describe(t) for t in terms],
    )


def run(workers, sexes=(1, 2)):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        record = {1: [], 2: []}
        jobs = [(s, part) for part in range(N_FOLDS) for s in sexes]
        for sex, part, rows in pool.map(tune_fold, jobs):
            print("Curve validation", name(sex), part, flush=True)
            record[sex].append(rows)
        for sex in sexes:
            side = name(sex)
            ids, alpha, grid = menu(sex)
            settings = []
            for key, records in zip(ids, zip(*record[sex], strict=True), strict=True):
                settings.append(dict(metric=key, **choose(records, grid), runs=records))
            rho = [item["rho"] for item in settings]
            print(side, "smoothing", rho, flush=True)
            checks = list(pool.map(refit, [(sex, j, rho) for j in [*range(N_FOLDS), None]]))
            result = checks.pop()
            write_json(
                RESULTS / f"curvature-{side}.json",
                dict(
                    baseline=BASELINE,
                    sex=sex,
                    ids=ids,
                    alpha=alpha,
                    grid=grid,
                    bands=BANDS,
                    settings=settings,
                    stability=checks,
                    **result,
                ),
            )
            print(side, "turns", [x["turns"] for x in result["shapes"] if x["turns"]], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    run(**vars(parser.parse_args()))
