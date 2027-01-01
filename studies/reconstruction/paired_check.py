"""Compare empirical panel coupling against the same whole-study masks."""

import argparse
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

from .external import group_frame
from .paired import donor_ranks, reorder
from .transfer_check import comparison, correlation, joint_r
from .unified import COMPOSITES, NODES, Transfer, batches, ingredients, load_records, panels, scope


def overlap(a, b):
    """Share in the top 5% of one reading also in the other's top 5%, splitting ties."""

    def mass(x):
        y = x.ravel()
        n = y.size / 20
        k = len(y) - int(np.ceil(n))
        q = np.partition(y, k)[k]
        large = y > q
        tied = y == q
        return large.astype(float) + tied * ((n - large.sum()) / tied.sum())

    return mass(a) @ mass(b) * 20 / a.size


def compare(train, donors, model, test, cases, keys, name, hide):
    targets = [k for k in scope(keys) if k in hide and cases[k].notna().any()]
    if not targets:
        return
    tag = dict(sex=int(test.sex.iloc[0]), study=test.study.iloc[0], panel=name)
    active = [k for k in keys if k in hide]
    fields = scope(active)
    templates = donor_ranks(model, train, donors, hide)
    n = len(test)
    visible = cases.drop(columns=list(hide), errors="ignore")
    orig = {k: np.empty((n, NODES)) for k in fields}
    info = {k: np.zeros(n, bool) for k in fields}
    seen = np.zeros(n, bool)
    for ix, g, linked in batches(model, test, visible, keys, hidden=hide):
        if seen[ix].any():
            raise ValueError("Duplicate participant")
        seen[ix] = True
        for k in fields:
            orig[k][ix] = g[k]
            info[k][ix] = k in linked
    if not seen.all():
        raise ValueError("Missing audit participant")
    observed = {k: cases[k].to_numpy() for k in targets}
    use = {
        k: info[k] & np.isfinite(observed[k]) & np.isfinite(orig[k]).any(axis=1) for k in targets
    }
    people = np.argsort(np.argsort(test.index.to_numpy()))
    for method in ("original", "observed", "residual"):
        results = orig
        ranks = templates.get(method)
        if ranks is not None:
            results = {k: np.empty_like(orig[k]) for k in fields}
            for start in range(0, n, 1024):
                ix = slice(start, start + 1024)
                data = reorder(
                    ranks,
                    people[ix],
                    {k: z[ix] for k, z in orig.items()},
                    test.wave.iloc[0],
                    active,
                )
                for k in results:
                    results[k][ix] = data[k]
                    if not np.array_equal(
                        np.isfinite(results[k][ix]).sum(axis=1),
                        np.isfinite(orig[k][ix]).sum(axis=1),
                    ):
                        raise ValueError("Changed support")
        stamp = dict(**tag, method=method, donors=len(templates["observed"]) if templates else 0)
        for k in targets:
            ok = use[k]
            if k in COMPOSITES and ok.any():
                yield (
                    "derived",
                    dict(
                        **stamp,
                        metric=k,
                        individual=int(ok.sum()),
                        **comparison(observed[k][ok], results[k][ok], donors[k].median()),
                    ),
                )
        for a, b in combinations(targets, 2):
            measured = np.isfinite(observed[a]) & np.isfinite(observed[b])
            if not measured.any():
                continue
            ok = use[a] & use[b]
            row = dict(
                **stamp,
                a=a,
                b=b,
                observed=int(measured.sum()),
                individual=int(ok.sum()),
                both_terms=a in keys and b in keys,
                underlying=a in ingredients(keys) and b in ingredients(keys),
            )
            if ok.sum() >= 2:
                row.update(
                    actual_r=correlation(observed[a][ok], observed[b][ok]),
                    profile_r=joint_r(results[a][ok], results[b][ok]),
                )
                if set((a, b)) == {85, 87}:
                    for sign, end in [(1, "upper"), (-1, "lower")]:
                        row["actual_" + end] = overlap(
                            sign * observed[a][ok], sign * observed[b][ok]
                        )
                        row["profile_" + end] = overlap(
                            sign * results[a][ok], sign * results[b][ok]
                        )
            yield "pairs", row
        del results


def audit(p, v, keys, out):
    sex = int(p.sex.iloc[0])
    out.mkdir(exist_ok=True, parents=True)
    records = {"pairs": [], "derived": []}
    for study in p.study.value_counts().index:
        take = p.study.eq(study)
        test = p.loc[take]
        train = p.loc[p.partition.eq("development") & ~take]
        if len(group_frame(test).index.intersection(group_frame(train).index)):
            raise ValueError("Related or duplicate participant")
        donors = v.loc[train.index]
        model = Transfer.fit(train, donors, keys)
        cases = v.loc[test.index]
        for name, hide in panels(keys).items():
            if len(hide.intersection(ingredients(keys))) < 2:
                continue
            if not any(cases[k].notna().any() for k in hide.intersection(scope(keys))):
                continue
            for kind, row in compare(train, donors, model, test, cases, keys, name, hide):
                records[kind].append(row)
            print(sex, study, name, len(records["pairs"]), flush=True)
            for kind, rows in records.items():
                pd.DataFrame(rows).to_csv(out / f"{kind}-{sex}.csv", index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("store", "extras", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    for p, v, keys in load_records(args.store, args.extras, released=True):
        audit(p, v, keys, args.output)
