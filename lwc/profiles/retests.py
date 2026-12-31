"""Separate visits and standalone repeat panels. No Step 14 tests or selections."""

from types import SimpleNamespace

import numpy as np
import pandas as pd

from studies.variation import files, grip, pairs

from ..files import write_json
from .bridges import UNFLAGGED, legacy_limits, vitamin_c
from .database import read_table
from .protocols import leaves


def qualified(second):
    result = second.copy()
    # The repeat reader has already decoded its shorter nonresponse codes
    # and calculated the same clinical units. Exclude limits transitively.
    limits = list(legacy_limits("III"))
    limits.extend(
        ([name], code, "floor") for name, codes in UNFLAGGED["III"].items() for code in codes
    )
    for fields, code, _note in limits:
        raw = fields[0]
        k = {"CRP": 1125, "URP": 1253, "I1P": 961, "C1PSI": 847}.get(raw)
        if k is None:
            k = next((i for i, name in pairs.III_FIELDS.items() if name == raw), None)
        if k not in second:
            continue
        bad = second[k].sub(code * (10 if k == 1125 else 1)).abs().lt(1e-8)
        for j in second:
            if k in leaves("III", j):
                result.loc[bad, j] = np.nan
    if 1435 in result:
        adjusted = vitamin_c(result[1435])
        result[1435] = adjusted.where(adjusted.gt(0))
    # No VID_NH3 standardized re-exam and no verified common total vitamin D.
    if 130 in result:
        result[130] = np.nan
    return result


def retests(folder, repeat, workbooks):
    files.verify(repeat)
    people = read_table(folder, "III", "people")
    use = people.loc[people.partition.eq("development")]
    second, days = pairs.repeated(repeat, SimpleNamespace(people=use))
    if second.index.has_duplicates or not second.index.isin(use.index).all():
        raise ValueError("Repeat leakage")
    first = read_table(folder, "III", "qualified").reindex(second.index)
    out = qualified(second)
    out = out.where(first.reindex(columns=out.columns).notna())
    for frame, name in [(second, "reported"), (out, "paired")]:
        frame.rename(columns=str).assign(days=days.reindex(frame.index)).to_parquet(
            folder / f"repeat.{name}.parquet"
        )
    # Keep dedicated repeat studies independent of the cohort profiles.
    # Never equate dominant hand, best of both, hand sum or treated leg sites.
    hands, dominant = grip.readings(workbooks)
    for name, data in hands.items():
        both = grip.bilateral(data)
        rows = {
            "best": both[53],
            "sum": both[7074],
            "other": data.min(axis=2),
            "hand1": data[:, :, 0],
            "hand2": data[:, :, 1],
        }
        np.testing.assert_allclose(rows["sum"], rows["best"] + rows["other"])
        pd.DataFrame(
            {f"{k}_{i + 1}": v[:, i] for k, v in rows.items() for i in range(2)}
        ).to_parquet(folder / f"grip.{name}.parquet", index=False)
    pd.DataFrame(dominant, columns=["first", "second", "third"]).to_parquet(
        folder / "grip.dominant.parquet", index=False
    )
    # Verify the proxy source without entering anyone in the calf series.
    sheet = (
        grip.load(workbooks, "leg").get_sheet_by_name("Original").to_python(skip_empty_area=False)
    )
    leg = np.asarray([row[8:12] for row in sheet[2:34]], float)
    np.testing.assert_allclose(leg.mean(axis=0), sheet[34][8:12])
    pd.DataFrame(leg, columns=["left1", "right1", "left2", "right2"]).to_parquet(
        folder / "fixed-site-leg.parquet", index=False
    )
    write_json(
        folder / "retests.json",
        dict(
            sources={key: v[-1] for key, v in grip.FILES.items()},
            repeat=files.SHA256,
            matching=sorted(grip.SHORT),
            separate=["controls", "exercise", "judo", "dominant", "leg"],
            paired={str(k): int(x.count()) for k, x in out.items()},
        ),
    )
