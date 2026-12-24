"""Paired comparison with a verified earlier release on the same people.

Run after reproducing both versions. The prior directory supplies its own
intermediate observations. No individual records or scores are written.
"""

import argparse
from pathlib import Path

from .catalogue import SET_ASIDE, SOURCE_SPAN
from .files import RESULTS, read_json, sha256, write_json
from .lock import verify

PRIOR = "v2026-12-21.12"
LOCK = "a4d65cd6b5191be9bf48ff1653e4794f3719fef9b1e8c6f075d4bf3b38007d61"


def previous(folder, side, train, values):
    """Recover the old transformations on the old candidate set with no refitting of coefficients."""

    from .reproduce import difference
    from .shapes import Training
    from .train import pick, serialize

    def frozen(stem):
        p = folder / f"{stem}-{side}.json"
        if sha256(p) != read_json(folder / "lock.json")["results/" + p.name]:
            raise ValueError(f"Unrecognized historical file {p.name}")
        return read_json(p)

    panels = frozen("path-primary")["panels"]
    keys = panels["full"]["ids"]
    f, x = pick(train, values.loc[train.index], keys, False)
    shape = Training.fit(f, x, keys)
    model = frozen("formula-primary")
    ids = panels["small"]["ids"]
    beta = frozen("curvature")["beta"]
    if difference(model["terms"], serialize(shape, ids, beta)):
        raise ValueError("Previous features or coefficients changed")
    return shape, ids, beta


def check(f, universe, rows, old, side, split, prior_universe):
    import numpy as np
    import pandas as pd

    from .rank import compare

    joined = pd.concat(rows.values(), axis=1, join="inner")
    g = f.loc[joined.index]
    if not g.index.is_unique or not np.isfinite(joined).all().all():
        raise ValueError("Only paired predictions can be compared")
    scores = {label: joined[label].to_numpy() for label in rows}
    observed = joined[["prior_measured", "current_measured"]].all(axis=1)

    def estimate(mask):
        return compare(
            g[mask], universe, {k: v[mask] for k, v in scores.items()}, [("current", "prior")]
        )

    result = {
        "all": estimate(np.ones(len(g), bool)),
        "both_measured": estimate(observed.to_numpy()),
    }
    for label, folder in (("current", RESULTS), ("prior", old)):
        orig = read_json(folder / f"audit-{side}.json")[split]["all"]
        row = rows[label]
        population = prior_universe if label == "prior" else universe
        own = compare(population.loc[row.index], population, {label: row[label].to_numpy()})
        if (
            own["pairs"] != orig["pairs"]
            or abs(own["estimates"][label]["c"] - orig["estimates"]["small"]["c"]) > 1.0e-9
        ):
            raise ValueError("Could not reproduce the published test")
        result[label + "_excluded"] = len(row) - len(g)
    return result


BEHAVIOR = "v2026-12-22.8"
BEHAVIOR_LOCK = "03b4e21c1ceeb821190eb6c124e9a85499117887c6dd85a5b2ea99e2e6eb38fb"


LAST = "v2026-12-22.11"
LAST_LOCK = "fd70923f71a71dbad69709946928cbef483fbe2b33a6d10f0eb3db2a8e056725"


BEFORE = "v2026-12-22.12"
BEFORE_LOCK = "1911be80391cf8d7198a4c2ff013e61a3482980cc40817da4bae55de6c6ef085"
ACCESS_ONLY = "Access revision with the earlier study design"
ACCESS_LOCK = "53522c5f197d5cd318284c4b635d38ae0343f61421235770248e11c916ae8d0f"
CLINICAL_CONTROL = "Exclude clinical cohorts"
SOURCE_CONTROL = f"Set aside recommendations from documents {SOURCE_SPAN}"
GUIDELINES97 = "v2026-12-24.1"
GUIDELINES97_LOCK = "02f559e686066fe3c3225c822dd73b2f3ec19d1562e2736ad6313762668e62b7"


BEFORE_STATE = "v2026-12-24.2"
BEFORE_STATE_LOCK = "79956787ca822b7a5c73077fa2e38049cfb948d078dec736d2faba65fb30b07f"


def identify(root, prior_lock):
    known = {
        LOCK: PRIOR,
        BEHAVIOR_LOCK: BEHAVIOR,
        LAST_LOCK: LAST,
        BEFORE_LOCK: BEFORE,
        ACCESS_LOCK: ACCESS_ONLY,
        GUIDELINES97_LOCK: GUIDELINES97,
        BEFORE_STATE_LOCK: BEFORE_STATE,
    }
    if prior_lock in known:
        return known[prior_lock]
    manifest = read_json(root / "results" / "lock.json")
    frozen = read_json(RESULTS / "lock.json")
    marker = root / "evidence" / "sensitivity.json"
    if not marker.is_file() or read_json(marker) not in (
        {"set_aside": list(SET_ASIDE)},
        {"omit_clinical": True},
    ):
        raise ValueError("Need a recorded release or a controlled sensitivity run")
    inputs = {k: v for k, v in manifest.items() if k.startswith("evidence/")}
    expected = {k: v for k, v in frozen.items() if k.startswith("evidence/")}
    expected["evidence/sensitivity.json"] = sha256(marker)
    if inputs != expected:
        raise ValueError("Source comparison changed other evidence")
    return CLINICAL_CONTROL if read_json(marker).get("omit_clinical") else SOURCE_CONTROL


def run(root):
    import pandas as pd

    from .audit import Model
    from .splits import joint_source, partition, sample

    verify()
    old = root / "results"
    prior_lock = sha256(old / "lock.json")
    prior = identify(root, prior_lock)
    folder = root / "data" / "intermediate"
    f, x, _ = sample("coverage", joint=True)
    ref = pd.read_parquet(folder / "people.parquet")
    # Replay the historical restriction ONLY for the archived score. Never
    # condition the new analysis on coverage in the archived data.
    if prior == PRIOR:
        ref = ref.loc[ref.wave.isin(["III", *"ABCDEFGHIJ"])]
    ref = ref.loc[ref.dead.notna() & ref.months.notna()]
    cols = ["wave", "age", "sex", "stratum", "psu", "weight", "months", "dead"]
    pd.testing.assert_frame_equal(
        f.loc[ref.index, cols], ref[cols], check_exact=True, check_dtype=False
    )
    prior_arms = partition(ref)
    if not prior_arms.equals(partition(f).loc[ref.index]):
        raise ValueError("Reassigned historical participants")
    v = pd.read_parquet(folder / "values.parquet").loc[ref.index]
    v.columns = v.columns.astype(int)
    if "reported_bmi_only" in ref:
        _, v, _ = joint_source(ref, v, v)
    if prior in (SOURCE_CONTROL, CLINICAL_CONTROL):
        extra = ["entry_months", "reported_bmi_only"]
        pd.testing.assert_frame_equal(
            ref[extra], f.loc[ref.index, extra], check_exact=True, check_dtype=False
        )
        pd.testing.assert_frame_equal(
            v, x.loc[ref.index, v.columns], check_exact=True, check_dtype=False, check_names=False
        )
    out = dict(prior=prior, prior_lock=prior_lock, current_lock=sha256(RESULTS / "lock.json"))
    arms = partition(f)
    for sex, side in enumerate(("men", "women"), 1):
        fitted = Model.frozen(sex, "primary")
        a = previous(old, side, ref[(ref.sex == sex) & (prior_arms == "development")], v)
        b = (fitted.shape, fitted.panels["small"]["ids"], fitted.panels["small"]["beta"])
        out[side] = {}
        for split in ("audit", "later"):
            block = f[(f.sex == sex) & (arms == split)]
            rows = {}
            for label, values, (shape, ids, beta) in [("prior", v, a), ("current", x, b)]:
                idx = (
                    block.index
                    if label == "current"
                    else ref.index[(ref.sex == sex) & (prior_arms == split)]
                )
                x0 = values.loc[idx, shape.keys].dropna(how="all")
                t = shape.transform(x0)
                cols = shape.indices([shape.keys.index(k) for k in ids])
                rows[label] = pd.DataFrame(
                    {
                        label: t.smooth[:, cols] @ beta,
                        label + "_measured": x0[ids].notna().all(axis=1),
                    },
                    index=x0.index,
                )
            out[side][split] = check(block, f, rows, old, side, split, ref)
            print(side, split, out[side][split]["all"]["deltas"])
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prior_study", type=Path)
    parser.add_argument("--output", type=Path, default=Path("output/access-comparison.json"))
    args = parser.parse_args()
    write_json(args.output, run(args.prior_study))
