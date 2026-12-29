"""Construct aggregate score curves for the medical comparison."""

import json
import traceback
from pathlib import Path

import numpy as np
from scipy.optimize import isotonic_regression
from scipy.sparse import coo_matrix

from research.bounded import bounded_rms, one_valley
from research.cohort import Study
from research.fit import Design, limits
from research.resolution import resolution
from research.rms import tail
from research.smoothing import age_mat

from .gp import BoundaryFit, Fast, primitives
from .valley import search


def joint(s, design, ix, q):
    F = primitives(s.b)[0]

    def cross(x, y):
        return s.ratio * (F(abs(x))[:, None] + F(abs(y)) - F(abs(x[:, None] - y)))

    K = cross(s.z, q)
    W = s.solve(K)
    E = s.A.mean(0)[:, None] - s.avg[:, :-1].T @ W
    B = np.linalg.solve(s.G, E)
    mean = K.T @ s.coef + s.A.mean(0) @ s.effects
    post = s.noise * (cross(q, q) - K.T @ W + E.T @ B)
    post = (post + post.T) * 0.5
    W += s.M[:, :-1] @ B
    noise = s.noise * ((W / s.c[:, None]).T @ W + B.T @ s.small[:-1, :-1] @ B)
    ind = np.arange(len(ix))
    m = len(design.strata)
    sparse = coo_matrix((s.resid / s.c[s.j], (design.where[ix], s.j)), shape=(m, len(s.z))).tocsr()
    adj = (
        coo_matrix((s.resid, (design.where[ix], ind)), shape=(m, len(ind))).tocsr()
        @ s.within[:, :-1]
    )
    ctr = coo_matrix(
        (np.ones(m), (design.strata, np.arange(m))), shape=(len(design.group), m)
    ).tocsr()
    z = sparse @ W + adj @ B
    z = (z - ((ctr @ z) * design.group[:, None])[design.strata]) * design.scale[:, None]
    if len(design.double):
        z[design.double[:, 0]] *= np.sqrt(2)
        z = np.delete(z, design.double[:, 1], axis=0)
    latent = post - noise
    cov = latent + z.T @ z
    # Average fitted value at the sample has weights 1/n (intercept in GLS).
    # Its latent interpolation error vanishes. The survey influence is the average residual contribution.
    avg = design.sum(ix, s.resid[:, None] / len(ix))
    sd2 = latent.diagonal() + ((z - avg) ** 2).sum(0)
    idx = np.arange(0, len(q), 35)
    w = (W[:, idx] / s.c[:, None])[s.j] + s.within[:, :-1] @ B[:, idx]
    np.testing.assert_allclose(w.sum(0), 1, atol=1e-5)
    np.testing.assert_allclose(z[:, idx], design.sum(ix, s.resid[:, None] * w), atol=1e-6)
    assert min(sd2) > -1e-5
    return mean, post, (cov + cov.T) * 0.5, np.maximum(0, sd2)


def fitmean(mean, post, meas):
    z = mean[meas]
    m = post[meas, meas]
    mult = np.zeros(len(z) - 1)
    C = np.diff(np.diff(m, axis=0), axis=1)
    sd = np.sqrt(np.maximum(1e-25, C.diagonal()))
    if np.any(np.diff(z) > 1e-7) and np.any(np.diff(z) < -1e-7):
        R = C / sd[:, None] / sd[None, :]
        _val, turn, alpha, _g, _num = search(
            np.ascontiguousarray((R + R.T) / 2), np.diff(z) / sd, tol=3e-7
        )
        mult = alpha / sd
        z2 = mean + np.diff(post[:, meas], axis=1) @ mult
        assert (
            np.min(np.diff(z2[meas])[turn:], initial=0) > -1e-4
            and np.max(np.diff(z2[meas])[:turn], initial=0) < 1e-4
        )
        return z2
    return mean.copy()


def data(study, row):
    """Condition only on the winner of the original association test."""
    k, sex = row["metric"], row["sex"]
    frame = study.frame(k, sex)
    month = row["winning"]["month"]
    use = limits(frame)[1] >= month
    ix = np.flatnonzero(use)
    if len(ix) != row["winning"]["n"]:
        raise ValueError(f"Changed development population for {k}/{sex}")
    # Codes can indicate a low result in the recorded-assay association test.
    # Do not fit quantitative losses to imputed concentrations.
    mask, notes = resolution(study, k, sex, frame, use)
    ix = ix[mask]
    x = frame.value[ix]
    y = np.maximum(0, month - frame.time[ix])
    age = age_mat(frame.age[ix], row["model"]["age_knots"])
    if np.ptp(x) <= 0:
        raise ValueError("No distinct quantified values")
    return x, Fast((x - x.min()) / np.ptp(x), age, y), Design.make(frame), ix, notes


def run(folder, mode, subset=(), fits=None):
    from .gp import verify

    verify()
    study = Study()
    folder.mkdir(parents=True, exist_ok=True)
    tests = json.loads(
        (Path(__file__).parents[1] / "results/screening.json").read_text(encoding="utf8")
    )["tests"]
    errors = []
    for r in sorted(tests, key=lambda r: (not r["predicts"], r["metric"], r["sex"])):
        k, sex = r["metric"], r["sex"]
        key = f"{k}-{sex}"
        if not r["winning"] or k == 6636 or (subset and key not in subset):
            continue
        out = folder / (key + ".json")
        if out.exists():
            raise FileExistsError(
                f"Use a fresh destination or select unfinished cases with --only. Found {out.name}"
            )
        try:
            obs, s, design, ix, notes = data(study, r)
            cached = fits / out.name if fits else None
            if cached and cached.exists():
                par = json.loads(cached.read_text())
                if par["b"] == "linear":
                    par["b"] = np.inf
                cost = s.model(par["b"], par["ratio"], True)
                np.testing.assert_allclose([par["cost"], par["noise"]], [cost, s.noise], rtol=1e-8)
            else:
                try:
                    par = s.optimize()
                except BoundaryFit:
                    # Confirm a perfect fit with age and one indicator per reading.
                    # A score would rely on continuing the zero-noise boundary.
                    yy = s.within[:, -1]
                    aa = s.within[:, :-1]
                    np.testing.assert_allclose(
                        aa @ np.linalg.lstsq(aa, yy, rcond=None)[0], yy, atol=1e-9
                    )
                    p = dict(
                        metric=k,
                        sex=sex,
                        month=r["winning"]["month"],
                        n=len(obs),
                        distinct=s.m,
                        unavailable="The fit ran to the zero-noise boundary. There is no stable score to compare.",
                    )
                    out.write_text(json.dumps(p), encoding="utf8")
                    print(key, p["unavailable"], flush=True)
                    continue
            p = dict(
                metric=k,
                sex=sex,
                month=r["winning"]["month"],
                n=len(obs),
                excluded=notes["flagged"],
                distinct=s.m,
                **{name: par[name] for name in ("b", "ratio", "noise", "cost", "null")},
            )
            if mode == "score":
                p.update(curve(obs, s, design, ix, p))
            if np.isinf(s.b):
                p["b"] = "linear"
            out.write_text(json.dumps(p, allow_nan=False, separators=(",", ":")), encoding="utf8")
            print(key, len(ix), p["b"], s.ratio, p.get("minimum"), flush=True)
        except Exception:
            errors.append(key)
            print(key, flush=True)
            traceback.print_exc()
    if errors:
        raise RuntimeError(errors)


def mesh(lo, hi, n):
    if lo == hi:
        return np.array([lo])
    if lo > 0 and hi / lo > 8:
        return np.geomspace(lo, hi, n + 1)
    return np.linspace(lo, hi, n + 1)


def unique_mesh(mid):
    # Derived cell counts can represent the same concentration through
    # several products. Keep all records but do not constrain the slope
    # between two grid nodes separated by floating-point roundoff.
    tol = 64 * np.spacing(mid[-1] - mid[0])
    interior = mid[1:-1]
    return np.r_[mid[0], interior[(np.diff(mid)[:-1] > tol) & (mid[-1] - interior > tol)], mid[-1]]


def grid(obs, s, k, res=768):
    a, b = obs.min(), obs.max()
    c, d = np.quantile(obs, [0.025, 0.975])
    mid = np.unique(
        np.r_[mesh(a, c, res // 4), np.linspace(c, d, res // 2 + 1), mesh(d, b, res // 4)]
    )
    if s.b == 0:
        mid = (
            np.unique(obs)
            if s.m <= res * 1.5
            else np.unique(np.r_[np.quantile(obs, np.linspace(0, 1, res + 1)), mid[::3]])
        )
    mid = unique_mesh(mid)
    limits = {
        83: 1,
        7077: 100,
        129: 100,
        1022: 100,
        1040: 100,
        994: 100,
        867: 10,
        868: 30,
        884: 30,
        692: 180,
        12: 100,
    }
    low = -180 if k == 692 else min(0.0, a)
    high = max(
        b,
        limits.get(
            k, max(2.7 * b, {53: 200, 7074: 400, 85: 90 * 18.01559, 106: 80, 1125: 600}.get(k, 0))
        ),
    )
    left = np.linspace(low, a, 65)[:-1] if a > low else []
    right = mesh(b, high, 128)[1:] if b < high else []
    x = np.r_[left, mid, right]
    assert np.all(np.diff(x) > 0)
    return x, slice(len(left), len(left) + len(mid))


def project(t, m):
    y = one_valley(t[m])[0]
    lo = tail(t[: m.start][::-1], y[0], y[0] < y[-1] and y[0] == y.min())[::-1] if m.start else []
    hi = tail(t[m.stop :], y[-1], y[-1] < y[0] and y[-1] == y.min()) if m.stop < len(t) else []
    return np.r_[lo, y, hi]


def plateau(v, cov, x, m, obs, month, side):
    """Locate the plateau on the measured grid before centering the uncertainty."""
    pilot = bounded_rms(v[m], np.sqrt(np.maximum(0, cov.diagonal()[m])), month)
    cut = (
        m.start + np.argmin(one_valley(pilot[::side])[0])
        if side == 1
        else m.stop - 1 - np.argmin(one_valley(pilot[::-1])[0])
    )
    clip = np.minimum if side == 1 else np.maximum
    z = clip(obs, x[cut])
    j = np.clip(np.searchsorted(x, z), 1, len(x) - 1)
    f = (z - x[j - 1]) / (x[j] - x[j - 1])
    w = (
        np.bincount(j, weights=f, minlength=len(x))
        + np.bincount(j - 1, weights=1 - f, minlength=len(x))
    ) / len(z)
    sd2 = cov.diagonal() + w @ cov @ w - 2 * cov @ w
    sl = slice(cut, None, side)
    sd2[sl] = sd2[cut]
    v[sl] = v[cut]
    return cut, np.maximum(0, sd2)


def curve(obs, s, design, ix, p):
    from .protocol import direction

    k = p["metric"]
    x, m = grid(obs, s, k)
    mu, post, cov, sd2 = joint(s, design, ix, (x - obs.min()) / np.ptp(obs))
    v = project(fitmean(mu, post, m), m)
    side = direction(k)
    if side:
        cut, sd2 = plateau(v, cov, x, m, obs, p["month"], side)
    sd = np.sqrt(sd2)
    adjusted = np.hypot(v - v[m].min(), sd)
    if side:
        # Fit only to the worse side. Repeated tail points have no vote.
        span = np.arange(m.start, cut + 1) if side == 1 else np.arange(m.stop - 1, cut - 1, -1)
        y = np.empty(len(x))
        y[span] = isotonic_regression(adjusted[span], increasing=False).x
        y[cut::side] = y[cut]
        ext = np.arange(span[0] - side, -1 if side == 1 else len(x), -side)
        if len(ext):
            y[ext] = np.maximum(y[span[0]], isotonic_regression(adjusted[ext]).x)
    else:
        y = project(adjusted, m)
    if s.ratio == 0:
        y[:] = sd[:] = 0
        v[:] = v[m].mean()

    # Numerical noise on the scale of the linear solver is not a direction.
    def arr(a):
        return a.round(9).tolist()

    j = np.flatnonzero(np.round(y[m], 9) == round(float(np.round(y[m].min(), 9)), 9)) + m.start
    hist, edges = np.histogram(obs, bins=48)
    assert np.isfinite(y).all()
    return dict(
        x=x.tolist(),
        mean=arr(v),
        se=arr(sd),
        score=arr(y),
        measured=[m.start, m.stop],
        minimum=[float(x[j[0]]), float(x[j[-1]])],
        capacity=side,
        histogram=hist.tolist(),
        limits=[float(edges[0]), float(edges[-1])],
    )


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--fits", type=Path)
    parser.add_argument("--only", nargs="*")
    args = parser.parse_args()
    run(args.directory, "score", args.only, args.fits)
