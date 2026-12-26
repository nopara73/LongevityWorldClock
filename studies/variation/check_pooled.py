"""Verify elapsed days, ties and Step 14 p-values by reranking each reduced sample."""

import argparse
from pathlib import Path

import numpy as np
from scipy.stats import t

from . import grip, keep, pooled
from .check_first_pass import fixed
from .files import verify
from .first_pass import development
from .pairs import repeated


def retest_days(path):
    """Verify all valid lags against the CDC fixed-width records."""

    def valid(name, start, end):
        dates = fixed(path / (name + ".dat"), start, end)
        return {k: v for k, v in dates.items() if 1 <= v <= 52}

    lab = valid("labse", 9, 10)
    exam = valid("examse", 3727, 3729)
    if not (len(lab) == 1726 and lab == valid("lab2se", 9, 10) and lab.items() <= exam.items()):
        raise ValueError("Reconcile the three Second Exam dates")
    return exam


def tie_groups(x):
    """Reconstruct equal values from the observed gaps at binary precision."""
    v, inverse = np.unique(x, return_inverse=True)
    steps = np.spacing(np.abs(v))
    tied = np.diff(v) <= 4 * np.maximum(steps[:-1], steps[1:])
    groups = np.r_[0, np.cumsum(~tied)]
    return groups[inverse].reshape(x.shape), int(tied.sum())


def concordance(x):
    """Two direct midranks on the same reference, then the covariance formula."""
    v = np.sort(x.ravel())
    a, b = (v.searchsorted(x, "left") + v.searchsorted(x, "right")) / 2
    matrix = np.cov(a, b)
    return 2 * matrix[0, 1] / (np.trace(matrix) + (a.mean() - b.mean()) ** 2)


def direct(x):
    n = x.shape[1]
    estimate = concordance(x)
    deleted = np.array([concordance(np.delete(x, i, axis=1)) for i in range(n)])
    return estimate, deleted


def check_workbook(observed, expected):
    """Allow for rounding differences in distribution functions across platforms."""
    if isinstance(observed, dict):
        if observed.keys() != expected.keys():
            raise ValueError("Check the protocols in the workbook")
        for key in observed:
            check_workbook(observed[key], expected[key])
    else:
        np.testing.assert_allclose(observed, expected, rtol=1e-9, atol=1e-14)


def compare(data, path, external):
    """Relink the visits and recheck every eligible period without the batched code."""
    verify(path)
    dates = retest_days(path)
    study = development()
    second, days = repeated(path, study)
    observed = np.array([dates[k] for k in second.index])
    np.testing.assert_array_equal(observed, days.loc[second.index])
    split = int(np.median(observed))
    if pooled.reference(observed) != data["reference"]:
        raise ValueError("Unexpected return dates")
    p = {}
    ties = 0
    for k, row in data["evidence"].items():
        if k in pooled.GRIP:
            continue
        if k not in study.values or k not in second:
            if row:
                raise ValueError("Result without measurements")
            continue
        first = study.values[k].reindex(second.index)
        ix = first.notna() & second[k].notna()
        if not ix.any():
            if row:
                raise ValueError("Missing matches")
            continue
        x, count = tie_groups(np.stack([first[ix], second.loc[ix, k]]))
        ties += count
        lag = observed[ix]
        tail = []
        for window, take in (("early", lag <= split), ("late", lag > split)):
            c, reps = direct(x[:, take])
            df = int(take.sum()) - 1
            se = np.arctanh(reps).std() * np.sqrt(df)
            prob = t.sf((np.arctanh(c) - np.arctanh(0.5)) / se, df)
            fit = row[window]["rank"]
            np.testing.assert_allclose(
                [c, se, prob], [fit["agreement"], fit["se_z"], fit["p"]], rtol=1e-9, atol=1e-14
            )
            tail.append(prob)
        p[k] = max(tail)
    rows = keep.validate(data)
    order = sorted(p, key=p.get)
    raw = [min(1, len(data["evidence"]) * p[k] / j) for j, k in enumerate(order, 1)]
    q = dict(zip(order, np.minimum.accumulate(raw[::-1])[::-1], strict=True))
    for label in rows:
        k = label["key"]
        result = label["q"]["primary"]
        if k in q:
            np.testing.assert_allclose(q[k], result, rtol=1e-9, atol=1e-14)
        elif result is not None:
            raise ValueError("Unmatched joint p-value")
        if (label["decision"] == "keep") != (q.get(k, 1) <= 0.05):
            raise ValueError("Unexpected decision")
    if ties != 298:
        raise ValueError("Revisit the precision of derived measurements")
    hands, dominant = grip.analyze(external, split, int(observed.max()))
    for k, x in hands.items():
        check_workbook(x, data["evidence"][k])
    check_workbook(dominant, data["dominant"])
    check_workbook(grip.leg_check(external), data["leg"])
    print(f"Checked {len(p) * 2} period tests, {ties} numerical ties and {len(rows)} decisions.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nhanes", type=Path)
    parser.add_argument("external", type=Path)
    args = parser.parse_args()
    compare(keep.load(), args.nhanes, args.external)
