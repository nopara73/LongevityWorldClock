"""Descriptive Step 13 companion. No selection, model training or scoring imports consume it."""

import argparse
from pathlib import Path

import numpy as np
from scipy.stats import chi2, false_discovery_control

from research.cohort import Study
from research.fit import AGE_PROBS, MARK_PROBS, Design, Unsupported, limits, spline
from research.resolution import resolution
from research.review import compact

from .collect import tests
from .corpus import HERE, rows

FILE = HERE / "hazards.jsonl"


def partial(beta, x, event, last, deaths):
    """Breslow log partial likelihood, score contributions and observed information.

    last[i] is the number of distinct failure times at which i was still at risk.
    Includes the instant of their own event and all ties at that instant.
    """
    eta = x @ beta
    eta -= eta.max()
    mass = np.exp(eta)

    def risk(v):
        counts = np.bincount(last, v, minlength=len(deaths) + 1)
        return counts[:0:-1].cumsum()[::-1]

    denom = risk(mass)
    if np.min(denom) < 1e-150:
        raise Unsupported("An event risk set collapsed during fitting.")
    means = np.column_stack([risk(mass * z) for z in x.T]) / denom[:, None]
    jump = deaths / denom
    integrated = np.r_[0.0, jump.cumsum()][last]
    expected = mass * integrated
    weighted = np.vstack([np.zeros(x.shape[1]), (jump[:, None] * means).cumsum(axis=0)])
    contributions = (event - expected)[:, None] * x + mass[:, None] * weighted[last]
    contributions[event] -= means[last[event] - 1]
    info = x.T @ (expected[:, None] * x) - means.T @ (deaths[:, None] * means)
    return eta[event].sum() - deaths @ np.log(denom), contributions, info


def coefficients(x, time, event):
    """Fit without intercept. Return d(beta)/d(case weight) for design inference."""
    if not np.any(event):
        raise Unsupported("No deaths were observed.")
    times, deaths = np.unique(time[event], return_counts=True)
    last = np.searchsorted(times, time, side="right")
    centered = x - x.mean(axis=0)
    if np.linalg.matrix_rank(centered) < x.shape[1]:
        raise Unsupported("Age and measurement effects cannot be separated.")
    q, r = np.linalg.qr(centered)
    scale = np.sqrt(len(q))
    q *= scale
    inv = np.linalg.inv(r) * scale
    beta = np.zeros(q.shape[1])
    ll, g, h = partial(beta, q, event, last, deaths)
    for _ in range(45):
        if np.linalg.eigvalsh(h)[0] <= 1e-10 * deaths.sum():
            raise Unsupported("The data do not identify a stable hazard curve.")
        delta = np.linalg.solve(h, g.sum(axis=0))
        if np.max(abs(delta)) < 1e-8:
            return inv @ beta, g @ np.linalg.solve(h, inv.T)
        for _ in range(35):
            try:
                trial = partial(beta + delta, q, event, last, deaths)
            except Unsupported:
                pass
            else:
                if trial[0] >= ll - 1e-11 * len(event):
                    ll, g, h = trial
                    beta += delta
                    break
            delta *= 0.5
        else:
            break
    raise Unsupported("The hazard model did not converge.")


def period(f, ix, stop, design, matrix, ref):
    """The late fit receives only those still under observation after the split."""
    event = f.died[ix] & (f.time[ix] <= stop)
    result = dict(n=len(ix), deaths=int(event.sum()))
    try:
        if not event.any():
            raise Unsupported("No deaths in this period.")
        if np.unique(f.unit[ix[event]]).size <= matrix.shape[1]:
            raise Unsupported("Too few independent units with deaths for the fitted terms.")
        z = f.value[ix]
        if not z.min() <= ref <= z.max():
            raise Unsupported("The reference lies outside the readings still at risk.")
        beta, influence = coefficients(matrix, np.minimum(f.time[ix], stop), event)
        units = design.sum(ix, influence[:, -2:])
        covariance = units.T @ units
        if np.linalg.matrix_rank(covariance) < 2:
            raise Unsupported("Not enough independent information for an interval.")
    except Unsupported as e:
        return dict(**result, gap=str(e)), None
    return dict(
        **result,
        bounds=[float(z.min()), float(z.max())],
        beta=beta.tolist(),
        covariance=covariance.tolist(),
    ), units


def measure(study, k, sex, t):
    f = study.frame(k, sex)
    eligible, observed = limits(f)
    w = t["winning"]
    if not np.any(eligible > 0):
        return dict(gap="No common month of follow-up was available.")
    # Where no Step 12 window exists, the calendar alone determines the
    # longest common window for waves with any potential follow-up.
    month = w["month"] if w else int(eligible[eligible > 0].min())
    use = observed >= month
    if w:
        assert int(use.sum()) == w["n"]
    res = dict(month=month, calendar=not bool(w))
    if not use.any():
        return dict(**res, gap="No known outcomes in the common observation window.")
    quant, _ = resolution(study, k, sex, f, use)
    ix = np.flatnonzero(use)[quant]
    z = f.value[ix]
    res.update(n=len(ix), deaths=int((f.died[ix] & (f.time[ix] <= month)).sum()))
    ak = t["model"]["age_knots"] if w else np.unique(np.quantile(f.age[ix], AGE_PROBS)).tolist()
    if not res["deaths"]:
        return dict(**res, gap="No observed deaths in this window.")
    if res["deaths"] <= len(ak) + 1:
        return dict(**res, gap="Too few deaths to estimate a nonlinear curve adjusted for age.")
    cuts = np.quantile(z, MARK_PROBS[::4])
    ref = float(cuts[1])
    knots = cuts.copy()
    if np.any(np.diff(knots) <= 1e-10 * np.ptp(z)):
        inside = z[(z > z.min()) & (z < z.max())]
        if not len(inside):
            return dict(**res, gap="Fewer than three distinct quantified readings.")
        knots = np.array([z.min(), np.median(inside), z.max()])
    design = Design.make(f)
    x = np.column_stack([spline(f.age[ix], ak), spline(z, knots)])
    res.update(
        age_knots=ak, knots=knots.tolist(), ref=ref, central=[float(cuts[0]), float(cuts[2])]
    )
    total, _ = period(f, ix, month, design, x, ref)
    res.update(total)
    if "gap" in res:
        return res
    split = month / 2
    late = f.time[ix] > split
    a, u = period(f, ix, split, design, x, ref)
    b, v = period(f, ix[late], month, design, x[late], ref)
    res.update(early=a, late=b)
    if u is not None and v is not None:
        # Keep common PSUs aligned, including participants in both risk sets.
        cov = (v - u).T @ (v - u)
        if np.linalg.matrix_rank(cov) == 2:
            d = np.array(b["beta"][-2:]) - a["beta"][-2:]
            res.update(change_cov=cov.tolist(), p=float(chi2.sf(d @ np.linalg.solve(cov, d), 2)))
    return res


def timing(results):
    for sex in (1, 2):
        family = [r for r in results if r["sex"] == sex and "shared" not in r]
        q = false_discovery_control([r.get("p", 1.0) for r in family])
        for r, adj in zip(family, q, strict=True):
            if "p" in r:
                r["q"] = float(adj)


def build():
    study = Study()
    results = []
    for (k, sex), t in sorted(tests().items()):
        if not t["retested"]:
            continue
        r = dict(metric=k, sex=sex)
        if t.get("shared"):
            assert (k, t["shared"]) == (6636, 31)
            r.update(shared=31)
        else:
            r.update(measure(study, k, sex, t))
        results.append(r)
    timing(results)
    return results


def stored():
    allowed = {pair for pair, t in tests().items() if t["retested"]}
    raw = [r for r in rows(FILE) if (r["metric"], r["sex"]) in allowed]
    for r in raw:
        r.pop("q", None)
    timing(raw)
    return {(r["metric"], r["sex"]): r for r in raw}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    records = build()
    with args.output.open("x", encoding="utf8", newline="\n") as file:
        for row in records:
            file.write(compact(row) + "\n")
    print("Recorded", len(records), "Step 13 outcomes.")
