"""Optional bounded-error implementation of the full logistic objective."""

import ctypes
import os
from functools import lru_cache

import numpy as np
from scipy.special import expit


@lru_cache(maxsize=1)
def native():
    file = os.environ.get("LWC_RISK_LIBRARY")
    if not file:
        return None
    if not os.path.isabs(file):
        raise ValueError("Expected an absolute path to a locally built library")
    func = ctypes.CDLL(file).paired_loss
    f = np.ctypeslib.ndpointer(dtype=np.float64, ndim=1, flags="C_CONTIGUOUS")
    i = np.ctypeslib.ndpointer(dtype=np.int32, ndim=1, flags="C_CONTIGUOUS")
    func.argtypes = [ctypes.c_int64, i, i, f, f, f, f]
    func.restype = ctypes.c_double
    x = np.arange(-512, 513, dtype=float) / 32
    p = expit(x)
    d = p * (1 - p)
    table = np.column_stack(
        [
            np.logaddexp(0, x),
            p,
            d / 2,
            d * (1 - 2 * p) / 6,
            d * (1 - 6 * d) / 24,
            d * (1 - 2 * p) * (1 - 12 * d) / 120,
            d * (1 - 30 * d + 120 * d * d) / 720,
        ]
    )
    return func, table.ravel()


def loss(scores, pairs, weights):
    if not (len(pairs.earlier) == len(pairs.later) == len(weights) and len(scores) == pairs.n):
        raise ValueError("Mismatched score or pair dimensions")
    f, table = native()
    v = np.zeros_like(scores)
    return f(len(weights), pairs.earlier, pairs.later, weights, scores, table, v), v
