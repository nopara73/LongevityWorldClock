"""Remove whole studies before fitting the relationships, then hide each panel."""

from itertools import combinations

import numpy as np
import pandas as pd

from .unified import NODES, Transfer, batches, panels, scope


def correlation(a, b):
    if len(a) < 2 or np.ptp(a) == 0 or np.ptp(b) == 0:
        return np.nan
    return np.corrcoef(a, b)[0, 1]


def joint_r(a, b):
    ok = np.isfinite(a) & np.isfinite(b)
    count = ok.sum(axis=1)
    if not (count > 0).all():
        raise ValueError("No jointly supported draws")
    if ok.all():
        return correlation(a.ravel(), b.ravel())
    x, y = a[ok], b[ok]
    w = np.repeat(1 / count, count)
    x = x - np.average(x, weights=w)
    y = y - np.average(y, weights=w)
    denom = np.sqrt((w @ x**2) * (w @ y**2))
    return (w * x) @ y / denom if denom else np.nan


def ks_points(actual, draws):
    """Largest CDF gap. Handle tied results and conditional formulas explicitly."""
    ok = np.isfinite(draws)
    n = ok.sum(axis=1)
    if not (n > 0).all() or len(actual) != len(n):
        raise ValueError("Each participant needs at least one supported reading")
    # Between two observed values the predicted CDF can only increase. Check
    # both sides of every observed jump, including the outer tails.
    x = np.sort(actual)
    edges = np.unique(actual)
    y = draws[ok]
    order = np.argsort(y)
    mass = np.r_[0, np.cumsum(np.repeat(1 / n, n)[order])]
    y = y[order]
    return (
        max(
            abs(np.searchsorted(x, edges, side) - mass[np.searchsorted(y, edges, side)]).max()
            for side in ("left", "right")
        )
        * 100
        / len(x)
    )


def comparison(actual, draws, baseline):
    """One prediction per person, one unit of probability per row for the KS gap."""
    quantile = np.quantile if np.isfinite(draws).all() else np.nanquantile
    lo, med, hi = quantile(draws, [0.05, 0.5, 0.95], axis=1)
    return dict(
        mae=np.mean(np.abs(actual - med)),
        baseline_mae=np.mean(np.abs(actual - baseline)),
        bias=np.mean(med - actual),
        baseline=baseline,
        ks_points=ks_points(actual, draws),
        covered=int(((lo <= actual) & (actual <= hi)).sum()),
        width=np.mean(hi - lo),
        median_r=correlation(actual, med),
    )


def study_test(p, v, keys, study, *, pairing_log=None):
    from .external import group_frame
    from .paired import AdjustedPairing

    take = p.study.eq(study)
    test = p.loc[take]
    train = p.loc[p.partition.eq("development") & ~take]
    if len(group_frame(test).index.intersection(group_frame(train).index)):
        raise ValueError("Related or duplicate participants in donor study")
    donors = v.loc[train.index]
    model = Transfer.fit(train, donors, keys)
    cases = v.loc[test.index]
    measurements, correlations = [], []
    fields = scope(keys)
    for name, hide in panels(keys).items():
        targets = [k for k in fields if k in hide and cases[k].notna().any()]
        if not targets:
            continue
        # The same donor-only fit is valid across panels. Within the target study
        # even the rank lookup for an observed predictor has no hidden column.
        visible = cases.drop(columns=list(hide), errors="ignore")
        samples = {k: np.full((len(test), NODES), np.nan) for k in targets}
        personal = {k: np.zeros(len(test), bool) for k in targets}
        seen = np.zeros(len(test), bool)
        pairing = (
            AdjustedPairing(model, train, donors, test, hide) if pairing_log is not None else None
        )
        for ix, ghosts, linked in batches(model, test, visible, keys, hidden=hide, pairing=pairing):
            if seen[ix].any():
                raise ValueError("Repeated audit participant")
            seen[ix] = True
            for k in targets:
                samples[k][ix] = ghosts[k]
                personal[k][ix] = k in linked
        if not seen.all():
            raise ValueError("Unaccounted audit rows")
        tag = dict(sex=int(test.sex.iloc[0]), study=study, panel=name)
        if pairing is not None:
            methods = pairing.audit(test)
            counts = cases[targets].notna().sum(axis=1)
            scored = cases[[k for k in targets if k in keys]].notna().sum(axis=1)
            for method, group in methods.loc[counts.gt(0)].groupby("method"):
                pairing_log.append(
                    dict(
                        **tag,
                        method=method,
                        people=len(group),
                        fields=counts[group.index].sum(),
                        markers=scored[group.index].sum(),
                    )
                )
            print(tag["sex"], study, name, methods.method.value_counts().to_dict(), flush=True)
        ok = {}
        for k in targets:
            actual = cases[k].to_numpy()
            present = np.isfinite(actual)
            feasible = present & np.isfinite(samples[k]).any(axis=1)
            use = feasible & personal[k]
            ok[k] = use
            # A simple constant on the harmonized unit scale, learned only in donors.
            base = donors[k].dropna().median()
            result = dict(
                **tag,
                metric=k,
                role="marker" if k in keys else "input",
                actual=int(present.sum()),
                individual=int(use.sum()),
                age_only=int((feasible & ~use).sum()),
                unsupported=int((present & ~feasible).sum()),
            )
            if use.any() and np.isfinite(base):
                result.update(comparison(actual[use], samples[k][use], base))
            if (feasible & ~use).any() and np.isfinite(base):
                a = feasible & ~use
                result.update(
                    {
                        "age_" + key: number
                        for key, number in comparison(actual[a], samples[k][a], base).items()
                    }
                )
            measurements.append(result)
        for a, b in combinations(targets, 2):
            measured = cases[[a, b]].notna().all(axis=1).to_numpy()
            if not measured.any():
                continue
            use = ok[a] & ok[b]
            row = dict(
                **tag,
                a=a,
                b=b,
                observed=int(measured.sum()),
                individual=int(use.sum()),
                both_terms=a in keys and b in keys,
            )
            if use.sum() >= 2:
                y = correlation(cases[a].to_numpy()[use], cases[b].to_numpy()[use])
                z = joint_r(samples[a][use], samples[b][use])
                row.update(actual_r=y, profile_r=z, absolute_error=abs(y - z))
            correlations.append(row)
    return measurements, correlations


def audit(p, v, keys, out, *, adjusted=False):
    rows, pairs = [], []
    log = [] if adjusted else None
    sex = int(p.sex.iloc[0])
    for name in p.study.value_counts().index:
        group, links = study_test(p, v, keys, name, pairing_log=log)
        rows.extend(group)
        pairs.extend(links)
        print(sex, name, len(rows), len(pairs), flush=True)
        pd.DataFrame(rows).to_csv(out / f"held-{sex}.csv", index=False)
        pd.DataFrame(pairs).to_csv(out / f"links-{sex}.csv", index=False)
        if adjusted:
            pd.DataFrame(log).to_csv(out / f"routes-{sex}.csv", index=False)
    if sum(row["actual"] for row in rows) != v[scope(keys)].count().sum():
        raise ValueError("Incomplete whole-study masking")
