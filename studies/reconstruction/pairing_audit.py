"""Check which jointly measured inputs were missing from the training evidence."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES
from lwc.profiles.register import labels

from .database import check_pairing
from .unified import ingredients


def audit(folder, side):
    p = pd.read_parquet(folder / "people.parquet")
    records = pd.read_parquet(folder / "recorded.parquet")
    log = pd.read_parquet(folder / "pairing.parquet")
    flags = pd.read_parquet(folder / "status.parquet")
    info = json.loads((folder / "layout.json").read_text("utf8"))
    keys = ingredients(info["keys"])
    fields = list(map(str, keys))
    known = records.loc[p.partition.eq("development"), fields].notna().to_numpy(dtype=int)
    missing = ~flags[fields].isin([1, 4]).to_numpy()
    support = known.T @ known
    blocked = np.zeros(len(p), bool)
    rows = []
    for i, j in zip(*np.where(np.triu(support < 2, 1)), strict=True):
        both = missing[:, i] & missing[:, j]
        blocked |= both
        rows.append(
            dict(
                sex=side,
                a=keys[i],
                b=keys[j],
                name_a=labels()[keys[i]][0],
                name_b=labels()[keys[j]][0],
                measured_together=support[i, j],
                missing_together=both.sum(),
            )
        )
    # Count complete donors a second way, by multiplying distinct observation
    # and missingness patterns. An unobserved triple need not contain a missing pair.
    observed, freq = np.unique(known, axis=0, return_counts=True)
    patterns, code = np.unique(missing, axis=0, return_inverse=True)
    covers = patterns @ observed.T == patterns.sum(axis=1)[:, None]
    counts = (covers @ freq)[code.ravel()]
    lack = (counts < 2) & (missing.sum(axis=1) >= 2)
    if not np.array_equal(lack, log.method.eq("no_joint_sample")) or (blocked & ~lack).any():
        raise ValueError("Incorrect joint sample counts")
    if (log.joint_donors > counts).any():
        raise ValueError("More usable donors than recorded joint measurements")
    cases = pd.DataFrame(
        dict(
            sex=side,
            partition=p.partition,
            people=1,
            adjusted=log.method.eq("adjusted"),
            unnecessary=log.method.eq("unnecessary"),
            absent_pair=blocked,
            larger_gap=lack & ~blocked,
            other_fallback=~lack & ~log.method.isin(["adjusted", "unnecessary"]),
        )
    )
    return cases.groupby(["sex", "partition"], as_index=False).sum(), pd.DataFrame(rows)


def report(original, adjusted, out):
    out.mkdir(exist_ok=True, parents=True)
    tables = []
    for sex, side in enumerate(SIDES, 1):
        path = f"private-{sex}"
        comparison = check_pairing(original / path, adjusted / path)
        tables.append((*audit(adjusted / path, side), pd.DataFrame([dict(sex=side, **comparison)])))
    for name, frames in zip(["support", "gaps", "checks"], zip(*tables, strict=True), strict=True):
        pd.concat(frames).to_csv(out / f"{name}.csv", index=False, lineterminator="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("adjusted", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    report(args.original, args.adjusted, args.report)
