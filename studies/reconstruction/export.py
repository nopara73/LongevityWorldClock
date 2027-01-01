"""Portable, non-identifying summaries of the development fit for offline scoring."""

from base64 import b64encode
from dataclasses import asdict

import numpy as np

from lwc.combined_study import save
from lwc.production import records
from studies.variation.step14 import INPUT_IDS

from .clock import Reconstruction
from .consistency import STEPS
from .paired import AdjustedPairing, template_orders
from .unified import NODES, ingredients, panels


def permutations(engine, people, values):
    # A client must never receive a donor table. Compile anonymous permutations
    # for the joint gaps seen in the database and for whole missing panels.
    pair = AdjustedPairing(engine.model, engine.train, engine.donors, people)
    keys = pair.inputs
    masks = set()
    for row in values[keys].isna().drop_duplicates().to_numpy():
        masks.add(tuple(k for k, missing in zip(keys, row, strict=True) if missing))
    for group in panels(engine.model.keys).values():
        masks.add(tuple(k for k in keys if k in group))
    result = {}
    for targets in sorted(masks):
        if len(targets) < 2:
            continue
        _, ranks = pair.template(targets)
        if ranks is None:
            continue
        # Keep only the within-ghost permutations, with repeated orders shared.
        orders = {}
        for key, table in template_orders(ranks, np.arange(STEPS), NODES):
            orders[key] = [b64encode(row.astype("uint8")).decode("ascii") for row in table]
        result[",".join(map(str, targets))] = orders
    return result


def export(db, out, sex):
    p, v, keys = records(db, sex)
    export_fit(p, v, keys, out, sex)


def export_fit(p, v, keys, out, sex):
    engine = Reconstruction.fit(p, v, keys, out / f"mixture-{sex}.npz", reuse=True)
    m = engine.model
    columns = ingredients(keys)
    assert m.columns[: len(columns)] == columns
    names = {i: name for name, i in INPUT_IDS.items() if name != "prior_grip"}
    ages, counts = np.unique(engine.train.exam_age, return_counts=True)
    d = len(columns)
    patterns = permutations(engine, p, v)
    book = {}
    for table in patterns.values():
        for k, rows in table.items():
            table[k] = [book.setdefault(row, len(book)) for row in rows]
    public = dict(
        columns=columns,
        fields=[names[k] for k in columns],
        steps=STEPS,
        nodes=NODES,
        ages=ages,
        counts=counts,
        trend=m.trends[:, :d],
        methods=[m.reference[k] for k in columns],
        marginal=[asdict(m.laws[k, m.reference[k]]) for k in columns],
        probability=engine.mixture.probability,
        center=engine.mixture.center[:, :d],
        covariance=engine.mixture.covariance[:, :d, :d],
        patterns=patterns,
        orders=list(book),
    )
    save(out / f"portable-{sex}.json", public)
    print(sex, len(patterns), len(book), flush=True)


if __name__ == "__main__":
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser()
    parser.add_argument("db", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    for sex in (1, 2):
        export(args.db, args.out, sex)
