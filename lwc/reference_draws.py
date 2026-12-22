"""Joint predictive sampling for the population reference, never personal scoring.

The frozen age-free survival fit still assigns a single score to a research
record. Here each respondent represents a distribution of possible complete
scores. Examination age is known for these respondents only.
"""

import numpy as np
from scipy.interpolate import PPoly
from scipy.special import ndtr, ndtri

from .rank import weights
from .reconstruct import age_basis, fit_trends, predict
from .score import formula
from .shapes import GRID, QUAD
from .splits import partition

DRAWS = 1024
SEED = 116720
MASS, WAIST, THIGH, GRIP = 19, 20, 29, 53
FEV1, FVC, FEV1_FVC = 81, 82, 83
RELATIVE_GRIP, WAIST_THIGH, WWI = 6641, 7048, 7052


def age_parameters(z, train, w):
    """Wave-adjusted age means and residual SD on the capped training scale."""
    if not train.age.between(20, 79).all() or train.sex.nunique() != 1:
        raise ValueError("Expected one development stratum aged 20–79")
    residual, coef = fit_trends(z, train, w, age=True)
    basis = age_basis(train.age)
    grid = age_basis(np.arange(20, 80))
    means, spread = [], []
    for v, e, beta in zip(z.T, residual.T, coef[-grid.shape[1] :].T, strict=True):
        ok = np.isfinite(v)
        # Marginalize the wave intercepts using this measurement's training mix.
        level = np.average(v[ok] - basis[ok] @ beta, weights=w[ok])
        # Do not extrapolate an age trend beyond the observed development
        # ages for this test. Some contributing cohorts start in midlife.
        a = train.age.to_numpy(int)[ok]
        bounded = np.clip(np.arange(20, 80), a.min(), a.max()) - 20
        means.append((level + grid @ beta)[bounded])
        spread.append(np.sqrt(np.average(e[ok] ** 2, weights=w[ok])))
    if not np.all(np.isfinite(spread)) or min(spread) <= 0:
        raise ValueError("A reference predictor has no residual variation")
    return np.column_stack(means), np.array(spread)


def conditional(r, observed, target):
    """Regression and right Cholesky factor for a *joint* conditional draw."""
    cross = r[np.ix_(observed, target)]
    b = np.linalg.solve(r[np.ix_(observed, observed)] + 0.05 * np.eye(observed.sum()), cross)
    covariance = r[np.ix_(target, target)] - cross.T @ b
    return b, np.linalg.cholesky(covariance).T, np.sqrt(np.diag(covariance))


def enforce_ratios(drawn, measured):
    """Recompute shared terms without overwriting a single observed value."""

    def value(k):
        return drawn[k] if k in drawn else measured[k]

    if WWI in drawn or RELATIVE_GRIP in drawn:
        mass = measured[MASS]
        if RELATIVE_GRIP not in drawn and RELATIVE_GRIP in measured:
            mass = np.where(np.isfinite(mass), mass, value(GRIP) / value(RELATIVE_GRIP))
        waist = value(WAIST)
        if WWI in drawn:
            drawn[WWI] = np.where(np.isfinite(mass), waist / np.sqrt(mass), drawn[WWI])
        if RELATIVE_GRIP in drawn:
            # With no weight, waist and WWI imply one shared mass.
            mass = np.where(np.isfinite(mass), mass, (waist / value(WWI)) ** 2)
            drawn[RELATIVE_GRIP] = value(GRIP) / np.maximum(mass, 1e-10)
    if WAIST_THIGH in drawn:
        thigh = measured[THIGH]
        drawn[WAIST_THIGH] = np.where(np.isfinite(thigh), value(WAIST) / thigh, drawn[WAIST_THIGH])
    if FEV1_FVC in drawn:
        # A sampled ratio cannot contradict either observed or drawn volumes.
        # Invalid proposals are rejected with the whole joint draw.
        with np.errstate(divide="ignore", invalid="ignore"):
            drawn[FEV1_FVC] = value(FEV1) / value(FVC)


def truncate_waist(z, rng, mass, waist, limits, center, sd, factor):
    """For extreme known mass, sample admissible waist before conditioning the rest.

    Rejection alone can take millions of proposals. A transport along the
    covariance column preserves the conditional law of every other coordinate.
    """
    rare = (mass > 130) | (mass < 55)
    if not rare.any():
        return
    bounds = waist.raw(np.clip(np.sqrt(mass[rare, None]) * limits, *waist.limits))
    if np.any(bounds[:, 1] <= bounds[:, 0]):
        raise ArithmeticError("No admissible waist for a measured body mass")
    mu = center[rare, None]
    # Reflect upper tails before inversion to avoid subtraction from one.
    sign = np.where(bounds.mean(axis=1, keepdims=True) > mu, -1.0, 1.0)
    cdf = np.sort(ndtr((bounds - mu) * sign / sd), axis=1)
    u = rng.random((rare.sum(), z.shape[1])) * (cdf[:, 1:] - cdf[:, :1]) + cdf[:, :1]
    new = mu + sign * sd * ndtri(u)
    # The caller supplies the column index and corresponding covariance column.
    j, covariance = factor
    z[rare] += (new - z[rare, :, j])[:, :, None] * (covariance / sd**2)


class SurveySampler:
    """Fit physiological trends only on observations in the frozen development set."""

    def __init__(self, model, values, *, terms=None):
        train = model.train
        self.sex = model.sex
        if not train.sex.eq(self.sex).all() or not partition(train).eq("development").all():
            raise ValueError("Reference trends require the original sex-specific development rows")
        self.keys = model.shape.keys
        self.features = dict(zip(self.keys, model.shape.features, strict=True))
        self.geometry = model.shape.geometry
        if terms is None:
            terms = formula({1: "men", 2: "women"}[self.sex])["terms"]
        self.terms = {t["metric"]: t for t in terms}
        self.ids = list(self.terms)
        if self.ids != model.panels["small"]["ids"]:
            raise ValueError("Reference terms differ from the frozen equation")
        self.curves = {
            k: PPoly(np.asarray(t["pieces"]).T, t["knots"]) for k, t in self.terms.items()
        }
        _, z = self.standardize(values.loc[train.index])
        self.means, self.sd = age_parameters(z, train[["sex", "wave", "age"]], weights(train))

    def standardize(self, x):
        raw = np.column_stack([f.raw(x[k].to_numpy()) for k, f in self.features.items()])
        z = np.column_stack(
            [np.clip(v, *f.robust) for f, v in zip(self.features.values(), raw.T, strict=True)]
        )
        return raw, z

    def effect(self, k, z):
        """Vectorized evaluation of the same fixed, tapered score function."""
        t = self.terms[k]
        v = np.clip(z, t["knots"][0], t["knots"][-1])
        d = t["taper"] * np.tanh((z - v) / t["taper"])
        return (
            self.curves[k](v)
            + np.maximum(0, -d) * t["outward"][0]
            + np.maximum(0, d) * t["outward"][1]
        )

    def point_scores(self, x, ids):
        """A single age-free estimate per participant for paired comparisons."""
        raw, z = self.standardize(x)
        mu, sigma = predict(z, self.geometry.raw)
        out = np.zeros(len(x))
        for k in ids:
            j = self.keys.index(k)
            known = np.isfinite(raw[:, j])
            out[known] += self.effect(k, raw[known, j])
            grid = mu[~known, j, None] + sigma[~known, j, None] * GRID
            out[~known] += self.effect(k, self.features[k].reported(grid)) @ QUAD
        return out

    def score_draws(self, z, lost, measured, base):
        """Return complete scores and eligibility of the entire proposed vector."""
        drawn = {}
        for j, k in enumerate(lost):
            f = self.features[k]
            v = z[:, :, j] * f.scale + f.center
            drawn[k] = np.exp(v) if f.log else v
            if k == 570:
                drawn[k] = np.maximum(6, np.floor(drawn[k] + 0.5))
        enforce_ratios(drawn, measured)
        valid = np.ones(z.shape[:2], dtype=bool)
        if FEV1 in drawn and FVC in measured:
            fvc = measured[FVC]
            valid &= ~np.isfinite(fvc) | (drawn[FEV1] <= fvc)
        if FVC in drawn and FEV1 in measured:
            first = measured[FEV1]
            valid &= ~np.isfinite(first) | (first <= drawn[FVC])
        if FEV1 in drawn and FVC in drawn:
            valid &= drawn[FEV1] <= drawn[FVC]
        score = np.broadcast_to(base[:, None], valid.shape).copy()
        for k, v in drawn.items():
            f = self.features[k]
            lo, hi = f.limits
            valid &= (v >= lo) & (v <= hi)
            score += self.effect(k, f.raw(v))
        return score, valid

    def _fill(self, rng, x, ix, lost, mean, sd, factor, base, out):
        """Bound peak memory and replenish rejected draws for the same person."""
        n = out.shape[1]
        batch = max(1, 48_000 // n)
        for start in range(0, len(ix), batch):
            rows = np.arange(start, min(len(ix), start + batch))
            need = np.full(len(rows), n)
            for attempt in range(1, 91):
                take = (
                    n
                    if attempt == 1
                    else max(12, min(max(512, n * 4), int(need.max() * min(2**attempt, 32))))
                )
                h = ix[rows]
                z = rng.standard_normal((len(rows), take, len(lost))) @ factor + mean[rows, None, :]
                if WAIST in lost and WWI in lost:
                    j = lost.index(WAIST)
                    truncate_waist(
                        z,
                        rng,
                        x[MASS][h],
                        self.features[WAIST],
                        self.features[WWI].limits,
                        mean[rows, j],
                        sd[j],
                        (j, (factor.T @ factor)[j]),
                    )
                observed = {k: v[h, None] for k, v in x.items() if k not in lost}
                scores, valid = self.score_draws(z, lost, observed, base[h])
                good = valid.all(axis=1) & (need == n) & (take == n)
                if good.any():
                    out[h[good]] = scores[good]
                for i in np.flatnonzero(~good):
                    accepted = scores[i, valid[i]][: need[i]]
                    offset = n - need[i]
                    out[h[i], offset : offset + len(accepted)] = accepted
                need = np.maximum(0, need - valid.sum(axis=1))
                rows, need = rows[need > 0], need[need > 0]
                if not len(rows):
                    break
            else:
                raise ArithmeticError("Unable to complete all joint profiles within support")

    def draw(self, values, ages, *, n, seed, ids=None, basic=False):
        """Return one row per respondent. The unadjusted option is an audit control."""
        if not values.index.equals(ages.index) or not ages.between(18, 79).all():
            raise ValueError("Expected aligned reference observations aged 18–79")
        if n < 1 or not ages.eq(ages.astype(int)).all():
            raise ValueError("Positive draw count and completed years required")
        ids = self.ids if ids is None else ids
        raw, z = self.standardize(values)
        # The mortality model's training range starts at age 20.
        adj = self.means[np.maximum(ages.to_numpy(int), 20) - 20]
        known = np.isfinite(z)
        masks, inverse = np.unique(known, axis=0, return_inverse=True)
        groups = np.split(np.argsort(inverse, kind="stable"), np.cumsum(np.bincount(inverse))[:-1])
        columns = set(ids) | {MASS, THIGH} | ({FVC} & set(self.keys))
        x = {k: values[k].to_numpy() for k in columns}
        base = np.zeros(len(values))
        for k in ids:
            j = self.keys.index(k)
            good = known[:, j]
            base[good] += self.effect(k, raw[good, j])
        out = np.full((len(values), n), np.nan)
        rng = np.random.default_rng(seed)
        for obs, ix in zip(masks, groups, strict=True):
            lost = [k for k in ids if not obs[self.keys.index(k)]]
            if not lost:
                out[ix] = base[ix, None]
                continue
            target = [self.keys.index(k) for k in lost]
            geometry = self.geometry.raw if basic else self.geometry.adjusted
            b, factor, sd = conditional(geometry, obs, target)
            features = z[np.ix_(ix, obs)]
            if basic:
                mean = features @ b
            else:
                residual = (features - adj[np.ix_(ix, obs)]) / self.sd[obs]
                mean = adj[np.ix_(ix, target)] + (residual @ b) * self.sd[target]
                factor = factor * self.sd[target]
                sd = sd * self.sd[target]
            self._fill(rng, x, ix, lost, mean, sd, factor, base, out)
        if not np.isfinite(out).all():
            raise ArithmeticError("A reference draw was not a finite score")
        return out
