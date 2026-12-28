"""Tune linear comparators on the same fixed inputs, using development data alone."""

import argparse
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from .files import RESULTS, read_json, write_json
from .fit import STRENGTHS
from .train import N_FOLDS, name, prepare


def controls(job):
    sex, family, fold = job
    spec = read_json(RESULTS / f"path-{family}-{name(sex)}.json")
    ids = spec["panels"]["small"]["ids"]
    learner, p, test, _ = prepare(sex, family, fold)
    q = [learner.shape.keys.index(k) for k in ids]
    v = dict(sex=sex, family=family, fold=fold, ids=ids, weight=float(p.w.sum()))
    for kind in ("plain", "linear"):
        v[kind] = [p.c(getattr(test, kind)[:, q] @ learner.linear(q, s, kind)) for s in STRENGTHS]
    return v


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    run(args.workers)


def run(workers, keep=None):
    keep = keep or {}
    comb = [(s, f) for s in (1, 2) for f in ("primary", "common")]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        records = list(
            pool.map(
                controls, [(s, f, j) for s, f in comb if (s, f) not in keep for j in range(N_FOLDS)]
            )
        )
    results = []
    for s, f in comb:
        if (s, f) in keep:
            results.append(keep[s, f])
            continue
        rows = [v for v in records if v["sex"] == s and v["family"] == f]
        summary = dict(sex=s, family=f, ids=rows[0]["ids"])
        learner, _, _, _ = prepare(s, f, None)
        q = [learner.shape.keys.index(k) for k in summary["ids"]]
        for kind in ("plain", "linear"):
            c = np.average([r[kind] for r in rows], axis=0, weights=[r["weight"] for r in rows])
            s0 = STRENGTHS[np.argmax(c)]
            summary[kind] = dict(
                strength=s0, c=c.tolist(), beta=learner.linear(q, s0, kind).tolist()
            )
        results.append(summary)
    write_json(RESULTS / "controls.json", dict(settings=STRENGTHS, results=results))


if __name__ == "__main__":
    main()
