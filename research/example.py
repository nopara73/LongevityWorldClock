"""Aggregate working for the men's grip example. Never export participant rows."""

import argparse
from pathlib import Path

import numpy as np

from lwc.files import read_json, write_json

from .cohort import Study
from .estimate import extend
from .fit import limits, spline
from .implications import contrast
from .run import output_path
from .search import winner


def cells(value, time, died):
    """Coarse two-dimensional groups for an anonymous one-dot-per-person plot.

    Partition each status separately, keeping at least five observations
    in every area. Only rounded group centers and frequencies leave here.
    """
    out = []

    def group(x, y, status):
        if len(x) < 5:
            raise ValueError("No sparse cells in a figure")
        sx, sy = np.ptp(x) / 2.5, np.ptp(y) / 5
        if len(x) >= 10 and max(sx, sy) > 1:
            ix = np.argsort(x if sx >= sy else y, kind="stable")
            mid = len(x) // 2
            for part in (ix[:mid], ix[mid:]):
                group(x[part], y[part], status)
            return
        out.append([int(status), int(round(x.mean())), int(round(y.mean())), len(x)])

    for z in (False, True):
        group(value[died == z], time[died == z], z)
    return out


def age_trends(model, x):
    grid = np.column_stack((np.ones(len(x)), spline(x, model["age_knots"])))
    return grid @ model["age_marker"], grid @ model["age_time"]


def groups(measured, outcome):
    """Equal-count display only. No group labels enter the analysis."""
    return [
        dict(n=len(ix), mean=float(measured[ix].mean()), months=float(outcome[ix].mean()))
        for ix in np.array_split(np.argsort(measured, kind="stable"), 5)
    ]


def demonstrate(data, path):
    f = data.frame(53, 1)
    fitted = read_json(output_path(path, "primary", 53, 1))
    extend(path, 53, 1, fitted)
    t = fitted["winning"]["month"]
    subset, fit = winner(f, t)
    assert np.isclose(fit.row["stat"], fitted["winning"]["stat"])
    cap, known = limits(f)
    use = known >= t
    assert np.array_equal(np.flatnonzero(use), subset.ix)
    grip, expected = age_trends(fitted["model"], f.age[use])
    x = f.value[use] - grip
    y = np.minimum(f.time[use], t) - expected
    assert np.allclose(x, subset.m)
    assert np.allclose(y.sum(), 0.0, atol=1e-5)
    example = [40, 70]
    a, b = age_trends(fitted["model"], example)
    wave = []
    for name in sorted(set(f.wave)):
        i = f.wave == name
        wave.append(
            dict(
                wave=name,
                original=int(i.sum()),
                delayed=int(np.sum(f.delayed & i)),
                short=int(np.sum((cap < t) & ~f.delayed & i)),
                lost=int(np.sum((cap >= t) & (known < t) & i)),
                n=int(np.sum(use & i)),
                died=int(np.sum(use & i & f.died & (f.time <= t + 1.0e-10))),
            )
        )
    counts = {}
    for h in (t,):
        counts[str(h)] = dict(
            early=int(np.sum((cap < h) & ~f.delayed & f.died & (f.time <= h + 1.0e-10))),
            equal=int(np.sum((known >= h) & f.died & np.isclose(f.time, h, atol=1e-9, rtol=0))),
            later=int(np.sum((known >= h) & f.died & (f.time > h + 1.0e-10))),
            alive=int(np.sum((known >= h) & ~f.died)),
        )
    return dict(
        figure=cells(f.value, f.time, f.died),
        source=wave,
        examples=[
            dict(age=i, grip=float(g), months=float(m))
            for i, g, m in zip(example, a, b, strict=True)
        ],
        groups=groups(x, y),
        counts=counts,
        limits=[float(n) for n in np.quantile(x, [0.005, 0.995])],
        thresholds={
            str(n): contrast(fitted["model"], fitted["critical"], n, 0.0)
            for n in (-20, -10, 0, 10, 20)
        },
        tail=contrast(fitted["model"], fitted["critical"], 20.0, 10.0),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("cache", type=Path)
    p.add_argument("out", type=Path)
    args = p.parse_args()
    write_json(args.out, demonstrate(Study(), args.cache))
