"""Paired performance and uncertainty in the gain retained over chance."""

import numpy as np
from scipy.stats import t

from .rank import Cluster, pairs


def retention(p, cluster, small, full):
    c, u = p.linearize(p.credits(small))
    baseline, v = p.linearize(p.credits(full))
    x, y = c - 0.5, baseline - 0.5
    value = x / y if y > 0 else None
    result = dict(
        fraction=value, lo=None, hi=None, target_gap=x - 0.95 * y, gap_lo=None, gap_hi=None
    )
    if cluster.df <= 0:
        return result
    critical = float(t.ppf(0.975, cluster.df))
    delta = critical * cluster.se(u - 0.95 * v)
    result.update(gap_lo=x - 0.95 * y - delta, gap_hi=x - 0.95 * y + delta)
    # Fieller interval. Null bounds mean that the ratio is not bounded precisely.
    vx, vy = cluster.se(u) ** 2, cluster.se(v) ** 2
    cov = (vx + vy - cluster.se(u - v) ** 2) / 2
    a = y * y - critical**2 * vy
    b = x * y - critical**2 * cov
    d = b * b - a * (x * x - critical**2 * vx)
    if y > 0 and a > 0 and d >= 0:
        result.update(lo=float((b - np.sqrt(d)) / a), hi=float((b + np.sqrt(d)) / a))
    return result


def summarize(f, universe, pred, *, mask=None, weighted=True, tail=None):
    if mask is None:
        mask = np.ones(len(f), dtype=bool)
    f = f[mask]
    scores = {k: v[mask] for k, v in pred.items()}
    p = pairs(f, weighted) if len(f) > 1 else None
    if p is not None and tail is not None:
        which = tail[mask]
        p = p.selected(which[p.earlier] | which[p.later])
    if p is None:
        return dict(
            n=len(f), deaths=int(f.dead.sum()), pairs=0, estimates={}, deltas={}, retained=None
        )
    cluster = Cluster(f, universe, p)
    estimates = {k: cluster.estimate(p, v) for k, v in scores.items()}
    contrasts = {k: cluster.diff(p, scores["small"], v) for k, v in scores.items() if k != "small"}
    return dict(
        **p.stats(f),
        estimates=estimates,
        deltas=contrasts,
        retained=retention(p, cluster, scores["small"], scores["full"])
        if "full" in scores
        else None,
    )
