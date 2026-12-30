"""Transform compatible public assays into the units of the screened tests.

The source notes, handling of special samples and survey documentation are
collected in docs/assays.md. No outcome, age or predicted value is an argument.
"""

import bz2
from functools import lru_cache
from struct import pack

import numpy as np
import pandas as pd


def harmonize_folate(serum, red, hematocrit):
    """Convert paired Bio-Rad results (nmol/L) to the microbiologic scale.

    NHANES III phase 1 was already adjusted to phase 2 before publication.
    The FOLATE_F equations apply the whole blood conversion *before* removing
    the plasma contribution. The two compartments need different adjustments.
    """
    fraction = (hematocrit / 100).where(hematocrit.between(0, 100, inclusive="neither"))
    whole = red * fraction + serum * (1 - fraction)
    x = np.log10(serum.where(serum > 1))
    serum_ma = 10 ** (0.0188 * x**3 - 2.7109 * x**-0.5 + 3.8276)
    whole_ma = 10 ** (0.2204 + 1.017 * np.log10(whole.where(whole > 0)))
    rbc_ma = (whole_ma - serum_ma * (1 - fraction)) / fraction
    return serum_ma, rbc_ma.where(rbc_ma.gt(0))


def bone_phosphatase(hybritech):
    """CDC's LAB11 log spline for pre-2001 BAP values in µg/L.

    The 2001–02 public field already applies the correction where needed.
    """
    x = np.log(hybritech.where(hybritech > 0))
    return np.exp(
        -0.5326
        + 1.1139 * x
        - 0.7963 * (x - 4.5151).clip(lower=0)
        + 0.9660 * (x - 4.9030).clip(lower=0)
    )


def angle(resistance, reactance):
    return np.degrees(np.arctan2(reactance, resistance)).where((resistance > 0) & (reactance >= 0))


def urine_clearance(d, serum):
    """UCr / SCr × volume / minutes, for a complete timed collection.

    The specimen pools all supplied voids. A zero-volume attempt still
    contributes time. Reject unknown time or volume inside the collection,
    even if the survey has a later valid interval.
    """
    total, minutes = collection_totals(d)
    rate = total / minutes.where(minutes.gt(0))
    return (rate * d.URXUCR / serum).where((serum > 0) & (d.URXUCR > 0) & (total > 0))


def collection_totals(d):
    """Return the volume and elapsed minutes behind the clearance measurement."""
    total = pd.Series(0.0, index=d.index)
    minutes = total.copy()
    include = pd.Series(False, index=d.index)
    for i in (3, 2, 1):
        v = d[f"URXVOL{i}"]
        t = d[f"URDTIME{i}"]
        include |= v.gt(0)
        total += v.where(v.ge(0)).where(include, 0)
        minutes += t.where(t.gt(0)).where(include, 0)
    return total, minutes


@lru_cache
def _martin_factors():
    """Read the published 360-cell lookup as numeric data only.

    The archived LDLcalc package stores the six columns and two sets of bounds in the
    pinned XDR file. Parse just those fixed arrays, without loading R code.
    """
    from .source import RAW

    raw = bz2.decompress((RAW / "LDLcalc-lookup.rda").read_bytes())

    def vector(offset, count):
        if raw[offset : offset + 8] != pack(">ii", 14, count):
            raise ValueError("Unexpected Martin table shape")
        return np.frombuffer(raw, dtype=">f8", count=count, offset=offset + 8)

    def after(name):
        if raw.count(name) != 1:
            raise ValueError("Missing LDL factors")
        return raw.index(name) + len(name)

    def cuts(name, n):
        grid = vector(after(name), 2 * n).reshape(n, 2)
        if not np.array_equal(grid[1:, 0], grid[:-1, 1] + 1):
            raise ValueError("Ambiguous Martin table limits")
        return grid[:-1, 1]

    offset = after(b"dfCell360")
    if raw[offset : offset + 8] != pack(">ii", 787, 6):
        raise ValueError("Expected six non-HDL strata")
    lookup = np.column_stack([vector(offset + 8 + j * (8 + 60 * 8), 60) for j in range(6)])
    return cuts(b"TGRanges360", 60), cuts(b"nonHDLRanges360", 6), lookup


def martin_ldl(non_hdl, tg):
    """Martin–Hopkins with the 360 strata used by NHANES, all in mg/dL."""
    if not non_hdl.index.equals(tg.index):
        raise ValueError("Lipids are from different examinations")
    # Many cohorts do not contain both lipid measurements. There is no
    # stratum to look up for these records, even in an otherwise valid exam.
    eligible = tg.between(7, 400, inclusive="left") & non_hdl.ge(0)
    if not eligible.any():
        return pd.Series(np.nan, index=tg.index, dtype=float)
    t, n, factors = _martin_factors()
    divisor = factors[np.searchsorted(t, tg), np.searchsorted(n, non_hdl)]
    estimate = non_hdl - tg / divisor
    valid = eligible & estimate.gt(0)
    return np.floor(estimate + 0.5 + 1e-10).where(valid)
