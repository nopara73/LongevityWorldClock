"""Replay the earlier masks on comparable development support. Never fit a clock."""

from hashlib import sha256

import numpy as np
import pandas as pd
from scipy.special import ndtri
from scipy.stats import ks_2samp

from studies.reconstruction.profiles import Reconstruction

from ..combined_study import sample
from ..reference_draws import conditional
from .audit import save
from .database import load
from .protocols import CBC, leaves

GROUPS = (
    (7, 8),
    (53, 7074),
    (81, 82, 84),
    (21, 7088),
    (28, 474, 6628),
    (85, 958),
    (108, 972, 1022),
    (118, 1239),
    (127, 128, 129),
    (2719, 1235),
)
# Digest covers the ordered held-out IDs, metric order and the three original masks.
MASKS = {
    1: "ccae2b0f19173bb9b6b1d1fcc7d6380cf8a9718efb7a3620961fff3783daf69a",
    2: "57106754b44cc8721261ccdac0ab59fbb9b98ab302a161c3869946606fe72b3c",
}


def plan(x, sex):
    groups = [sorted(set(g).intersection(x)) for g in GROUPS]
    single = [[k] for k in x if not any(k in g for g in groups)]
    groups = [g for g in groups if g] + single
    if sorted(sum(groups, [])) != sorted(x):
        raise ValueError("Mask grouping is not a partition")
    column = np.array([next(j for j, g in enumerate(groups) if k in g) for k in x])
    present = np.stack([x[g].notna().any(axis=1) for g in groups], axis=1)
    count = present.sum(1)
    keep = count >= 2
    rng = np.random.default_rng(388122 + sex)
    rank = np.argsort(np.argsort(np.where(present, rng.random(present.shape), 2.0), axis=1), axis=1)
    side = rank < (count[:, None] + 1) // 2
    obs = x.notna().to_numpy() & keep[:, None]
    return keep, side[:, column] & obs, (~side[:, column]) & obs


def replay(x, sex):
    masks = plan(x, sex)
    h = sha256("\n".join(x.index).encode())
    h.update(np.asarray(list(x), dtype="<i8").tobytes())
    for m in masks:
        h.update(m.tobytes())
    if h.hexdigest() != MASKS[sex]:
        raise ValueError("Earlier masks or sample changed")
    return [pd.DataFrame(m, index=x.index, columns=x.columns) for m in masks[1:]]


def parameters(model, values, ages, visible, targets):
    """Batch identical masks. Match Reconstruction.conditional_parameters before joint constraints."""
    x = values.to_numpy(float)
    z = np.column_stack([m.normal(v) for m, v in zip(model.marginals, x.T, strict=True)])
    level = np.clip(ages, 20, 79) - 20
    lo = level.astype(int)
    mix = (level - lo)[:, None]
    mu = (1 - mix) * model.means[lo] + mix * model.means[np.minimum(lo + 1, 59)]
    prediction = np.full_like(x, np.nan)
    sd = np.full_like(x, np.nan)
    active = visible.any(axis=1) & targets.any(axis=1)
    group = {}
    for i in np.flatnonzero(active):
        group.setdefault(visible[i].tobytes(), []).append(i)
    for rows in group.values():
        seen = visible[rows[0]]
        lost = ~seen
        beta, _, spread = conditional(model.prediction, seen, np.flatnonzero(lost))
        known = np.ix_(rows, seen)
        unknown = np.ix_(rows, lost)
        prediction[unknown] = (
            mu[unknown] + ((z[known] - mu[known]) / model.spread[seen] @ beta) * model.spread[lost]
        )
        sd[unknown] = spread * model.spread[lost]
    return prediction, sd


def errors(marginal, y, mean, sd):
    # One unit of probability per held-out observation. All 64 strata have
    # equal mass. This is a marginal diagnostic, not a feasible completed panel.
    z = ndtri((np.arange(64) + 0.5) / 64)
    pred = marginal.readings(mean[:, None] + sd[:, None] * z)
    return dict(
        n=len(y),
        truth=np.median(y),
        reconstructed=np.median(pred),
        median_ae=np.median(np.abs(y - marginal.readings(mean))),
        ks=ks_2samp(y, pred.ravel(), method="asymp").statistic,
    )


def test_panel(frame, values, development, rows, a, b):
    dev = values.loc[development]
    dev = dev.loc[dev.notna().any(axis=1)]
    model = Reconstruction.fit(frame.loc[dev.index], dev)
    test = values.loc[rows]
    ages = frame.loc[rows, "exam_age"].to_numpy(float)
    left, right = [
        side.loc[rows, test.columns].to_numpy() & test.notna().to_numpy() for side in (a, b)
    ]
    truth = test.to_numpy(float)
    mu = np.full_like(truth, np.nan)
    sigma = mu.copy()
    for given, hidden in [(left, right), (right, left)]:
        mean, spread = parameters(model, test, ages, given, hidden)
        use = hidden & given.any(axis=1)[:, None]
        mu[use], sigma[use] = mean[use], spread[use]
    if (np.isfinite(mu) != np.isfinite(sigma)).any():
        raise ValueError("Invalid predictive distribution")
    result = {}
    for j, k in enumerate(test):
        valid = np.isfinite(mu[:, j])
        if valid.any():
            result[k] = errors(model.marginals[j], truth[valid, j], mu[valid, j], sigma[valid, j])
    return result


def diagnostic(folder, sex, *, isolate_h=False):
    raw, old, part = sample(sex)
    tr = part == "development"
    hold = old.loc[~tr]
    a, b = replay(hold, sex)
    p, new, _ = load(folder, old.columns)
    p = p.loc[old.index]
    if (
        not p.partition.eq(part).all()
        or not p.sex.eq(sex).all()
        or not p.exam_age.eq(raw.exam_age).all()
    ):
        raise ValueError("Inconsistent partitions, sex or age")
    del raw
    new = new.loc[p.index]
    groups = p.source.copy()
    lab = p.wave.eq("CRELES-2005")
    groups.loc[lab] = groups.loc[lab] + "/" + p.loc[lab, "crp_lab"]
    result = []
    for source, group in p.loc[hold.index].groupby(groups.loc[hold.index]):
        rows = group.index
        eligible = a.loc[rows] | b.loc[rows]
        measured = eligible.sum()
        active = measured[measured.gt(0)].index
        if not len(active):
            continue
        supported = {}
        counts = {}
        for k in active:
            candidates = new[k].loc[rows].where(eligible[k], axis=0).notna().any()
            if candidates.sum() > 1:
                raise ValueError("Ambiguous target protocol")
            if not candidates.any():
                counts[k] = (0, 0)
                continue
            col = new[k, candidates.idxmax()].where(old[k].notna())
            if isolate_h and source in ("I", "J") and leaves(source, k) & CBC:
                col = col.mask(p.wave.eq("H"))
            counts[k] = (int(col.loc[rows].where(eligible[k]).count()), int(col[tr].count()))
            if min(col[tr].nunique(), old.loc[tr, k].where(col[tr].notna()).nunique()) >= 2:
                supported[k] = col
        paired = pd.DataFrame(supported, index=p.index)
        before = old[list(paired)].where(paired.notna())
        # Require at least two co-observed development readings for a pair.
        # Disconnected panels are separate reconstructions, never joined by zeros.
        left, right = {}, {}
        if len(paired.columns) >= 2:
            from scipy.sparse.csgraph import connected_components

            have = paired.loc[tr].notna().to_numpy(float)
            _, components = connected_components(have.T @ have >= 2, directed=False)
            for c in np.unique(components):
                keys = paired.columns[components == c]
                if len(keys) < 2:
                    continue
                for out, data in [(left, before), (right, paired)]:
                    out.update(test_panel(p, data[keys], tr, rows, a, b))
        for k in active:
            if left.get(k, {}).get("n") != right.get(k, {}).get("n"):
                raise ValueError("Different masked comparison populations")
            result.append(
                dict(
                    sex=sex,
                    partition=group.partition.iloc[0],
                    source=source,
                    metric=k,
                    original=int(measured[k]),
                    qualified=counts[k][0],
                    development=counts[k][1],
                    compared=left.get(k, {}).get("n", 0),
                    **{"before_" + i: v for i, v in left.get(k, {}).items()},
                    **{"after_" + i: v for i, v in right.get(k, {}).items()},
                )
            )
    if sum(row["original"] for row in result) != int((a | b).to_numpy().sum()):
        raise ValueError("Incomplete mask accounting")
    return result


def compare(folder, *, isolate_h=False):
    rows = []
    for sex in (1, 2):
        result = diagnostic(folder, sex, isolate_h=isolate_h)
        rows.extend(result)
        print(
            "Matched",
            sum(r["compared"] for r in result),
            "of",
            sum(r["original"] for r in result),
            flush=True,
        )
    save(
        folder,
        "isolated" if isolate_h else "masked",
        {"comparisons": rows},
        ["masked.py", "audit.py"],
    )
