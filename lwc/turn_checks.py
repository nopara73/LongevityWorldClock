"""Checks of the complete Step 10 screen on invented data.

The assignments and coefficients here never guide fitting or selection.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from scipy.stats import binomtest

from .files import RESULTS, write_json
from .screen import test_one

SEED = 438031
# Number of simulations per scenario. No selection of random seeds.
CASES = {
    "null": 300,
    "binary_null": 300,
    "increasing": 40,
    "trough": 40,
    "peak": 40,
    "j": 40,
    "plateau": 40,
}


def artificial(key, seed):
    """Mortality and the measurement have independent cluster effects."""
    rng = np.random.default_rng(seed)
    unit = np.repeat(np.arange(160), 20)
    wave = unit // 80
    n = len(unit)
    age = rng.integers(20, 80, size=n)
    # All scenarios, including both nulls, have an age trend and wave difference.
    x = (age - 50) / 22 + wave / 4 + rng.normal(0, 0.35, 160)[unit] + rng.normal(size=n)
    if key == "binary_null":
        x = (x > 0).astype(float)
    effects = {
        "null": 0.0,
        "binary_null": 0.0,
        "increasing": 0.65 * x,
        "trough": 0.42 * (x + 0.3) ** 2,
        "peak": -0.42 * (x - 0.3) ** 2,
        "j": np.where(x < -0.5, 0.13, 0.58) * (x + 0.5) ** 2,
        "plateau": 0.9 * np.maximum(0.5 - x, 0.0),
    }
    log_rate = (age - 55) / 20 + rng.normal(0, 0.45, 160)[unit] + effects[key]
    death = rng.exponential(135 * np.exp(-log_rate))
    last = rng.uniform(8, 76, size=n)
    sample = pd.DataFrame(
        dict(
            age=age,
            sex=1,
            stratum=unit // 4,
            psu=unit,
            wave=wave.astype(str),
            months=np.minimum(death, last),
            dead=(death < last).astype(int),
        )
    )
    values = pd.DataFrame({-1: x})
    weights = pd.DataFrame({-1: rng.lognormal(0, 0.45, n)})
    return sample, values, weights


def one(job):
    key, seed = job
    result = test_one(*artificial(key, seed), dict(metric=-1, name=key, sex=1))
    return {k: result[k] for k in ("p", "direction", "c", "bend")}


def summary(rows):
    n = len(rows)
    calls = sum(bool(t["p"] is not None and t["p"] <= 0.05 and t["c"] > 0.5) for t in rows)
    ci = binomtest(calls, n).proportion_ci()
    return dict(
        simulations=n,
        answered=sum(t["p"] is not None for t in rows),
        detected=calls,
        low=float(ci.low),
        high=float(ci.high),
        p_under_05=sum(t["p"] is not None and t["p"] <= 0.05 for t in rows),
        mean_c=float(np.mean([t["c"] for t in rows if t["c"] is not None])),
        shapes={
            k: sum(t["direction"] == k for t in rows)
            for k in ("tails", "middle", "high", "low", "flat")
        },
    )


def run(workers):
    out = dict(n=3200, units=160, seed=SEED, cases={})
    with ProcessPoolExecutor(max_workers=workers) as pool:
        start = SEED
        for key, reps in CASES.items():
            rows = list(pool.map(one, [(key, i) for i in range(start, start + reps)], chunksize=4))
            out["cases"][key] = summary(rows)
            start += reps
            print(key, out["cases"][key], flush=True)
    write_json(RESULTS / "turn-checks.json", out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    run(**vars(parser.parse_args()))
