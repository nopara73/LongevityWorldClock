"""Development-only fits for the four-way diagnostic. No mortality outcomes."""

from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.special import logsumexp, ndtri

from lwc.reconstruct import complete, detrend, pairwise

from .gaps import contributions
from .inputs import label
from .profiles import Marginal
from .unified import AUX, _ranks


@dataclass
class Mixture:
    probability: np.ndarray
    center: np.ndarray
    covariance: np.ndarray


def em(residual, covariance, iterations=70, *, components=2):
    """Full Gaussian EM with analytic first and second moments of missing entries."""
    observed = np.isfinite(residual)
    use = observed.any(axis=1)
    z = residual[use]
    patterns, codes = np.unique(observed[use], axis=0, return_inverse=True)
    groups = [
        (np.flatnonzero(codes.ravel() == j), np.flatnonzero(mask), np.flatnonzero(~mask))
        for j, mask in enumerate(patterns)
    ]
    blocks = [(rows, have, missing, z[np.ix_(rows, have)]) for rows, have, missing in groups]
    n, d = z.shape
    if components < 1:
        raise ValueError("Need at least one component")
    scales = np.linspace(0.65, 1.35, components) if components > 1 else np.ones(1)
    fit = Mixture(
        np.full(components, 1.0 / components),
        np.zeros((components, d)),
        scales[:, None, None] * covariance,
    )
    history = []
    for step in range(iterations):
        log_p = np.empty((n, components))
        means = np.empty((components, n, d))
        conditional = [[] for _ in range(components)]
        for j in range(components):
            mu = fit.center[j]
            sigma = fit.covariance[j]
            for rows, have, miss, x in blocks:
                order = np.r_[have, miss]
                lower = np.linalg.cholesky(sigma[np.ix_(order, order)])
                k = len(have)
                a = lower[:k, :k]
                centered = np.linalg.solve(a, (x - mu[have]).T)
                log_p[rows, j] = (
                    np.log(fit.probability[j])
                    - np.log(a.diagonal()).sum()
                    - 0.5 * np.sum(centered**2, axis=0)
                )
                means[j][np.ix_(rows, have)] = x
                means[j][np.ix_(rows, miss)] = mu[miss] + (lower[k:, :k] @ centered).T
                conditional[j].append(lower[k:, k:] @ lower[k:, k:].T)
        ll = logsumexp(log_p, axis=1)
        history.append(ll.sum())
        resp = np.exp(log_p - ll[:, None])
        mass = resp.sum(axis=0)
        for j in range(components):
            weights = resp[:, j] / mass[j]
            fit.probability[j] = mass[j] / n
            fit.center[j] = weights @ means[j]
            delta = means[j] - fit.center[j]
            var = (delta.T * weights) @ delta
            for (rows, _, miss), cond in zip(groups, conditional[j], strict=True):
                var[np.ix_(miss, miss)] += weights[rows].sum() * cond
            fit.covariance[j] = (var + var.T) * 0.5
            np.linalg.cholesky(fit.covariance[j])
        if step % 10 == 9:
            print("EM", step + 1, round(history[-1], 3), fit.probability, flush=True)
    if np.any(np.diff(history) < -1e-6):
        raise ValueError("EM decreased the observed likelihood")
    return fit, np.asarray(history)


def fit_mixture(model, train, donors, *, components=2):
    z = _ranks(train, donors, model.columns)[0].to_numpy()
    trend, _ = model.latent([], model.columns, None, train.exam_age.to_numpy())
    return em(z - trend, model.covariance, components=components)


def prepare(database, private, sex):
    from lwc.combined import SIDES
    from studies.reconstruction.frozen import instrument

    from .unified import Transfer

    folder = database / f"private-{sex}"
    p = pd.read_parquet(folder / "people.parquet")
    train = p[p.partition.eq("development")]
    donors = pd.read_parquet(folder / "recorded.parquet").loc[train.index]
    donors.columns = [int(k) if k.isnumeric() else k for k in donors]
    model = Transfer.fit(train, donors, [t["metric"] for t in instrument(SIDES[sex - 1])["terms"]])
    mix, loglik = fit_mixture(model, train, donors)
    np.savez(
        private / f"em-{sex}.npz",
        probability=mix.probability,
        center=mix.center,
        covariance=mix.covariance,
        loglik=loglik,
    )


def blend(x, ref, m):
    """Cross-fitted local and compatible empirical probability masses, ties intact."""
    from scipy.special import ndtr

    from lwc.age import quantiles

    x = x[np.isfinite(x)]
    n = len(x)
    if n < 2 or np.ptp(x) == 0:
        return ref, 0.0
    if ref is None:
        return Marginal.fit(x), 1.0
    grid = np.union1d(x, ref.values)
    f = np.searchsorted(np.sort(x), grid, "right") / n
    g = np.r_[0.0, ndtr(ref.edges), 1.0][ref.values.searchsorted(grid, "right")]
    u = np.diff(np.r_[0.0, (f + g) * 0.5])
    a = u @ (f * (1 - f)) / (n - 1)
    b = u @ (g * (1 - g)) / (m - 1)
    t = max(0.0, u @ (f - g) ** 2 - a - b)
    weight = (t + b) / (t + a + b)
    mass = np.diff(np.r_[0.0, weight * f + (1 - weight) * g])
    keep = mass > 0
    grid, mass = grid[keep], mass[keep]
    cdf = mass.cumsum() / mass.sum()
    z = ndtri(cdf - 0.5 * mass)
    limits = np.interp(quantiles(grid, mass, [0.005, 0.995]), grid, z)
    return Marginal(grid, z, ndtri(cdf[:-1]), limits), weight


def groups(model, people, masked, sizes, local, train, donors):
    """Exclude an entire design unit or family when building any local law."""
    from dataclasses import replace

    for (w, s), rows in people.groupby(["wave", "source"]).indices.items():
        if not local:
            for start in range(0, len(rows), 160):
                yield rows[start : start + 160], model, []
            continue
        part = people.iloc[rows]
        blocks = ["cluster"] if part.cluster.notna().all() else ["stratum", "psu"]
        if part[blocks].isna().any().any():
            raise ValueError("Missing dependence identifiers")
        data = masked.iloc[rows][model.columns].to_numpy()
        overlap = train.wave.eq(w).to_numpy()
        units = train.loc[overlap].groupby(blocks).indices
        reference_sets = {}
        for unit, ix in part.groupby(blocks).indices.items():
            changes = {}
            stats = []
            comparison = np.delete(data, ix, axis=0)
            if unit in units:
                excluded = np.flatnonzero(overlap)[units[unit]]
                # In earlier waves development donors can share a survey unit
                # with the audit. Cross-fit the reference CDF as well.
                if not reference_sets:
                    for (wave, source), pos in train.groupby(["wave", "source"]).indices.items():
                        for k in model.columns:
                            if label(wave, source, k) == label(w, s, k):
                                reference_sets.setdefault(k, []).append(pos)
            for j, k in enumerate(model.columns):
                if k in AUX:
                    continue
                key = label(w, s, k)
                reference = model.laws.get(key)
                m = sizes.get(key)
                if (
                    unit in units
                    and reference is not None
                    and donors[k].iloc[excluded].notna().any()
                ):
                    pos = np.setdiff1d(
                        np.concatenate(reference_sets[k]), excluded, assume_unique=True
                    )
                    values = donors[k].to_numpy()[pos]
                    values = values[np.isfinite(values)]
                    m = len(values)
                    reference = Marginal.fit(values) if m and np.ptp(values) else None
                law, alpha = blend(comparison[:, j], reference, m)
                if law is None and key in model.laws:
                    raise ValueError("A development procedure is confined to one held-out unit")
                if law is not None and law is not model.laws.get(key):
                    changes[key] = law
                    if law is not reference:
                        stats.append((reference is not None, alpha))
            yield rows[ix], replace(model, laws=model.laws | changes), stats


def normal_values(model, people, raw):
    values = np.full((len(people), len(model.columns)), np.nan)
    for (w, s), ix in people.groupby(["wave", "source"]).indices.items():
        for j, k in enumerate(model.columns):
            law = model.laws.get(label(w, s, k))
            if law is not None and k not in AUX:
                values[ix, j] = law.normal(raw[k].to_numpy()[ix])
    return values


def posterior(model, mixture, training_ages, z, steps):
    """Integrate jointly over component and age. No personal ages."""
    from dataclasses import replace

    from scipy.special import softmax

    ages, count = np.unique(training_ages, return_counts=True)
    out = np.empty((len(z), steps), int)
    points = (np.arange(steps) + 0.5) / steps
    patterns, codes = np.unique(np.isfinite(z), axis=0, return_inverse=True)
    components = [
        replace(model, trends=model.trends + mu, covariance=sigma)
        for mu, sigma in zip(mixture.center, mixture.covariance, strict=True)
    ]
    for i, keep in enumerate(patterns):
        known = [k for k, take in zip(model.columns, keep, strict=True) if take]
        rows = np.flatnonzero(codes.ravel() == i)
        x = z[rows][:, keep]
        joint = []
        for prior, part in zip(mixture.probability, components, strict=True):
            mu, lower = part.latent([], known, None, ages)
            a = np.linalg.solve(lower, mu.T)
            b = np.linalg.solve(lower, x.T)
            joint.append(
                np.log(count * prior)
                - np.log(lower.diagonal()).sum()
                + b.T @ a
                - 0.5 * ((a * a).sum(axis=0) + (b * b).sum(axis=0)[:, None])
            )
        cdf = softmax(np.column_stack(joint), axis=1).cumsum(axis=1)
        cdf[:, -1] = 1.0
        for row, probs in zip(rows, cdf, strict=True):
            out[row] = probs.searchsorted(points)
    return ages[out % len(ages)], out // len(ages), components


@dataclass
class CurveModel:
    mean: np.ndarray
    covariance: np.ndarray

    @classmethod
    def fit(cls, z, cost, train):
        joint = np.column_stack((z, cost))
        unit = np.ones(len(z))
        residual = detrend(joint, train, unit, False)
        r, eff, _ = pairwise(residual, unit)
        sd = np.nanstd(residual, axis=0)
        return cls(np.nanmean(joint, axis=0), complete(r, eff) * np.outer(sd, sd))

    def update(self, z, cost):
        """Conditional shift and variance ratio for the sum of all missing terms."""
        joint = np.column_stack((z, cost)) - self.mean
        patterns, codes = np.unique(np.isfinite(joint), axis=0, return_inverse=True)
        result = np.tile([0.0, 1.0], (len(z), 1))
        for j, pattern in enumerate(patterns):
            missing = np.flatnonzero(~pattern[z.shape[1] :]) + z.shape[1]
            if not len(missing) or not np.any(pattern[z.shape[1] :]):
                continue
            visible = np.flatnonzero(pattern)
            raw = visible[visible < z.shape[1]]
            rows = np.flatnonzero(codes.ravel() == j)
            var = self.covariance[np.ix_(missing, missing)].sum()
            means, variances = [], []
            for given in (raw, visible):
                cov = self.covariance[np.ix_(given, missing)].sum(axis=1)
                beta = np.linalg.solve(self.covariance[np.ix_(given, given)], cov)
                means.append(joint[np.ix_(rows, given)] @ beta)
                variances.append(var - cov @ beta)
            if min(variances) <= 0:
                raise ValueError("Invalid projection variance")
            result[rows, 0] = (means[1] - means[0]) / np.sqrt(variances[0])
            result[rows, 1] = variances[1] / variances[0]
        return result


def probability(scores, update):
    """Change the mass of whole profiles, conditional on an applicable equation."""
    valid = np.isfinite(scores)
    count = np.maximum(1, valid.sum(axis=1, keepdims=True))
    plain = valid / count
    y = np.where(valid, scores, 0.0)
    diff = np.where(valid, y - (plain * y).sum(axis=1, keepdims=True), 0.0)
    sd = np.sqrt((plain * diff**2).sum(axis=1, keepdims=True))
    x = np.divide(diff, sd, out=np.zeros_like(diff), where=sd > 0)
    d, v = update.T
    logw = 0.5 * (x**2 - (x - d[:, None]) ** 2 / v[:, None])
    logw[~valid] = -np.inf
    logw[~valid.any(axis=1)] = 0.0
    weights = np.exp(logw - logw.max(axis=1, keepdims=True)) * valid
    return plain, weights / np.maximum(1.0, weights.sum(axis=1, keepdims=True))


def summaries(ages, weights, costs):
    """One entry per person. Empty support stays missing."""
    n = len(ages)
    stats = np.full((n, 4), np.nan)
    mask = weights.sum(axis=1) > 0
    np.testing.assert_allclose(weights[mask].sum(axis=1), 1.0)
    stats[mask, 0] = np.nansum(ages[mask] * weights[mask], axis=1)
    stats[mask, 3] = 1 / (weights[mask] ** 2).sum(axis=1)
    for i in np.flatnonzero(mask):
        idx = ages[i].argsort()
        indices = idx[weights[i, idx] > 0]
        w = weights[i, indices]
        stats[i, 1:3] = np.interp([0.05, 0.95], w.cumsum() - 0.5 * w, ages[i, indices])
    expected = np.einsum("ij,ijk->ik", weights, costs) if costs is not None else None
    return stats, expected


def individual(part, w, source, row, z, age, pair):
    """Fast path for an entire sampling unit consisting of one person.

    The 16 posterior slices have the same observed fields, procedure and ranks.
    Route exceptional protocols and disconnected inputs through batches instead.
    """
    from .unified import NODES, _propose, derive

    known = [k for k, v in zip(part.columns, z, strict=True) if np.isfinite(v)]
    lost = [k for k in pair.inputs if not np.isfinite(row[k])]
    raw = {k: np.full(len(age), row[k]) for k in pair.inputs if k not in lost}
    data = {k: np.broadcast_to(x[:, None], (len(age), NODES)) for k, x in raw.items()}
    if lost:
        observed = np.broadcast_to(z[np.isfinite(z)], (len(age), len(known)))
        data.update(_propose(part, w, source, known, lost, observed, age, raw, NODES))
    result = derive(w, pair.apply(np.arange(len(age)), data, set(lost)), part.keys)
    for k in part.keys:
        if np.isfinite(row[k]):
            result[k] = np.full((len(age), NODES), row[k])
    yield np.arange(len(age)), result, None


def simulate(
    model,
    train,
    donors,
    people,
    masked,
    raw,
    clock,
    table,
    fit,
    sizes,
    mixture,
    saved,
    tilt=True,
    *,
    use_local=True,
    capture=None,
):
    from dataclasses import replace

    from .age_bias import possible_ages, years
    from .consistency import STEPS
    from .paired import AdjustedPairing
    from .unified import NODES, batches

    n = len(raw)
    has_mixture = mixture is not None
    local = has_mixture and use_local
    proc = people[["wave", "source", "sex"]]
    parts = list(groups(model, people, masked, sizes, local, train, donors))
    np.testing.assert_array_equal(np.sort(np.concatenate([ix for ix, _, _ in parts])), np.arange(n))
    z = np.empty((n, len(model.columns)))
    for ix, law, _ in parts:
        z[ix] = normal_values(law, proc.iloc[ix], raw.iloc[ix])
    cost = contributions(clock, raw[model.keys].to_numpy())
    update = fit.update(z, cost) if tilt else np.tile([0.0, 1.0], (n, 1))
    if has_mixture:
        ages, idx, components = posterior(model, mixture, train.exam_age, z, STEPS)
    else:
        ages = possible_ages(model, train.exam_age, proc, raw, STEPS)
        idx = np.zeros_like(ages, int)
        components = [model]
    from copy import copy

    # Development coverage and the template cache are shared across all
    # sampling units. The assignment and the audit arrays are local to a block.
    training_pair = AdjustedPairing(model, train, donors, proc)
    result = np.full((2, n, 4), np.nan)
    expected = np.full((2, n, len(model.keys)), np.nan)
    counts = np.zeros(n, int)
    for chunk, (rows, law, _) in enumerate(parts):
        repeat = np.repeat(rows, STEPS)
        numbers = idx[rows].ravel()
        slots = np.arange(len(repeat))
        summary = np.empty((len(repeat), NODES))
        costs = np.zeros((len(repeat), NODES, len(model.keys))) if raw is masked else None
        if not has_mixture and costs is None:
            summary[:] = saved[rows].reshape(summary.shape)
        else:
            seen = np.zeros(len(repeat), int)
            for j, component in enumerate(components):
                pos = slots[numbers == j]
                if not len(pos):
                    continue
                part = replace(component, laws=law.laws)
                pair = copy(training_pair)
                pair.reason = np.full(len(pos), "", dtype=object)
                pair.count = np.zeros(len(pos), dtype=int)
                pair.size = np.zeros(len(pos), dtype=int)
                pair.positions = pos % STEPS
                if (
                    len(rows) == 1
                    and capture is not None
                    and proc.wave.iat[rows[0]] != "Wuhan"
                    and len(set(part.labels)) == 1
                    and set(pair.inputs) <= set(part.columns)
                ):
                    i = rows[0]
                    stream = individual(
                        part,
                        proc.wave.iat[i],
                        proc.source.iat[i],
                        raw.iloc[i].to_dict(),
                        z[i],
                        ages[i, pos],
                        pair,
                    )
                else:
                    frame = proc.iloc[repeat[pos]].reset_index(drop=True)
                    frame["exam_age"] = ages[rows].ravel()[pos]
                    visible = raw.iloc[repeat[pos]].reset_index(drop=True)
                    stream = batches(part, frame, visible, model.keys, pairing=pair)
                for active, profiles, _ in stream:
                    ix = pos[active]
                    seen[ix] += 1
                    total = np.zeros((len(ix), NODES))
                    for a, t in enumerate(clock["terms"]):
                        y = np.interp(profiles[t["metric"]], t["x"], t["y"])
                        total += y
                        if costs is not None:
                            costs[ix, :, a] = np.nan_to_num(y)
                    summary[ix] = total
            np.testing.assert_array_equal(seen, 1)
        score = summary.reshape(len(rows), -1)
        counts[rows] = np.isfinite(score).sum(axis=1)
        if not has_mixture:
            np.testing.assert_allclose(score, saved[rows], rtol=1e-12, atol=1e-12)
        if costs is not None:
            costs = costs.reshape((len(rows), -1, len(model.keys)))
        if capture is not None:
            capture(rows, score, costs)
            continue
        age = years(table, score)
        for arm, mass in enumerate(probability(score, update[rows])):
            if arm and not tilt:
                break
            stats, est = summaries(age, mass, costs)
            result[arm, rows] = stats
            if est is not None:
                expected[arm, rows] = est
        if chunk % 10 == 0:
            print(
                "local",
                local,
                "partial",
                raw is masked,
                "block",
                chunk + 1,
                "of",
                len(parts),
                flush=True,
            )
    return result, expected, counts, np.asarray([a for _, _, stats in parts for a in stats])


def comparison(database, private, sex, winner=None, extra=False):
    from lwc.combined import SIDES, scale

    from .age_bias import load_comparison
    from .consistency import inputs

    tag = "personal" if winner is None else "paired"
    if extra and winner != 3:
        raise ValueError("The extra comparison is for method 3")
    clock, model, tr, dn, p, masked, _, saved = inputs(database, private, sex, tag)
    side = SIDES[sex - 1]
    rich = pd.read_parquet(database / f"private-{sex}" / "recorded.parquet").loc[p.index].copy()
    rich.columns = [int(k) if k.isnumeric() else k for k in rich]
    rich[list(AUX)] = np.nan
    table = scale(clock)
    first, _, allowed = load_comparison(private, side, tag)
    intact = first["scores"][allowed]
    z, _, sizes = _ranks(tr, dn, model.columns)
    fit = CurveModel.fit(z.to_numpy(), contributions(clock, dn[model.keys].to_numpy()), tr)
    for local in [False, True]:
        arms = [2, 4] if local else [1, 3]
        required = [j for j in arms if winner is None or j in (1, winner)]
        if not required:
            continue
        mix = None
        if local:
            with np.load(private / f"em-{sex}.npz") as data:
                mix = Mixture(data["probability"], data["center"], data["covariance"])

        def run(raw, ref, mixture=mix, tilt=arms[1] in required):
            return simulate(
                model,
                tr,
                dn,
                p,
                masked,
                raw,
                clock,
                table,
                fit,
                sizes,
                mixture,
                ref,
                tilt,
            )

        partial, expected, count, lab = run(masked, saved)
        restored, _, later, _ = run(rich, intact)
        if extra:
            with np.load(private / f"four-{tag}-{sex}-1.npz") as old:
                for name, replay in [
                    ("partial", partial[0]),
                    ("restored", restored[0]),
                    ("count", count),
                    ("later", later),
                    ("expected", expected[0]),
                ]:
                    np.testing.assert_allclose(old[name], replay, atol=1e-12, rtol=1e-12)
            required = [3]
        for k, arm in enumerate(arms):
            if arm in required:
                np.savez(
                    private / f"four-{tag}-{sex}-{arm}.npz",
                    partial=partial[k],
                    restored=restored[k],
                    expected=expected[k],
                    count=count,
                    later=later,
                    lab=lab,
                )
        print("finished", tag, sex, required, flush=True)
