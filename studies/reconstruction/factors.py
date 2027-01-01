"""Exploratory factor analysis of unobserved correlations. No clock training."""

import argparse
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.sparse.csgraph import connected_components

from lwc.profiles.protocols import CONTINUOUS
from lwc.reconstruct import complete, near

from .checks import frozen
from .cohort import features, files
from .external import EXTERNAL
from .inputs import bases, calculate, feasible, label
from .joint import JointModel
from .profiles import grid
from .stress import paired


def loadings(d, support, rank):
    """Weighted minimum residual factor analysis with nonnegative unique variance."""
    weight = np.where(np.isfinite(d), support, 0.0)
    np.fill_diagonal(weight, 0.0)
    if not weight.any():
        return np.zeros((len(d), rank))
    weight /= weight.max()
    goal = np.where(weight > 0, d, 0.0)
    eig, vec = np.linalg.eigh(goal)
    start = vec[:, -rank:] * np.sqrt(np.maximum(eig[-rank:], 0.0))

    def bounded(x):
        raw = x.reshape(len(d), rank)
        size = np.linalg.norm(raw, axis=1, keepdims=True)
        return raw / np.maximum(1.0, size), size

    def objective(x):
        a, size = bounded(x)
        delta = a @ a.T - goal
        weighted = weight * delta
        grad = weighted @ a
        radial = np.sum(grad * a, axis=1, keepdims=True)
        grad = np.where(size > 1, (grad - a * radial) / np.maximum(size, 1), grad)
        return 0.25 * np.sum(weighted * delta), grad.ravel()

    fit = minimize(
        objective,
        start.ravel(),
        jac=True,
        method="L-BFGS-B",
        options={"maxiter": 300, "ftol": 1e-8},
    )
    if not np.isfinite(fit.fun):
        raise ValueError("Failed factor fit")
    return bounded(fit.x)[0]


def choose(d, support, *, limited=False):
    """Hold out off-diagonal entries inside the masked development matrix only."""
    i, j = np.where(np.triu(np.isfinite(d), 1))
    if len(i) < 3:
        return 1
    # Reproducible split. Both orientations are held out together.
    folds = np.random.default_rng(71031).permutation(len(i)) % 3
    ranks = [2**k for k in range((len(d) - 1).bit_length())]
    if limited:
        # A necessary parameter count, not a guarantee of identification.
        entries = len(i) - max(np.bincount(folds))
        ranks = [k for k in ranks if len(d) * k - k * (k - 1) // 2 <= entries] or [1]
    scores = np.zeros(len(ranks))
    for fold in range(3):
        a, b = i[folds == fold], j[folds == fold]
        train = d.copy()
        train[a, b] = train[b, a] = np.nan
        _, group = connected_components(np.isfinite(train), directed=False)
        ok = group[a] == group[b]
        a, b = a[ok], b[ok]
        if not len(a):
            continue
        for idx, r in enumerate(ranks):
            z = loadings(train, support, r)
            pred = np.sum(z[a] * z[b], axis=1)
            scores[idx] += support[a, b] @ abs(pred - d[a, b])
    return ranks[int(np.argmin(scores))]


class Trial:
    """Same fitted inputs for the reference, factor-only and gap-only alternatives."""

    def __init__(self, *, limited=False):
        self.ranks = []
        self.limited = limited

    def __call__(self, frame, data):
        matrices = []

        def solve(d, support):
            if len(d) == 1:
                matrices.append((d, d))
                return d
            rank = choose(d, support, limited=self.limited)
            self.ranks.append(dict(size=len(d), rank=rank, gaps=np.isnan(d).sum() // 2))
            z = loadings(d, support, rank)
            proposal = z @ z.T
            np.fill_diagonal(proposal, 1)
            # A unique variance of zero is on the boundary. Retain a numerical
            # positive diagonal to allow conditioning on any subset.
            pure = (proposal + 1e-8 * np.eye(len(d))) / (1 + 1e-8)
            matrices.append((pure, near(d, support, proposal)))
            return complete(d, support)

        reference = JointModel.fit(frame, data, completion=solve)
        c = reference.covariance
        sd = np.sqrt(c.diagonal())
        n, group = connected_components(np.isfinite(c), directed=False)
        if len(matrices) != n:
            raise ValueError("Different protocol components")
        results = {"reference": reference}
        for j, key in enumerate(["factor", "gaps"]):
            cov = np.full_like(c, np.nan)
            for component, pair in enumerate(matrices):
                ix = np.flatnonzero(group == component)
                cov[np.ix_(ix, ix)] = pair[j] * np.outer(sd[ix], sd[ix])
            results[key] = replace(reference, covariance=cov)
        return results


def project_pair(model, a, b, ages):
    """Compare implications for two different wave protocols. No test readings enter."""
    labels = [label(w, w, k) for w, key in (a, b) for k in bases(w, key)]
    if len({k for k, _ in labels}) != len(labels):
        raise ValueError("Expected separate inputs")
    age, n = np.unique(ages, return_counts=True)
    center, factor, _ = model.conditional([], labels, np.empty((len(n), 0)), age)
    latent = grid(len(labels), 2048)[1] @ factor.T
    vals = {}
    for j, col in enumerate(labels):
        marginal = model.marginals[model.locations[col]]
        vals[col[0]] = marginal.readings(center[:, j, None] + latent[None, :, j])
    ok = np.broadcast_to(feasible(vals, [a[1], b[1]]), (len(age), len(latent)))
    if not ok.any(axis=1).all():
        raise ValueError("Unsupported profile")
    weights = (ok * (n / ok.sum(axis=1))[:, None]).ravel()
    pair = [calculate(w, k, vals).ravel() for w, k in (a, b)]
    impacts = [np.interp(x, *frozen(k, model.sex)) for x, (_, k) in zip(pair, (a, b), strict=True)]
    return {
        scale: np.cov(data, aweights=weights, ddof=0)
        for scale, data in (("raw", pair), ("curve", impacts))
    }


def grip(p, x, panels, out, sex, *, limited=False):
    # Original missing-pair inventory. This list is used only after fitting.
    from itertools import product

    queries = list(product([53, 7074], [29, 126, 128, 129, 165, 847, 960])) + [
        (7074, k) for k in [21, 474, 1125, 6628]
    ]
    if sex == 2:
        queries = [(53, k) for k in [29, 126, 128, 129, 847, 960]]
    tr = p[p.wave.isin(CONTINUOUS) & p.partition.eq("development") & p.sex.eq(sex)]
    data = features(tr, x, panels[sex - 1])
    trial = Trial(limited=limited)
    models = trial(tr, data)
    print("development", sex, trial.ranks, flush=True)
    results = []
    for a, b in queries:
        seen = set()
        for w in sorted(tr.wave.unique()):
            col = label(w, w, b)
            if col in seen or col not in x or x.loc[tr.index[tr.wave.eq(w)], col].count() < 2:
                continue
            seen.add(col)
            cols = [label(w, w, k) for k in bases(w, b)]
            hands = [label("G", "G", k) for k in bases("G", a)]
            if any(c not in models["reference"].columns for c in cols + hands):
                continue
            have = data[hands].notna().all(axis=1)
            if (have & data[cols].notna().all(axis=1)).any():
                raise ValueError("Directly measured pair in the original gaps")
            for method, model in models.items():
                implied = project_pair(model, ("G", a), (w, b), tr.loc[have, "exam_age"])
                for scale, cov in implied.items():
                    results.append(
                        dict(
                            sex=sex,
                            a=a,
                            b=b,
                            protocol=col[1],
                            method=method,
                            scale=scale,
                            implied=cov[0, 1] / np.sqrt(cov.diagonal().prod()),
                        )
                    )
    pd.DataFrame(results).to_csv(out / f"grip-{sex}.csv", index=False)


def run(store, extras, out, sex, limited=False):
    if limited:
        out = out / "limited"
    out.mkdir(parents=True, exist_ok=True)
    p, x, panels = files(store, extras, released=True)
    if sex == 0:
        for s in (1, 2):
            grip(p, x, panels, out, s, limited=limited)
        return
    people = p[p.sex.eq(sex) & p.partition.ne("reference")]
    keys = panels[sex - 1]
    src = people.wave.isin(EXTERNAL)
    for name, group, scope in [
        ("isolated", people[~src], {(100, 101), (87, 958), (28, 474), (7, 8)}),
        ("extra", people[src], None),
        ("all", people[~src], None),
    ]:
        folder = out / name
        folder.mkdir(exist_ok=True)
        trial = Trial(limited=limited)
        paired(group, x, keys, sex, folder, isolate=scope, variants=trial)
        pd.DataFrame(trial.ranks).to_csv(folder / f"ranks-{sex}.csv", index=False)
        if limited:
            grip(p, x, panels, out, sex, limited=True)
            break


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("store", type=Path)
    cli.add_argument("extras", type=Path)
    cli.add_argument("out", type=Path)
    cli.add_argument(
        "--limited", action="store_true", help="Parameter count check on isolated pairs and grip"
    )
    cli.add_argument(
        "sex", type=int, choices=(1, 2, 0), help="1 men, 2 women, 0 grip projections only"
    )
    args = cli.parse_args()
    run(args.store, args.extras, args.out, args.sex, args.limited)
