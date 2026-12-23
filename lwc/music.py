"""Adult ambulatory heart failure patients from the open MUSIC release 1.0.1."""

import numpy as np
import pandas as pd

from .clinical import records
from .source import CACHE, RAW

NAME = "MUSIC-2003"
LABS = {
    123: ("Albumin (g/L)", 0.1),
    119: ("ALT or GPT (IU/L)", 1.0),
    120: ("AST or GOT (IU/L)", 1.0),
    95: ("Total Cholesterol (mmol/L)", 38.67),
    109: ("Creatinine", 1 / 88.4),
    125: ("Gamma-glutamil transpeptidase (IU/L)", 1.0),
    100: ("Hemoglobin (g/L)", 0.1),
    94: ("HDL (mmol/L)", 38.67),
    112: ("Potassium (mEq/L)", 1.0),
    111: ("Sodium (mEq/L)", 1.0),
    124: ("Protein (g/L)", 0.1),
    136: ("TSH (mIU/L)", 1.0),
}


def music():
    x = pd.read_csv(RAW / "music-subject-info.csv", encoding="latin1", sep=";", decimal=",")
    ids = x["Patient ID"]
    if not ids.is_unique or len(ids) != 992:
        raise ValueError("MUSIC participant linkage changed")
    # The two average RR fields differ only by a trailing space in this release.
    # Neither is a substitute for the R peaks in the specified resting window.
    age = pd.to_numeric(x.Age.mask(x.Age.eq(">89")))
    status = x["Exit of the study"]
    cause = x["Cause of death"]
    follow = x["Follow-up period from enrollment (days)"]
    # Codebook: 3 death of any cause, 2 transplant, 1 lost. The 695 survivors
    # have blank exit and explicit cause 0. Check these against the study totals.
    died = status.eq(3)
    if (
        status.fillna(0).value_counts().to_dict() != {0: 695, 1: 11, 2: 20, 3: 266}
        or not cause.gt(0).equals(died)
        or not cause.isin([0, 1, 3, 6, 7]).all()
        or not follow.gt(0).all()
        or not follow.clip(upper=1460).eq(x.days_4years).all()
    ):
        raise ValueError("MUSIC follow-up or censoring mismatch")
    # The public record for one patient over 89 does not disclose exact age.
    d = records(
        x.index[age.notna()],
        NAME,
        x["Gender (male=1)"].map({1: 1, 0: 2}),
        age,
        died.astype(int),
        follow * (12 / 365.25),
    )
    d["cm"] = x["Height (cm)"]
    d["kg"] = x["Weight (kg)"]
    for k, (label, factor) in LABS.items():
        if k == 109:
            label = next(c for c in x if c.startswith("Creatinine (") and c.endswith("mol/L)"))
        d[f"v{k}"] = x[label] * factor
    # Confirm the corrected QT convention rather than merging unlike corrections.
    expected = x["QT interval (ms)"] / np.sqrt(x["Average RR (ms) "] / 1000)
    if (x["QT corrected "] - expected).abs().max() > 0.51:
        raise ValueError("MUSIC correction differs from Bazett")
    # PR has a sentinel for absent P waves. Limit all four durations to sinus rhythm.
    sinus = x["ECG rhythm "].eq(0)
    for k, c in [
        (545, "QT corrected "),
        (682, "PR interval (ms)"),
        (690, "QRS duration (ms)"),
        (691, "QT interval (ms)"),
    ]:
        d[f"v{k}"] = x[c].where(sinus & x[c].between(1, 998))
    short = pd.read_parquet(CACHE / "music.parquet")
    if set(short.index) != set(ids[sinus & x["Hig-resolution ECG available"].eq(1)]):
        raise ValueError("Wrong ECG subset")
    for k in short.columns:
        d[f"v{k}"] = ids.map(short[k])
    d.index = ids.loc[d.index].str.slice(1).astype(int)
    return d
