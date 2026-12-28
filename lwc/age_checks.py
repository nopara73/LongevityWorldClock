"""Age-only controls for the ranking analysis.

Run after the model lock. These diagnoses cannot select an input or a
curve. The matched comparison is reported only to distinguish protocols.
"""

import numpy as np

from .audit import Model
from .balance import AgeBalance
from .files import RESULTS, read_json, write_json
from .incidence import exam_age
from .lock import verify
from .rank import Cluster, pairs, weights
from .splits import folds, sample
from .train import name, pick


def negative_controls(f):
    a = exam_age(f)
    return dict(age=a, quadratic=(a - 45) ** 2, cyclic=np.sin(a / 5))


def cv_indices(model):
    res = []
    adjustment = []
    tr = model.train
    fold = folds(tr)
    for k in range(5):
        g = tr[fold == k]
        adj = AgeBalance.fit(tr[fold != k])
        adjustment.append(adj)
        p = pairs(g, adjustment=adj)
        z = negative_controls(g)
        w = weights(g)
        raw = w[p.earlier] * w[p.later]
        row = dict(
            fold=k,
            pairs=len(p.w),
            mass=p.w.sum(),
            raw_mass=raw.sum(),
            raw=float(raw @ p.credits(z["age"]) / raw.sum()),
        )
        row.update({j: p.c(v) for j, v in z.items()})
        res.append(row)
    overall = {
        key: float(
            np.average(
                [r[key] for r in res],
                weights=[r["raw_mass" if key == "raw" else "mass"] for r in res],
            )
        )
        for key in ("raw", "age", "quadratic", "cyclic")
    }
    return dict(overall=overall, folds=res), adjustment


def by_wave(f, universe, primary, estimates):
    """Keep individual study deviations visible even when the pooled C is 0.5."""
    output = []
    for label, g in f.groupby("wave", sort=True):
        p = pairs(g, adjustment=primary.adjustment)
        if p is None:
            continue
        controls = negative_controls(g)
        unit = Cluster(g, universe, p)
        w = weights(g)
        raw = w[p.earlier] * w[p.later]
        output.append(
            dict(
                wave=str(label),
                **p.stats(g),
                mass=float(p.w.sum()),
                raw=float(raw @ p.credits(controls["age"]) / raw.sum()),
                adjusted={k: unit.estimate(p, v) for k, v in controls.items()},
            )
        )
    if sum(row["pairs"] for row in output) != len(primary.w):
        raise ArithmeticError("The wave groups must partition the comparison pairs")
    for key in ("age", "quadratic", "cyclic"):
        mean = np.average(
            [row["adjusted"][key]["c"] for row in output],
            weights=[row["mass"] for row in output],
        )
        if not np.isclose(mean, estimates[key]["c"], rtol=0, atol=1e-12):
            raise ArithmeticError("Wave controls did not reproduce the pooled estimate")
    return output


def evaluation(model, split, adjustment):
    """Perturb training only, keeping the tested scores and population fixed."""
    sex = model.sex
    f, x, _ = sample(split, sex, joint=True)
    g, v = pick(f, x, model.shape.keys, False)
    z = model.scores(model.shape.transform(v))["smooth"]
    control = negative_controls(g)
    p = pairs(g)
    unit = Cluster(g, f, p)
    adj = {label: unit.estimate(p, val) for label, val in {**control, "clock": z}.items()}
    target = read_json(RESULTS / f"audit-{name(sex)}.json")[split]["all"]
    if len(p.w) != target["pairs"] or not np.isclose(
        adj["clock"]["c"], target["estimates"]["small"]["c"], atol=1e-11, rtol=0
    ):
        raise ArithmeticError("The control must reproduce the primary evaluation")
    w = weights(g)
    raw = w[p.earlier] * w[p.later]
    naive = float(raw @ p.credits(control["age"]) / raw.sum())
    p0 = pairs(g, adjustment="historical")
    original = Cluster(g, f, p0).estimate(p0, z)
    vary = []
    for k, fit in enumerate(adjustment):
        q = pairs(g, adjustment=fit)
        vary.append(dict(omitted_fold=k, age=q.c(control["age"]), clock=q.c(z)))
    return dict(
        **p.stats(g),
        age_raw=naive,
        adjusted=adj,
        waves=by_wave(g, f, p, adj),
        refits=vary,
        matched=dict(**p0.stats(g), estimate=original),
    )


def run(keep=None):
    verify()
    results = dict(keep or {})
    for sex in [1, 2]:
        if name(sex) in results:
            continue
        f, _, _ = sample("development", sex, joint=True)
        model = Model.frozen(sex, "primary")
        check, adj = cv_indices(model)
        side = name(sex)
        results[side] = dict(
            age_precision=[
                dict(
                    wave=str(wave),
                    n=len(group),
                    fractional=int(np.count_nonzero(exam_age(group) % 1)),
                    age=[float(np.min(exam_age(group))), float(np.max(exam_age(group)))],
                )
                for wave, group in f.groupby("wave", sort=True)
            ],
            development=check,
            audit=evaluation(model, "audit", adj),
            later=evaluation(model, "later", adj),
        )
        print(side, check["overall"], flush=True)
    write_json(RESULTS / "age-checks.json", results)


if __name__ == "__main__":
    run()
