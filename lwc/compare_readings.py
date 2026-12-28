"""Compare the clocks before and after imposing one minimum on each joint term.

Both fits must use the same source records and sampling design. Validate each
published result with its own training weights before using common weights.
"""

import argparse
import json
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


def winners(folder, sex, decision="pass13"):
    screen = read_json(folder.parent / "research/results/screening.json")
    return {t["metric"] for t in screen["tests"] if t["sex"] == sex and t[decision]}


def change(before, after):
    a, b = set(before), set(after)
    return dict(before=len(a), after=len(b), removed=sorted(a - b), added=sorted(b - a))


def panel(folder, side, family="primary"):
    return read_json(folder / f"path-{family}-{side}.json")


def changes(old, sex, side, before, after):
    final = winners(RESULTS, sex)
    prior = winners(old, sex)
    reliable = final & set(after["retained"])
    pools = [panel(folder, side)["panels"]["full"]["ids"] for folder in (old, RESULTS)]
    row = dict(
        step_12=change(winners(old, sex, "predicts"), winners(RESULTS, sex, "predicts")),
        step_13=change(prior, final),
        step_14=change(prior & set(before["retained"]), reliable),
        full_panel=change(*pools),
    )
    row["failed_repeatability"] = sorted(final - reliable)
    row["set_aside"] = sorted(reliable - set(pools[1]))
    if not set(pools[1]) <= reliable:
        raise ValueError("An unreliable measurement entered training")
    for family in ("primary", "sensitivity", "common"):
        a, b = [panel(folder, side, family)["panels"]["small"] for folder in (old, RESULTS)]
        row[family] = {
            "terms": change(a["ids"], b["ids"]),
            "readings": change(a["fields"], b["fields"]),
        }
    old_terms = panel(old, side)["panels"]["small"]["ids"]
    row["prior_terms_failing_step_14"] = sorted(set(old_terms) - set(before["retained"]))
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
    """Verify common source records, values and weights before comparing scores."""
    frame, x, w = sample("coverage", joint=True)
    ref, raw, weights = [
        pd.read_parquet(cache / (k + ".parquet")) for k in ("people", "values", "weights")
    ]
    for table in (raw, weights):
        table.columns = table.columns.astype(int)
    ref, raw, weights = joint_source(ref, raw, weights)
    pd.testing.assert_frame_equal(ref.loc[frame.index], frame, check_exact=True)
    for a, b in ((raw, x), (weights, w)):
        columns = a.columns.intersection(b.columns)
        pd.testing.assert_frame_equal(a.loc[b.index, columns], b[columns], check_exact=True)
        for side in ("men", "women"):
            if set(panel(RESULTS, side)["panels"]["full"]["ids"]) - set(columns):
                raise ValueError("A new fitted term requires a different population")
    return frame, raw.loc[frame.index], x


def worked_years(root, side):
    """Score exactly the same fictional profile using each edition's own calibration."""
    from .score import evaluate
    from .years import Scale

    model = read_json(root / "results" / f"formula-primary-{side}.json")
    profile = read_json(ROOT / "examples/synthetic.json")[side]
    values = {k: profile[k] for k in model["fields"]}
    if values != read_json(root / "examples" / f"{side}.json"):
        raise ValueError("The example readings are not the same across editions")
    ref = read_json(root / "results" / f"years-{side}.json")
    curve = Scale(ref["first_tick"], ref["ticks_per_score"], ref["slope"], tuple(ref["years"]))
    score = evaluate(model, values)
    return curve(score["score"])


def repeat_data(root):
    """Reconcile identical raw tests even if the multiple-testing families changed."""
    derived = {"name", "q", "decision", "blocked_by"}

    def unchanged(row):
        return {k: v for k, v in row.items() if k not in derived}

    snapshot = root / "studies/variation/step14.jsonl"
    with snapshot.open(encoding="utf-8") as source:
        meta, *rows = [json.loads(line, object_hook=unchanged) for line in source]
    if meta["target"] != 0.0:
        raise ValueError("Wrong repeatability null")
    del meta["screening"], meta["screen_sha256"]
    all_tests = rows + meta.pop("auxiliary")
    by_id = {r["metric"]: r for r in all_tests}
    if len(all_tests) != len(by_id):
        raise ValueError("Duplicate repeatability test")
    return meta, by_id


def run(prior, cache, original):
    from .lock import verify_reference

    verify()
    verify_reference()
    verify_gate()
    history = read_json(ROOT / "provenance/shape-comparison.json")
    inputs = observations(cache)
    revised_rows = {}
    result = comparison(prior, inputs, history, False, revised_rows)
    start = comparison(original, inputs, history, True, revised_rows)
    # The current clocks and screening have a single set of links at the top level.
    for key in ("revised_lock", "revised_reference", "screening"):
        if start.pop(key) != result[key]:
            raise ValueError("Different final editions in paired comparisons")
    result["overall"] = start
    return result


def comparison(prior, inputs, history, overall, revised_rows):
    """Compare directly on matched records. Consecutive changes are correlated."""
    edition = history["prior"] if overall else "v2026-12-28.1"
    baseline = "prior" if overall else "revised"
    old = prior / "results"
    for folder, manifest in ((prior, "lock.json"), (old, "years-lock.json")):
        for key, digest in read_json(old / manifest).items():
            if sha256(folder / key) != digest:
                raise ValueError(f"Changed prior file {key}")
    if read_json(prior / "paper/release.json")["version"] != edition:
        raise ValueError("Wrong release tag")
    before, after = [read_json(p / "studies/variation/retained-14.json") for p in (prior, ROOT)]
    for p, decision in [(prior, before), (ROOT, after)]:
        if sha256(p / "research/results/screening.json") != decision["screen_sha256"]:
            raise ValueError("Repeatability applied to another screening")
    meta, a = repeat_data(prior)
    revised_meta, b = repeat_data(ROOT)
    shared = a.keys() & b.keys()
    if meta != revised_meta or not shared or any(a[k] != b[k] for k in shared):
        raise ValueError("Step 14 observations, inputs or prediction errors changed")
    result = dict(
        repeatability=dict(
            null_reduction=meta["target"],
            shared_tests=len(shared),
            shared_with_pairs=sum("pooled" in a[k] for k in shared),
            all_tests_including_inputs=change(a, b),
        ),
        step_14=change(before["retained"], after["retained"]),
        prior=edition,
        prior_lock=sha256(old / "lock.json"),
        screening=read_json(ROOT / "research/release.json")["tag"],
        revised_lock=sha256(RESULTS / "lock.json"),
        prior_screening=before["screening"],
        prior_reference=sha256(old / "years-lock.json"),
        revised_reference=sha256(RESULTS / "years-lock.json"),
    )
    if (
        result["prior_lock"] != history[f"{baseline}_lock"]
        or result["prior_reference"] != history[f"{baseline}_reference"]
        or before["screen_sha256"] == after["screen_sha256"]
        or result["screening"] != after["screening"]
        or history["prior_screening" if overall else "screening"] != before["screening"]
    ):
        raise ValueError("Wrong baseline release")
    f, prior_x, x = inputs
    labels = partition(f)
    for sex, side in enumerate(("men", "women"), 1):
        row = result[side] = changes(old, sex, side, before, after)
        row["example_years"] = [worked_years(root, side) for root in (prior, ROOT)]
        dev = f.loc[(f.sex == sex) & (labels == "development")]
        previous_fit = previous(old, side, dev, prior_x)
        if side not in revised_rows:
            model = Model.frozen(sex, "primary")
            small = model.panels["small"]
            revised_rows[side] = model.shape, small["ids"], small["beta"]
        revised = revised_rows[side]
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
            key = (side, split)
            if key not in revised_rows:
                revised_rows[key] = predict(RESULTS, sex, side, block, x, revised, split)
            rows = {
                "prior": predict(old, sex, side, block, prior_x, previous_fit, split),
                "revised": revised_rows[key],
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
    parser.add_argument("prior", type=Path, help="Release just before constraining clock terms")
    parser.add_argument(
        "--original", type=Path, required=True, help="Release before Step 12 changed"
    )
    parser.add_argument("cache", type=Path, help="Original intermediate directory")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    from .update import record_comparison

    write_json(args.output, run(args.prior, args.cache, args.original))
    record_comparison(args.output)
