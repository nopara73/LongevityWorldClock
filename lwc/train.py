"""Tune, select and freeze the two sex-specific rankings. No audit outcomes are loaded for fitting."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from functools import lru_cache

import numpy as np

from .balance import AgeBalance
from .files import RESULTS, read_json, write_json
from .fit import BUDGET_TARGET, GRID, STRENGTHS, Learner
from .inputs import bill, panel_ids
from .rank import pairs, weights
from .reconstruct import hidden_edges
from .shapes import Training
from .splits import N_FOLDS, folds, sample

COMMON = {7, 20, 31, 87, 106, 118, 123, 958, 6638, 6639, 7052}
FAMILIES = ("primary", "common", "sensitivity")


def name(sex):
    return {1: "men", 2: "women"}[sex]


@lru_cache(maxsize=1)
def development():
    return sample("development", joint=True)[:2]


@lru_cache(maxsize=1)
def training_tests():
    from .eligibility import checked_gate

    return checked_gate()["tests"]


def pick(frame, values, keys, common):
    exists = values[keys].notna()
    keep = exists.all(axis=1) if common else exists.any(axis=1)
    return frame[keep], values.loc[keep, keys]


def prepare(sex, family, part=None):
    if family not in FAMILIES:
        raise ValueError(family)
    keys = panel_ids(training_tests(), sex)
    f, x = development()
    if family == "common":
        keys = [k for k in keys if k in COMMON]
    f, x = pick(f[f.sex.eq(sex)], x[f.sex.eq(sex)], keys, family == "common")
    mask = folds(f) != part if part is not None else np.ones(len(f), dtype=bool)
    train, val = f[mask], f[~mask]
    shape = Training.fit(train, x[mask], keys)
    trainpairs = pairs(train, adjustment="train")
    learner = Learner.build(shape, x[mask], trainpairs, guard=family != "sensitivity")
    testpairs = pairs(val, adjustment=trainpairs.adjustment) if len(val) else None
    test = shape.transform(x[~mask]) if len(val) else None
    return learner, testpairs, test, train


def tune_one(job):
    sex, family, part = job
    learner, p, test, _ = prepare(sex, family, part)
    q = list(range(len(learner.shape.keys)))
    scores = []
    for setting in GRID:
        beta = learner.smooth(q, setting)
        scores.append(p.c(test.smooth @ beta))
    linear = {}
    for kind in ("linear", "plain"):
        linear[kind] = [p.c(getattr(test, kind) @ learner.linear(q, s, kind)) for s in STRENGTHS]
    return dict(
        sex=sex,
        family=family,
        fold=part,
        pairs=len(p.w),
        weight=float(p.w.sum()),
        smooth=scores,
        **linear,
    )


def tasks(keep, parts):
    return [(s, f, j) for s in (1, 2) for f in FAMILIES if (s, f) not in keep for j in parts]


def tune(pool, keep=None):
    keep = keep or {}
    jobs = tasks(keep, range(N_FOLDS))
    records = []
    for r in pool.map(tune_one, jobs):
        records.append(r)
        print("Tuned", r["sex"], r["family"], r["fold"], flush=True)
    report = []
    for sex in [1, 2]:
        for family in FAMILIES:
            if (sex, family) in keep:
                report.append(keep[sex, family])
                continue
            runs = [r for r in records if r["sex"] == sex and r["family"] == family]
            res = dict(sex=sex, family=family, runs=runs)
            for kind, settings in [("smooth", GRID), ("linear", STRENGTHS), ("plain", STRENGTHS)]:
                c = np.average([r[kind] for r in runs], axis=0, weights=[r["weight"] for r in runs])
                choice = int(np.argmax(c))
                res[kind] = dict(setting=settings[choice], c=float(c[choice]), grid=c.tolist())
            report.append(res)
    write_json(
        RESULTS / "tuning.json",
        dict(smooth_settings=GRID, linear_settings=STRENGTHS, results=report),
    )
    return report


def setting(sex, family):
    records = read_json(RESULTS / "tuning.json")["results"]
    return next(r for r in records if r["sex"] == sex and r["family"] == family)


def diagnostics(sex, train, shape, data):
    keys = shape.keys
    write_json(RESULTS / f"factors-{name(sex)}.json", shape.geometry.summary(keys))
    edges = hidden_edges(
        data.mean.copy() if data.observed.all() else np.where(data.observed, data.mean, np.nan),
        train,
        weights(train),
        keys,
        679 + sex,
    )
    write_json(RESULTS / f"hidden-{name(sex)}.json", edges)


def recover_diagnostics(sex):
    f, x = development()
    keys = panel_ids(training_tests(), sex)
    f, x = pick(f[f.sex.eq(sex)], x[f.sex.eq(sex)], keys, False)
    shape = Training.fit(f, x, keys)
    diagnostics(sex, f, shape, shape.transform(x))


def develop_one(job):
    sex, family, part, *options = job
    omit_diagnostics = bool(options and options[0])
    tune = setting(sex, family)
    learner, p, test, train = prepare(sex, family, part)
    shape = learner.shape
    keys = shape.keys
    q = tuple(range(len(keys)))
    hp = tune["smooth"]["setting"]
    teacher = learner.smooth(q, hp)
    search, visited = learner.search(teacher, hp)
    scores = {}
    path = []
    for item in search:
        selected = item["subset"]
        if selected not in scores:
            fitted = teacher if selected == q else learner.smooth(selected, hp)
            if part is not None:
                pred = test.smooth[:, shape.indices(selected)] @ fitted
                scores[selected] = dict(
                    c=p.c(pred),
                    observed=int(test.observed[:, selected].all(axis=1).sum()),
                    estimated=float(1.0 - test.observed[:, selected].mean()),
                )
            else:
                scores[selected] = dict(beta=fitted.tolist())
        ids = [keys[i] for i in selected]
        path.append(
            dict(
                budget=item["budget"],
                projection=item["projection"],
                ids=ids,
                fields=bill(ids),
                **scores[selected],
            )
        )
    res = dict(sex=sex, family=family, fold=part, visited=visited, rows=path)
    if part is not None:
        res.update(weight=float(p.w.sum()), pairs=len(p.w), n=p.n)
    else:
        if family == "primary" and not omit_diagnostics:
            diagnostics(sex, train, shape, learner.data)
        res.update(train=learner.pairs.stats(train))
    return res


def summarize(fits):
    total = [s["weight"] for s in fits]
    sizes = [len(s["rows"]) for s in fits]
    if min(sizes) != max(sizes):
        raise ValueError("A fold does not support the same budget range")
    curve = []
    for j in range(sizes[0]):
        rows = [s["rows"][j] for s in fits]
        budgets = {row["budget"] for row in rows}
        if len(budgets) != 1:
            raise ValueError("Budgets differ")
        curve.append(
            dict(
                budget=rows[0]["budget"],
                c=float(np.average([v["c"] for v in rows], weights=total)),
                measured=sum(r["observed"] for r in rows),
                folds=rows,
            )
        )
    full = curve[-1]["c"]
    if full <= 0.5:
        raise ValueError("No full-model gain")
    for r in curve:
        r["retained"] = (r["c"] - 0.5) / (full - 0.5)
    targets = {
        str(p): next(r["budget"] for r in curve if r["retained"] >= p / 100) for p in (90, 95, 99)
    }
    first = next(r for r in curve if r["retained"] >= BUDGET_TARGET)
    return curve, first, targets


def serialize(shape, ids, beta):
    q = [shape.keys.index(i) for i in ids]
    start = 0
    terms = []
    for j in q:
        feature = shape.features[j]
        end = start + feature.basis.size
        terms.append(feature.export(np.array(beta[start:end])))
        start = end
    if start != len(beta):
        raise ValueError("Length of coefficient vector does not match formula")
    return terms


def finalize(job):
    sex, family, fits, final = job
    curve, chosen, targets = summarize(fits)
    tune = setting(sex, family)
    if abs(curve[-1]["c"] - tune["smooth"]["c"]) > 1.0e-8:
        raise ArithmeticError("Full-panel replay differs from tuning")
    selected = next(r for r in final["rows"] if r["budget"] == chosen["budget"])
    full = final["rows"][-1]
    ids = selected["ids"]
    learner, _, _, _ = prepare(sex, family, None)
    shape = learner.shape
    stability = []
    for i in shape.keys:
        count = sum(i in row["ids"] for row in chosen["folds"])
        stability.append(dict(metric=i, n=count, selected=i in ids))
    panels = {}
    for key, row in [("small", selected), ("full", full)]:
        q = [shape.keys.index(i) for i in row["ids"]]
        linear = {}
        for kind in ("linear", "plain"):
            strength = tune[kind]["setting"]
            linear[kind] = learner.linear(q, strength, kind).tolist()
        panels[key] = dict(ids=row["ids"], fields=row["fields"], beta=row["beta"], **linear)
        complete = learner.data.observed[:, q].all(axis=1)
        panels[key]["complete_train"] = int(complete.sum())
        panels[key]["estimated"] = float(1.0 - learner.data.observed[:, q].mean())
    report = dict(
        sex=sex,
        family=family,
        train=final["train"],
        n_candidates=final["visited"],
        thresholds=targets,
        chosen_budget=chosen["budget"],
        oof=chosen["c"],
        full_oof=curve[-1]["c"],
        stability=stability,
        curve=curve,
        development_path=final["rows"],
        panels=panels,
    )
    write_json(RESULTS / f"path-{family}-{name(sex)}.json", report)
    if family in ("primary", "common"):
        formula = dict(
            sex=sex, fields=bill(ids), family=family, terms=serialize(shape, ids, selected["beta"])
        )
        # Preserve the shared-penalty equations for paired comparisons.
        # The subsequent development-only curve fit writes the personal equations.
        label = "shared" if family == "primary" else family
        write_json(RESULTS / f"formula-{label}-{name(sex)}.json", formula)
    return dict(
        sex=sex,
        family=family,
        chosen=chosen["budget"],
        ids=ids,
        c=chosen["c"],
        full=curve[-1]["c"],
        retained=chosen["retained"],
        complete=panels["small"]["complete_train"],
    )


def replay_path(sex, family):
    """The full search stores each fold at every budget, even the rejected budgets."""
    report = read_json(RESULTS / f"path-{family}-{name(sex)}.json")
    runs = setting(sex, family)["runs"]
    if [r["fold"] for r in runs] != list(range(N_FOLDS)):
        raise ValueError("Incomplete fold path")
    fits = [
        dict(weight=r["weight"], rows=[point["folds"][r["fold"]] for point in report["curve"]])
        for r in runs
    ]
    final = dict(
        visited=report["n_candidates"], train=report["train"], rows=report["development_path"]
    )
    return sex, family, fits, final


def select(pool, keep=None, paths=(), geometry=()):
    keep = keep or {}
    ready = {*keep, *paths}
    jobs = [(s, f, j, s in geometry) for s, f, j in tasks(ready, [*range(N_FOLDS), None])]
    done = []
    for r in pool.map(develop_one, jobs):
        done.append(r)
        print("Search", r["sex"], r["family"], r["fold"], r["visited"], flush=True)
    finish = []
    for s in [1, 2]:
        for family in FAMILIES:
            if (s, family) in keep:
                continue
            if (s, family) in paths:
                finish.append(replay_path(s, family))
                continue
            inputs = [v for v in done if v["sex"] == s and v["family"] == family]
            finish.append((s, family, inputs[:-1], inputs[-1]))
    results = dict(keep)
    for v in pool.map(finalize, finish):
        print("Selected", v, flush=True)
        results[v["sex"], v["family"]] = v
    write_json(RESULTS / "selection.json", [results[s, f] for s in (1, 2) for f in FAMILIES])


def freeze_adjustment(keep=None):
    # Research-only weights for comparisons across the same held-out people.
    # Use one full development fit for every panel on a given test sample.
    f, x = development()
    models = dict(keep or {})
    for sex in (1, 2):
        if str(sex) in models:
            continue
        keys = panel_ids(training_tests(), sex)
        g, _ = pick(f[f.sex.eq(sex)], x[f.sex.eq(sex)], keys, False)
        models[str(sex)] = asdict(AgeBalance.fit(g))
    write_json(RESULTS / "age-adjustment.json", models)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--stage", choices=("all", "tune", "select"), default="all")
    args = parser.parse_args()
    freeze_adjustment()
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        if args.stage != "select":
            tune(pool)
        if args.stage != "tune":
            select(pool)


if __name__ == "__main__":
    main()
