"""Search all single-turn modes with the posterior precision as metric.
A relaxed fit bounds the cost for each remaining interval of possible splits.
"""

import heapq

import numpy as np
from scipy.linalg import cho_factor, cho_solve


def simplex(M, h, lo, hi, old=None, tol=1e-8):
    # Rows <lo must be <=0, rows >=hi must be >=0, remaining rows free.
    # alpha maximizes -2*alpha.h-alpha.M.alpha for multipliers of these signs.
    n = len(h)
    sign = np.empty(n)
    sign[:lo] = -1.0
    sign[lo:hi] = 0.0
    sign[hi:] = 1.0
    if old is None:
        x = np.zeros(n)
        active = []
    else:
        x = old.copy()
        active = list(np.flatnonzero(x))
    for it in range(4 * n + 100):
        a = np.asarray(active, dtype=int)
        if len(a):
            B = M[np.ix_(a, a)]
            w = cho_solve(cho_factor(B, check_finite=False), -h[a], check_finite=False)
            bad = w * sign[a] <= 0.0
            if np.any(bad):
                c = x[a][bad]
                frac = c / (c - w[bad])
                f = np.argmin(frac)
                d = frac[f]
                which = a[bad][f]
                x[a] += d * (w - x[a])
                x[which] = 0
                active.remove(which)
                continue
            x[a] = w
            grad = h + x[a] @ M[a]
        else:
            grad = h.copy()
        v = grad * sign
        j = np.argmin(v)
        if v[j] >= -tol:
            assert np.min(x * sign) >= 0 and np.max(abs(grad[a]), initial=0) < tol
            return -x @ h, x, grad
        assert j not in active, (it, v[j])
        active.append(j)
    raise AssertionError("active set did not converge")


def search(M, h, tol=1e-8):
    # Every admissible split in [lo,hi] obeys the common restrictions.
    n = len(h)
    q = [(0.0, 0, n, np.zeros(n), h)]
    solves = 1
    while q:
        score, lo, hi, x, g = heapq.heappop(q)
        positive = np.flatnonzero(g[lo:hi] > tol)
        negative = np.flatnonzero(g[lo:hi] < -tol)
        a = lo + negative[-1] + 1 if len(negative) else lo
        b = lo + positive[0] if len(positive) else hi
        if a <= b:
            assert max(g[:a], default=0) <= tol and min(g[a:], default=0) >= -tol
            return score, a, x, g, solves
        j = (a + b - 1) // 2
        for left, right in [(lo, j), (j + 1, hi)]:
            value, alpha, d = simplex(M, h, left, right, x, tol)
            assert value >= score - 1e-7
            solves += 1
            heapq.heappush(q, (value, left, right, alpha, d))
