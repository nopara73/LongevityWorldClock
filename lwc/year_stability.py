"""Fit stability in displayed years. No test outcomes or personal ages enter this search."""

import ctypes as ct
import os
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize

from studies.reconstruction.age_bias import years
from studies.reconstruction.database import read_blocks
from studies.reconstruction.unified import NODES

from .combined import grid
from .profile_reference import Reference
from .reference_map import ANCHOR_START, ANCHOR_YEARS, FIT_START, TICKS, trend
from .source import WAVES
from .stability import matrices
from .years import FLOOR, PROJECT_FROM


def training_population(p):
    """Include reference-only young adults. Never use audit or later participants."""
    mask = p.wave.isin(WAVES) & p.age.between(FLOOR, PROJECT_FROM - 1)
    pop = p[mask & p.partition.isin(["development", "reference"])].copy()
    if not pop[pop.partition.eq("reference")].age.isin([18, 19]).all():
        raise ValueError("Unexpected reference-only age")
    pop["age"] = pop.age.astype(int)
    pop["w"] = 1.0
    return pop.sort_values("age", kind="stable")


def training_profiles(out, sex, p, fit, people, visits):
    pop = training_population(p)
    idx = pop.index.get_indexer(p.index)
    keys = fit["metrics"]
    curves = [grid(k, sex) for k in keys]
    reference = np.empty((len(pop), NODES, len(keys)))
    seen = np.zeros(len(pop), int)
    for rows, values in read_blocks(out / f"private-{sex}"):
        use = idx[rows] >= 0
        if not use.any():
            continue
        dest = idx[rows[use]]
        seen[dest] += 1
        for j, (k, curve, coef) in enumerate(
            zip(keys, curves, fit["base_coefficients"], strict=True)
        ):
            reference[dest, :, j] = np.interp(values[k][use], *curve) * coef
    if not (seen == 1).all() or not np.isfinite(reference).all():
        raise ValueError("Need complete, equally weighted research profiles")
    dev = people.partition.eq("development").to_numpy()
    if not people.index.is_unique or not people.index[dev].isin(pop.index).all():
        raise ValueError("Unverified retest participants")
    if keys != visits["keys"].tolist():
        raise ValueError("Wrong retest order")
    blocks = []
    for v in (0, 1):
        data = np.load(out / f"visits{sex}" / f"profiles-{v}.npy", mmap_mode="r")
        blocks.append(data[dev])
    profiles = np.stack(blocks)
    if not np.isfinite(profiles).all() or not (visits["valid"][:, dev] == profiles.shape[2]).all():
        raise ValueError("Incomplete retest profiles")
    np.testing.assert_allclose(profiles.mean(2), visits["parts"][:, dev], atol=1e-10)
    return pop, reference, profiles


def concordance(ps, q):
    native = ct.CDLL(str(Path(os.environ["LWC_CONCORDANCE"]).resolve())).mass_gradient
    ip = np.ctypeslib.ndpointer(np.int32, 1, flags="C_CONTIGUOUS")
    dp = np.ctypeslib.ndpointer(np.float64, 1, flags="C_CONTIGUOUS")
    native.argtypes = [ct.c_int64, ip, ip, dp, dp, ct.c_double, dp]
    native.restype = ct.c_double
    if len(q) != ps.n or not np.isfinite(q).all() or ps.n > np.iinfo(np.int32).max:
        raise ValueError("Invalid development data")
    i, j = [np.ascontiguousarray(x, dtype=np.int32) for x in (ps.earlier, ps.later)]
    pair = np.ascontiguousarray(ps.w, dtype=float)
    total = pair.sum()

    def evaluate(w):
        u = np.round(q @ w, 12)
        g = np.zeros_like(u)
        value = native(len(i), i, j, pair, u, 0.045 * np.std(u), g) / total
        u -= u.mean()
        grad = q.T @ (g - u * (u @ g) / (u @ u)) / total
        return value, grad

    return evaluate


def statistics(y):
    return np.array([np.sqrt(np.mean((y[1] - y[0]) ** 2)), np.std(y.mean(0))])


class AgeObjective:
    """Sum empirical age CDFs on the production tick grid; differentiate proposals only."""

    def __init__(self, pop, reference, profiles):
        self.pop, self.reference, self.profiles = pop, reference, profiles
        ages = pop.age.to_numpy()
        nodes = reference.shape[1]
        if (
            len(ages) != len(reference)
            or not np.array_equal(np.unique(ages), np.arange(FLOOR, PROJECT_FROM))
            or np.any(np.diff(ages) < 0)
            or not pop.w.eq(1).all()
            or nodes % 8
            or profiles.shape[2] % 8
        ):
            raise ValueError("Invalid development age distribution")
        self.bins = np.searchsorted(ages, np.arange(PROJECT_FROM + 1)) * nodes
        self.masses = np.repeat(1.0 / (np.bincount(ages)[ages] * nodes), nodes)
        self.anchor = np.repeat(PROJECT_FROM - 0.5 - ages[ages >= ANCHOR_START], nodes)

    def verify(self, w):
        scale = Reference.fit(self.pop, self.reference @ w).export()
        return years(scale, self.profiles @ w).mean(2)

    def evaluate(self, w, wantgrad=True):
        R, V = self.reference, self.profiles
        scores, vs = R @ w, V @ w
        bins, masses, anchor = self.bins, self.masses, self.anchor
        dims = len(w)
        # Exact 1/2000 grid. All reference persons supply 128 weighted profiles.
        t = TICKS
        raw = scores.ravel()
        centers = np.array(
            [np.median(raw[bins[i] : bins[i + 1]]) for i in range(FIT_START, PROJECT_FROM)]
        )
        b = float(trend(centers))
        if vs.min() < 0 or raw.min() < 0:
            raise ValueError("Expected nonnegative contributions")
        first = bins[ANCHOR_START]
        a = raw[first:] + anchor * b
        size = int(np.ceil(max(raw.max(), a.max(), vs.max()) * t)) + 5

        def gridindex(x):
            return (x * t).astype(np.int32)

        def hist(ix, wt=None):
            return np.bincount(ix, weights=wt, minlength=size)

        def before(arr):
            return np.r_[0, arr[:-1].cumsum()]

        j = gridindex(raw)
        ja = gridindex(a)
        mass = hist(j, masses)
        tail = hist(ja, masses[first:])
        x = np.arange(size) / t
        ext = (x * before(tail) - before(hist(ja, a * masses[first:]))) / (ANCHOR_YEARS * b)
        tab = np.round(FLOOR + before(mass) + ext, 7)
        v = vs.ravel()
        left = gridindex(v)
        frac = v * t - left
        yy = (tab[left] + frac * (tab[left + 1] - tab[left])).reshape(vs.shape).mean(2)
        if not wantgrad:
            return yy, b
        # Directional derivatives for the line search only. Recompute both the
        # empirical reference and every participant's actual age at each trial.
        d = yy[0] - yy[1]
        m = yy.mean(0)
        fac = np.stack(
            [
                np.stack([d, -d], 0) / (np.linalg.norm(d) * np.sqrt(len(d))),
                np.tile((m - m.mean()) / (2 * len(d) * np.std(m)), (2, 1)),
            ],
            axis=2,
        )
        fl = fac.reshape(-1, 2)
        std = max(1.25, 0.03 * v.std() * t)

        def smooth(g):
            return gaussian_filter1d(g, std, mode="constant")

        def approx(den, x0):
            u = x0 * t
            i = u.astype(np.int32)
            return den[i] + (u - i) * (den[i + 1] - den[i])

        slope = smooth(mass) * t + before(tail) / (ANCHOR_YEARS * b)
        # Subsample the gradient, retaining the full node integrations for values.
        vr = V[:, :, ::8].reshape(-1, dims)
        vrz = vs[:, :, ::8].ravel()
        rr = R[:, ::8].reshape(-1, dims)
        rz = scores[:, ::8].ravel()
        rm = masses[::8] * 8.0
        vf = np.repeat(fl, vs.shape[2] // 8, axis=0) / (vs.shape[2] // 8)
        jm = gridindex(vrz)
        dx = approx(slope, vrz)
        ax = a[::8]
        ra = raw[first::8]
        slopegrad = np.zeros(dims)
        ages = np.arange(FIT_START, PROJECT_FROM)
        ages = ages - ages.mean()
        for k in range(FIT_START, PROJECT_FROM):
            q = slice(bins[k] // 8, bins[k + 1] // 8)
            z = rz[q]
            c = centers[k - FIT_START]
            u = np.exp(-0.5 * ((z - c) * t / std) ** 2)
            slopegrad += (ages[k - FIT_START] / (ages @ ages)) * (rr[q].T @ u) / u.sum()
        grads = []
        for k in range(2):
            obs = hist(jm, vf[:, k])
            right = obs[::-1].cumsum()[::-1]
            density = smooth(obs) * t
            # Opposite sign for changes in reference scores.
            ref = -approx(density, rz) * rm
            ref[first // 8 :] -= approx(right, ax) * rm[first // 8 :] / (ANCHOR_YEARS * b)
            gb = (
                -rm[first // 8 :]
                @ (approx((obs * x)[::-1].cumsum()[::-1], ax) - ra * approx(right, ax))
                / (ANCHOR_YEARS * b * b)
            )
            grads.append(vr.T @ (vf[:, k] * dx) + rr.T @ ref + gb * slopegrad)
        return yy, b, np.array(grads)


def canonical(w):
    """Remove floating point residue of active bounds, then verify again."""
    w = np.asarray(w, float).copy()
    if not np.isfinite(w).all() or w.min() < 0 or not w.max():
        raise ValueError("Invalid candidate weights")
    w[w <= np.finfo(float).eps * len(w) * w.max()] = 0
    return w / w.mean()


def solve_years(objective, ps, q, start, previous, visit_means):
    """Choose the best feasible years result, including the starting solution."""
    dim = len(start)
    cov, noise = matrices(*visit_means)
    sc = np.sqrt(np.diag(cov))
    if (sc <= 0).any():
        raise ValueError("Constant development contribution")
    initial = start * sc / np.mean(start * sc)
    score = concordance(ps, q)
    floor = ps.c(q @ start)
    if abs(floor - previous["achieved"]) > 1.0e-11:
        raise ValueError("Wrong mortality comparison")
    initial_ages = objective.verify(start)
    original = statistics(initial_ages)
    cache = {}

    def run(x):
        x = np.maximum(x, 0.0)
        key = x.tobytes()
        if key not in cache:
            w = x / sc
            rate = w.mean()
            w /= rate
            c, g = score(w)
            age, _, gg = objective.evaluate(w)
            rms, spread = statistics(age)
            movement = np.sqrt(2 * (w @ noise @ w) / (w @ cov @ w))
            derivative = movement * ((noise @ w) / (w @ noise @ w) - (cov @ w) / (w @ cov @ w))
            deriv = np.vstack([gg[0], derivative, gg[1], g])
            jac = (deriv - (deriv @ w)[:, None] / dim) / (sc * rate)
            cache[key] = (np.array([rms, movement, spread, c]), jac, w)
            if len(cache) % 10 == 0:
                print("Years search", len(cache), cache[key][0], flush=True)
        return cache[key]

    ori = run(initial)[0]
    np.testing.assert_allclose(ori[[0, 2]], original, rtol=0, atol=1e-6)
    np.testing.assert_allclose(ori[3], floor, rtol=0, atol=1e-10)
    scale = np.array([1.0, 1800.0])

    class Budget(Exception):
        pass

    def loss(x):
        if len(cache) >= 65:
            raise Budget
        value, grad, _ = run(x)
        return value[0] * (30 / ori[0]), grad[0] * (30 / ori[0])

    # Small interior margins guide proposals near the empirical staircases.
    # Acceptance below uses the actual starting floors, without margins.
    def limits(x):
        return (run(x)[0][2:] - ori[2:] - [0.025, 0.000004]) * scale

    def gradient(x):
        return run(x)[1][2:] * scale[:, None]

    try:
        status = minimize(
            loss,
            initial,
            method="SLSQP",
            jac=True,
            bounds=[(0, None)] * dim,
            constraints=[
                dict(type="eq", fun=lambda x: x.sum() - dim, jac=lambda x: np.ones_like(x)),
                dict(type="ineq", fun=limits, jac=gradient),
            ],
            options=dict(ftol=2e-5, maxiter=30),
        ).message
    except Budget:
        status = "Evaluation budget reached"

    best, final, achieved = start.copy(), original, floor
    for values, _, trial in sorted(cache.values(), key=lambda item: item[0][0]):
        if values[0] >= final[0] + 1e-6:
            break
        if values[2] < original[1] - 1e-6 or values[3] < floor - 1e-10:
            continue
        w = canonical(trial)
        exact = ps.c(q @ w)
        if exact < floor:
            continue
        checked = objective.verify(w)
        current = statistics(checked)
        np.testing.assert_allclose(current, values[[0, 2]], atol=1e-6, rtol=0)
        if current[1] >= original[1] and current[0] < final[0]:
            best, final, achieved = w, current, exact
    info = dict(
        target=floor,
        achieved=achieved,
        original=original[0],
        optimized=final[0],
        spread_target=original[1],
        spread=final[1],
        calls=len(cache),
        status=status,
        reference_n=len(objective.pop),
        visits=len(initial_ages[0]),
        n=ps.n,
        pairs=len(ps.w),
        attempted=previous["attempted"],
        score_constraint=previous,
        score_weights=start.tolist(),
    )
    return best, info


def optimize(out, sex, p, fit, people, visits, ps, q, start, previous):
    objective = AgeObjective(*training_profiles(out, sex, p, fit, people, visits))
    means = visits["parts"][:, people.partition.eq("development").to_numpy()]
    return solve_years(objective, ps, q, start, previous, means)
