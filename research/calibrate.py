"""Null experiments for the pooled maximum test. Never simulate a death for screening."""

import argparse
from dataclasses import replace
from pathlib import Path

import numpy as np
from scipy.stats import binomtest

from lwc.files import write_json

from .cohort import Frame, Study
from .search import null_summary, reference

SEED = 862512
N_SIM = 500
N_DRAW = 199
CASES = ("synthetic", "grip_design")


def artificial(seed):
    """Three sources. Age affects both variables. Their residuals are independent."""
    rng = np.random.default_rng(seed)
    size = 120
    units = np.repeat(np.arange(3 * size), 5)
    wave = units // size
    n = len(wave)
    age = rng.uniform(20, 80, n)
    a = (age - 50) / 20
    u = rng.normal(size=len(np.unique(units)))[units]
    v = rng.normal(size=len(np.unique(units)))[units]
    x = 0.55 * a * a + 0.35 * a + 0.55 * u + rng.normal(size=n)
    log_rate = 0.70 * a + 0.22 * a * a + 0.55 * v
    death = rng.exponential(210 * np.exp(-log_rate))
    limit = np.choose(wave, [15, 28, 48])
    limit = np.where(wave == 2, rng.integers(29, 49, n), limit)
    censor = rng.exponential(240, n)
    end = np.minimum(limit, censor)
    time = np.minimum(death, end)
    strata = np.arange(size * 3) // size
    return Frame(
        wave, age, x, time, death <= end, np.zeros(n, bool), limit, units, strata, wave == 1
    )


def null_marker(template, seed):
    """Real age, attrition, design and mortality. Replace grip by a null marker.

    Smooth curvature, increasing variance, skew, rounding and a shared
    component per sampling unit. No use of anyone's actual reading.
    """
    rng = np.random.default_rng(seed)
    a = (template.age - 50) / 30
    u = rng.normal(size=len(template.stratum))[template.unit]
    z = rng.standard_normal(len(template))
    error = 0.32 * u + np.exp(0.52 * z) - np.exp(0.52**2 / 2)
    x = 18 - 2.2 * a - 1.2 * a * a + (2.5 + 1.2 * a) * error
    return replace(template, value=x.round(1))


def summary(den, hits):
    low, high = binomtest(int(hits), int(den)).proportion_ci()
    return dict(n=int(den), hits=int(hits), lo=float(low), hi=float(high))


def simulate(case, template, i):
    seed = SEED + 10 * i + 2 * CASES.index(case)
    frame = artificial(seed) if case == "synthetic" else null_marker(template, seed)
    scores, meta = reference(frame, N_DRAW, seed + 1)
    assert meta["between"] > 0 and meta["cross"] > 0
    return null_summary(scores)["p"]


def run(path, case):
    template = Study().frame(53, 1) if case == "grip_design" else None
    dest = path / f"{case}.txt"
    path.mkdir(parents=True, exist_ok=True)
    with dest.open("w", encoding="ascii") as fd:
        for i in range(N_SIM):
            p = simulate(case, template, i)
            print(p, file=fd, flush=True)
            if i % 25 == 24:
                print(case, i + 1, flush=True)


def collect(path, out):
    result = dict(seed=SEED, draws=N_DRAW, cases={})
    for k in CASES:
        p = np.loadtxt(path / f"{k}.txt")
        assert len(p) == N_SIM and np.all((p >= 1 / (1 + N_DRAW)) & (p <= 1))
        result["cases"][k] = dict(
            **summary(N_SIM, np.sum(p <= 0.05)),
            p01=int(np.sum(p <= 0.01)),
            bins=np.bincount(np.ceil(p * 10 - 1.0e-12).astype(int), minlength=11)[1:].tolist(),
        )
    print(result)
    write_json(out, result)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("folder", type=Path)
    cli.add_argument("--case", choices=CASES)
    cli.add_argument("--out", type=Path)
    args = cli.parse_args()
    if args.case:
        run(args.folder, args.case)
    elif args.out:
        collect(args.folder, args.out)
    else:
        cli.error("Specify --case to simulate or --out to assemble")
