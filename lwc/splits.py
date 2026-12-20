"""Participant-level partitions are deterministic and never use outcomes."""

from hashlib import sha256

import numpy as np
import pandas as pd

from .measure import load

PANEL_WAVES = ("III", *"ABCDEFGHIJ")
LATER = ("I", "J")
N_FOLDS = 5


def key(uid, salt="boundary1"):
    return int.from_bytes(sha256(f"lwc:{salt}:{uid}".encode("ascii")).digest()[:8], "big")


def partition(frame):
    if frame.index.has_duplicates or frame.index.hasnans:
        raise ValueError("Records must be uniquely identified")
    number = np.array([key(v) for v in frame.index], dtype=np.uint64)
    # The wave-specific ID is unique before any assay joins.
    holdout = number % 10 < 3
    labels = np.where(frame.wave.isin(LATER), "later", np.where(holdout, "audit", "development"))
    return pd.Series(labels, index=frame.index)


def folds(frame):
    return np.array([key(v, "fold1") % N_FOLDS for v in frame.index])


def sample(part="development", sex=None, joint=False):
    frame, x, w = load()
    if part not in ("development", "audit", "later", "coverage"):
        raise ValueError(part)
    keep = partition(frame).eq(part) if part != "coverage" else frame.sex.notna()
    if sex is not None:
        keep &= frame.sex.eq(sex)
    if joint:
        keep &= frame.wave.isin(PANEL_WAVES) & frame.dead.notna() & frame.months.notna()
    return frame[keep].copy(), x[keep].copy(), w[keep].copy()
