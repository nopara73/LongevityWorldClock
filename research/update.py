"""Incremental Step 12. Keep old work intact and stage only verified matches.

A full search, an estimated smooth and its absolute uncertainty have different
inputs. A new p-value alone need not change the selected month's smooth.
Only monthly evidence is carried across families. Reassemble BH and the two
medical readings from the current set before publishing.
"""

import argparse
from dataclasses import fields
from functools import lru_cache
from pathlib import Path
from shutil import copyfile

import numpy as np

from lwc.dependencies import (
    array,
    artifact,
    definitions,
    method,
    optional,
    runtime,
    verified,
    write_atomic,
)
from lwc.files import read_json

from . import calibrate, estimate, rms_fit, run
from .cohort import Study
from .fit import limits
from .implications import local_context
from .resolution import resolution
from .results import SHARED, fetch
from .search import DRAWS, SEED
from .smoothing import solve


@lru_cache(maxsize=1)
def algorithms():
    search = method(
        "research/fit",
        "research/search",
        "research/permutations",
        "research/refit.c",
        "research/run:analyse",
    )
    smoothing = method(
        "research/fit:Design limits spline AGE_PROBS bend",
        "research/curves:SEED SIMULATIONS summary band mesh pilot_influence",
        "research/smoothing",
    )
    absolute = method(
        "research/fit:Design limits spline AGE_PROBS bend",
        "research/smoothing",
        "research/extrapolation",
        "research/rms_fit:GRID refit influence grid build",
    )
    return tuple([runtime(), key] for key in (search, smoothing, absolute))


def inputs(frame, ids, marker, sex, definition):
    # Clinical status is counted for the paper and never conditions the pooled search.
    cases = {f.name: array(getattr(frame, f.name)) for f in fields(frame) if f.name != "clinical"}
    return dict(marker=marker, sex=sex, definition=definition, people=array(ids), data=cases)


def test_key(case, shared=None):
    return dict(case=case, search=algorithms()[0], seed=SEED, draws=DRAWS, shared=shared)


def smooth_key(frame, case, record):
    """Use only observations contributing at the winning month, including design strata."""
    month = record["winning"]["month"]
    ix = limits(frame)[1] >= month
    m = record["model"]
    return [
        algorithms()[1],
        case["marker"],
        case["sex"],
        case["definition"],
        month,
        record["seed"],
        {key: m[key] for key in ("age_knots", "knots", "sse0", "sst")},
        array(frame.age[ix]),
        array(frame.value[ix]),
        array(np.minimum(frame.time[ix], month)),
        array(frame.unit[ix]),
        array(frame.stratum),
    ]


def absolute_key(key, curve, context, quantified, frame, month):
    # The uncertainty refit needs the selected penalty and grid. It does
    # not use the simulated multiplier or the portal's display choices.
    use = limits(frame)[1] >= month
    return [
        algorithms()[2],
        key[1:],
        {k: curve[k] for k in ("penalty", "scale", "x", "y", "nodes")},
        array(quantified),
        array(frame.died[use] & (frame.time[use] <= month + 1.0e-10))
        if key[1] in (106, 1125)
        else None,
    ]


def control_key(case, grip):
    # The grip null uses the men's design and follow-up with a synthetic reading.
    support = None
    if case == "grip_design":
        support = {k: v for k, v in grip["data"].items() if k != "value"}
    return [
        case,
        support,
        algorithms()[0],
        method("research/calibrate:SEED N_SIM N_DRAW CASES artificial null_marker simulate"),
    ]


class Checkpoints:
    def __init__(self, root, previous=None):
        self.root = root
        self.previous = previous
        self.index = optional(previous / "dependencies.json") if previous else {}
        self.saved = {}
        self.reused = {}

    def carry(self, path, key):
        name = path.relative_to(self.root).as_posix()
        if self.previous is None or not verified(self.previous / name, key, self.index.get(name)):
            return False
        path.parent.mkdir(exist_ok=True, parents=True)
        copyfile(self.previous / name, path)
        if not verified(path, key, self.index[name]):
            raise ValueError(f"Copy differs from verified input at {name}")
        folder = name.split("/")[0]
        self.reused[folder] = self.reused.get(folder, 0) + 1
        return True

    def retain(self, path, key):
        self.saved[path.relative_to(self.root).as_posix()] = artifact(path, key)

    def finish(self):
        write_atomic(self.root / "dependencies.json", self.saved)
        print("Verified reuse", self.reused, flush=True)


def run_screen(root, previous=None):
    if root.exists() and any(root.iterdir()):
        raise ValueError(
            "Use a new private output directory. Pass --previous to reuse checkpoints."
        )
    root = run.checkpoint(root)
    cache = Checkpoints(root, previous)
    study = Study()
    protocols = definitions()
    cases = {}
    for r in study.rows:
        k, s = r["metric"], r["sex"]
        sub, _ = study.records(k)
        ids = sub.index[sub.sex.eq(s)]
        cases[k, s] = inputs(study.frame(k, s), ids, k, s, protocols[k])
    for sex in (1, 2):
        missing = []
        for (k, s), case in cases.items():
            if s != sex:
                continue
            path = run.output_path(root, "primary", k, s)
            key = test_key(case, cases[SHARED[k], s] if k in SHARED else None)
            if not cache.carry(path, key):
                missing.append(k)
        if missing:
            run.analyse(root, [sex], priority=missing)
    for (k, s), case in cases.items():
        path = run.output_path(root, "primary", k, s)
        row = fetch(root, "primary", k, s)
        frame = study.frame(k, s)
        if row.get("model"):
            use = limits(frame)[1] >= row["winning"]["month"]
            number = int(frame.clinical[use].sum())
            if number != row["clinical"]:
                row["clinical"] = number
                write_atomic(path, row)
        cache.retain(path, test_key(case, cases[SHARED[k], s] if k in SHARED else None))
        if not row.get("model"):
            continue
        refresh_fit(cache, study, frame, case, row, path.name)
    for name in calibrate.CASES:
        key = control_key(name, cases[53, 1] if name == "grip_design" else None)
        path = root / (name + ".txt")
        if not cache.carry(path, key):
            calibrate.run(root, name)
        cache.retain(path, key)
    cache.finish()


def refresh_fit(cache, study, frame, case, row, name):
    root = cache.root
    k, s = case["marker"], case["sex"]
    month = row["winning"]["month"]
    key = smooth_key(frame, case, row)
    path = root / "estimates" / name
    solution = None
    if cache.carry(path, key):
        c = read_json(path)["curve"]
    else:
        use = limits(frame)[1] >= month
        lost = np.minimum(frame.time[use] - month, 0) / (month / 365.25)
        solution = solve(frame.age[use], frame.value[use], lost, frame.unit[use])
        c = estimate.summary(frame, row, solution=solution)
    write_atomic(
        path,
        dict(
            metric=k,
            sex=s,
            search=estimate.binding(row),
            month=month,
            code=estimate.source(),
            curve=c,
        ),
    )
    estimate.result(root, k, s, row)
    cache.retain(path, key)

    # Refresh the comparison range and the assay citation even if only
    # their wording changed. Refit only if they change actual numerical inputs.
    context = local_context(row, frame)
    write_atomic(root / "illustrations" / name, context)
    quant, assay = resolution(study, k, s, frame, limits(frame)[1] >= month)
    rms_key = absolute_key(key, c, context, quant, frame, month)
    path = root / "rms" / name
    if cache.carry(path, rms_key):
        data = read_json(path)["data"]
        data.update(assay=assay, illustration=context)
    else:
        data = rms_fit.build(study, frame, row, c, context, solution=solution)
    write_atomic(path, dict(binding=rms_fit.binding(root, k, s), code=rms_fit.source(), data=data))
    rms_fit.load(root, k, s)
    cache.retain(path, rms_key)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    run_screen(args.destination, args.previous)
