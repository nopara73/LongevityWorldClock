"""Compare the exact-output screen with its predecessor on common participants.

Both fits must use the same source records and sampling design. Validate each
published result with its own training weights before using common weights.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from .audit import Model
from .balance import AgeBalance
from .compare_access import previous
from .eligibility import verify as verify_gate
from .files import RESULTS, ROOT, read_json, sha256, write_json
from .lock import verify
from .rank import compare, pairs
from .splits import folds, joint_source, partition, sample
from .train import pick


def winners(folder, sex):
    screen = read_json(folder.parent / "research/results/screening.json")
    return {t["metric"] for t in screen["tests"] if t["sex"] == sex and t["pass13"]}


def change(before, after):
    a, b = set(before), set(after)
    return dict(before=len(a), after=len(b), removed=sorted(a - b), added=sorted(b - a))


def panel(folder, side, family="primary"):
    return read_json(folder / f"path-{family}-{side}.json")


def changes(old, sex, side):
    final = winners(RESULTS, sex)
    pools = [panel(folder, side)["panels"]["full"]["ids"] for folder in (old, RESULTS)]
    row = dict(step_13=change(winners(old, sex), final), full_panel=change(*pools))
    reasons = {
        1454: "no concurrent training measurements",
        6636: "represented by waist-to-height ratio",
    }
    row["set_aside"] = {k: reasons[k] for k in sorted(final - set(pools[1]))}
    for family in ("primary", "sensitivity", "common"):
        a, b = [panel(folder, side, family)["panels"]["small"] for folder in (old, RESULTS)]
        row[family] = {
            "terms": change(a["ids"], b["ids"]),
            "readings": change(a["fields"], b["fields"]),
        }
    for key in ("path-common-", "formula-common-"):
        name = key + side + ".json"
        if sha256(old / name) != sha256(RESULTS / name):
            raise ValueError("Comparison with complete inputs changed")
    return row


def paired(frame, population, scores, mask):
    q = compare(
        frame[mask], population, {k: v[mask] for k, v in scores.items()}, [("revised", "prior")]
    )
    result = {k: q[k] for k in ("n", "deaths", "pairs")}
    if q["pairs"]:
        for label in scores:
            result[label] = q["estimates"][label]["c"]
        result["difference"] = {k: q["deltas"]["revised-prior"][k] for k in ("diff", "lo", "hi")}
    return result


def predict(folder, sex, side, block, x, model, split):
    shape, ids, beta = model
    values = x.loc[block.index, shape.keys].dropna(how="all")
    ix = shape.indices([shape.keys.index(k) for k in ids])
    scores = shape.transform(values).smooth[:, ix] @ np.asarray(beta)
    target = read_json(folder / f"audit-{side}.json")[split]["all"]
    weights = AgeBalance(**read_json(folder / "age-adjustment.json")[str(sex)])
    p = pairs(block.loc[values.index], adjustment=weights)
    if (len(values), len(p.w)) != (target["n"], target["pairs"]) or abs(
        p.c(scores) - target["estimates"]["small"]["c"]
    ) > 1e-10:
        raise ValueError(f"Cannot reproduce {side} {split} on its original population")
    return pd.DataFrame(
        dict(score=scores, complete=values[ids].notna().all(axis=1)), index=values.index
    )


def observations(cache):
    """Check identical sampling and retained values. Only the old fit sees removed columns."""
    frame, x, w = sample("coverage", joint=True)
    ref, raw, weights = [
        pd.read_parquet(cache / (k + ".parquet")) for k in ("people", "values", "weights")
    ]
    for table in (raw, weights):
        table.columns = table.columns.astype(int)
    ref, raw, weights = joint_source(ref, raw, weights)
    pd.testing.assert_frame_equal(ref.loc[frame.index], frame, check_exact=True)
    for a, b in ((raw, x), (weights, w)):
        pd.testing.assert_frame_equal(a.loc[b.index, b.columns], b, check_exact=True)
    return frame, raw.loc[frame.index], x


def run(prior, cache):
    verify()
    verify_gate()
    history = read_json(ROOT / "provenance/access-screen.json")
    old = prior / "results"
    for folder, manifest in ((prior, "lock.json"), (old, "years-lock.json")):
        for key, digest in read_json(old / manifest).items():
            if sha256(folder / key) != digest:
                raise ValueError(f"Changed prior file {key}")
    if read_json(prior / "paper/release.json")["version"] != history["edition"]:
        raise ValueError("Wrong release tag")
    before, after = [read_json(p / "studies/variation/retained-14.json") for p in (prior, ROOT)]
    for p, decision in [(prior, before), (ROOT, after)]:
        if sha256(p / "research/results/screening.json") != decision["screen_sha256"]:
            raise ValueError("Repeatability applied to another screening")
    result = dict(
        step_14=change(before["retained"], after["retained"]),
        prior=history["edition"],
        prior_lock=sha256(old / "lock.json"),
        screening=read_json(ROOT / "research/release.json")["tag"],
        revised_lock=sha256(RESULTS / "lock.json"),
        excluded_at_step_8=sorted(r["metric"] for r in history["prior_ledger"]),
    )
    if (
        result["prior_lock"] != read_json(ROOT / "provenance/sleep-comparison.json")["revised_lock"]
        or result["screening"] != after["screening"]
        or history["screening"] != before["screening"]
    ):
        raise ValueError("Wrong baseline release")
    f, prior_x, x = observations(cache)
    labels = partition(f)
    for sex, side in enumerate(("men", "women"), 1):
        row = result[side] = changes(old, sex, side)
        dev = f.loc[(f.sex == sex) & (labels == "development")]
        previous_fit = previous(old, side, dev, prior_x)
        model = Model.frozen(sex, "primary")
        revised = (model.shape, model.panels["small"]["ids"], model.panels["small"]["beta"])
        a, b = [
            pick(dev, values.loc[dev.index], fit[0].keys, False)[0]
            for values, fit in ((prior_x, previous_fit), (x, revised))
        ]
        both = a.index.intersection(b.index)
        if not a.loc[both].equals(b.loc[both]) or not np.array_equal(
            folds(a.loc[both]), folds(b.loc[both])
        ):
            raise ValueError("Reassigned development folds")
        if [len(a), len(b)] != [panel(p, side)["train"]["n"] for p in (old, RESULTS)]:
            raise ValueError("Training population mismatch")
        row["training"] = {
            "prior": len(a),
            "revised": len(b),
            "both": len(both),
            "folds_changed": 0,
        }
        for split in ("audit", "later"):
            block = f.loc[(f.sex == sex) & (labels == split)]
            rows = {
                "prior": predict(old, sex, side, block, prior_x, previous_fit, split),
                "revised": predict(RESULTS, sex, side, block, x, revised, split),
            }
            joined = pd.concat(rows, axis=1, join="inner")
            if not np.isfinite(joined.to_numpy(dtype=float)).all():
                raise ValueError("Incomplete comparison")
            g = block.loc[joined.index]
            complete = joined.xs("complete", level=1, axis=1).all(axis=1).to_numpy()
            scores = {k: joined[k, "score"].to_numpy() for k in rows}
            row[split] = dict(
                prior_only=len(rows["prior"]) - len(g),
                revised_only=len(rows["revised"]) - len(g),
                same_people=paired(g, f, scores, np.ones(len(g), bool)),
                both_complete=paired(g, f, scores, complete),
            )
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prior", type=Path, help="Original release checkout")
    parser.add_argument("cache", type=Path, help="Original intermediate directory")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    write_json(args.output, run(args.prior, args.cache))
