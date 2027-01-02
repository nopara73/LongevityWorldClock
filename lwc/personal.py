"""Apply the development mixture without a participant's age or a local lab sample."""

from base64 import b64decode

import numpy as np

from studies.reconstruction.age_bias import years
from studies.reconstruction.alternatives import Mixture, posterior
from studies.reconstruction.paired import enforce
from studies.reconstruction.profiles import Marginal
from studies.reconstruction.unified import ORDER, Transfer, _propose, derive

from .combined import scale


def reconstruct(payload, keys, readings):
    cols = payload["columns"]
    names = payload["fields"]
    laws = {
        (k, "reference"): Marginal(**{name: np.array(v) for name, v in law.items()})
        for k, law in zip(cols, payload["marginal"], strict=True)
    }
    mixture = Mixture(*(np.asarray(payload[k]) for k in ("probability", "center", "covariance")))
    fit = Transfer(
        keys,
        cols,
        laws,
        dict.fromkeys(cols, "reference"),
        None,
        np.asarray(payload["trend"]),
        None,
        None,
    )
    given = {k: readings[name] for k, name in zip(cols, names, strict=True) if name in readings}
    lymph = readings.get("lymphocytes")
    if lymph is not None:
        if 108 in given and 1022 not in given:
            given[1022] = 100 * lymph / given[108]
        elif given.get(1022, 0) > 0 and 108 not in given:
            given[108] = 100 * lymph / given[1022]
    known = [k for k in cols if k in given]
    missing = [k for k in cols if k not in given]
    z = np.array([[laws[k, "reference"].normal(given[k]) if k in known else np.nan for k in cols]])
    steps, nodes = payload["steps"], payload["nodes"]
    ages, ix, components = posterior(
        fit, mixture, np.repeat(payload["ages"], payload["counts"]), z, steps
    )
    grid = {k: np.full((steps, nodes), given.get(k, np.nan), float) for k in cols}
    for j in np.unique(ix):
        rows = np.flatnonzero(ix[0] == j)
        if not missing:
            break
        draws = _propose(
            components[j],
            "reference",
            "reference",
            known,
            missing,
            np.tile(z[np.isfinite(z)], (len(rows), 1)),
            ages[0, rows],
            {k: np.full(len(rows), v) for k, v in given.items()},
            nodes,
        )
        for k, values in draws.items():
            grid[k][rows] = values
    pattern = payload["patterns"].get(",".join(map(str, missing)))
    if pattern:
        for k in missing:
            order = np.array(
                [
                    np.frombuffer(b64decode(payload["orders"][i]), dtype="uint8")
                    for i in pattern[str(k)]
                ]
            )
            grid[k] = np.take_along_axis(np.sort(grid[k], axis=1), order, axis=1)
        for (a, b), strict in ORDER.items():
            if a in missing and b in missing:
                enforce(grid[a], grid[b], strict)
        if 474 in missing and 28 in missing:
            enforce(grid[474], grid[28] * 10 / np.pi, True)
    if lymph is not None:
        if 1022 in missing:
            grid[1022] = 100 * lymph / grid[108]
        grid[972] = np.full((steps, nodes), lymph)
    out = derive("A", grid, keys)
    if lymph is not None:
        out[972] = np.where((grid[108] >= lymph) & (grid[1022] <= 100), lymph, np.nan)
    return out, ("adjusted" if pattern else "mixture" if len(missing) > 1 else "unnecessary")


def personal(model, readings, values):
    terms = model["terms"]
    keys = [t["metric"] for t in terms if t["final_coefficient"] > 0]
    known = np.isfinite(values)
    direct = np.array([t["final_coefficient"] > 0 for t in terms])
    if known[direct].all():
        generated, method = {}, "complete"
    else:
        generated, method = reconstruct(model["reconstruction"], keys, readings)
    size = model["reconstruction"]["steps"] * model["reconstruction"]["nodes"] if generated else 1
    parts = np.empty((size, len(terms)))
    for j, t in enumerate(terms):
        if not direct[j]:
            parts[:, j] = 0.0
            continue
        x = values[j] if known[j] else generated[t["metric"]].ravel()
        parts[:, j] = np.interp(x, t["x"], t["y"])
    valid = np.isfinite(parts).all(axis=1)
    if not valid.any():
        raise ValueError("No compatible complete profile for these readings")
    parts = parts[valid]
    scores = parts.sum(1)
    ages = years(scale(model), scores)
    mean = parts.mean(0)
    mean[known] = parts[0, known]
    return dict(
        score=float(mean.sum()),
        years=float(ages.mean()),
        sd=float(scores.std()),
        score_range=np.quantile(scores, [0.025, 0.975], method="hazen").tolist(),
        year_range=np.quantile(ages, [0.05, 0.95], method="hazen").tolist(),
        profiles=len(scores),
        pairing=method,
        known=int(known[direct].sum()),
        contributions=mean.tolist(),
    )
