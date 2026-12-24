"""Historical paired-exam calculations for the v2026-12-24.2 study only.

The current screen excludes progression before acquiring data. The older
study used the files listed in that edition's manifest, with this rule:

A change is unknowable at the first exam. Its measurement age and remaining
observation time must move together. Never copy these results onto the first
exam in the joint panel or make a new participant out of a second visit.
"""

import re

import numpy as np
import pandas as pd

from .source import RAW

WEIGHT_CHANGE, WEIGHT_RATE, BMI_CHANGE = 7522, 7523, 7524
SIX_MONTH_LOSS = 7227
LB_TO_KG = 0.45359237


def _long(prefix, data, columns):
    """Return one value per person and test with that test's own time origin."""
    rows = []
    for k, value in columns.items():
        valid = value.notna() & np.isfinite(value) & data.age.between(20, 79) & data.months.gt(0)
        z = data.loc[valid, ["age", "months"]].copy()
        z["uid"] = prefix + "-" + z.index.astype(str)
        z["metric"] = k
        z["valuenum"] = value.loc[valid]
        rows.append(z)
    result = pd.concat(rows, ignore_index=True)
    if result.duplicated(["uid", "metric"]).any():
        raise ValueError("Duplicate longitudinal observation")
    return result


def survey_interviews():
    """1982–84 NHEFS physical measurements, file positions from the CDC labels."""
    layout = (RAW / "intv82.inputs.labels.txt").read_text("ascii", errors="ignore")
    fields = "SEQNUM1 FINTDMO FINTDYR NEXDTMO NEXDTYR SEXSUBJ SUBAGE RECAGENH PMR5b1 PMR5b2".split()
    spec = {
        name: (int(pos) - 1, int(pos) - 1 + int(size))
        for pos, name, size in re.findall(r"@(\d+)\s+(\w+)\s+\$CHAR(\d+)\.", layout)
    }
    return pd.read_fwf(
        RAW / "N82int.txt", colspecs=[spec[key] for key in fields], names=fields
    ).set_index("SEQNUM1")


def survey_changes(baseline, subsequent):
    """Compare observed scale weights. Ignore K4 (reported) and top-coded readings."""
    if not subsequent.index.is_unique or len(subsequent.index.difference(baseline.index)):
        raise ValueError("Unmatched or repeated NHEFS interview")
    later = subsequent.join(
        baseline[["NEXAMMO", "NEXAMYR", "age", "sex", "months", "kg", "cm"]],
        how="left",
        validate="1:1",
    )
    if not (
        later.NEXAMYR.eq(later.NEXDTYR)
        & later.NEXAMMO.eq(later.NEXDTMO)
        & later.age.eq(later.RECAGENH)
        & later.sex.eq(later.SEXSUBJ)
    ).all():
        raise ValueError("Inconsistent NHEFS linkage to the first examination")
    # 995 is 301 lb or more, 996 unsatisfactory, 997 inapplicable, 999 unknown.
    # The repeat is a replacement following an unsatisfactory first reading.
    measured = later.PMR5b1.where(later.PMR5b1.between(69, 300))
    repeat = later.PMR5b2.where(later.PMR5b2.between(69, 300))
    if (repeat.notna() & ~later.PMR5b1.eq(996)).any():
        raise ValueError("Review the NHEFS repeat weight protocol")
    kg = measured.fillna(repeat) * LB_TO_KG
    elapsed = (later.FINTDYR - later.NEXAMYR) * 12 + later.FINTDMO - later.NEXAMMO
    dates = later.FINTDMO.between(1, 12) & later.FINTDYR.between(82, 84)
    if (kg.notna() & ~(dates & elapsed.gt(0))).any():
        raise ValueError("Invalid NHEFS remeasurement date")
    if (
        kg.notna()
        & later.SUBAGE.between(20, 79)
        & (later.SUBAGE - later.age - elapsed / 12).abs().gt(1)
    ).any():
        raise ValueError("Inconsistent NHEFS remeasurement age")
    later["age"] = later.SUBAGE
    later["months"] -= elapsed
    change = kg - later.kg
    # Month-resolution dates support the mean rate over the interval only.
    weeks = elapsed * 365.25 / (12 * 7)
    return _long(
        "I-1971",
        later,
        {
            WEIGHT_CHANGE: change,
            WEIGHT_RATE: change / weeks.where(weeks.gt(0)),
            BMI_CHANGE: change / (later.cm.where(later.cm.gt(0)) / 100) ** 2,
        },
    )


def clinic_changes(prefix, chart, patients, start, end):
    """Use charted weights within follow-up. Never select a pair using survival."""
    rows = chart.loc[
        chart.result_name.isin(["Weight (Lbs)", "Height (Inches)"])
        & chart.chartdate.ge(chart.subject_id.map(start))
    ].copy()
    rows["reading"] = pd.to_numeric(rows.result_value, errors="coerce")
    rows = rows[rows.reading.gt(0) & np.isfinite(rows.reading)].sort_values(
        ["subject_id", "chartdate", "seq_num"]
    )
    day = (
        rows.drop_duplicates(["subject_id", "chartdate", "result_name"])
        .pivot(index=["subject_id", "chartdate"], columns="result_name", values="reading")
        .reindex(columns=["Weight (Lbs)", "Height (Inches)"])
        .reset_index()
    )
    day["kg"] = day["Weight (Lbs)"] * LB_TO_KG
    # One adult height is entered as five inches. Even its stored BMI
    # reproduces that error. Do not guess feet, shift decimals or carry
    # another day's height forward. Weight itself is a distinct field.
    inches = day["Height (Inches)"]
    day["bmi"] = day.kg / (inches.where(inches.ge(12)) * 0.0254) ** 2

    def paired(field, *, half_year=False):
        v = day.dropna(subset=[field])[["subject_id", "chartdate", "kg", "bmi"]]
        if half_year:
            # Dates shift together within a participant. Six consecutive
            # calendar months can span 181–184 days, including leap years.
            pairs = v.merge(v, on="subject_id", suffixes=("_a", "_b"))
            gap = (pairs.chartdate_b - pairs.chartdate_a).dt.days
            pairs = pairs[gap.between(181, 184)]
        else:
            first = v.drop_duplicates("subject_id")
            next_visit = v[v.duplicated("subject_id")].drop_duplicates("subject_id")
            pairs = first.merge(next_visit, on="subject_id", suffixes=("_a", "_b"))
        pairs = pairs.sort_values(["chartdate_b", "chartdate_a"])
        pairs = pairs.drop_duplicates("subject_id").set_index("subject_id")
        days = (pairs.chartdate_b - pairs.chartdate_a).dt.days
        if not days.gt(0).all():
            raise ValueError("The second outpatient date must follow the first")
        pairs["age"] = patients.anchor_age - patients.anchor_year + pairs.chartdate_b.dt.year
        pairs["months"] = (end - pairs.chartdate_b).dt.days * (12 / 365.25)
        # If the number of pounds on one date equals the number of
        # kilograms on the other to the nearest unit, a switch of units
        # cannot be ruled out. Suppress the pair rather than convert twice
        # or search for a more convenient follow-up value.
        a, b = pairs.kg_a, pairs.kg_b
        ambiguous = a.round().eq((b / LB_TO_KG).round()) | b.round().eq((a / LB_TO_KG).round())
        diff = (pairs[field + "_b"] - pairs[field + "_a"]).mask(ambiguous)
        if half_year:
            values = {SIX_MONTH_LOSS: -100 * diff / pairs.kg_a}
        elif field == "kg":
            values = {WEIGHT_CHANGE: diff, WEIGHT_RATE: diff * 7 / days}
        else:
            values = {BMI_CHANGE: diff}
        return _long(prefix, pairs, values)

    return pd.concat([paired("kg"), paired("bmi"), paired("kg", half_year=True)], ignore_index=True)
