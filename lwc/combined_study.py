"""Fit and assess the locked fixed-curve score using private development data."""

import json
from dataclasses import asdict
from functools import lru_cache

import numpy as np
import pandas as pd

from research.resolution import INGREDIENTS, RULES

from .cohorts import PRE, _stata
from .combined import HERE, SIDES, eligible, export, grid
from .files import DATA
from .measure import load
from .rank import weights
from .reconstruct import detrend, predict
from .reference import extra_ages, survival_checks
from .reference_ci import sampling_intervals
from .reference_draws import (
    DRAWS,
    HEIGHT,
    SEED,
    SurveySampler,
    age_parameters,
    implied_ingredients,
    ingredient_bounds,
    tail_limits,
    truncate_coordinate,
)
from .reference_map import Reference, trend
from .shapes import GRID, QUAD, Training
from .source import WAVES
from .splits import joint_source, mortality_records, partition


def clean(frame, x, ids):
    out = x[ids].copy()
    w = frame.wave.to_numpy()
    for key in ids:
        bad = np.zeros(len(x), bool)
        for ing in INGREDIENTS.get(key, [key]):
            if ing not in RULES:
                continue
            v = (100 * x[1239] / x[118] if ing == "urine creatinine" else x[ing]).to_numpy()
            for wave, code, _ in RULES[ing]:
                bad |= (w == wave) & np.isclose(v, code, atol=1e-8, rtol=0)
        if key == 1125 and (w == PRE).any():
            lab = _stata(PRE, "DS9_Biomarkers")
            lab.index = PRE + "-" + lab.index.astype(int).astype(str)
            labraw = lab.pcrhsjd.reindex(out.index).to_numpy()
            for code in [2.98, 3.08, 3.2]:
                bad |= (w == PRE) & np.isclose(labraw, code, atol=1e-8, rtol=0)
        out.loc[bad, key] = np.nan
    return out


def fixed(shape, X, sex):
    arr = X.to_numpy(float)
    observed = np.isfinite(arr)
    z = np.column_stack(
        [np.clip(fe.raw(arr[:, j]), *fe.robust) for j, fe in enumerate(shape.features)]
    )
    mu, sd = predict(z, shape.geometry.raw)
    q = np.empty_like(arr)
    for j, fe in enumerate(shape.features):
        x, loss = grid(fe.key, sex)
        a = observed[:, j]
        assert (np.diff(x) > 0).all() and loss.min() >= -1e-8
        q[a, j] = np.interp(arr[a, j], x, loss)
        Z = mu[~a, j, None] + sd[~a, j, None] * GRID
        raw = fe.scale * Z + fe.center
        if fe.log:
            raw = np.exp(raw)
        # Imputed draws stay inside development support. Use actual values for observations.
        q[~a, j] = np.interp(np.clip(raw, *fe.limits), x, loss) @ QUAD

    return q


def save(path, obj):
    path.write_text(
        json.dumps(
            obj,
            ensure_ascii=False,
            allow_nan=False,
            default=lambda x: x.tolist(),
            separators=(",", ":"),
        )
        + "\n",
        encoding="utf8",
        newline="\n",
    )


def correlations(frame, q):
    w = weights(frame)
    avg = (w @ q) / w.sum()
    z = (q - avg) / np.sqrt((w @ ((q - avg) ** 2)) / w.sum())
    a = detrend(z, frame, w, True)
    a = a / np.sqrt(w @ (a * a) / w.sum())
    r = (a.T * w) @ a / w.sum()
    r = (r + r.T) * 0.5
    np.fill_diagonal(r, 1)
    return r


@lru_cache(maxsize=1)
def source():
    u, v, w = load()
    a = mortality_records(u)
    return joint_source(u[a], v[a], w[a])[:2]


def sample(sex):
    side = SIDES[sex - 1]
    ids = [t["metric"] for t in eligible(side)]
    u, v = source()
    people = u[u.sex == sex]
    z = clean(people, v.loc[people.index], ids)
    x = z[z.notna().any(axis=1)]
    f = people.loc[x.index]
    return f, x, partition(f).to_numpy()


def fit(sex):
    f, x, part = sample(sex)
    tr = part == "development"
    shape = Training.fit(f[tr], x[tr], list(x))
    q = fixed(shape, x, sex)
    side = SIDES[sex - 1]
    terms = eligible(side)
    coef = np.array([v["final_coefficient"] for v in terms])
    mat = correlations(f[tr], q[tr] * [v["multiplier"] for v in terms])
    discount = 1 / (mat * mat).sum(1)
    np.testing.assert_allclose(discount, [v["discount"] for v in terms], rtol=1e-10)
    model = export(side, shape, mat)
    model["training"] = int(tr.sum())
    model["measured"] = x[tr].count().tolist()
    return f, x, part, shape, q, coef, model


class FixedSampler(SurveySampler):
    """Use the established age-informed survey sampler with the fixed curve grids."""

    def __init__(self, sex, train, values, shape, coef):
        if not partition(train).eq("development").all():
            raise ValueError("Development only")
        self.sex = sex
        self.keys = self.ids = shape.keys
        self.features = dict(zip(shape.keys, shape.features, strict=True))
        self.geometry = shape.geometry
        self.curves = {}
        for k, b in zip(shape.keys, coef, strict=True):
            x, y = grid(k, sex)
            self.curves[k] = x, y * b
        self.ranges = implied_ingredients(values)
        self.ingredient_limits = {}
        _, z = self.standardize(values)
        self.means, self.sd = age_parameters(z, train, weights(train))

    def effect(self, k, z):
        f = self.features[k]
        u = z * f.scale + f.center
        return np.interp(np.exp(u) if f.log else u, *self.curves[k])

    def _fill(self, rng, x, ix, lost, mean, sd, factor, base, out):
        # Restrict a single proposal coordinate before rejecting the joint draw.
        # Outside the possible range for an index keep the recorded ingredient.
        subset = {k: v[ix] for k, v in x.items()}
        limits, forced = ingredient_bounds(subset, self.features, lost)

        def restrict(key, index, lo, hi):
            raw = self.features[key].limits
            bounds = np.column_stack((np.fmax(lo, raw[0]), np.fmin(hi, raw[1])))
            invalid = bounds[:, 0] >= bounds[:, 1]
            bounds[invalid] = raw
            limits[key] = bounds
            if invalid.any():
                forced[index] = invalid

        if 129 in lost:
            lo, hi = self.features[129].limits
            if 127 in lost and 128 not in lost:
                restrict(127, 129, lo * subset[128] / 100, hi * subset[128] / 100)
            if 128 in lost and 127 not in lost:
                restrict(128, 129, 100 * subset[127] / hi, 100 * subset[127] / lo)
        if 7088 in lost and 21 in lost:
            lo, hi = self.features[7088].limits
            ratio = (subset[HEIGHT] / 100) ** 1.5
            restrict(21, 7088, (lo + 18) * ratio, (hi + 18) * ratio)
        if 7074 in lost and 53 not in lost:
            limits[7074] = np.column_stack((subset[53], 2 * subset[53]))
            forced[7074] = np.ones(len(ix), bool)
        pick, bounds = tail_limits(self.features, lost, mean, sd, limits)
        # The VLDL estimate has only one ingredient, fasting triglycerides.
        # It is a latent reading here, never overwritten by another draw.
        if 2719 in lost:
            j = lost.index(2719)
            f = self.features[2719]
            a, b = f.raw(f.limits)
            limit = np.maximum(a - mean[:, j], mean[:, j] - b) / sd[j]
            current = np.zeros(len(pick))
            for k in np.unique(pick[pick >= 0]):
                ixk = pick == k
                current[ixk] = (
                    np.maximum(bounds[ixk, 0] - mean[ixk, k], mean[ixk, k] - bounds[ixk, 1]) / sd[k]
                )
            pick[limit > current] = j
            bounds[limit > current] = [a, b]
        if 7074 in limits:
            j = lost.index(7074)
            pick[:] = j
            bounds[:] = self.features[7074].raw(limits[7074])
        transport = {int(j): (factor.T @ factor)[j] for j in np.unique(pick) if j >= 0}
        # Both grip quantities are linear. Condition on the difference between
        # the two hands being nonnegative, an exact half-space truncation.
        # Conditioning on either grip alone can miss this very narrow wedge.
        bilateral = 7074 in lost and 53 in lost
        if bilateral:
            d = np.zeros(len(lost))
            offset = 0.0
            for k, c in ((53, 2.0), (7074, -1.0)):
                feature = self.features[k]
                assert not feature.log
                d[lost.index(k)] = c * feature.scale
                offset += c * feature.center
            cov = factor.T @ (factor @ d)
            sigma = np.sqrt(d @ cov)
            gap = mean @ d + offset
            truncate = gap < 0
            pick[truncate] = -1
        for key, which in forced.items():
            self.forced[key] = self.forced.get(key, 0) + int(which.sum())
        n = out.shape[1]
        batch = max(1, 48000 // n)
        for start in range(0, len(ix), batch):
            rows = np.arange(start, min(len(ix), start + batch))
            need = np.full(len(rows), n)
            for attempt in range(2048):
                take = (
                    n
                    if not attempt
                    else max(20, min(n * 8, int(need.max() * 2 ** min(attempt, 13))))
                )
                h = ix[rows]
                z = rng.standard_normal((len(h), take, len(lost))) @ factor + mean[rows, None, :]
                if bilateral and truncate[rows].any():
                    from scipy.special import log_ndtr, ndtri_exp

                    use = truncate[rows]
                    p = log_ndtr(gap[rows[use], None] / sigma)
                    target = gap[rows[use], None] - sigma * ndtri_exp(
                        p + np.log1p(-rng.random((use.sum(), take)))
                    )
                    z[use] += (target - z[use] @ d - offset)[:, :, None] * (cov / sigma**2)
                for j, cov in transport.items():
                    truncate_coordinate(
                        z, rng, bounds[rows], mean[rows, j], sd[j], (j, cov), pick[rows] == j
                    )
                observed = {k: v[h, None] for k, v in x.items() if k not in lost}
                flags = {k: v[rows, None] for k, v in forced.items()}
                scores, valid = self.score_draws(z, lost, observed, base[h], flags)
                for i, row in enumerate(h):
                    a = scores[i, valid[i]][: need[i]]
                    out[row, n - need[i] : n - need[i] + len(a)] = a
                    need[i] -= len(a)
                rows, need = rows[need > 0], need[need > 0]
                if not len(rows):
                    break
            else:
                raise ArithmeticError(
                    f"Failed to complete {len(rows)} profiles, missing {lost}, still needed {need.sum()}"
                )

    def score_draws(self, z, lost, measured, base, forced=None):
        def val(k):
            if k in measured:
                return measured[k]
            f = self.features[k]
            r = z[:, :, lost.index(k)] * f.scale + f.center
            return np.exp(r) if f.log else r

        valid = True
        for k in (129, 7088):
            if k not in lost:
                continue
            if k == 129:
                v = 100 * val(127) / np.maximum(val(128), 1e-8)
            else:
                h = measured[HEIGHT]
                v = np.where(np.isfinite(h), val(21) / (h / 100) ** 1.5 - 18, val(k))
            z[:, :, lost.index(k)] = self.features[k].raw(v)
        if 7074 in lost:
            g = val(53)
            valid = (val(7074) >= g) & (val(7074) <= 2 * g)
        scores, accept = super().score_draws(z, lost, measured, base, forced)
        return scores, accept & valid


@lru_cache(maxsize=1)
def boundaries():
    ids = sorted({19, 29} | {t["metric"] for side in SIDES for t in eligible(side)})
    return extra_ages(ids)


def reference(sex, train, values, shape, coef):
    people, x = source()
    extra, v, height = boundaries()
    keep = people.wave.isin(WAVES) & people.sex.eq(sex)
    frame = pd.concat([people[keep], extra[extra.sex.eq(sex)]], verify_integrity=True)
    cols = list(set(shape.keys) | {19, 29})
    raw = pd.concat(
        [
            x.loc[people[keep].index, cols],
            v.reindex(columns=cols).loc[frame.index.intersection(extra.index)],
        ]
    )
    obs = clean(frame, raw.loc[frame.index], shape.keys)
    f = frame[obs.notna().any(axis=1)].copy()
    obs = obs.loc[f.index]
    f["score"] = fixed(shape, obs, sex) @ coef
    f["complete"] = obs.notna().all(axis=1)
    f["supported"] = True
    f["observed"] = obs.notna().mean(axis=1)
    f["age"] = f.age.astype(int)
    f["w"] = f.weight / f.wave.map(f[f.age.between(20, 79)].groupby("wave").weight.mean())
    f = f.sort_values(["age", "score"], kind="stable")
    measured = f[f.age < 80]
    x = obs.loc[measured.index].copy()
    x[HEIGHT] = height.reindex(x.index)
    x[19] = raw.loc[x.index, 19]
    sampler = FixedSampler(sex, train, values, shape, coef)
    cache = DATA / "intermediate" / f"joint-reference-{sex}.npy"
    print("Reference", sex, len(measured), flush=True)
    draws = sampler.draw(x, measured.exam_age, n=DRAWS, seed=SEED + sex)
    np.save(cache, draws)
    return finish(sex, f, frame, draws)


def finish(sex, f, frame, draws):
    measured = f[f.age < 80]
    ref = Reference.fit(measured, draws)
    scale = ref.export()
    points = Reference.fit(measured)
    baseline = points.export()
    f = f.copy()
    f["years"] = f.score.map(scale)
    err = np.abs(ref.evaluate(f.score.to_numpy()) - f.years.to_numpy())
    print("Max error", err.max(), "slope", ref.slope, flush=True)
    assert err.max() < 0.05
    probes = np.percentile(measured.score, [10, 50, 90])
    ci, slope_ci, delta = sampling_intervals(
        measured, draws, [447891, 104913][sex - 1], probes, baseline, scale
    )
    median = ref.medians()
    annual = [
        dict(
            age=int(a),
            n=len(g),
            median=m,
            lo=low,
            hi=h,
            typical=scale(float(points.rooms[a].median())),
        )
        for (a, g), m, (low, h) in zip(measured.groupby("age"), median, ci, strict=True)
    ]
    worked = []
    for v in probes:
        fr = [float(g.below(v)) for g in ref.rooms.values()]
        worked.append(
            dict(score=v, fractions=fr, tail=float(ref.project(v)), years=scale(float(v)))
        )
    rep = dict(
        n=len(measured),
        annual=annual,
        interval=slope_ci,
        point_delta=delta,
        worked=worked,
        max_error=err.max(),
        missing=np.average(1 - measured.observed, weights=measured.w),
        checks=survival_checks(f, frame),
        sensitivity={
            str(a): ref.evaluate(probes, slope=trend(median, a)).tolist() for a in (50, 65)
        },
    )
    return asdict(scale), rep


def run(sex):
    f, x, part, shape, _q, coef, model = fit(sex)
    side = SIDES[sex - 1]
    dev = part == "development"
    print("Reconstructed", side, len(f), flush=True)
    path = HERE / f"{side}.json"
    model["scale"], model["reference"] = reference(sex, f[dev], x[dev], shape, coef)
    save(path, model)
    print("Saved", side, flush=True)


if __name__ == "__main__":
    import sys

    for s in sys.argv[1:] or ["1", "2"]:
        run(int(s))
