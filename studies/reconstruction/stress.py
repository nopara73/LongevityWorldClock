"""Tests on intact study, wave and measurement blocks. No mortality data or fits."""

import argparse
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.profiles.protocols import CONTINUOUS

from .checks import (
    NODES,
    PANELS,
    blocks,
    features,
    files,
    frozen,
    local,
    predict,
    report,
    study,
    supported,
)
from .inputs import bases, label
from .joint import JointModel


def qualified(x, g, keys):
    w, s = g.wave.iloc[0], g.source.iloc[0]
    sub = [k for k in keys if label(w, s, k) in x and x.loc[g.index, label(w, s, k)].notna().any()]
    needed = list(dict.fromkeys([*sub, *(b for k in sub for b in bases(w, k))]))
    return w, s, sub, local(w, s, needed, x, g.index)


def study_gaps(p, x, keys):
    # A missing protocol cannot borrow the same-named reading from a different assay.
    for name, g in p.groupby(p.wave.map(study)):
        train = p.loc[p.partition.eq("development") & p.wave.map(study).ne(name)]
        support = x.loc[train.index].count()
        for _, segment in g.groupby("source"):
            w, s, ks, v = qualified(x, segment, keys)
            for k in ks:
                c = min(support.get(label(w, s, b), 0) for b in bases(w, k))
                yield dict(
                    study=name,
                    source=s,
                    metric=k,
                    n=v[k].count(),
                    other_studies=c,
                    panel=next(group for group, items in PANELS.items() if k in items),
                )


def pair_results(model, sex, w, source, ages, values, keys, relevant):
    """Only age is visible. Integrate once per distinct age and reuse its moments."""
    age, idx = np.unique(ages, return_inverse=True)
    sample = predict(model, w, source, {}, age, [], keys).transpose(0, 2, 1)
    truth = values[keys].to_numpy(copy=True)
    pos = {k: i for i, k in enumerate(keys)}
    for scale in ("raw", "curve"):
        if scale == "curve":
            for i, k in enumerate(keys):
                truth[:, i] = np.interp(truth[:, i], *frozen(k, sex))
                sample[:, i] = np.interp(sample[:, i], *frozen(k, sex))
        valid = np.isfinite(truth) & np.isfinite(sample[idx, :, 0])
        first = sample.mean(axis=2)
        second = np.einsum("ijk,ijk->ij", sample, sample) / NODES
        for a, b in relevant:
            i, j = pos[a], pos[b]
            keep = valid[:, i] & valid[:, j]
            n = int(keep.sum())
            if n < 2:
                continue
            pair = truth[keep][:, [i, j]]
            residual = pair - pair.mean(axis=0)
            actual = residual.T @ residual
            freq = np.bincount(idx[keep], minlength=len(age))
            take = freq > 0
            count = freq[take]
            sums = count @ first[take][:, [i, j]]
            ss = count @ second[take][:, [i, j]] - sums**2 / n
            if min(*ss, *actual.diagonal()) <= 1e-10:
                continue
            cross = np.einsum("ij,ij->i", sample[take, i], sample[take, j]) / NODES
            cov = count @ cross - sums.prod() / n
            yield dict(
                sex=sex,
                source=source,
                scale=scale,
                a=a,
                b=b,
                n=n,
                actual=actual[0, 1] / np.sqrt(actual.diagonal().prod()),
                reconstructed=cov / np.sqrt(ss.prod()),
            )


def paired(p, x, keys, sex, out, *, isolate=None, variants=None):
    """Each ternary contrast separates two sets of inputs in development.

    The third set stays visible on both sides. An audit participant is never
    on either side. Use disjoint people to estimate the two sets of links.
    """
    results = []
    inventory = []
    for name, g in p.groupby(p.wave.map(study)):
        tr = g.loc[g.partition.eq("development")]
        test = g.loc[g.partition.eq("audit")]
        if tr.empty or test.empty:
            continue
        data = features(tr, x, keys)
        data = data.loc[:, data.nunique() >= 2]
        if data.shape[1] < 2:
            continue
        # Keep any two different lab protocols for the same quantity on the same side.
        numbers = {k: i for i, k in enumerate(dict.fromkeys(k for k, _ in data))}
        jobs = {}
        for source, t in test.groupby("source"):
            w, s, ks, v = qualified(x, t, keys)
            for a, b in combinations(ks, 2):
                if isolate is not None and (a, b) not in isolate:
                    continue
                aa = [label(w, s, i) for i in bases(w, a)]
                bb = [label(w, s, i) for i in bases(w, b)]
                n = int(v[[a, b]].notna().all(axis=1).sum())
                if n < 2:
                    continue
                record = dict(sex=sex, source=s, a=a, b=b, n=n)
                inventory.append(record)
                if set(aa) & set(bb):
                    record["status"] = "shared input"
                    continue
                if any(i not in data for i in aa + bb):
                    record["status"] = "unsupported input"
                    continue
                if (data[aa + bb].notna().all(axis=1)).sum() < 2:
                    record["status"] = "no known pair"
                    continue
                # Assign all inputs of a formula to its side, even for nested terms.
                job = None
                for d in range(1 + int(np.log(max(len(numbers), 2)) / np.log(3))):
                    for u, vv in combinations(range(3), 2):
                        left = {k for k in numbers if numbers[k] // (3**d) % 3 == u}
                        right = {k for k in numbers if numbers[k] // (3**d) % 3 == vv}
                        ai = {k for k, _ in aa}
                        bi = {k for k, _ in bb}
                        if (ai <= left and bi <= right) or (ai <= right and bi <= left):
                            job = (tuple(sorted(left, key=str)), tuple(sorted(right, key=str)))
                            break
                    if job:
                        break
                if not job or isolate is not None:
                    job = (tuple(k for k, _ in aa), tuple(k for k, _ in bb))
                jobs.setdefault(job, {}).setdefault(source, []).append(record)
                record["status"] = "disconnected or insufficient"
        for (left, right), groups in jobs.items():
            half = tr.fold.le(1).to_numpy()
            data2 = data.copy()
            for mask, which in [(half, left), (~half, right)]:
                data2.loc[mask, data.columns.get_level_values(0).isin(which)] = np.nan
            if data2.nunique().max() < 2:
                continue
            models = variants(tr, data2) if variants else {"": JointModel.fit(tr, data2)}
            model = next(iter(models.values()))
            for source, records in groups.items():
                t = test[test.source.eq(source)]
                w, s, _, v = qualified(x, t, keys)
                eligible = sorted({r[k] for r in records for k in ("a", "b")})
                usable = supported(model, w, s, eligible)
                for sub in blocks(model, w, s, usable):
                    relevant = {
                        (r["a"], r["b"]): r for r in records if r["a"] in sub and r["b"] in sub
                    }
                    if not relevant:
                        continue
                    for a, b in relevant:
                        for u in bases(w, a):
                            for q in bases(w, b):
                                if model.shared[
                                    model.locations[label(w, s, u)], model.locations[label(w, s, q)]
                                ]:
                                    raise ValueError("Direct observations leaked")
                    for method, candidate in models.items():
                        for r in pair_results(candidate, sex, w, s, t.exam_age, v, sub, relevant):
                            if method:
                                r["method"] = method
                            relevant[r["a"], r["b"]]["status"] = "tested"
                            results.append(r)
        print("pair tests", sex, name, len(jobs), len(results), flush=True)
    pd.DataFrame(results).to_csv(out / f"inferred-{sex}.csv", index=False)
    pd.DataFrame(inventory).to_csv(out / f"pair-support-{sex}.csv", index=False)


def run(folder, out, mode):
    p, x, panels = files(folder, released=True)
    out.mkdir(exist_ok=True, parents=True)
    for sex, keys in enumerate(panels, 1):
        g = p[p.sex.eq(sex) & p.partition.ne("reference")]
        if mode == "pairs":
            gaps = pd.DataFrame(study_gaps(g, x, keys))
            gaps.to_csv(out / f"studies-{sex}.csv", index=False)
            print(
                "study", sex, gaps.n.sum(), gaps.loc[gaps.other_studies >= 2, "n"].sum(), flush=True
            )
            paired(g, x, keys, sex, out)
        elif mode == "isolated":
            # Stress-test the biggest observed misses with all other links intact.
            (out / mode).mkdir(exist_ok=True)
            paired(g, x, keys, sex, out / mode, isolate={(100, 101), (87, 958), (28, 474), (7, 8)})
        else:
            waves(g, x, keys, sex, out)


def extra_pairs(directory, out):
    from lwc.combined import SIDES, eligible

    from .external import additions

    participants, readings = zip(*additions(directory), strict=True)
    p = pd.concat(participants, verify_integrity=True)
    x = pd.concat(readings, verify_integrity=True)
    out.mkdir(exist_ok=True, parents=True)
    for sex, side in enumerate(SIDES, 1):
        paired(p[p.sex.eq(sex)], x, [t["metric"] for t in eligible(side)], sex, out)


def waves(p, x, keys, sex, out):
    """All target-wave records are absent at training, including their unmasked fields."""
    stats, pairs = [], []
    p = p[p.wave.isin(CONTINUOUS)]
    for w in CONTINUOUS:
        tr = p[p.partition.eq("development") & p.wave.ne(w)]
        t = p[p.wave.eq(w) & p.partition.isin(["audit", "later"])]
        assert not len(t.index.intersection(tr.index))
        model = JointModel.fit(tr, features(tr, x, keys))
        _, _, requested, y = qualified(x, t, keys)
        active = supported(model, w, w, requested)
        for sub in blocks(model, w, w, active):
            if len(sub) < 2:
                continue
            present = y[sub].notna().to_numpy()
            groups = {}
            for i, pattern in enumerate(present):
                groups.setdefault(pattern.tobytes(), []).append(i)
            age = t.exam_age.to_numpy()
            raw = {k: y[k].to_numpy() for k in y}
            for mode, cases in [("single", {str(k): (k,) for k in sub}), ("panel", PANELS)]:
                for name, case in cases.items():
                    targets = [k for k in sub if k in case]
                    if not targets or (mode == "panel" and len(targets) == 1):
                        continue
                    forbidden = {b for k in case for b in bases(w, k)}
                    candidates = [k for k in sub if forbidden.isdisjoint(bases(w, k))]
                    # Related assays such as random and fasting glucose are hidden together.
                    from lwc.profiles.masked import GROUPS

                    related = {
                        k for group in GROUPS if set(group).intersection(case) for k in group
                    }
                    candidates = [k for k in candidates if k not in related]
                    draws = np.full((len(t), len(targets), NODES), np.nan)
                    for rows in groups.values():
                        known = {k for k, j in zip(sub, present[rows[0]], strict=True) if j}
                        seen = [k for k in candidates if k in known]
                        hidden = [k for k in targets if k in known]
                        if not seen or not hidden:
                            continue
                        for start in range(0, len(rows), 256):
                            idx = np.asarray(rows[start : start + 256])
                            batch = {k: v[idx] for k, v in raw.items()}
                            pred = predict(model, w, w, batch, age[idx], seen, hidden)
                            draws[idx[:, None], [targets.index(k) for k in hidden]] = (
                                pred.transpose(0, 2, 1)
                            )
                    report(
                        dict(sex=sex, source=w, test=mode, group=name),
                        targets,
                        y[targets].to_numpy(),
                        draws,
                        stats,
                        pairs if len(targets) > 1 else None,
                    )
        print("wave", sex, w, len(active), len(requested), flush=True)
        pd.DataFrame(stats).to_csv(out / f"waves-{sex}.csv", index=False)
        pd.DataFrame(pairs).to_csv(out / f"panels-{sex}.csv", index=False)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("folder", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("mode", choices=("pairs", "waves", "extra", "isolated"))
    args = cli.parse_args()
    if args.mode == "extra":
        extra_pairs(args.folder, args.output / "extra")
    else:
        run(args.folder, args.output, args.mode)
