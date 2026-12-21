"""Positive and negative controls for the curvature search, using synthetic people only.

Three independent Gaussian tests yield a centered U, either an offset U or
an asymmetric J, and a decline followed by a plateau.
No simulation chooses an equation, a clinical limit or a research threshold.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from .curvature import MULTIPLIERS, choose, describe, validate
from .files import RESULTS, write_json
from .fit import Learner
from .rank import pairs
from .score import contribution
from .shapes import Training
from .splits import N_FOLDS, folds
from .train import name, serialize, setting

IDS = [-1, -2, -3]
REPETITIONS = 40
SCENARIOS = [
    ("offset_u", "strong", 1.0),
    ("offset_u", "modest", 0.25),
    ("j", "strong", 1.0),
    ("j", "modest", 0.25),
]
FIRST_SEED = 802410
N = 8000


def second_effect(y, variant):
    # The old control is symmetric around -0.7. For a genuine J, the rise
    # at equal distances is four times as large on the right as on the left.
    if variant == "offset_u":
        return 0.6 * (y + 0.7) ** 2
    if variant == "j":
        return np.where(y < -0.7, 0.15, 0.6) * (y + 0.7) ** 2
    raise ValueError("Unrecognized control shape")


def simulate(n, signal, seed, variant="offset_u"):
    rng = np.random.default_rng(seed)
    data = rng.normal(size=(n, 3))
    x, y, z = data.T
    # True minima at x=0, y=-0.7. Risk stops declining at z=0.3.
    log_rate = signal * (0.75 * x**2 + second_effect(y, variant) + 1.3 * np.maximum(0.3 - z, 0) - 2)
    time = rng.exponential(scale=200 * np.exp(-log_rate))
    frame = pd.DataFrame(
        dict(
            age=rng.integers(20, 80, n),
            sex=1,  # A single artificial stratum. No demographics are predictors.
            wave=rng.choice(list("ABCDE"), n),
            weight=1.0,
            months=np.minimum(time, 50.0),
            dead=(time < 50.0).astype(int),
        )
    )
    return frame, pd.DataFrame(100 + 10 * data, columns=IDS)


def inspect_fit(train, p, test, alpha, rho, variant):
    beta = train.smooth(range(3), (alpha, rho))
    terms = serialize(train.shape, IDS, beta)
    result = dict(c=p.c(test.smooth @ beta))
    for label, t, center in zip(("u", variant), terms[:2], (100, 93), strict=True):
        # Rank the true bottom below readings one population SD to either side.
        a, b, c = [contribution(t, center + v) for v in (-10, 0, 10)]
        turns = describe(t)["turns"]
        result[label] = dict(
            both_higher=bool(a > b and c > b),
            single_min=bool(len(turns) == 1 and turns[0]["kind"] == "min"),
        )
    control = terms[-1]
    result["plateau_turn"] = bool(describe(control)["turns"])
    result["plateau_drift"] = abs(contribution(control, 120) - contribution(control, 103))
    return result


def one(job):
    signal, seed, parameters, variant = job
    f, x = simulate(N, signal, seed, variant)
    fold = folds(f)
    runs = {key: [] for key in parameters}
    for k in range(N_FOLDS):
        keep = fold != k
        shape = Training.fit(f[keep], x[keep], IDS)
        learn = Learner.build(shape, x[keep], pairs(f[keep]))
        test = shape.transform(x[~keep])
        p = pairs(f[~keep])
        for key, (alpha, grid) in parameters.items():
            runs[key].append(validate(learn, p, test, IDS, alpha, grid))

    shape = Training.fit(f, x, IDS)
    learn = Learner.build(shape, x, pairs(f))
    unseen, z = simulate(N // 2, signal, seed + 100000, variant)
    test = shape.transform(z)
    p = pairs(unseen)
    out = {}
    for key, (alpha, grid) in parameters.items():
        rho = [choose(rows, grid)["rho"] for rows in zip(*runs[key], strict=True)]
        out[key] = dict(
            rho=rho,
            shared=inspect_fit(learn, p, test, alpha, grid[0], variant),
            revised=inspect_fit(learn, p, test, alpha, rho, variant),
            # Diagnostic only. Keep size penalties and endpoint bounds, and
            # drop curvature regularization on every term simultaneously.
            unsmoothed=inspect_fit(learn, p, test, alpha, 0.0, variant),
        )
    return dict(seed=seed, deaths=int(f.dead.sum()), settings=out)


def summarize(rows, key, variant):
    stats = {}
    for method in ("shared", "revised", "unsmoothed"):
        data = [r["settings"][key][method] for r in rows]
        stats[method] = {
            "u": sum(d["u"]["both_higher"] for d in data),
            variant: sum(d[variant]["both_higher"] for d in data),
            "plateau_turns": sum(d["plateau_turn"] for d in data),
            "median_plateau_drift": float(np.median([d["plateau_drift"] for d in data])),
            "mean_c": float(np.mean([d["c"] for d in data])),
        }
    return stats


def run(workers):
    parameters = {}
    for sex in (1, 2):
        alpha, base = setting(sex, "primary")["smooth"]["setting"]
        parameters[name(sex)] = (alpha, [base * v for v in MULTIPLIERS])
    out = dict(n=N, test_n=N // 2, repeats=REPETITIONS, parameters=parameters, scenarios={})
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i, (variant, label, value) in enumerate(SCENARIOS):
            scenario = f"{variant}_{label}"
            start = FIRST_SEED + i * REPETITIONS
            jobs = [(value, j, parameters, variant) for j in range(start, start + REPETITIONS)]
            reports = []
            for row in pool.map(one, jobs):
                reports.append(row)
                if len(reports) % 10 == 0:
                    print("Synthetic checks", scenario, len(reports), flush=True)
            summary = {k: summarize(reports, k, variant) for k in parameters}
            out["scenarios"][scenario] = dict(
                variant=variant, label=label, signal=value, summary=summary, runs=reports
            )
            print(scenario, summary, flush=True)
    write_json(RESULTS / "known-shapes.json", out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    run(**vars(parser.parse_args()))
