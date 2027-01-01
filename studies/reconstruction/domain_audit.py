"""Replay the panel change on the same participants and the same joint profiles."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES

from .database import NODES, available_nodes, read_blocks, verify
from .domains import EXCLUSIONS, panel_ids
from .unified import load_records, scope


def retained_blocks(folder, sex):
    """A view of the adjusted database. Never drop or resample a row or node."""
    layout = json.loads((folder / "layout.json").read_text("utf8"))
    original = panel_ids(released=True)[sex - 1]
    if (
        layout["keys"] != original
        or layout["fields"] != scope(original)
        or layout["pairing"] != "adjusted_empirical"
        or layout["nodes"] != NODES
    ):
        raise ValueError("Different source panel or reconstruction")
    # A measured differential remains an input to the absolute cell count.
    # Keep even draws of ingredients no longer required for completeness.
    removed = EXCLUSIONS.keys() - set(scope(panel_ids()[sex - 1]))
    for ix, profiles in read_blocks(folder):
        yield ix, {k: v for k, v in profiles.items() if k not in removed}


def audit(folder, sex, people, readings, keys):
    """Verify every recorded field and recompute coverage without a new fit."""
    if keys != panel_ids()[sex - 1] or not people.sex.eq(sex).all():
        raise ValueError("Wrong research panel")
    before, grid = verify(folder)
    pd.testing.assert_frame_equal(people, pd.read_parquet(folder / "people.parquet"))
    old = pd.read_parquet(folder / "recorded.parquet")
    keep = set(old) - {str(k) for k in EXCLUSIONS if k not in scope(keys)}
    if set(map(str, readings)) != keep:
        raise ValueError("Changed set of recorded readings")
    current = readings.rename(columns=str)
    pd.testing.assert_frame_equal(current, old[current.columns], check_exact=True)
    n = len(people)
    seen = np.zeros(n, int)
    complete = np.zeros(n, int)
    high = np.zeros(n, int)
    out_of_bounds = np.zeros(n, int)
    fields = scope(keys)
    status = pd.read_parquet(folder / "status.parquet")[list(map(str, fields))]
    observed = status.eq(1).to_numpy()
    raw = readings[fields].to_numpy()
    for ix, data in retained_blocks(folder, sex):
        np.add.at(seen, ix, 1)
        valid = np.ones((len(ix), NODES), bool)
        for j, k in enumerate(fields):
            x = data[k]
            fixed = observed[ix, j]
            if not (x[fixed] == raw[ix[fixed], j, None]).all():
                raise ValueError(f"Changed reading for {k}")
            valid &= available_nodes(keys, data, k)
        complete[ix] = valid.sum(axis=1)
        if 97 in data:
            high[ix] = (data[97] >= 400).sum(axis=1)
        if 26 in data:
            fat = data[21] / (data[26] / 100) ** 1.5 - 18
            out_of_bounds[ix] = ((fat <= 0) | (fat >= 100)).sum(axis=1)
    if not (seen == 1).all():
        raise ValueError("Missing or repeated person")
    informed = ~status.eq(3).any(axis=1)
    full = complete == NODES
    if not (before.people.sum() == n == people.index.nunique()):
        raise ValueError("Changed population")
    return dict(
        participants=n,
        profiles=n * NODES,
        terms=keys,
        previous_complete_people=int(before.complete.sum()),
        previous_all_profiles=int(before.all_nodes.sum()),
        previous_complete_profiles=int(before.complete_nodes.sum()),
        complete_people=int((complete > 0).sum()),
        all_profiles=int(full.sum()),
        complete_profiles=int(complete.sum()),
        all_informed=int((full & informed).sum()),
        age_only=int((~informed).sum()),
        zero_white_counts=int(old["108"].eq(0).sum()),
        paired_counts_wuhan=int(
            (people.wave.eq("Wuhan") & old[["108", "972"]].notna().all(axis=1)).sum()
        ),
        body_fat_outside_percent=int(out_of_bounds.sum()) if "26" in old else None,
        absent={
            str(k): int(status[str(k)].eq(0).sum()) for k in fields if status[str(k)].eq(0).any()
        },
        fasting_tg_400_or_above=dict(
            measured=int(old["97"].ge(400).sum()) if "97" in old else None,
            every_profile=int((high == NODES).sum()),
            some_profiles=int(((high > 0) & (high < NODES)).sum()),
            profiles=int(high.sum()),
        )
        if "97" in old
        else None,
        removed={
            str(k): dict(
                observed=int(rows.observed.sum()),
                unsupported=int(rows.missing.sum()),
                partial=int(rows.partial.sum()),
            )
            for k, rows in grid[grid.metric.isin(EXCLUSIONS)].groupby("metric")
        },
    )


def run(store, extras, database):
    records = load_records(store, extras)
    return {
        side: audit(database / f"private-{sex}", sex, *group)
        for sex, (side, group) in enumerate(zip(SIDES, records, strict=True), 1)
    }


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ("store", "extras", "database"):
        cli.add_argument(key, type=Path)
    print(json.dumps(run(**vars(cli.parse_args())), indent=2))
