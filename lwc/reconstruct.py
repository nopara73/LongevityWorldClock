"""Correlation completion and conditional prediction using training biomarkers alone.

Locations and scales are empirical. Pair-specific moments exclude unavailable
values. The age-adjusted geometry is used for MFA and for population
reference draws. Individual research scores use the unadjusted geometry.
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.interpolate import CubicSpline
from scipy.sparse.csgraph import connected_components
from scipy.spatial.distance import squareform


def pairwise(x, w):
    keep = np.isfinite(x).astype(float)
    x = np.nan_to_num(x, nan=0.0)
    mw = keep * w[:, None]
    count = keep.T @ keep
    total = keep.T @ mw
    sq = mw.T @ mw
    s = x.T @ mw
    safe = np.maximum(total, 1.0e-14)
    v = (x * x).T @ mw - s * s / safe
    cov = (x.T * w) @ x - s * s.T / safe
    r = cov / np.sqrt(np.maximum(v * v.T, 1.0e-28))
    ok = (count >= 2) & (v > 1.0e-12) & (v.T > 1.0e-12)
    eff = np.where(ok, total * total / np.maximum(sq, 1.0e-20), 0.0)
    r = np.where(ok, np.clip((r + r.T) / 2, -1.0, 1.0), np.nan)
    if not np.isfinite(r.diagonal()).all():
        raise ValueError("Constant or unsupported input")
    return r, eff, count.astype(int)


def project(a, floor=0.0):
    val, v = np.linalg.eigh((a + a.T) * 0.5)
    return (v * np.maximum(val, floor)) @ v.T


def near(d, e, prior=None):
    have = np.isfinite(d)
    target = np.where(have, d, 0.0 if prior is None else prior)
    w = np.where(have, e / (e + 100), 0.04 if prior is None else 0.2)
    np.fill_diagonal(w, 1.0)
    np.fill_diagonal(target, 1.0)
    mat = target.copy()
    for _ in range(120):
        change = project(mat + w * (target - mat))
        eps = np.max(abs(mat - change))
        mat = change
        if eps < 5.0e-7:
            break
    a = project(mat, 0.003)
    scale = np.sqrt(a.diagonal())
    return a / np.outer(scale, scale)


def complete(d, e):
    """Positive-definite completion with a shared-predictor regression target."""
    known = np.isfinite(d)
    if connected_components(known, directed=False, return_labels=False) > 1:
        raise ValueError("Cannot identify the association between disconnected sources")
    anchor = near(d, e)
    prior = np.zeros_like(d)
    for i, j in zip(*np.where(np.triu(~known, 1)), strict=True):
        common = known[i] & known[j]
        if not common.any():
            continue
        a = anchor[np.ix_(common, common)] + 0.1 * np.eye(common.sum())
        pred = d[i, common] @ np.linalg.solve(a, d[j, common])
        prior[i, j] = prior[j, i] = np.clip(pred, -0.995, 0.995)
    return near(d, e, prior)


def mfa(r):
    """Return groups, column multipliers, principal axes and their variances."""
    if len(r) == 1:
        return [[0]], np.ones(1), np.ones((1, 1)), np.ones(1)
    distance = np.maximum(0.0, 1 - np.abs(r))
    np.fill_diagonal(distance, 0.0)
    tree = linkage(squareform(distance, checks=False), method="complete")
    label = fcluster(tree, 1 - 2**-0.5, criterion="distance")
    groups = [np.flatnonzero(label == g).tolist() for g in np.unique(label)]
    groups.sort(key=lambda g: (-len(g), g[0]))
    d = np.ones(len(r))
    for g in groups:
        sub = r[np.ix_(g, g)]
        d[g] = np.linalg.eigvalsh(sub)[-1] ** -0.5
    val, vec = np.linalg.eigh(r * np.outer(d, d))
    val, vec = val[::-1], vec[:, ::-1]
    axes = d[:, None] * vec
    axes *= np.sign(axes[np.abs(axes).argmax(axis=0), np.arange(len(axes))])
    return groups, d, axes, val


def age_basis(ages):
    """The five contrasts used in both MFA and the population reference."""
    spline = CubicSpline(np.linspace(20, 79, 6), np.eye(6), bc_type="natural")
    return spline(ages)[:, 1:]


def fit_trends(z, frame, w, age):
    """Fit wave intercepts and, if requested, a regularized age trend.

    A six-knot spline can interpolate every observation in a small fold.
    Center its six knot heights and penalize each with the weight of one
    observed reading. This treats both ends symmetrically. Wave intercepts
    are unpenalized and the penalty is invariant to survey weight units.
    """
    wave = pd.get_dummies(frame.wave, dtype=float).to_numpy()
    design = np.column_stack((wave, age_basis(frame.get("exam_age", frame.age)))) if age else wave
    if age:
        n = design.shape[1] - wave.shape[1] + 1
        penalty = np.zeros((n, design.shape[1]))
        penalty[:, wave.shape[1] :] = (np.eye(n) - 1 / n)[:, 1:]
    x = z.copy()
    coefficients = []
    for j in range(x.shape[1]):
        good = np.isfinite(x[:, j])
        sw = np.sqrt(w[good])
        a = design[good]
        lhs, rhs = a * sw[:, None], x[good, j] * sw
        if age and good.any():
            lhs = np.vstack((lhs, np.sqrt(np.mean(w[good])) * penalty))
            rhs = np.r_[rhs, np.zeros(n)]
        beta = np.linalg.lstsq(lhs, rhs, rcond=1.0e-9)[0]
        x[good, j] -= a @ beta
        coefficients.append(beta)
    return x, np.column_stack(coefficients)


def detrend(z, frame, w, age):
    return fit_trends(z, frame, w, age)[0]


@dataclass
class Geometry:
    direct: np.ndarray
    effective: np.ndarray
    shared: np.ndarray
    raw: np.ndarray
    adjusted: np.ndarray
    groups: list
    scale: np.ndarray
    axes: np.ndarray
    eigen: np.ndarray

    @classmethod
    def learn(cls, z, frame, w):
        direct, eff, shared = pairwise(detrend(z, frame, w, False), w)
        partial, n_eff, _ = pairwise(detrend(z, frame, w, True), w)
        raw = complete(direct, eff)
        adj = complete(partial, n_eff)
        return cls(direct, eff, shared, raw, adj, *mfa(adj))

    def summary(self, keys):
        seen = np.isfinite(self.direct)
        structure = self.adjusted @ self.axes / np.sqrt(self.eigen)
        return dict(
            ids=keys,
            groups=[[keys[j] for j in g] for g in self.groups],
            n_unknown=int(np.triu(~seen, 1).sum()),
            overlap=self.shared.tolist(),
            completed=self.raw.round(8).tolist(),
            age_adjusted=self.adjusted.round(8).tolist(),
            weights=self.scale.tolist(),
            variances=self.eigen.tolist(),
            axes=self.axes.round(9).tolist(),
            loadings=structure.round(8).tolist(),
        )


def predict(z, r, ridge=0.05):
    """Return conditional z means and SDs. Keep observed cells unchanged."""
    original = np.isfinite(z)
    result = z.copy()
    sigma = np.zeros_like(z)
    masks, back = np.unique(original, axis=0, return_inverse=True)
    for h, keep in enumerate(masks):
        absent = ~keep
        if not absent.any():
            continue
        ix = np.flatnonzero(back == h)
        dst = np.ix_(ix, absent)
        if not keep.any():
            result[dst] = 0.0
            sigma[dst] = 1.0
            continue
        cov = r[np.ix_(keep, absent)]
        b = np.linalg.solve(r[np.ix_(keep, keep)] + ridge * np.eye(keep.sum()), cov)
        result[dst] = z[np.ix_(ix, keep)] @ b
        sigma[dst] = np.sqrt(np.clip(1.0 - np.sum(cov * b, axis=0), 0.0, 1.0))
    return result, sigma


def masking_domains(keys):
    """Assign whole measurement families for the hidden-correlation check."""
    blocks = (
        [10, 11, 12, 81, 82, 83, 84, 1594, 6629],
        [
            7205,
            438,
            447,
            6636,
            6637,
            20,
            21,
            27,
            28,
            29,
            30,
            31,
            32,
            36,
            474,
            6628,
            6638,
            6639,
            7048,
            7052,
            7088,
        ],
        [13, 545, 682, 690, 691, 6462, 6463, 7, 8, 9, 7414, 692, 6465, 6466, 7113],
        [
            71,
            73,
            154,
            866,
            6472,
            6915,
            53,
            6860,
            75,
            884,
            6641,
            7074,
            156,
            1770,
            6623,
            911,
            7479,
            165,
            867,
            868,
            6480,
            6481,
            7066,
        ],
        [
            93,
            1230,  # Sampson and Friedewald LDL use the same three readings.
            96,
            1235,
            2719,
            6645,
            85,
            87,
            847,
            951,
            94,
            95,
            1226,
            97,
            98,
            958,
            966,
            2489,
            6603,
            6626,
            6640,
            7077,
            7079,
            7080,
            7082,
            7083,
            7084,
            7085,
            7482,
            7569,
        ],
        [
            967,
            971,
            6610,
            100,
            101,
            102,
            103,
            104,
            105,
            106,
            107,
            108,
            1022,
            1040,
            1064,
            7234,
            135,
            972,
            7483,
            973,
            974,
            6669,
            6670,
            6671,
            7149,
            7150,
        ],
        [
            1091,
            1275,
            1561,
            6705,
            109,
            110,
            111,
            112,
            113,
            114,
            115,
            117,
            118,
            142,
            1276,
            1239,
            850,
            864,
            7076,
        ],
        [
            122,
            126,
            128,
            131,
            137,
            506,
            792,
            1222,
            1254,
            1454,
            119,
            120,
            7075,
            121,
            123,
            124,
            125,
            127,
            129,
            130,
            132,
            133,
            136,
            960,
            965,
            999,
            1099,
            1113,
            1125,
            6615,
            7152,
            7153,
            7154,
            7235,
        ],
        [221],  # Impedance spectroscopy / measured reactance and resistance.
        [570, 2235],  # Stored specimens with only partial coverage across waves.
    )
    # A new finalist requires a decision about its masking family before fitting.
    membership = {k: j for j, group in enumerate(blocks) for k in group}
    if len(membership) != sum(map(len, blocks)):
        raise ValueError("A biomarker belongs to more than one reconstruction block")
    if ungrouped := set(keys) - membership.keys():
        raise ValueError(f"Assign reconstruction blocks to {sorted(ungrouped)}")
    return np.array([membership[k] for k in keys]), len(blocks)


def hidden_edges(z, frame, w, keys, seed):
    """Hold out whole pairs across all waves. No withheld entry feeds its own prediction."""
    domain, groups = masking_domains(keys)
    r, n, _ = pairwise(detrend(z, frame, w, False), w)
    rng = np.random.default_rng(seed)
    pairs = np.argwhere(np.triu(np.isfinite(r), 1))
    variants = []
    for q in np.array_split(rng.permutation(pairs), 5):
        variants.append(("random", q))
    for a in range(groups):
        for b in range(a + 1, groups):
            q = pairs[
                ((domain[pairs[:, 0]] == a) & (domain[pairs[:, 1]] == b))
                | ((domain[pairs[:, 0]] == b) & (domain[pairs[:, 1]] == a))
            ]
            if len(q):
                variants.append(("block", q))
    out = []
    for scheme, q in variants:
        masked = r.copy()
        neff = n.copy()
        i, j = q.T
        masked[i, j] = masked[j, i] = np.nan
        neff[i, j] = neff[j, i] = 0
        if connected_components(np.isfinite(masked), directed=False, return_labels=False) > 1:
            continue
        bridge = complete(masked, neff)
        psd = near(masked, neff)
        for u, v in q:
            out.append(
                dict(
                    kind=scheme,
                    left=keys[u],
                    right=keys[v],
                    effective=float(n[u, v]),
                    observed=float(r[u, v]),
                    conditional=float(bridge[u, v]),
                    psd=float(psd[u, v]),
                )
            )
    return out
