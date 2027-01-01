"""Replay individual formulas and both ways of using the same fitted database."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from .checks import supported
from .cohort import files, fit
from .external import EXTERNAL, groups
from .inputs import bases, calculate, label, parents
from .stress import qualified, study_gaps


def run(folder, extras, output):
    p, x, panels = files(folder, extras, released=True)
    added = p.wave.isin(EXTERNAL)
    if not groups(p.loc[added]).equals(p.partition.loc[added]) or not p.index.equals(x.index):
        raise ValueError("Bad external keys or partitions")
    if p.loc[added].groupby("cluster").partition.nunique().max() != 1:
        raise ValueError("Cluster split")
    output.mkdir(exist_ok=True, parents=True)
    for sex, keys in enumerate(panels, 1):
        population = p[p.sex.eq(sex) & p.partition.ne("reference")]
        model = fit(p, x, keys, sex)
        print(
            "model",
            sex,
            len(model.columns),
            len(model.unsupported),
            population.partition.eq("development").sum(),
            flush=True,
        )
        info, attempts = [], []
        for _, t in population.groupby("source"):
            w, s, ks, v = qualified(x, t, keys)
            available = supported(model, w, s, ks)
            for k in ks:
                if not parents(w, k):
                    continue
                ok = v[k].notna()
                expected = calculate(w, k, {i: v[i][ok] for i in bases(w, k)})
                if k == 972:
                    expected = v[108][ok] * v[1022][ok] / 100
                err = (expected - v[k][ok]).abs()
                tol = 0.051 if k == 972 else 0.5 if w == "KOMPAS" and k == 129 else 1.0e-6
                if err.isna().any() or err.max() > tol:
                    raise ValueError((w, k, err.count(), err.max()))
                info.append(dict(source=s, k=k, n=ok.sum(), maxerr=err.max()))
            if t.wave.iloc[0] in EXTERNAL:
                for k in ks:
                    if k in (53, 7074):
                        continue
                    for grip in (53, 7074):
                        if grip not in ks:
                            continue
                        complete = v[[k, grip]].notna().all(axis=1)
                        print(
                            "extra",
                            sex,
                            w,
                            grip,
                            k,
                            int(complete.sum()),
                            int((complete & t.partition.eq("development")).sum()),
                            flush=True,
                        )
            # Check a masked subset for each independently supported procedure.
            for k in available:
                given = [
                    j
                    for j in available
                    if set(bases(w, k)).isdisjoint(bases(w, j)) and not parents(w, j)
                ]
                if not given:
                    continue
                keep = t.partition.ne("development") & v[k].notna() & v[given].notna().any(axis=1)
                if not keep.any():
                    continue
                i = v.loc[keep, given].count(axis=1).idxmax()
                row = v.loc[i, given].dropna().copy()
                row.loc[k] = np.nan
                row.index = pd.MultiIndex.from_tuples([label(w, s, j) for j in row.index])
                for mode in ["personal", "research"]:
                    try:
                        result = (
                            model.personal(row, wave=w)
                            if mode == "personal"
                            else model.research(row, t.at[i, "exam_age"], wave=w)
                        )
                        assert np.all(result.readings[:, :-1] == row.to_numpy()[:-1])
                        assert np.isfinite(result.readings).all() and np.isclose(
                            result.mass.sum(), 1
                        )
                        status = "ok"
                    except ValueError as exc:
                        status = str(exc)
                    attempts.append(dict(source=s, metric=k, mode=mode, status=status))
        pd.DataFrame(info).to_csv(output / f"formula-{sex}.csv", index=False)
        checks = pd.DataFrame(attempts)
        checks.to_csv(output / f"personal-{sex}.csv", index=False)
        print(checks.groupby(["mode", "status"]).size(), flush=True)
        gaps = pd.DataFrame(study_gaps(population, x, keys))
        gaps.to_csv(output / f"all-studies-{sex}.csv", index=False)
        print("study", sex, gaps.n.sum(), gaps.loc[gaps.other_studies >= 2, "n"].sum(), flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("folder", type=Path)
    cli.add_argument("extras", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    run(args.folder, args.extras, args.output)
