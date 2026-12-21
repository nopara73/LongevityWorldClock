"""Paired, post-lock checks at the extremes of each actual measurement."""

import numpy as np

from .curvature import zones
from .rank import Cluster, pairs


def contrast(frame, universe, p, edge, center, scores):
    """Preserve the panel weights. Never assign a person to a tail by imputation."""
    if (edge & center).any():
        raise ValueError("The two measurement bands overlap")
    a, b = p.earlier, p.later
    selected = p.selected((edge[a] & center[b]) | (edge[b] & center[a]))
    result = dict(
        n=int(edge.sum()),
        deaths=int(frame.dead.to_numpy()[edge].sum()),
        middle_n=int(center.sum()),
        middle_deaths=int(frame.dead.to_numpy()[center].sum()),
        pairs=0,
        contributors=0,
        edge_contributors=0,
        estimates={},
        deltas={},
    )
    if selected is None:
        return result
    design = Cluster(frame, universe, selected)
    people = np.union1d(selected.earlier, selected.later)
    result.update(
        pairs=len(selected.w),
        contributors=len(people),
        edge_contributors=int(edge[people].sum()),
        earlier_deaths=len(np.unique(selected.earlier)),
        edge_died_first=design.estimate(selected, edge.astype(float)),
    )
    for k, v in scores.items():
        result["estimates"][k] = design.estimate(selected, v)
        if k == "shared":
            continue
        delta = design.diff(selected, v, scores["shared"])
        # No observed switches do not imply a zero population uncertainty.
        if delta["se"] <= 1e-12:
            delta.update(lo=None, hi=None)
        delta["changed_pairs"] = int(
            np.count_nonzero(selected.credits(v) != selected.credits(scores["shared"]))
        )
        result["deltas"][k] = delta
    return result


def tail_audit(model, frame, universe, data, pred):
    p = pairs(frame)
    updated = np.asarray(model.panels["small"]["beta"])
    original = np.asarray(model.panels["shared"]["beta"])
    cols = model.index("small")
    offset = 0
    out = {}
    for j in cols:
        feature = model.shape.features[j]
        right = offset + feature.basis.size
        matrix = data.smooth[:, model.shape.columns[j]]
        # Keep the other old contributions fixed to isolate just this change.
        one = pred["shared"] + matrix @ (updated[offset:right] - original[offset:right])
        scores = dict(small=pred["small"], shared=pred["shared"], one=one)
        offset = right
        z = data.raw_z[:, j]
        low, middle, high = zones(z, feature.basis.knots)
        if not np.array_equal(low | middle | high, data.observed[:, j]):
            raise ValueError("An estimated value entered an observed tail comparison")
        row = {
            label: contrast(frame, universe, p, edge, middle, scores)
            for label, edge in [("low", low), ("high", high)]
        }
        # Descriptive bands from the original post-release investigation.
        # These thresholds never feed into the spline or its tuning.
        if feature.key in (7, 53):
            a, b = (110, 130) if feature.key == 7 else (45, 55)
            center = (z >= feature.raw(a)) & (z < feature.raw(b))
            edge = z < feature.raw(90) if feature.key == 7 else z >= feature.raw(62.5)
            row["example"] = contrast(frame, universe, p, edge, center, scores)
        out[feature.key] = row
    if offset != len(updated) or offset != len(original):
        raise ValueError("Effect alignment failed")
    return out
