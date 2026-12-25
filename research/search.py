"""Use the largest unmodified two-term score across common follow-up times."""

from collections import Counter

import numpy as np

from .fit import Design, Set, Unsupported, limits
from .permutations import refit, shuffled

DRAWS = 2499
SEED = 2512026


def collect(f):
    """Transparent reference scan of the actual observations."""
    eligible, observed = limits(f)
    design = Design.make(f)
    reasons = Counter()
    rows = []
    active = None
    for t in range(1, int(eligible.max(initial=0)) + 1):
        ix = np.flatnonzero(observed >= t)
        try:
            if active is None or not np.array_equal(active.ix, ix):
                active = Set(f, ix)
            item = active.at(f, t, design)
        except Unsupported as e:
            reasons[str(e)] += 1
            continue
        n = int((eligible >= t).sum())
        item.row.update(eligible=n, lost=n - len(ix))
        rows.append(item.row)
    return rows, dict(reasons)


def winner(f, t):
    ix = np.flatnonzero(limits(f)[1] >= t)
    data = Set(f, ix)
    fit = data.at(f, t, Design.make(f), details=True)
    return data, fit


def null_summary(scores):
    """The observed assignment is row zero. Count larger and tied maxima."""
    best = scores.max(axis=1)
    # Empty searches are the lower endpoint of the statistic on all assignments.
    # Keep them in the reference distribution and expose their frequency.
    observed = float(best[0])
    if observed < 0 or len(best) < 2:
        raise ValueError("No comparison")
    tol = 1.0e-9 * max(1.0, observed)
    exceed = int(np.sum(best[1:] >= observed - tol))
    n = len(best)
    # Invert the permutation rank at alpha .05. Conservative for ties.
    boundary = float(np.partition(best, n - 1 - n // 20)[n - 1 - n // 20])
    return dict(
        draws=n - 1,
        exceed=exceed,
        p=(1 + exceed) / n,
        empty=int(np.sum(best[1:] < 0)),
        max95=boundary,
        largest=float(best[1:].max()),
        critical=float(np.sqrt(max(boundary, 0.0))),
    )


def reference(f, draws, seed):
    ix = np.flatnonzero(limits(f)[0] > 0)
    values, info = shuffled(f, ix, draws, seed)
    scores = refit(f, ix, values)
    return scores, info


def search(f, *, draws=DRAWS, seed=SEED, save_search=False):
    rows, reasons = collect(f)
    result = dict(
        n=len(f),
        deaths=int(f.died.sum()),
        delayed=int(f.delayed.sum()),
        tested=len(rows),
        unavailable=reasons,
        winning=None,
        p=None,
        seed=seed,
    )
    if save_search:
        result["search"] = rows
    if not rows:
        result["unsupported"] = "No estimable month."
        return result
    top = max(rows, key=lambda r: r["stat"])
    data, fit = winner(f, top["month"])
    assert len(data.ix) == top["n"] and np.isclose(fit.row["stat"], top["stat"])
    result.update(winning=top, model=fit.details)
    scores, info = reference(f, draws, seed)
    # Observed row takes the identical native path as the permutations.
    # Independently verify every estimable month against the Python fit.
    expected = np.full(scores.shape[1], -1.0)
    for row in rows:
        expected[row["month"] - 1] = row["stat"]
    np.testing.assert_allclose(scores[0], expected, rtol=2.0e-6, atol=1.0e-8)
    result["exchange"] = info
    if not info["draws"]:
        result["unsupported"] = "No interchangeable sampling units."
        return result
    # Population labels are descriptive only. Incompatible block sizes can
    # limit which differences are randomized. Report this in the evidence.
    result.update(null_summary(scores))
    if result["empty"] == info["draws"] or result["max95"] <= 0:
        result.update(unsupported="No estimable reference distribution.", p=None)
        return result
    if save_search:
        best = scores[1:].max(axis=1)
        result["maxima"] = best.tolist()
    return result
