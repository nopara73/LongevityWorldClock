"""Rank agreement for two visits. Elapsed time and age play no role in this estimator."""

import numpy as np
from scipy.stats import rankdata

from .first_pass import inference


def ranks(a, b, omitted):
    """Pooled midranks after deletions, with ties split exactly."""
    n = len(a)
    ranks = rankdata(np.r_[a, b]) - 0.5

    def update(values, initial):
        scores = np.broadcast_to(initial, (len(omitted), n)).copy()
        for removed in (a, b):
            v = removed[omitted, None]
            scores -= (v < values) + 0.5 * (v == values)
        return scores * (50 / (n - 1))

    return update(a, ranks[:n]), update(b, ranks[n:])


def parts(a, b, mask, sex=None):
    """Batched comparisons. A masked person is absent from both visits."""
    n = mask.sum(axis=1)
    midpoint = (a + b) / 2
    delta = (b - a) / 2
    bias = (delta * mask).sum(axis=1) / n
    v = (((delta - bias[:, None]) ** 2) * mask).sum(axis=1) / (n - 1)
    residual = np.zeros(len(n))
    parameters = np.zeros(len(n), int)
    # A single binary covariate is used only in the diagnostic that holds
    # the old sex term fixed when measuring the effect of removing age.
    groups = [mask] if sex is None else [mask & (sex == x) for x in np.unique(sex)]
    for group in groups:
        size = group.sum(axis=1)
        mu = (midpoint * group).sum(axis=1) / np.maximum(size, 1)
        residual += ((midpoint - mu[:, None]) ** 2 * group).sum(axis=1)
        parameters += size > 0
    m = np.divide(residual, n - parameters, out=np.full(len(n), np.nan), where=n > parameters)
    stable = m - v
    within = 2 * (v + bias**2)
    total = stable + within
    c = np.divide(stable, total, out=np.full(len(n), np.nan), where=total > 0)
    return c, stable, within


def jackknife(a, b, sex=None):
    """Recompute ranks in small batches. The effective sample size is people."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    n = len(a)
    if a.ndim != 1 or b.shape != a.shape or not np.isfinite([a, b]).all():
        raise ValueError("Invalid measurements")
    if sex is not None:
        sex = np.asarray(sex)
        if sex.shape != a.shape or not np.isfinite(sex).all():
            raise ValueError("Invalid covariate")
    if n < 3:
        return {}, None
    full = np.ones((1, n), bool)
    u, v = np.split((rankdata(np.r_[a, b]) - 0.5) * (50 / n), 2)
    point = {"rank": parts(u, v, full), "raw": parts(a, b, full)}
    if sex is not None:
        point["sex_only"] = parts(u, v, full, sex)
    deleted = {name: np.zeros(n) for name in point}
    for start in range(0, n, 96):
        out = np.arange(start, min(n, start + 96))
        mask = np.arange(n) != out[:, None]
        x, y = ranks(a, b, out)
        deleted["rank"][out] = parts(x, y, mask)[0]
        deleted["raw"][out] = parts(a, b, mask)[0]
        if sex is not None:
            deleted["sex_only"][out] = parts(x, y, mask, sex)[0]
    results = {}
    for key, (c, stable, within) in point.items():
        if np.isfinite(c[0]):
            test = inference(c[0], deleted[key], greater=True)
            results[key] = dict(
                agreement=float(c[0]),
                stable=float(stable[0]),
                within=float(within[0]),
                **(test or {}),
            )
    return results, deleted["rank"]
