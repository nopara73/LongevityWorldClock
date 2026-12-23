"""Count permanent teeth with untreated coronal caries, excluding third molars.

A sound or restored mouth may genuinely score zero. Incomplete exams, missing
sites, and mouths without assessable permanent teeth cannot provide that zero.
See the protocol and survey-specific keys in docs/assays.md.
"""

import numpy as np
import pandas as pd

POSITIONS = [i for i in range(2, 32) if i not in (16, 17)]


def third_survey(frame):
    # Four quadrants, each starting with three anterior teeth. The first
    # surface of each of these teeth is an unused slot in the record.
    names = [f"DEPCS{i}" for i in range(1, 141)]
    sites = frame[names].to_numpy(dtype=float).reshape(len(frame), 28, 5)
    expected = np.ones((28, 5), dtype=bool)
    expected[np.arange(28) % 7 < 3, 0] = False
    # 00 means present but excluded. Missing and unerupted teeth have
    # explicit codes. A primary tooth never contributes to the count.
    valid = np.isin(sites[:, expected], [1, 2, 3, 4, 5, 7, 8, 10, 11, 12, 13]).all(axis=1)
    permanent = np.isin(sites, [5, 7, 8]).any(axis=(1, 2))
    count = (sites == 7).any(axis=2).sum(axis=1)
    return pd.Series(count, index=frame.index).where(frame.DEPCCFLG.eq(1) & valid & permanent)


def continuous_survey(frame, wave):
    if wave not in {"A", "B", "C", "G", "H", "I", "J"}:
        raise ValueError("No compatible coronal chart for this survey")
    prefix = "OHD" if wave == "B" else "OHX"
    status = "OHASCST3" if wave in "ABC" else "OHDDESTS"
    fields = [f"{prefix}{i:02d}" for i in POSITIONS]
    codes = frame[[f + "CTC" for f in fields]]
    valid = codes.isin(list("ADEFJKMPQRSTUXZ")).all(axis=1)
    permanent = codes.isin(["S", "F", "Z"]).any(axis=1)
    affected = codes.eq("Z").to_numpy(copy=True)
    if wave in "ABCGH":
        # Through 2014 Z also included restorations. At least one surface
        # must be coded 0–4 for decay. Codes 5–9 alone mean restoration.
        calls = frame[[f + "CSC" for f in fields]]
        usable = calls.apply(lambda col: col.str.fullmatch("[0-9]+", na=False))
        valid &= (~affected | usable.to_numpy()).all(axis=1)
        decay = calls.apply(lambda col: col.str.contains("[0-4]", na=False))
        affected &= decay.to_numpy()
    # In 2015–18 Z explicitly denotes caries, F denotes restoration and
    # the same digits in surface strings can encode restoration materials.
    return pd.Series(affected.sum(axis=1), index=frame.index).where(
        frame[status].eq(1) & valid & permanent
    )
