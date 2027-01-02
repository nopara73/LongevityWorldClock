"""Assemble quantifiable score profiles and preserve the underlying equivalence of measures."""

import argparse
import json
from pathlib import Path

import numpy as np

from research.results import bh
from research.review import compact

from .corpus import HERE, rows
from .identities import MERGES, active
from .reviewer import freeze, key


def original():
    """The released fits and frozen requests include the pre-merge comparisons."""
    return json.loads((HERE.parent / "results/screening.json").read_text("utf8"))["tests"]


def tests():
    records = active(original())
    # Keep each canonical test's original observations, search and null shuffles.
    # Only the membership of the two multiple-testing families changed.
    from .retests import available

    eligible = available({r["metric"] for r in records})
    for r in records:
        r.update(retested=r["metric"] in eligible, predicts=False, pass13=False, q=None, mc=[])
    bh([r for r in records if r["retested"]])
    by_pair = {key(r): r for r in records}
    assert len(by_pair) == len(records)
    return by_pair


def archived_curves():
    """Only used to verify the full pre-merge review."""
    return {key(r): r for r in rows(HERE / "curves.jsonl") if r["metric"] in MERGES}


def transform(x, s):
    return 64 + 12 * (s - 1) - 20 / np.asarray(x)


def relative_fat(parent):
    """One-to-one re-expression, not a second fit. Map the density bin edges too."""
    r = parent.copy()
    r.update(metric=6636, shared=31)
    sex = r["sex"]
    x = np.asarray(parent["x"])
    a, b = parent["measured"]
    j = int(np.searchsorted(x, 20 / (64 + 12 * (sex - 1)), side="right"))
    assert j <= a
    r["measured"] = [a - j + 1, b - j + 1]
    r["x"] = [0.0, *transform(x[j:], sex).tolist()]
    for col in ("mean", "score", "se"):
        r[col] = [float(np.interp(20 / (64 + 12 * (sex - 1)), x, parent[col])), *parent[col][j:]]
    r["minimum"] = transform(r["minimum"], sex).tolist()
    r["edges"] = transform(np.linspace(*parent["limits"], 49), sex).tolist()
    r["limits"] = transform(parent["limits"], sex).tolist()
    return r


def load(path, all_tests):
    curves = {}
    for pair, t in sorted((key(r), r) for r in original()):
        k, s = pair
        if not t["winning"] or (not all_tests and not t["predicts"]):
            continue
        if t.get("shared"):
            assert (k, t["shared"]) == (6636, 31)
            r = relative_fat(curves[31, s])
        else:
            r = json.loads((path / f"{k}-{s}.json").read_text("utf8"))
        assert key(r) == pair and r["month"] == t["winning"]["month"]
        curves[pair] = r
    return curves


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("cache", type=Path)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    curves = load(args.cache, args.all)
    freeze(curves)
    if args.all:
        (HERE / "curves.jsonl").write_text(
            "".join(compact(r) + "\n" for r in curves.values()), "utf8", newline="\n"
        )


if __name__ == "__main__":
    main()
