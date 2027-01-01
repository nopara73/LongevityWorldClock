"""Private reconstruction checks only. No fitted clocks or mortality outcomes."""

import argparse
from functools import lru_cache
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.sparse.csgraph import connected_components
from scipy.stats import ks_2samp

from lwc.combined import grid as curve
from lwc.profiles.masked import replay
from lwc.profiles.protocols import CONTINUOUS

from .cohort import features, files
from .inputs import bases, calculate, feasible, label, parents
from .joint import JointModel
from .profiles import grid

NODES = 128
PANELS = {
    "pressure": (7, 8, 9),
    "body": (21, 28, 29, 474, 6628, 7088),
    "grip": (53, 7074),
    "spirometry": (81, 82, 84),
    "blood_count": (100, 101, 102, 106, 107, 108, 972, 1022),
    "glucose": (85, 87, 847, 951, 958),
    "lipids": (94, 1235, 2719),
    "chemistry": (109, 110, 112, 113, 121, 122, 123, 124, 125, 850, 864),
    "iron": (126, 127, 128, 129),
    "vitamins": (130, 131, 132, 960),
    "urine": (118, 1239),
    "inflammation": (1125,),
    "reaction": (165,),
}


def study(w):
    if w in CONTINUOUS:
        return "Continuous NHANES"
    if w.startswith("HealthABC-"):
        return "Health ABC"
    if w.startswith("CRELES-"):
        return "CRELES"
    if w.startswith("Olmsted-"):
        return "Olmsted"
    return w


def train(p, x, keys, *, donor=None, direct=False):
    tr = p.partition.eq("development")
    if donor:
        donors = p.wave.eq(donor) & p.partition.ne("reference")
        if (
            donor not in ("I", "J")
            or not donors.any()
            or not p.loc[donors, "partition"].eq("later").all()
        ):
            raise ValueError("Invalid donor wave")
        tr = tr | donors
    data = features(p, x, keys, direct)
    frame, values = p.loc[tr], data.loc[tr]
    if direct:
        # This comparator deliberately fits calculated quantities as separate terms.
        JointModel._development(frame, values)
        return JointModel._estimate(frame, values)
    return (JointModel._estimate if donor else JointModel.fit)(frame, values)


def masks(sex):
    # Only replay the previously published membership and observation masks.
    # Never send the original frame, outcomes or unqualified readings to a fit.
    from lwc.combined_study import sample

    _, old, part = sample(sex)
    return replay(old.loc[part != "development"], sex)


def local(wave, source, keys, x, rows):
    if not keys:
        return pd.DataFrame(index=rows)
    y = x.reindex(
        index=rows, columns=pd.MultiIndex.from_tuples([label(wave, source, k) for k in keys])
    )
    y.columns = keys
    return y


def supported(model, wave, source, keys, direct=False):
    return [
        k
        for k in keys
        if all(
            label(wave, source, b) in model.columns for b in ((k,) if direct else bases(wave, k))
        )
    ]


def blocks(model, wave, source, keys):
    loc = [model.columns.get_loc(label(wave, source, bases(wave, k)[0])) for k in keys]
    n, c = connected_components(np.isfinite(model.covariance[np.ix_(loc, loc)]), directed=False)
    return [[k for k, other in zip(keys, c, strict=True) if other == i] for i in range(n)]


def predict(model, wave, source, values, ages, given, hidden, *, direct=False, nodes=NODES):
    """One mask and protocol at a time. Never inspect a hidden value to condition a draw."""

    def inputs(k):
        return (k,) if direct else bases(wave, k)

    def columns(ids):
        return [label(wave, source, k) for k in ids]

    seen = list(dict.fromkeys(b for k in given for b in inputs(k)))
    lost = list(dict.fromkeys(b for k in hidden for b in inputs(k)))
    if set(seen) & set(lost):
        raise ValueError("Ingredient leaks across mask")
    x = np.column_stack([values[k] for k in seen]) if seen else np.empty((len(ages), 0))
    if not np.isfinite(x).all():
        raise ValueError("Missing ingredient of a visible value")
    centers, factor, _ = model.conditional(columns(seen), columns(lost), x, ages)
    normal = grid(len(lost), nodes)[1] @ factor.T
    vals = {k: v[:, None] for k, v in zip(seen, x.T, strict=True)}
    for j, key in enumerate(columns(lost)):
        m = model.marginals[model.locations[key]]
        vals[lost[j]] = m.readings(centers[:, j, None] + normal[None, :, j])
    ok = np.broadcast_to(feasible(vals, hidden), (len(x), nodes)).copy()
    out = np.stack([calculate(wave, k, vals) for k in hidden], axis=2)
    if direct and 7074 in vals and 53 in vals:
        ok &= (vals[7074] >= vals[53]) & (vals[7074] <= 2 * vals[53])
    if not ok.all():
        # Invert the empirical CDF of feasible nodes. Keep the same joint node
        # for every ingredient, with equal total probability for each person.
        for i in np.flatnonzero(~ok.all(axis=1)):
            good = np.flatnonzero(ok[i])
            if len(good):
                out[i] = out[i, good[((np.arange(nodes) + 0.5) * len(good) / nodes).astype(int)]]
            else:
                out[i] = np.nan
    return out


def masked_predictions(
    model, wave, source, values, ages, keys, visible, hidden, *, direct=False, nodes=NODES
):
    n, d = visible.shape
    result = np.full((n, d, nodes), np.nan)
    groups = {}
    for i, row in enumerate((visible + 2 * hidden).astype(np.int8)):
        if 1 in row and 2 in row:
            groups.setdefault(row.tobytes(), []).append(i)
    raw = {k: values[k].to_numpy() for k in values}
    for token, rows in groups.items():
        mask = np.frombuffer(token, dtype=np.int8)
        known = np.flatnonzero(mask == 1)
        target = np.flatnonzero(mask == 2)
        seen = [keys[j] for j in known]
        lost = [keys[j] for j in target]
        for t in range(0, len(rows), 256):
            idx = np.asarray(rows[t : t + 256])
            batch = {k: v[idx] for k, v in raw.items()}
            estimates = predict(
                model, wave, source, batch, ages[idx], seen, lost, direct=direct, nodes=nodes
            )
            result[idx[:, None], target] = estimates.transpose(0, 2, 1)
    return result


@lru_cache(None)
def frozen(k, sex):
    return curve(k, sex)


def report(tags, keys, y, draws, summary, pairs, observed=None):
    """Evaluate the empirical distribution and co-hidden pairs with one vote per exam."""
    good = np.isfinite(draws[:, :, 0]) & np.isfinite(y)
    if observed is not None:
        good &= observed
    for j, k in enumerate(keys):
        take = good[:, j]
        if not take.any():
            continue
        a, b = y[take, j], draws[take, j]
        lo, med, hi = np.quantile(b, [0.025, 0.5, 0.975], axis=1)
        err = np.abs(a - med)
        ks = ks_2samp(a, b.ravel(), method="asymp").statistic
        summary.append(
            dict(
                **tags,
                metric=k,
                n=len(a),
                ks=ks,
                mae=err.mean(),
                covered=int(((lo <= a) & (a <= hi)).sum()),
                width=np.mean(hi - lo),
            )
        )
    if pairs is None:
        return
    for scale in ("raw", "curve"):
        val = np.dstack([y, draws])
        if scale == "curve":
            for j, k in enumerate(keys):
                val[:, j] = np.interp(val[:, j], *frozen(k, tags["sex"]))
        val = np.where(good[:, :, None], val, 0.0)
        have = good.astype(float)
        count = have.T @ have
        vals = []
        for a in (val[:, :, :1], val[:, :, 1:]):
            z = a.transpose(1, 0, 2).reshape(len(keys), -1)
            totals = a.mean(axis=2).T @ have
            squares = (a * a).mean(axis=2).T @ have
            safe = np.maximum(1, count)
            ss = squares - totals**2 / safe
            cov = z @ z.T / a.shape[2] - totals * totals.T / safe
            valid = (ss > 1e-10) & (ss.T > 1e-10) & (count >= 2)
            vals.append(np.where(valid, cov / np.sqrt(np.maximum(1e-28, ss * ss.T)), np.nan))
        for j, other in combinations(range(len(keys)), 2):
            actual, estimate = [r[j, other] for r in vals]
            if np.isfinite(actual + estimate):
                pairs.append(
                    dict(
                        **tags,
                        scale=scale,
                        a=keys[j],
                        b=keys[other],
                        n=int(count[j, other]),
                        actual=actual,
                        reconstructed=estimate,
                    )
                )


def compare(folder, p, x, keys, sex, out, *, later=False):
    p = p[p.sex.eq(sex)]
    a, b = masks(sex)
    stats, pairs, account = [], [], []
    checked = pd.read_csv(folder / "masked" / "comparisons.csv")
    checked = checked[checked.sex.eq(sex)].set_index(["source", "metric"])
    if not later:
        base = train(p, x, keys)
    for donor in ("J", "I") if later else (None,):
        experiment = train(p, x, keys, donor=donor) if donor else train(p, x, keys, direct=True)
        for source, g in p.loc[a.index].groupby("source"):
            wave = g.wave.iloc[0]
            if donor and wave != dict(I="J", J="I")[donor]:
                continue
            target = (a | b).loc[g.index].sum()
            active = [k for k in keys if target[k]]
            if not active:
                continue
            panel = supported(experiment, wave, source, active, direct=not donor)
            if not donor:
                panel = supported(base, wave, source, panel)
            active_cols = list(
                dict.fromkeys([*active, *(r for k in active for r in bases(wave, k))])
            )
            v = local(wave, source, active_cols, x, g.index)
            for k in active:
                if parents(wave, k) and v[k].notna().any():
                    d = calculate(wave, k, {col: v[col] for col in bases(wave, k)})
                    err = (v[k] - d)[v[k].notna()]
                    if err.isna().any() or err.abs().max() > (0.101 if k == 972 else 1e-6):
                        raise ValueError(
                            (wave, k, "inconsistent formula", err.count(), err.abs().max())
                        )
            ages = g.exam_age.to_numpy()
            for sub in blocks(experiment if donor else base, wave, source, panel):
                tags = dict(sex=sex, source=source, donor=donor or "development")
                observed = v[sub].notna().to_numpy()
                left = a.loc[g.index, sub].to_numpy() & observed
                right = b.loc[g.index, sub].to_numpy() & observed
                truth = v[sub].to_numpy()
                outputs = []
                for m, direct in (
                    [(experiment, False)] if donor else [(experiment, True), (base, False)]
                ):
                    z = np.full((*truth.shape, NODES), np.nan)
                    for visible, hidden in ((left, right), (right, left)):
                        estimates = masked_predictions(
                            m, wave, source, v, ages, sub, visible, hidden, direct=direct
                        )
                        z[hidden] = estimates[hidden]
                    outputs.append(z)
                shared = np.logical_and.reduce([np.isfinite(z[:, :, 0]) for z in outputs])
                for j, k in enumerate(sub):
                    old = checked.loc[(source, k)]
                    account.append(
                        dict(
                            **tags,
                            metric=k,
                            qualified=int(old.qualified),
                            gap=bool(old.development < 2),
                            compared=int(shared[:, j].sum()),
                        )
                    )
                # The two complementary masks must stay separate for correlations.
                for z, name in zip(
                    outputs, ["inputs"] if donor else ["direct", "inputs"], strict=True
                ):
                    for side in (left, right):
                        report(
                            dict(**tags, method=name),
                            sub,
                            truth,
                            z,
                            stats,
                            pairs,
                            observed=shared & side,
                        )
            print("checked", sex, source, donor, len(panel), flush=True)
        for name, rows in [("individual", stats), ("pairs", pairs), ("targets", account)]:
            prefix = "later-" if later else ""
            pd.DataFrame(rows).to_csv(out / f"{prefix}{name}-{sex}.csv", index=False)
        del experiment


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("folder", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--later", action="store_true")
    args = cli.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    people, values, panels = files(args.folder, released=True)
    for s, ks in enumerate(panels, 1):
        compare(args.folder, people, values, ks, s, args.output, later=args.later)
