"""Hide several complete panels together. No clock inputs are changed."""

import argparse
from itertools import combinations, product
from pathlib import Path

import numpy as np
import pandas as pd

from .external import group_frame
from .paired import donor_ranks, reorder
from .transfer_check import correlation
from .unified import COMPOSITES, Transfer, batches, load_records, panels, scope

METHODS = ("original", "paired", "residual")


def masks(names):
    """The 13 lines of the order-three projective plane. Each pair lies on one line."""
    if len(names) > 13:
        raise ValueError("A larger design is required")
    points = np.array([p for p in product(range(3), repeat=3) if next((x for x in p if x), 0) == 1])
    for line in points @ points.T:
        block = tuple(k for k, x in zip(names, line, strict=False) if x % 3 == 0)
        if len(block) >= 2:
            yield block


def moments(draws, ok, fields):
    """Pair-specific counts and moments, one unit of mass per participant.

    Each column can have a different set of measured people. For partially
    defined formulas renormalize over valid joint rows for each pair.
    """
    n, d = ok.shape
    x = np.stack([draws[k] for k in fields], axis=-1)
    nodes = x.shape[1]
    x[~np.broadcast_to(ok[:, None, :], x.shape)] = 0
    partial = np.where(~np.isfinite(x).all(axis=(0, 1)))[0]
    if partial.size:
        complete = np.nan_to_num(x, nan=0)
    else:
        complete = x
    take = ok.astype(float)
    flat = complete.reshape(n * nodes, d)
    count = take.T @ take
    first = complete.mean(axis=1).T @ take
    second = np.einsum("ijk,ijk->ki", complete, complete, optimize=True) @ take / nodes
    cross = (flat.T @ flat) / nodes
    for j in partial:
        for i in range(d):
            if i == j:
                continue
            select = ok[:, i] & ok[:, j]
            a, b = x[select, :, i], x[select, :, j]
            active = np.isfinite(a) & np.isfinite(b)
            mass = active.sum(axis=1)
            if not (mass > 0).all():
                raise ValueError("No jointly defined profile")
            a, b = np.where(active, a, 0.0), np.where(active, b, 0.0)
            first[i, j] = (a.sum(axis=1) / mass).sum()
            first[j, i] = (b.sum(axis=1) / mass).sum()
            second[i, j] = ((a * a).sum(axis=1) / mass).sum()
            second[j, i] = ((b * b).sum(axis=1) / mass).sum()
            cross[i, j] = cross[j, i] = ((a * b).sum(axis=1) / mass).sum()
    return np.stack([count, first, second, cross])


def correlations(total):
    count, s, ss, xy = total
    n = np.maximum(count, 1)
    v = ss - s**2 / n
    cov = xy - s * s.T / n
    good = (count >= 2) & (v > 0) & (v.T > 0)
    return np.divide(cov, np.sqrt(np.maximum(0, v * v.T)), out=np.full_like(n, np.nan), where=good)


def evaluate(model, train, donors, test, cases, keys, block, groups):
    """Build one joint template from donors with all inputs for the entire mask."""
    hide = set.union(*(groups[g] for g in block))
    active = [k for k in keys if k in hide]
    fields = scope(active)
    assignment = {k: g for g in block for k in groups[g]}
    actual = cases[fields].to_numpy()
    present = np.isfinite(actual)
    seen_panels = np.stack(
        [present[:, [assignment[k] == g for k in fields]].any(axis=1) for g in block]
    )
    multiple = seen_panels.sum(axis=0) >= 2
    if not multiple.any():
        return [], [], None
    tag = dict(sex=int(test.sex.iloc[0]), study=test.study.iloc[0], mask="|".join(block))
    templates = donor_ranks(model, train, donors, hide)
    methods = {
        "original": None,
        **{("paired" if k == "observed" else k): t for k, t in templates.items()},
    }
    tag["donors"] = len(templates["observed"]) if templates else 0
    # The hidden readings are used for evaluation alone. All target-study
    # participants contribute visible predictors to the procedure rank lookup.
    visible = cases.drop(columns=list(hide), errors="ignore")
    recipients = np.argsort(np.argsort(test.index.to_numpy()))
    ok = np.zeros_like(present)
    available = np.zeros_like(present)
    totals = {m: np.zeros((4, len(fields), len(fields))) for m in methods}
    derived = {m: {k: np.zeros(3) for k in active if k in COMPOSITES} for m in methods}
    done = np.zeros(len(test), bool)
    buf = []

    def consume():
        ix = np.concatenate([i for i, _ in buf])
        raw = {k: np.concatenate([v[k] for _, v in buf]) for k in fields}
        for m, t in methods.items():
            data = raw if t is None else reorder(t, recipients[ix], raw, test.wave.iloc[0], active)
            for k in derived[m]:
                if not np.array_equal(
                    np.isfinite(data[k]).sum(axis=1), np.isfinite(raw[k]).sum(axis=1)
                ):
                    raise ValueError("Formula coverage changed")
                j = fields.index(k)
                valid = ok[ix, j]
                if not valid.any():
                    continue
                q = data[k][valid]
                y = actual[ix[valid], j]
                func = np.quantile if np.isfinite(q).all() else np.nanquantile
                lo, mid, hi = func(q, [0.05, 0.5, 0.95], axis=1)
                derived[m][k] += np.array(
                    [len(y), np.abs(mid - y).sum(), ((lo <= y) & (y <= hi)).sum()]
                )
            totals[m] += moments(data, ok[ix], fields)
        buf.clear()

    for ix, data, linked in batches(model, test, visible, keys, hidden=hide):
        if done[ix].any():
            raise ValueError("Duplicate participant")
        done[ix] = True
        keep = multiple[ix]
        if not keep.any():
            continue
        ix = ix[keep]
        raw = {k: data[k][keep] for k in fields}
        available[ix] = np.stack([np.isfinite(raw[k]).any(axis=1) for k in fields], axis=1)
        ok[ix] = present[ix] & available[ix] & np.array([k in linked for k in fields])
        buf.append((ix, raw))
        if sum(len(i) for i, _ in buf) >= 1024:
            consume()
    if buf:
        consume()
    if not done.all():
        raise ValueError("Participants missing from evaluation")
    estimates = {m: correlations(mat) for m, mat in totals.items()}
    choices = []
    readings = []
    for i, j in combinations(range(len(fields)), 2):
        observed = present[:, i] & present[:, j] & multiple
        if not observed.any():
            continue
        use = ok[:, i] & ok[:, j]
        if not all(t[0, i, j] == use.sum() for t in totals.values()):
            raise ValueError("Unmatched comparison")
        a, b = fields[i], fields[j]
        ga, gb = assignment[a], assignment[b]
        item = dict(
            **tag,
            a=a,
            b=b,
            panel_a=ga,
            panel_b=gb,
            kind="within" if ga == gb else "across",
            both_terms=a in keys and b in keys,
            underlying=a not in COMPOSITES and b not in COMPOSITES,
            observed=int(observed.sum()),
            individual=int(use.sum()),
            unsupported=int((observed & ~(available[:, i] & available[:, j])).sum()),
            actual=correlation(actual[use, i], actual[use, j]),
        )
        for m in METHODS:
            item[m] = estimates.get(m, estimates["original"])[i, j]
        choices.append(item)
    for k in derived["original"]:
        if not derived["original"][k][0]:
            continue
        for m in METHODS:
            n, err, cover = derived.get(m, derived["original"])[k]
            readings.append(
                dict(**tag, metric=k, method=m, individual=int(n), errors=err, covered=int(cover))
            )
    return (
        choices,
        readings,
        dict(**tag, participants=int(multiple.sum()), with_predictor=int(ok.any(axis=1).sum())),
    )


def verify_inventory(p, v, keys, rows):
    """Count all recorded cross-panel pairs independently of mask generation."""
    membership = {k: name for name, part in panels(keys).items() for k in part}
    fields = scope(keys)
    expect = {}
    for study, ix in p.groupby("study").indices.items():
        measured = v.iloc[ix][fields].notna().to_numpy(dtype=float)
        joint = measured.T @ measured
        for i, j in combinations(range(len(fields)), 2):
            a, b = sorted((fields[i], fields[j]))
            if joint[i, j] and membership[a] != membership[b]:
                expect[study, a, b] = int(joint[i, j])
    actual = {}
    for item in rows:
        if item["kind"] == "across":
            a, b = sorted((item["a"], item["b"]))
            key = (item["study"], a, b)
            if key in actual:
                raise ValueError("Duplicate cross-panel comparison")
            actual[key] = item["observed"]
    if actual != expect:
        raise ValueError("Incomplete cross-panel inventory")


def audit(p, v, keys, out):
    sex = int(p.sex.iloc[0])
    out.mkdir(exist_ok=True, parents=True)
    groups = panels(keys)
    records = []
    built = []
    receipt = []
    for study in p.study.value_counts().index:
        test = p.loc[p.study.eq(study)]
        cases = v.loc[test.index]
        seen = {
            g
            for g, h in groups.items()
            if cases[list(h.intersection(scope(keys)))].notna().any().any()
        }
        if len(seen) < 2:
            continue
        train = p.loc[p.partition.eq("development") & ~p.study.eq(study)]
        if len(group_frame(test).index.intersection(group_frame(train).index)):
            raise ValueError("Related or duplicate participant")
        donors = v.loc[train.index]
        model = Transfer.fit(train, donors, keys)
        for block in masks(groups):
            used = tuple(g for g in block if g in seen)
            if len(used) < 2:
                continue
            pairs, measures, stats = evaluate(model, train, donors, test, cases, keys, used, groups)
            if stats is None:
                continue
            records.extend(pairs)
            built.extend(measures)
            receipt.append(stats)
            print(sex, study, stats["mask"], stats["donors"], len(records), flush=True)
        for name, data in [("pairs", records), ("derived", built), ("masks", receipt)]:
            pd.DataFrame(data).to_csv(out / f"{name}-{sex}.csv", index=False)
    verify_inventory(p, v, keys, records)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("store", "extras", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    for p, v, keys in load_records(args.store, args.extras, released=True):
        audit(p, v, keys, args.output)
