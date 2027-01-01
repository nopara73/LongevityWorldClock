"""Joint measurement profiles, including tests absent from a participant's study."""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
import pandas as pd
from scipy.sparse.csgraph import connected_components

from lwc.profiles.database import COVERAGE, read_table
from lwc.reconstruct import complete, detrend, pairwise
from lwc.reference_draws import age_parameters

from .checks import PANELS, local, study
from .cohort import files
from .domains import panel_ids
from .inputs import FORMULAS, bases, calculate, label
from .profiles import Marginal, grid

# Context only. Some participants have no panel reading at all.
AUX = (27, 884)
NODES = 128


def study_ids(p):
    return p.wave.map(study)


def load_records(store, extras, *, released=False):
    p, x, panels = files(store, extras, released=released)
    p["study"] = study_ids(p)
    # These auxiliary measurements never become clock terms. BMI is withheld
    # with all body measurements. The cognitive score has no panel ingredients.
    for k in AUX:
        p[str(k)] = np.nan
    for w, fields in COVERAGE.items():
        requested = set(fields).intersection(AUX)
        if requested:
            f = read_table(store, w, "qualified")
            for k in requested:
                p.loc[f.index, str(k)] = f[k]
    recorded = panel_ids(released=True)
    for sex, keys in enumerate(panels, 1):
        g = p.loc[p.sex.eq(sex)].copy()
        columns = list(keys) + sorted(
            {b for w in g.wave.unique() for k in recorded[sex - 1] for b in bases(w, k)}
            - set(keys),
            key=str,
        )
        values = pd.DataFrame(np.nan, index=g.index, columns=columns)
        for (w, s), ix in g.groupby(["wave", "source"]).groups.items():
            values.loc[ix] = local(w, s, columns, x, ix).to_numpy()
        for k in columns:
            if x.loc[g.index, k].count().sum() != values[k].count():
                raise ValueError(f"Unmapped procedure for {k}")
        for k in AUX:
            values[k] = g.pop(str(k))
        yield g, values, keys


def panel_members(keys):
    assignment = {}
    for name, group in PANELS.items():
        for k in group:
            if k in keys:
                assignment[k] = name
    if set(assignment) != set(keys):
        raise ValueError("Missing panel assignment")
    return assignment


# Standardized missing results use the same-visit ingredients. Preserve independently
# reported numbers (including rounding) in the observation layer.
COMPOSITES = (118, 129, 972, 2719, 6628, 7074, 7088)


def ingredients(keys):
    return list(dict.fromkeys(b for k in keys for b in bases("A", k)))


def scope(keys):
    return list(dict.fromkeys([*keys, *ingredients(keys)]))


def panels(keys):
    membership = panel_members(keys)
    out = {}
    for k, name in membership.items():
        out.setdefault(name, set()).update((k, *bases("A", k)))
    if "body" in out:
        out["body"].add(27)
    if "iron" in out:
        out["iron"].update(["uibc", "transferrin"])
    for g in out.values():
        if any(g.intersection(h) for h in out.values() if g is not h):
            raise ValueError("An ingredient crosses two panels")
    return out


def _ranks(p, v, columns):
    """A procedure has its own empirical ranks. Nothing in a test split defines them."""
    z = np.full((len(p), len(columns)), np.nan)
    laws, sizes = {}, {}
    parts = p.groupby(["wave", "source"]).indices
    tr = p.partition.eq("development").to_numpy()
    for j, k in enumerate(columns):
        a = v[k].to_numpy()
        groups = {}
        for (w, s), ix in parts.items():
            groups.setdefault(label(w, s, k)[1], []).append(ix)
        for method, parts0 in sorted(groups.items()):
            ix = np.concatenate(parts0)
            ix = ix[np.isfinite(a[ix])]
            train = a[ix[tr[ix]]]
            if len(train) < 2 or train.min() == train.max():
                continue
            law = Marginal.fit(train)
            z[ix, j] = law.normal(a[ix])
            laws[k, method] = law
            sizes[k, method] = len(train)
    return pd.DataFrame(z, index=p.index, columns=columns), laws, sizes


@dataclass
class Transfer:
    keys: list
    columns: list
    laws: dict
    reference: dict
    covariance: np.ndarray
    trends: np.ndarray
    pairs: np.ndarray
    labels: np.ndarray

    @classmethod
    def fit(cls, p, v, keys):
        """Estimate associations of within-protocol ranks, never pooled raw assays."""
        if (
            not p.index.equals(v.index)
            or p.index.has_duplicates
            or p.sex.nunique() != 1
            or not p.partition.eq("development").all()
        ):
            raise ValueError("Expected aligned development records of one sex")
        from .external import groups

        if not groups(p).eq("development").all():
            raise ValueError("A test participant or family entered training")
        cols = [*ingredients(keys), *AUX]
        z, laws, n = _ranks(p, v, cols)
        unit = np.ones(len(p))
        zz = z.to_numpy()
        residual = detrend(zz, p, unit, True)
        usable = np.nansum(residual**2, axis=0) > 1e-12
        columns = [k for k, ok in zip(cols, usable, strict=True) if ok]
        corr, eff, shared = pairwise(residual[:, usable], unit)
        trend, sd = age_parameters(zz[:, usable], p, unit)
        nc, labels = connected_components(np.isfinite(corr), directed=False)
        cov = np.full_like(corr, np.nan)
        for block in range(nc):
            ids = np.flatnonzero(labels == block)
            idx = np.ix_(ids, ids)
            cov[idx] = complete(corr[idx], eff[idx]) * np.outer(sd[ids], sd[ids])
        reference = {k: max((s for j, s in laws if j == k), key=lambda s: n[k, s]) for k in columns}
        # Choose donor procedures together for ingredients observed at the
        # same examination. A measured ingredient always keeps its own protocol.
        for pack in [
            (7, 8),
            (53, 7191),
            (81, 82, 84),
            (108, 1022),
            (123, 124),
            (127, 128),
            (1239, 1253),
            (28, 474),
            (21, 26),
        ]:
            if not set(pack) <= set(columns):
                continue
            counts = {}
            joint = v[list(pack)].notna().all(axis=1).to_numpy()
            for (w, s), ix in p.groupby(["wave", "source"]).indices.items():
                family = tuple(label(w, s, k) for k in pack)
                if all(t in laws for t in family):
                    counts[family] = counts.get(family, 0) + int(joint[ix].sum())
            if counts and max(counts.values()) > 0:
                reference.update(dict(max(counts, key=counts.get)))
        return cls(keys, columns, laws, reference, cov, trend, shared, labels)

    def method(self, w, s, k):
        own = label(w, s, k)[1]
        return own if (k, own) in self.laws else self.reference.get(k)

    def latent(self, known, wanted, z, age):
        """All participants in a batch have the same visible and missing columns."""
        idx = [self.columns.index(k) for k in known + wanted]
        matrix = self.covariance[np.ix_(idx, idx)]
        if not np.isfinite(matrix).all():
            raise ValueError("Cannot condition across disconnected measurements")
        lower = np.linalg.cholesky(matrix)
        level = np.clip(age, 20, 79) - 20
        lo = level.astype(int)
        means = self.trends[:, idx]
        mu = means[lo] + (level - lo)[:, None] * (means[np.minimum(lo + 1, 59)] - means[lo])
        n = len(known)
        centers = mu[:, n:]
        if n:
            beta = np.linalg.solve(lower[:n, :n].T, lower[n:, :n].T)
            centers = centers + (z - mu[:, :n]) @ beta
        return centers, lower[n:, n:]


ORDER = {(8, 7): True, (123, 124): True, (81, 82): False, (7191, 53): False, (127, 128): False}


def _screen(draws, targets):
    """Only reject a proposal when an imputed value breaks a joint constraint."""
    rejected = {}
    for (a, b), strict in ORDER.items():
        if a in draws and b in draws and targets.intersection([a, b]):
            rejected[a, b] = draws[a] >= draws[b] if strict else draws[a] > draws[b]
    # VLDL formula eligibility is checked AFTER drawing triglycerides.
    if 28 in draws and 474 in draws and targets.intersection([28, 474]):
        rejected[28, 474] = FORMULAS[6628](draws[28], draws[474]) <= 0
    return rejected


@lru_cache(maxsize=128)
def _normal_grid(d, n):
    return grid(d, n)[1]


def bounded_pair(pair, targets, laws, mean, lower, known, n):
    """Integrate a rare ordering directly. No clipping or invented support.

    Draw the bound first, the constrained coordinate from its truncated
    conditional normal, then the rest given both. Weight by the probability
    of satisfying the bound and resample complete rows together.
    """
    from scipy.special import log_ndtr, ndtri_exp, softmax

    a, b = pair
    limited, other, sign = (a, b, 1) if a in targets else (b, a, -1)
    order = [k for k in (other, limited) if k in targets]
    order.extend(k for k in targets if k not in pair)
    perm = [targets.index(k) for k in order]
    L = np.linalg.cholesky((lower @ lower.T)[np.ix_(perm, perm)])
    u, normal = grid(len(targets), 4096)
    z = normal.copy()
    j = order.index(limited)
    if j:
        limit = laws[perm[0]].readings(mean[perm[0]] + z[:, 0] * L[0, 0])
    else:
        limit = known[other]
    law = laws[perm[j]]
    side = "left" if ORDER[pair] == (sign == 1) else "right"
    edge = np.r_[-np.inf, law.edges, np.inf][law.values.searchsorted(limit, side)]
    loc = mean[perm[j]] + z[:, :j] @ L[j, :j]
    logmass = log_ndtr(sign * (edge - loc) / L[j, j])
    valid = np.isfinite(logmass)
    if not valid.any():
        return None
    z[valid, j] = sign * ndtri_exp(logmass[valid] + np.log(u[valid, j]))
    latent = (mean[perm] + z[valid] @ L.T)[:, np.argsort(perm)]
    result = {
        k: law.readings(latent[:, i]) for i, (k, law) in enumerate(zip(targets, laws, strict=True))
    }
    ok = np.ones(len(latent), bool)
    for conflict in _screen(known | result, set(targets)).values():
        ok &= ~conflict
    if not ok.any():
        return None
    cdf = softmax(logmass[valid][ok]).cumsum()
    take = np.searchsorted(cdf, (np.arange(n) + 0.5) / n)
    return np.column_stack([result[k][ok][take] for k in targets])


def _propose(fit, w, s, known, targets, z, age, original, nodes):
    mu, lower = fit.latent(known, targets, z, age)
    laws = [fit.laws[k, fit.method(w, s, k)] for k in targets]
    total = len(age)
    # Each accepted node carries the same probability for its participant.
    result = np.full((total, nodes, len(targets)), np.nan)
    waiting = np.arange(total)
    saved = np.zeros(total, dtype=int)
    start, size = 0, nodes
    for _ in range(6):
        normals = _normal_grid(len(targets), size)[start:] @ lower.T
        rows = {
            k: law.readings(mu[waiting, j, None] + normals[None, :, j])
            for j, (k, law) in enumerate(zip(targets, laws, strict=True))
        }
        given = {k: a[waiting, None] for k, a in original.items()}
        errors = _screen(given | rows, set(targets))
        ok = np.ones((len(waiting), len(normals)), bool)
        for conflict in errors.values():
            ok &= ~conflict
        if start == 0:
            for j, k in enumerate(targets):
                result[:, :, j] = rows[k]
            if ok.all():
                break
        for i, row in enumerate(waiting):
            take = np.flatnonzero(ok[i])[: nodes - saved[row]]
            off = saved[row]
            for j, k in enumerate(targets):
                result[row, off : off + len(take), j] = rows[k][i, take]
            saved[row] += len(take)
        proposed = waiting
        waiting = waiting[saved[waiting] < nodes]
        if not len(waiting):
            break
        start, size = size, size * 2
    else:
        # Keep fewer distinct nodes for sparse support. Never split a joint row.
        for row in waiting:
            known_row = {k: a[row] for k, a in original.items()}
            order_id = np.searchsorted(proposed, row)
            tight = max(errors, key=lambda pair, i=order_id: errors[pair][i].sum())
            if tight in ORDER:
                exact = bounded_pair(tight, targets, laws, mu[row], lower, known_row, nodes)
                if exact is not None:
                    result[row] = exact
                    continue
            if saved[row]:
                result[row] = result[row, np.arange(nodes) * saved[row] // nodes]
                continue
            # If no joint node is feasible, omit only the failed group(s).
            test = {k: result[row, :, j] for j, k in enumerate(targets)}
            bad = _screen({k: a[row] for k, a in original.items()} | test, set(targets))
            for group, flags in bad.items():
                if flags.all():
                    for k in set(group).intersection(targets):
                        result[row, :, targets.index(k)] = np.nan
            # Failure of a very sparse constraint must not turn an unrelated,
            # feasible measurement into a gap. Retain intact valid profiles.
            usable = np.ones(nodes, bool)
            for flags in bad.values():
                if not flags.all():
                    usable &= ~flags
            candidates = np.flatnonzero(usable)
            if len(candidates):
                result[row] = result[row, candidates[np.arange(nodes) * len(candidates) // nodes]]
            else:
                for group, flags in bad.items():
                    if flags.any():
                        for k in set(group).intersection(targets):
                            result[row, :, targets.index(k)] = np.nan
    return {k: result[:, :, j] for j, k in enumerate(targets)}


def derive(w, values, keys):
    out = dict(values)
    if 972 in keys and 1022 not in keys and 108 in values and 1022 in values:
        # The latent differential is unnecessary for an empty count. Recorded
        # results, including those rounded by a laboratory, are restored below.
        out[1022] = np.where(values[108] == 0, np.nan, values[1022])
    for k in keys:
        if k not in COMPOSITES:
            continue
        result = calculate("A" if w not in ("II-1976",) else w, k, values)
        if k == 2719:
            result = np.where(values[97] < 400, result, np.nan)
        out[k] = result
    return out


def differential(count, total, fallback):
    """A measured count constrains the differential only for a positive total."""
    observed = np.isfinite(count)
    pct = np.divide(
        100 * count, total, out=np.full_like(total, np.nan, dtype=float), where=total > 0
    )
    return np.where(observed, pct, fallback)


def batches(model, p, v, keys, *, hidden=None, nodes=NODES, pairing=None):
    """Yield joint profiles. In an audit, the hidden fields never reach a transform."""
    if not p.index.equals(v.index) or p.index.has_duplicates:
        raise ValueError("Unaligned profiles")
    fields = scope(keys)
    masks = set() if hidden is None else set(hidden)
    bases0 = ingredients(keys)
    ids = [k for k in model.columns if k not in masks]
    visible = v.loc[:, ids]
    # Observed predictors in an entirely new study need a scale. Use only the
    # visible procedure's development observations. Never rank a hidden field.
    sources = p.groupby(["wave", "source"]).indices
    if hidden is not None:
        zz = _ranks(p, visible, ids)[0].to_numpy()
    else:
        zz = np.full((len(p), len(ids)), np.nan)
        raw_matrix = visible.to_numpy()
        for (w, s), pos in sources.items():
            for j, k in enumerate(ids):
                law = model.laws.get(label(w, s, k))
                if law is not None:
                    zz[pos, j] = law.normal(raw_matrix[pos, j])
    available = v.reindex(columns=[k for k in bases0 if k not in masks])
    a = available.to_numpy()
    ages = p.exam_age.to_numpy()
    observed = v.drop(columns=list(masks), errors="ignore").reindex(columns=fields).to_numpy()
    # The selected method must reproduce the real missing pattern even during
    # masking. Keep the restricted masks only for the historical experiments.
    full = hidden is None or pairing is not None
    requested = [b for b in bases0 if full or b in masks]
    # Do not request a differential for someone with zero known white cells.
    # When the total is masked its value cannot select a missingness pattern.
    empty = np.zeros(len(p), bool)
    if 972 in keys and 1022 not in keys and 108 in available:
        empty = available[108].eq(0).to_numpy()
    # A fixed test group can have no matching target in any donor. Leave it blank.
    for (w, s), pos in sources.items():
        patterns = np.isfinite(np.column_stack((zz[pos], a[pos])))
        if empty[pos].any():
            patterns = np.column_stack((patterns, empty[pos]))
        _, inv = np.unique(np.packbits(patterns, axis=1), axis=0, return_inverse=True)
        for number in np.unique(inv):
            group = pos[inv.ravel() == number]
            known = [k for j, k in enumerate(ids) if np.isfinite(zz[group[0], j])]
            base = [k for j, k in enumerate(available) if np.isfinite(a[group[0], j])]
            missing = [k for k in requested if k not in base and k in model.columns]
            if empty[group[0]] and 1022 in missing:
                missing.remove(1022)
            for start in range(0, len(group), 96):
                rows = group[start : start + 96]
                raw = {k: a[rows, available.columns.get_loc(k)] for k in base}
                data = {
                    k: np.broadcast_to(val[:, None], (len(rows), nodes)) for k, val in raw.items()
                }
                link = set()
                for block in np.unique(model.labels):
                    subset = [k for k in missing if model.labels[model.columns.index(k)] == block]
                    if not subset:
                        continue
                    predictors = [k for k in known if model.labels[model.columns.index(k)] == block]
                    z = zz[np.ix_(rows, [ids.index(k) for k in predictors])]
                    data.update(
                        _propose(model, w, s, predictors, subset, z, ages[rows], raw, nodes)
                    )
                    if predictors:
                        link.update(subset)
                for k in requested:
                    if k not in data:
                        data[k] = np.full((len(rows), nodes), np.nan)
                active = [k for k in keys if full or k in masks]
                fixed_pct = w == "Wuhan" and full and 972 in keys and 972 not in masks
                if fixed_pct:
                    # A directly measured lymphocyte count and total imply the percentage.
                    count = observed[rows, fields.index(972)]
                    data[1022] = differential(count[:, None], data[108], data[1022])
                if pairing is not None:
                    targets = set(requested).difference(base)
                    if empty[group[0]]:
                        targets.discard(1022)
                    if fixed_pct and np.isfinite(count).any():
                        if not np.isfinite(count).all() or 108 not in base:
                            raise ValueError("Ambiguous calculated lymphocyte percentage")
                        targets.discard(1022)
                    data = pairing.apply(rows, data, targets)
                profiles = derive(w, data, active)
                for k in list(profiles):
                    if k not in fields:
                        continue
                    orig = observed[rows, fields.index(k)]
                    if np.isfinite(orig).any():
                        profiles[k] = np.where(
                            np.isfinite(orig[:, None]), orig[:, None], profiles[k]
                        )
                informed = {k for k in fields if link.intersection(bases("A", k))}
                if fixed_pct:
                    informed.add(1022)
                yield rows, profiles, informed
