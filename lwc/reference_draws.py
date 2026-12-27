"""Joint predictive sampling for the population reference, never personal scoring.

The frozen age-free survival fit still assigns a single score to a research
record. Here each respondent represents a distribution of possible complete
scores. Examination age is known for these respondents only.
"""

import numpy as np
from scipy.interpolate import PPoly
from scipy.special import log_ndtr, ndtri_exp

from .inputs import DIRECT, lorentz
from .rank import weights
from .reconstruct import age_basis, fit_trends, predict
from .score import formula
from .shapes import GRID, QUAD
from .splits import partition

DRAWS = 1024
SEED = 116720
# HEIGHT is an ingredient of ratios, never an additional predictor.
HEIGHT = -1
BMI, WAIST_HEIGHT, BODY_SHAPE, CONICITY, GNRI, GNRI22 = 27, 31, 6638, 6639, 7482, 7569
MASS, WAIST, THIGH, GRIP = 19, 20, 29, 53
FEV1, FVC, FEV1_FVC = 81, 82, 83
RELATIVE_GRIP, WAIST_THIGH, WWI = 6641, 7048, 7052
SBP, DBP, PULSE_PRESSURE = 7, 8, 7414
HB, HCT, RBC, MCV, MCH = 100, 101, 102, 103, 104
WBC, LYMPHOCYTES = 108, 972
CALCIUM, ALBUMIN, TOTAL_PROTEIN, ADJUSTED = 115, 123, 124, 7235
UACR, URINE_ALBUMIN = 118, 1239
ARM, SKINFOLD, MUSCLE_ARM = 28, 474, 6628
QT, QTC = 691, 545


def age_parameters(z, train, w):
    """Wave-adjusted age means and residual SD on the capped training scale."""
    if not train.age.between(20, 79).all() or train.sex.nunique() != 1:
        raise ValueError("Expected one development stratum aged 20–79")
    residual, coef = fit_trends(z, train, w, age=True)
    basis = age_basis(train.get("exam_age", train.age))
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
        return drawn.get(k, measured.get(k, np.nan))

    def replace(k, reading):
        drawn[k] = np.where(np.isfinite(reading), reading, drawn[k])

    with np.errstate(divide="ignore", invalid="ignore"):
        if MUSCLE_ARM in drawn:
            replace(MUSCLE_ARM, value(ARM) - np.pi * value(SKINFOLD) / 10)
        if 7152 in drawn:
            replace(7152, 10 * value(ALBUMIN) + 5 * value(LYMPHOCYTES))
        if 105 in drawn:
            replace(105, 100 * value(HB) / value(HCT))
        if 7075 in drawn:
            replace(7075, value(120) / value(119))
        if 32 in drawn:
            replace(32, value(WAIST) / value(21))
        if WWI in drawn or RELATIVE_GRIP in drawn:
            mass = value(MASS)
            if RELATIVE_GRIP not in drawn:
                mass = np.where(np.isfinite(mass), mass, value(GRIP) / value(RELATIVE_GRIP))
            waist = value(WAIST)
            if WWI in drawn:
                replace(WWI, waist / np.sqrt(mass))
            if RELATIVE_GRIP in drawn:
                # With no weight, waist and WWI imply one shared mass.
                mass = np.where(np.isfinite(mass), mass, (waist / value(WWI)) ** 2)
                replace(RELATIVE_GRIP, value(GRIP) / mass)
        if WAIST_THIGH in drawn:
            replace(WAIST_THIGH, value(WAIST) / value(THIGH))
        if FEV1_FVC in drawn:
            replace(FEV1_FVC, value(FEV1) / value(FVC))
        if PULSE_PRESSURE in drawn:
            replace(PULSE_PRESSURE, value(SBP) - value(DBP))
        if ADJUSTED in drawn:
            replace(ADJUSTED, value(CALCIUM) + 0.8 * (4 - value(ALBUMIN)))
        if MCV in drawn or MCH in drawn:
            # A count need not be its own term. Recover the common denominator
            # from a measured index or, if both are missing, from the MCV draw.
            red = value(RBC)
            for index, source in ((MCV, HCT), (MCH, HB)):
                if index not in drawn:
                    red = np.where(np.isfinite(red), red, 10 * value(source) / value(index))
            for index, source in ((MCV, HCT), (MCH, HB)):
                if index in drawn:
                    replace(index, 10 * value(source) / red)
                    red = np.where(np.isfinite(red), red, 10 * value(source) / value(index))


def body_profile(drawn, measured, sex, limits=None):
    """Keep a single height, weight and waist for all terms in a survey draw.

    Observed ingredients take precedence. For missing ones, invert waist/height
    and either BMI or waist/sqrt(weight). This supplies ingredients for the
    other terms without adding height or weight to the set of predictors.
    """
    if drawn.keys().isdisjoint({BMI, WAIST_HEIGHT, BODY_SHAPE, CONICITY, WWI, GNRI, GNRI22}):
        return True

    def value(k):
        return drawn.get(k, measured.get(k, np.nan))

    def prefer(observed, candidate):
        return np.where(np.isfinite(observed), observed, candidate)

    def replace(k, reading):
        if k in drawn:
            drawn[k] = prefer(reading, drawn[k])

    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        w = value(WAIST)
        m, h = value(MASS), value(HEIGHT)
        if BMI not in drawn:
            h = prefer(h, 100 * np.sqrt(m / value(BMI)))
        h = prefer(h, w / value(WAIST_HEIGHT))
        meters = h / 100
        m = prefer(m, value(BMI) * meters**2)
        m = prefer(m, (w / value(WWI)) ** 2)
        bmi = m / meters**2
        valid = True
        for k, a in [(HEIGHT, h), (MASS, m)]:
            if limits and k in limits:
                low, high = limits[k]
                valid = valid & (
                    np.isfinite(value(k)) | ~np.isfinite(a) | ((a >= low) & (a <= high))
                )
        # Reject impossible inversions, even when a squared term looks valid.
        for k in (BMI, WWI, WAIST_HEIGHT):
            if k in drawn:
                # A provisional ratio can be discarded if its denominator was recorded.
                key = HEIGHT if k == WAIST_HEIGHT else MASS
                valid = valid & (np.isfinite(value(key)) | (drawn[k] > 0))
        replace(BMI, bmi)
        replace(WAIST_HEIGHT, w / h)
        replace(WWI, w / np.sqrt(m))
        replace(BODY_SHAPE, (w / 100) / (bmi ** (2 / 3) * np.sqrt(meters)))
        replace(CONICITY, (w / 100) / (0.109 * np.sqrt(m / meters)))
        if GNRI22 in drawn:
            replace(GNRI22, 14.89 * value(ALBUMIN) + 41.7 * np.minimum(1.0, bmi / 22))
        if GNRI in drawn:
            ref = lorentz(h, sex)
            valid = valid & (~np.isfinite(ref) | (ref > 0))
            replace(GNRI, 14.89 * value(ALBUMIN) + 41.7 * np.minimum(1.0, m / ref))
    return valid


def compatible(drawn, measured):
    """Check only combinations with simulated readings. Leave measurements fixed."""
    valid = True
    for lower, higher, strict in (
        (FEV1, FVC, False),
        (DBP, SBP, True),
        (ALBUMIN, TOTAL_PROTEIN, True),
        (LYMPHOCYTES, WBC, False),
    ):
        if lower not in drawn and higher not in drawn:
            continue
        a = drawn.get(lower, measured.get(lower, np.nan))
        b = drawn.get(higher, measured.get(higher, np.nan))
        valid = valid & (~np.isfinite(a) | ~np.isfinite(b) | (a < b if strict else a <= b))
    return valid


def implied_ingredients(values):
    """Some ingredients have no separate term. Bound their implied values in draws."""
    limits = {}
    for k, v, factor in (
        # A Bazett correction fixes sqrt(ECG rate / 60). Bounding that
        # ratio is equivalent to bounding the implied ECG rate, not pulse.
        (QTC, QT, 1),
        (URINE_ALBUMIN, UACR, 100),
        (HCT, MCV, 10),
        (HB, MCH, 10),
        (GRIP, RELATIVE_GRIP, 1),
    ):
        if k not in values or v not in values:
            continue
        implied = (factor * values[k] / values[v]).dropna()
        if len(implied) and implied.min() > 0:
            limits[k, v] = (factor, float(implied.min()), float(implied.max()))
    return limits


def waist_limits(x, features, lost):
    """Intersect training ranges implied by every recorded common ingredient.

    Conditional on fixed height and mass, all these equations are linear in
    waist. A single draw in their intersection avoids impossible independent
    simulated values or repeated rejection for a person with an unusual build.
    A missing denominator supplies no bound at this point.
    """
    mass = x[MASS]
    height = x.get(HEIGHT, np.full(len(mass), np.nan))
    if BMI in x and BMI not in lost:
        use = np.isfinite(x[BMI])
        height = np.where(use & ~np.isfinite(height), 100 * np.sqrt(mass / x[BMI]), height)
        mass = np.where(use & ~np.isfinite(mass), x[BMI] * (height / 100) ** 2, mass)
    metres = height / 100
    limits = np.broadcast_to(features[WAIST].limits, (len(mass), 2)).astype(float, copy=True)
    forced = {}
    for k, scale in [
        (WWI, np.sqrt(mass)),
        (WAIST_HEIGHT, height),
        (BODY_SHAPE, 100 * (mass / metres**2) ** (2 / 3) * np.sqrt(metres)),
        (CONICITY, 10.9 * np.sqrt(mass / metres)),
        (WAIST_THIGH, x.get(THIGH)),
    ]:
        if k in lost and scale is not None:
            lower, upper = features[k].limits
            # A measured person's mass/height can force a derived index
            # beyond its training range for EVERY possible sampled waist.
            # Keep the actual ingredients and evaluate that term on the
            # same tapered tail as a measured profile. Never relax the
            # range of the simulated ingredient itself.
            wlo, whi = features[WAIST].limits
            beyond = (lower * scale >= whi) | (upper * scale <= wlo)
            if np.any(beyond):
                forced[k] = beyond
                scale = np.where(beyond, np.nan, scale)
            limits[:, 0] = np.fmax(limits[:, 0], lower * scale)
            limits[:, 1] = np.fmin(limits[:, 1], upper * scale)
    if np.any(limits[:, 0] >= limits[:, 1]):
        raise ArithmeticError("No admissible waist for measured ingredients")
    return limits, forced


def forced_nutrition_tail(x, features, limits, lost, sex, key=GNRI):
    """Does a measured albumin force GNRI outside support for all body sizes?"""
    if key not in lost or ALBUMIN in lost or ALBUMIN not in x:
        return None
    albumin = x[ALBUMIN]

    def span(k):
        v = x.get(k, np.full(len(albumin), np.nan))
        return [np.where(np.isfinite(v), v, z) for z in limits.get(k, (np.nan, np.nan))]

    low, high = features[key].limits
    min_mass, max_mass = span(MASS)
    min_height, max_height = span(HEIGHT)

    def reference(h):
        return lorentz(h, sex) if key == GNRI else 22 * (h / 100) ** 2

    low_ratio = np.minimum(1.0, min_mass / reference(max_height))
    high_ratio = np.minimum(1.0, max_mass / reference(min_height))
    base = 14.89 * albumin
    return (base + 41.7 * np.nan_to_num(high_ratio, nan=1.0) < low) | (
        base + 41.7 * np.nan_to_num(low_ratio, nan=0.0) > high
    )


def ingredient_bounds(x, features, lost):
    """Invert each linear two-ingredient index with one recorded ingredient."""
    limits, forced = {}, {}
    if WAIST in lost:
        limits[WAIST], forced = waist_limits(x, features, lost)
    for index, first, second, a, b, intercept in (
        (MUSCLE_ARM, ARM, SKINFOLD, 1, -np.pi / 10, 0),
        (PULSE_PRESSURE, SBP, DBP, 1, -1, 0),
        (ADJUSTED, CALCIUM, ALBUMIN, 1, -0.8, 3.2),
        (7152, ALBUMIN, LYMPHOCYTES, 10, 5, 0),
    ):
        if index not in lost or (first in lost) == (second in lost):
            continue
        if first not in lost:
            first, second, a, b = second, first, b, a
        if second not in x:
            continue
        fixed = intercept + b * x[second][:, None]
        lower, upper = np.sort((features[index].limits - fixed) / a, axis=1).T
        raw = features[first].limits
        lo, hi = np.fmax(lower, raw[0]), np.fmin(upper, raw[1])
        outside = lo >= hi
        limits[first] = np.column_stack((lo, hi))
        if outside.any():
            # No interval of positive probability. Preserve the direct reading
            # and the identity. Only the derived term may use a tapered tail.
            limits[first][outside] = raw
            forced[index] = outside
    return limits, forced


def tail_limits(features, lost, mean, sd, restricted=None):
    """Pick one necessary bound per person, before drawing any random numbers.

    Transporting multiple coordinates in sequence would bias a correlated draw.
    Pick the interval furthest from the conditional mean in standard deviations.
    The final rejection step still checks every constraint jointly.
    """
    priority = np.zeros(len(mean))
    pick = np.full(len(mean), -1)
    limits = np.empty((len(mean), 2))
    for j, k in enumerate(lost):
        # Never condition on a proposal subsequently rounded or overwritten
        # by a derived value. The event must constrain the latent draw itself.
        if k not in DIRECT or k == 570:
            continue
        f = features[k]
        bounds = restricted.get(k, f.limits) if restricted else f.limits
        bounds = np.broadcast_to(f.raw(bounds), limits.shape)
        distance = np.maximum(bounds[:, 0] - mean[:, j], mean[:, j] - bounds[:, 1]) / sd[j]
        use = distance > priority
        pick[use], priority[use], limits[use] = j, distance[use], bounds[use]
    return pick, limits


def truncate_coordinate(z, rng, bounds, center, sd, factor, rare):
    """Transport a Gaussian coordinate, keeping the conditional law of the rest."""
    if not rare.any():
        return
    mu = center[rare, None]
    # Reflect positive tails. Compute quantiles in log space even if the
    # original tail probabilities would underflow.
    sign = np.where(bounds[rare, 0:1] > mu, -1.0, 1.0)
    cdf = np.sort(log_ndtr((bounds[rare] - mu) * sign / sd), axis=1)
    u = rng.random((rare.sum(), z.shape[1]))
    with np.errstate(divide="ignore"):
        p = np.logaddexp(np.log1p(-u) + cdf[:, :1], np.log(u) + cdf[:, 1:])
    new = mu + sign * sd * ndtri_exp(p)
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
        self.ranges = implied_ingredients(values.loc[train.index, self.ids])
        self.ingredient_limits = {}
        if {MASS, WAIST, WAIST_HEIGHT} <= set(values.columns):
            X = values.loc[train.index]
            for k, v in [(MASS, X[MASS]), (HEIGHT, X[WAIST] / X[WAIST_HEIGHT])]:
                if v.notna().any():
                    self.ingredient_limits[k] = (float(v.min()), float(v.max()))
        _, z = self.standardize(values.loc[train.index])
        self.means, self.sd = age_parameters(z, train, weights(train))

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

    def score_draws(self, z, lost, measured, base, forced=None):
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
        valid &= body_profile(drawn, measured, self.sex, self.ingredient_limits)
        valid &= compatible(drawn, measured)
        for (k, index), (factor, low, high) in self.ranges.items():
            if k not in drawn and index not in drawn:
                continue
            upper = drawn.get(k, measured.get(k))
            lower = drawn.get(index, measured.get(index))
            if upper is None or lower is None:
                continue
            with np.errstate(divide="ignore", invalid="ignore"):
                implied = factor * upper / lower
                # Respect a recorded ingredient even if its value exceeds
                # the range among people observed with the complete ratio.
                known = np.isfinite(measured.get(MASS, np.nan)) if index == RELATIVE_GRIP else False
                valid &= (
                    known
                    | ~np.isfinite(upper)
                    | ~np.isfinite(lower)
                    | ((implied >= low - 1e-8) & (implied <= high + 1e-8))
                )
        score = np.broadcast_to(base[:, None], valid.shape).copy()
        for k, v in drawn.items():
            f = self.features[k]
            lo, hi = f.limits
            allowed = (v >= lo) & (v <= hi)
            if forced and k in forced:
                allowed |= forced[k] & np.isfinite(v) & (v > 0)
            valid &= allowed
            score += self.effect(k, f.raw(v))
        return score, valid

    def _fill(self, rng, x, ix, lost, mean, sd, factor, base, out):
        """Bound peak memory and replenish rejected draws for the same person."""
        n = out.shape[1]
        subset = {k: v[ix] for k, v in x.items()}
        limits, forced = ingredient_bounds(subset, self.features, lost)
        pick, bounds = tail_limits(self.features, lost, mean, sd, limits)
        transport = {int(j): (factor.T @ factor)[j] for j in np.unique(pick) if j >= 0}
        for key in (GNRI, GNRI22):
            outside = forced_nutrition_tail(
                subset, self.features, self.ingredient_limits, lost, self.sex, key
            )
            if outside is not None and outside.any():
                forced[key] = outside
        for k, which in forced.items():
            self.forced[k] = self.forced.get(k, 0) + int(which.sum())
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
                for j, covariance in transport.items():
                    truncate_coordinate(
                        z,
                        rng,
                        bounds[rows],
                        mean[rows, j],
                        sd[j],
                        (j, covariance),
                        pick[rows] == j,
                    )
                observed = {k: v[h, None] for k, v in x.items() if k not in lost}
                flags = {k: v[rows, None] for k, v in forced.items()}
                scores, valid = self.score_draws(z, lost, observed, base[h], flags)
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
                raise ArithmeticError(
                    f"Unable to complete {len(rows)} reference profiles. Missing terms {lost}"
                )

    def draw(self, values, ages, *, n, seed, ids=None, basic=False):
        """Return one row per respondent. The unadjusted option is an audit control."""
        if not values.index.equals(ages.index) or not ages.between(18, 80, inclusive="left").all():
            raise ValueError("Expected aligned reference observations aged 18–79")
        if n < 1:
            raise ValueError("Positive draw count required")
        ids = self.ids if ids is None else ids
        raw, z = self.standardize(values)
        # The mortality model's training range starts at age 20.
        coordinate = np.clip(ages.to_numpy(float), 20, 79) - 20
        base = coordinate.astype(int)
        mix = (coordinate - base)[:, None]
        adj = (1 - mix) * self.means[base] + mix * self.means[np.minimum(base + 1, 59)]
        known = np.isfinite(z)
        masks, inverse = np.unique(known, axis=0, return_inverse=True)
        groups = np.split(np.argsort(inverse, kind="stable"), np.cumsum(np.bincount(inverse))[:-1])
        columns = set(ids) | {MASS, THIGH} | ({FVC} & set(self.keys))
        if HEIGHT in values:
            columns.add(HEIGHT)
        x = {k: values[k].to_numpy() for k in columns}
        base = np.zeros(len(values))
        for k in ids:
            j = self.keys.index(k)
            good = known[:, j]
            base[good] += self.effect(k, raw[good, j])
        self.forced = {}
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
