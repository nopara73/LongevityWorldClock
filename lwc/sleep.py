"""Deterministic summaries of the public NHANES 2011-14 wrist classifications."""

import lzma
from functools import lru_cache

import numpy as np
import pandas as pd

from .source import RAW


def summarize(days):
    # Time is local clock time. Convert the first week to noon-to-noon windows.
    window = np.zeros((8, 1440), dtype="uint8")
    for day, x in days.items():
        if 1 <= day <= 8:
            window[day - 1] = x
    nights = window.ravel()[720:-720].reshape(7, 1440)
    ok = (nights[:-1] > 0) & (nights[1:] > 0)
    sri = 200 * np.mean((nights[:-1] == nights[1:])[ok]) - 100 if ok.sum() >= 4320 else np.nan
    bouts = []
    for day in nights:
        if np.count_nonzero(day) < 1200:
            continue
        asleep = np.flatnonzero(day == 2)
        if len(asleep) < 120:
            continue
        # The main sleep episode may include brief interruptions.
        s = max(np.split(asleep, np.flatnonzero(np.diff(asleep) > 60) + 1), key=len)
        if len(s) < 120 or s[0] < 15 or s[-1] >= 1425:
            continue
        interval = day[s[0] : s[-1] + 1]
        if np.mean(interval == 0) > 0.05:
            continue
        bouts.append((len(s), s[0], np.sum(interval == 1), (s[0] + s[-1] + 1) / 2))
    if len(bouts) < 3:
        return [np.nan] * 5 + [sri]
    duration, _, wake, _ = np.mean(bouts, axis=0)
    spread, start, _, midpoint = np.std(bouts, axis=0, ddof=1)
    return [duration, wake, spread, start, midpoint, sri]


@lru_cache(maxsize=1)
def sleep():
    days = {}
    with lzma.open(RAW / "PAXPREDM.csv.xz") as p, lzma.open(RAW / "PAXFLGSM.csv.xz") as f:
        if next(p) != next(f):
            raise ValueError("Wrist file headers differ")
        for row, flags in zip(p, f, strict=True):
            i, day, w, seq = row.rstrip().split(b",", 3)
            ii, j, ww, quality = flags.rstrip().split(b",", 3)
            if (i, day, w) != (ii, j, ww):
                raise ValueError("Mismatched wrist files")
            group = days.setdefault(int(i), {})
            if int(day) in group:
                raise ValueError("Duplicate day")
            # One validated digit per minute and one comma between minutes.
            vals = seq.replace(b"NA", b"0")
            bad = quality.replace(b"FALSE", b"0").replace(b"TRUE", b"1").replace(b"NA", b"1")
            if (
                vals[1::2] != b"," * 1439
                or bad[1::2] != b"," * 1439
                or len(vals) != 2879
                or len(bad) != 2879
            ):
                raise ValueError("Unexpected minute encoding")
            st = np.frombuffer(vals[::2], dtype="uint8") - 48
            st[(np.frombuffer(bad[::2], dtype="uint8") != 48) | (st > 2)] = 0
            group[int(day)] = st
    return pd.DataFrame.from_dict(
        {i: summarize(d) for i, d in days.items()},
        orient="index",
        columns=[71, 73, 6480, 6481, 7066, 75],
    )
