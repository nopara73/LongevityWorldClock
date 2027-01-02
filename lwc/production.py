"""Build the equal-participant equations from qualified, partitioned records."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from studies.reconstruction.inputs import bases
from studies.reconstruction.overlap import overlap
from studies.reconstruction.validation import calibrate

from .combined import SEL, grid
from .combined_study import save, source
from .files import read_json
from .repeatability import adjust, retests


def recorded(database, sex):
    folder = database / f"private-{sex}"
    p = pd.read_parquet(folder / "people.parquet")
    x = pd.read_parquet(folder / "recorded.parquet")
    x.columns = [int(c) if c.isnumeric() else c for c in x]
    keys = [k for k, s in read_json(SEL / "results.json")["steps"]["14"]["pairs"] if s == sex]
    if not p.index.equals(x.index) or not p.index.is_unique or not p.sex.eq(sex).all():
        raise ValueError("Misaligned profiles")
    if [k for k in x if k in keys] != keys:
        raise ValueError("Different input panel")
    return p, x, keys


def records(database, sex):
    p, x, keys = recorded(database, sex)
    for wave, rows in p.groupby("wave").groups.items():
        part = x.loc[rows]
        for k in keys:
            leaves = list(bases(wave, k))
            if (part[k].notna() & part[leaves].isna().any(axis=1)).any():
                raise ValueError(f"Unverified inputs in {wave} for {k}")
    return p, x, keys


def linked(p, values, keys):
    outcomes = source()[0]
    use = p.index.intersection(outcomes.index, sort=False)
    f = outcomes.loc[use].copy()
    if not (f.wave == p.loc[use, "wave"]).all():
        raise ValueError("Different outcome linkage")
    f["partition"] = p.loc[use, "partition"]
    f["fold"] = p.loc[use, "fold"]
    f["weight"] = 1.0
    return f[values.loc[use, keys].notna().any(axis=1)]


def calibration(database, out, sex):
    p, x, keys = records(database, sex)
    calibrate_panel(p, x, keys, out, sex)


def calibrate_panel(p, x, keys, out, sex):
    p = p[p.partition.eq("development")]
    raw = x.loc[p.index, keys]
    scores = pd.DataFrame({k: np.interp(raw[k], *grid(k, sex)) for k in keys}, index=p.index)
    repeat = retests(p, raw, keys, sex)
    f = linked(p, raw, keys)
    report = dict(training=len(f), folds=[], metrics=keys, waves=f.wave.value_counts().to_dict())
    for i in [None, *range(5)]:
        q = p if i is None else p[p.fold != i]
        train = f if i is None else f[f.fold != i]
        observations = scores.loc[q.index]
        r, counts = overlap(q, observations, observations.notna())
        print(
            "Calibration",
            sex,
            i,
            len(train),
            "gaps",
            int((counts == 0).sum().sum() / 2),
            flush=True,
        )
        _, coefficients = calibrate(train, raw.loc[train.index], r, sex)
        row = dict(
            people=len(f) - len(train),
            calibration_pairs=coefficients.pairs.astype(int).tolist(),
            multipliers=coefficients.slope.tolist(),
            overlap_counts=counts.to_numpy().astype(int).tolist(),
            overlap=r.to_numpy().tolist(),
            coefficients=coefficients.coefficient.tolist(),
        )
        adjust(row, repeat, i)
        print("smallest multiplier", coefficients.slope.min(), flush=True)
        if i is None:
            row.pop("people")
            report.update(row, measured=raw.loc[train.index].count().tolist())
            save(out / f"fit-{sex}.json", report)
        else:
            report["folds"].append(row)
    save(out / f"calibration-{sex}.json", report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("database", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("sex", type=int)
    a = parser.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    calibration(a.database, a.out, a.sex)
