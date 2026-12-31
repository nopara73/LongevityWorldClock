"""Reorder possible readings within each person using jointly observed panel ranks.

Use a single template for the entire missing set. Indices from independent
templates must never be zipped across panels.
"""

import numpy as np
import pandas as pd

from .inputs import label
from .profiles import grid
from .unified import ORDER, _screen, derive, ingredients


def donor_ranks(model, train, values, hidden):
    """Construct two templates, one from readings and one from their residuals."""
    if not train.partition.eq("development").all() or not train.index.equals(values.index):
        raise ValueError("Templates require aligned development participants")
    targets = [k for k in ingredients(model.keys) if k in hidden]
    if len(targets) < 2 or not set(targets) <= set(model.columns):
        return {}
    use = values[targets].notna().all(axis=1)
    donors = train.loc[use].sort_index()
    if len(donors) < 2:
        return {}
    # Put each reading on its own procedure's scale. Keep distinct upper ranks.
    z = pd.DataFrame(np.nan, index=donors.index, columns=model.columns)
    raw = values.loc[donors.index, model.columns]
    for (wave, source), ix in donors.groupby(["wave", "source"]).groups.items():
        for k in z:
            law = model.laws.get(label(wave, source, k))
            if law is None:
                continue
            a = raw.loc[ix, k].to_numpy()
            z.loc[ix, k] = np.interp(a, law.values, law.z) if k in targets else law.normal(a)
    z = z.dropna(subset=targets)
    if len(z) < 2 or (z[targets].nunique() < 2).any():
        return {}
    known = [k for k in model.columns if k not in hidden]
    visible = z[known].notna().to_numpy()
    masks, inverse = np.unique(visible, axis=0, return_inverse=True)
    residual = np.empty((len(z), len(targets)))
    for i, mask in enumerate(masks):
        ix = np.flatnonzero(inverse.ravel() == i)
        active = [k for k, seen in zip(known, mask, strict=True) if seen]
        block = z.iloc[ix]
        mu, lower = model.latent(
            active,
            targets,
            block[active].to_numpy(),
            donors.loc[block.index, "exam_age"].to_numpy(),
        )
        residual[ix] = (block[targets].to_numpy() - mu) / np.linalg.norm(lower, axis=1)
    return {
        "observed": z[targets],
        "residual": pd.DataFrame(residual, index=z.index, columns=targets),
    }


def template_orders(ranks, rows, nodes):
    """Stratify on the first input and rotate the same joint donor rows deterministically."""
    n = len(ranks)
    # Break between-person ties separately for each input.
    breaks = grid(len(ranks.columns), max(4, 1 << (n - 1).bit_length()))[0][:n]
    rank = np.lexsort((breaks, ranks.to_numpy()), axis=0).argsort(axis=0)
    u = grid(1, nodes)[0].ravel()
    shift = np.asarray(rows)[:, None] * ((np.sqrt(5) - 1) / 2)
    index = np.floor((np.arange(nodes)[None, :] + ((u + shift) % 1)) * n / nodes).astype(int)
    take = rank[:, 0].argsort()[index]
    # A small donor set may supply the same row several times.
    for j, k in enumerate(ranks):
        yield k, rank[take, j].argsort(axis=1, kind="stable").argsort(axis=1)


def enforce(low, high, strict):
    """Assign the tightest upper bounds first. Exchange values only on a violation."""
    bad = (low >= high if strict else low > high).any(axis=1)
    if not bad.any():
        return
    a = low[bad]
    b = high[bad]
    order = b.argsort(axis=1, kind="stable")
    a = np.take_along_axis(a, order, axis=1)
    b = np.take_along_axis(b, order, axis=1)
    for j in range(a.shape[1]):
        invalid = a[:, j] >= b[:, j] if strict else a[:, j] > b[:, j]
        if not invalid.any():
            continue
        later = a[invalid, j:]
        limit = b[invalid, j, None]
        eligible = later < limit if strict else later <= limit
        if not eligible.any(axis=1).all():
            raise ValueError("Original readings cannot meet the ordering constraint")
        # Use the largest feasible reading to minimize the change in rank.
        other = j + np.where(eligible, later, -np.inf).argmax(axis=1)
        a[invalid, j], a[invalid, other] = a[invalid, other], a[invalid, j]
    low[bad] = np.take_along_axis(a, order.argsort(axis=1), axis=1)


def reorder(ranks, rows, original, wave, keys):
    """Every underlying list is a permutation. Calculations follow their ingredients."""
    if set(ranks.columns) != set(ingredients(keys)):
        raise ValueError("A template must supply every input of one hidden panel")
    inputs = permute_inputs(ranks, rows, {k: original[k] for k in ranks})
    return derive(wave, inputs, keys)


def permute_inputs(ranks, rows, original):
    """Only move missing values. Observed bounds still apply to every profile."""
    nodes = original[ranks.columns[0]].shape[1]
    if not all(np.isfinite(original[k]).all() for k in ranks):
        raise ValueError("Cannot reorder an unsupported input")
    inputs = dict(original)
    for k, order in template_orders(ranks, rows, nodes):
        inputs[k] = np.take_along_axis(np.sort(original[k], axis=1), order, axis=1)
    for (lo, hi), strict in ORDER.items():
        if lo in ranks and hi in ranks:
            enforce(inputs[lo], inputs[hi], strict)
    if 28 in ranks and 474 in ranks:
        enforce(inputs[474], inputs[28] * 10 / np.pi, True)
    if any(x.any() for x in _screen(inputs, set(ranks)).values()):
        raise ValueError("Incompatible readings in a profile")
    for k in ranks:
        if not np.array_equal(np.sort(inputs[k], axis=1), np.sort(original[k], axis=1)):
            raise ValueError("An underlying distribution changed")
    return inputs


class AdjustedPairing:
    """One training split, one pattern per joint gap, one audit row per person."""

    def __init__(self, model, train, donors, people, hidden=()):
        if (
            not train.index.equals(donors.index)
            or not train.partition.eq("development").all()
            or train.sex.nunique() != 1
            or not people.sex.eq(train.sex.iloc[0]).all()
        ):
            raise ValueError("Expected aligned development donors of the same sex")
        self.model, self.train, self.donors = model, train, donors
        self.hidden = set(hidden)
        self.inputs = ingredients(model.keys)
        # Index donor coverage once, including rare patterns. Only actual joint
        # observations qualify, never an estimate made by the reconstruction.
        self.observed = {k: donors[k].notna().to_numpy() for k in self.inputs}
        self.templates = {}
        self.positions = people.index.argsort().argsort()
        self.reason = np.full(len(people), "", dtype=object)
        self.count = np.zeros(len(people), dtype=int)
        self.size = np.zeros(len(people), dtype=int)

    def template(self, targets):
        if targets in self.templates:
            return self.templates[targets]
        eligible = np.logical_and.reduce([self.observed[k] for k in targets])
        if not set(targets) <= set(self.model.columns):
            result = ("unsupported", None)
        elif eligible.sum() < 2:
            result = ("no_joint_sample", None)
        else:
            ix = np.flatnonzero(eligible)
            ranks = donor_ranks(
                self.model, self.train.iloc[ix], self.donors.iloc[ix], self.hidden.union(targets)
            ).get("residual")
            result = ("adjusted", ranks) if ranks is not None else ("no_usable_ranks", None)
        self.templates[targets] = result
        return result

    def apply(self, rows, data, missing):
        """All rows here share the same missing inputs, including natural gaps."""
        if (self.reason[rows] != "").any():
            raise ValueError("Participant already paired")
        targets = tuple(k for k in self.inputs if k in missing)
        self.size[rows] = len(targets)
        if len(targets) < 2:
            self.reason[rows] = "unnecessary"
            return data
        reason, ranks = self.template(targets)
        self.reason[rows] = reason
        if ranks is None:
            return data
        ok = np.logical_and.reduce([np.isfinite(data[k]).all(axis=1) for k in targets])
        self.reason[rows[~ok]] = "incomplete_input"
        if not ok.any():
            return data
        self.count[rows[ok]] = len(ranks)
        if ok.all():
            return permute_inputs(ranks, self.positions[rows], data)
        paired = permute_inputs(
            ranks, self.positions[rows[ok]], {k: v[ok] for k, v in data.items()}
        )
        result = dict(data)
        for k in targets:
            result[k] = data[k].copy()
            result[k][ok] = paired[k]
        return result

    def audit(self, people):
        if (self.reason == "").any():
            raise ValueError("Unaccounted pairing decision")
        return pd.DataFrame(
            dict(method=self.reason, missing_inputs=self.size, joint_donors=self.count),
            index=people.index,
        )
