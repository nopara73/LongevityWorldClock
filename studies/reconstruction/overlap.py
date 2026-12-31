"""Step 18 for the next build. The released clocks retain their original estimators."""

import numpy as np
import pandas as pd

from lwc.combined import grid
from lwc.reconstruct import complete, detrend, pairwise

from .cohort import features
from .inputs import bases, label
from .joint import JointModel
from .stress import qualified


def fill_gaps(measured, counts):
    """Only missing pairs may take values from the shared-predictor fit."""
    missing = counts == 0
    if not np.array_equal(missing, np.isnan(measured)):
        raise ValueError("Undefined correlation despite joint observations")
    if not missing.any():
        return measured.copy()
    known = (~missing).astype(int)
    if ((known @ known.T)[missing] == 0).any():
        raise ValueError("No shared predictor for a missing pair")
    # Reconciliation inside complete() can move observed entries. Step 18 uses
    # squared pairwise correlations, so it does not require a covariance matrix.
    return np.where(missing, complete(measured, counts), measured)


def overlap(frame, scores, measured):
    """Return score correlations and joint observation counts in the panel's order.

    One development row per person. The boolean mask must certify each procedure
    and every underlying input, even where scores also contain estimates.
    """
    JointModel._development(frame, scores)
    if (
        not scores.index.is_unique
        or not scores.columns.is_unique
        or frame.sex.nunique() != 1
        or frame.sex.isna().any()
        or not scores.columns.equals(measured.columns)
        or not scores.index.equals(measured.index)
        or not measured.dtypes.eq(bool).all()
    ):
        raise ValueError("Expected one sex, unique rows and an aligned measurement mask")
    x = scores.where(measured).to_numpy(float)
    if not np.array_equal(np.isfinite(x), measured.to_numpy()):
        raise ValueError("Missing score for a measured term")
    unit = np.ones(len(frame))
    observed, _, counts = pairwise(detrend(x, frame, unit, True), unit)
    result = fill_gaps(observed, counts)
    keys = scores.columns
    return pd.DataFrame(result, keys, keys), pd.DataFrame(counts, keys, keys)


def from_records(frame, readings, keys):
    """Use the qualified store and the fixed curves for one development split."""
    scores = pd.DataFrame(np.nan, index=frame.index, columns=keys)
    JointModel._development(frame, scores)
    sex = int(frame.sex.iloc[0])
    # Retain the same protocol support as the profile comparison. A procedure
    # with a single observed value cannot establish within-procedure variation.
    inputs = features(frame, readings, keys)
    usable = set(inputs.columns[inputs.nunique() >= 2])
    curves = {k: grid(k, sex) for k in keys}
    for _, group in frame.groupby(["wave", "source"]):
        w, s, available, values = qualified(readings, group, keys)
        for k in available:
            leaves = bases(w, k)
            if any(label(w, s, b) not in usable for b in leaves):
                continue
            valid = values[k].notna() & values[list(leaves)].notna().all(axis=1)
            if k in (7, 8) and 7 in available and 8 in available:
                valid &= ~(values[8] >= values[7])
            if k == 2719:
                valid &= values[97] < 400
            v = values.loc[valid, k]
            scores.loc[v.index, k] = np.interp(v, *curves[k])
    return overlap(frame, scores, scores.notna())
