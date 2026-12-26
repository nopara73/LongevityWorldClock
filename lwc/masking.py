"""Reconstruction checks on real, held-out measurements.

Hide all fields in the same test plus dependent formulas before predicting.
The fixed score never refits itself to the hidden entries or mortality outcomes.
"""

import numpy as np

from .inputs import bill
from .rank import weights
from .reconstruct import predict
from .uncertainty import summarize


def protect(keys, hidden):
    repeated = [
        {"fev1", "fev6", "fvc", "pef", "fef"},
        {"hear500", "hear1000", "hear2000", "hear4000"},
        {"fpg", "glucose", "ogtt"},
        {"sbp", "dbp"},
        {"grip", "other_grip", "prior_grip"},
        {"response", "response_sd"},
        {"learning", "recall"},
        {"hf", "lf", "axis", "qt", "ecg_rate", "pulse", "pr", "qrs", "rmssd", "pnn50", "sdnn"},
        {"tg", "serum_tg"},
        {"sri", "onset_sd", "midpoint_sd", "duration_sd", "sleep", "waso"},
        {"hb", "hct", "rbc"},
        {"wbc", "lymphocytes", "neutrophils", "monocytes", "basophils", "eosinophils"},
        {"morning_albumin", "morning_creatinine", "urine_albumin", "urine_creatinine", "timed_uc"},
    ]
    removed = set(bill(hidden))
    for s in repeated:
        if s & removed:
            removed.update(s)
    return [i for i, k in enumerate(keys) if set(bill([k])) & removed]


def expanded_score(model, data, hidden, mode="conditional"):
    shape = model.shape
    idx = protect(shape.keys, hidden)
    z = data.mean.copy()
    z[~data.observed] = np.nan
    z[:, idx] = np.nan
    if mode == "conditional":
        predicted, sd = predict(z, shape.geometry.raw)
    else:
        predicted, sd = np.zeros_like(z), np.ones_like(z)
    panel = model.panels["small"]
    q = shape.indices([shape.keys.index(k) for k in panel["ids"]])
    H = data.smooth[:, q].copy()
    betas = np.array(panel["beta"])
    start = 0
    for k in panel["ids"]:
        j = shape.keys.index(k)
        f = shape.features[j]
        end = start + f.basis.size
        if j in idx:
            H[:, start:end] = f.expected_basis(predicted[:, j], sd[:, j])
        start = end
    return H @ betas, np.isfinite(z).sum(axis=1)


def stress(model, frame, universe, data, actual):
    keys = model.shape.keys
    selected = model.panels["small"]["ids"]
    measured = data.observed[:, [keys.index(k) for k in selected]].all(axis=1)
    scenarios = [[k] for k in selected] + [selected]
    out = []
    if not measured.any():
        return out
    for hide in scenarios:
        estimated, n = expanded_score(model, data, hide)
        marginal, _ = expanded_score(model, data, hide, "marginal")
        scores = dict(small=actual, hidden=estimated, marginal=marginal)
        out.append(
            dict(
                hidden=hide,
                empty=int((measured & (n == 0)).sum()),
                result=summarize(frame, universe, scores, mask=measured),
            )
        )
    return out


def metrics(model, frame, universe, data):
    shape = model.shape
    result = []
    for j, k in enumerate(shape.keys):
        m = data.observed[:, j]
        if not m.any():
            result.append(dict(metric=k, n=0))
            continue
        drop = protect(shape.keys, [k])
        x = data.mean[m].copy()
        x[~data.observed[m]] = np.nan
        x[:, drop] = np.nan
        mu, _ = predict(x, shape.geometry.raw)
        v = mu[:, j]
        truth = data.raw_z[m, j]
        w = weights(frame[m])
        w /= w.sum()
        uu, vv = truth - w @ truth, v - w @ v
        den = np.sqrt((w @ uu**2) * (w @ vv**2))
        # Compare the observed and reconstructed contribution from the same
        # joint model. Never read a curve from another screening analysis.
        beta = np.asarray(model.panels["full"]["beta"])[shape.columns[j]]

        def fixed(z, feature=shape.features[j], beta=beta):
            return feature.basis.at(z) @ beta

        check = summarize(frame[m], universe, dict(small=fixed(truth), hidden=fixed(v)))
        result.append(
            dict(
                metric=k,
                n=int(m.sum()),
                rmse=float(np.sqrt(w @ (truth - v) ** 2)),
                reference_rmse=float(np.sqrt(w @ truth**2)),
                corr=float((w * uu) @ vv / den) if den > 1.0e-14 else None,
                empty=int(np.isnan(x).all(axis=1).sum()),
                performance=check,
                protected=[shape.keys[u] for u in drop],
            )
        )
    return result
