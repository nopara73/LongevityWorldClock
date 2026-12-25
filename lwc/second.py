"""NHANES II (1976–80). Match the baseline tapes to the original 1992 linkage.

Column numbers are the one-based positions in the NCHS questionnaires.
The three examination files share the same sample and public design fields.
"""

from zipfile import ZipFile

import pandas as pd

from .source import RAW, fixed

SHARED = {55: "sex", 190: "age", 282: "weight", 324: "stratum", 326: "psu"}
DIFFERENTIAL = {
    131,
    132,
    1426,
    967,
    971,
    972,
    973,
    974,
    994,
    1022,
    1040,
    6669,
    6670,
    6671,
    7149,
    7150,
    7152,
    7483,
}


def _tape(code, prefix, columns):
    fields = " ".join(f"N2{prefix}{k:04d}" for k in [*SHARED, *columns])
    return fixed("DU" + code, fields).rename(columns=lambda x: int(x[-4:]))


def _linkage():
    with ZipFile(RAW / "h2ms1992.zip") as archive:
        rows = archive.read("H2M1992.DAT").splitlines()
    fields = {
        "SEQN": (1, 5),
        "status": (17, 17),
        "last_month": (18, 19),
        "last_year": (22, 23),
        "exam_month": (33, 34),
        "exam_year": (37, 38),
        "age": (39, 40),
        "stratum": (41, 42),
        "psu": (43, 43),
        "sex": (46, 46),
        "death_month": (61, 62),
        "death_year": (65, 66),
        "weight": (69, 74),
    }
    m = pd.DataFrame(
        {
            k: pd.to_numeric(pd.Series([r[start - 1 : end].strip().decode("ascii") for r in rows]))
            for k, (start, end) in fields.items()
        }
    ).set_index("SEQN", verify_integrity=True)
    if m.status.value_counts().to_dict() != {1: 7105, 2: 2145, 3: 2}:
        raise ValueError("Unrecognized NHANES II mortality release")
    alive, dead = m.status.eq(1), m.status.eq(2)
    if not (m.last_month.eq(12) & m.last_year.eq(92))[alive].all():
        raise ValueError("Inconsistent 1992 censoring date")
    if not (m.death_month.eq(m.last_month) & m.death_year.eq(m.last_year))[dead].all():
        raise ValueError("Inconsistent 1992 death date")
    m["dead"] = dead.astype(float).where(alive | dead)
    m["months"] = 12 * (m.last_year - m.exam_year) + m.last_month - m.exam_month
    if not m.months.notna().equals(m.dead.notna()) or m.months.lt(0).any():
        raise ValueError("Unusable NHANES II follow-up")
    return m


def _verified_exam(body, exam, lab, follow):
    d = lab[list(SHARED)].rename(columns=SHARED)
    for frame in [body, exam]:
        check = frame[list(SHARED)].rename(columns=SHARED)
        if not d.sort_index().equals(check.sort_index()):
            raise ValueError("NHANES II baseline tapes disagree")
    if not d.reindex(follow.index).eq(follow[d.columns]).all().all():
        raise ValueError("NHANES II registered mortality does not match the examination")
    return d.join(follow[["dead", "months"]], how="left", validate="1:1")


def _in(frame, key, low, high, divisor=1):
    v = frame[key]
    return v.where(v.between(low, high)) / divisor


def _laboratory(d, lab):
    d["fast_weight"] = lab[294]
    d["lead_weight"] = lab[300]
    d["ferritin_weight"] = lab[328]
    d["special_weight"] = lab[334]
    d["hdl_stratum"] = _in(lab, 438, 1, 31)
    for metric, key, low, high, divisor in [
        (102, 365, 225, 798, 100),
        (108, 368, 21, 735, 10),
        (127, 381, 7, 343, 1),
        (128, 384, 157, 792, 1),
        (123, 390, 20, 59, 10),
        (1435, 393, 1, 181, 10),
        (1461, 396, 42, 240, 1),
        (1432, 399, 11, 346, 1),
        (1512, 409, 2, 116, 1),  # Whole-blood lead (µg/dL), 888/999 unavailable
        (94, 434, 15, 187, 1),
        (126, 475, 1, 1596, 1),
        (131, 487, 54, 5553, 1),
        (109, 511, 3, 169, 10),
        (140, 514, 5, 9, 1),  # Urine pH, 1 and 2 are missing codes.
    ]:
        d[f"v{metric}"] = _in(lab, key, low, high, divisor)
    d["v1426"] = _in(lab, 479, 25, 3089) * 2.266
    d["v132"] = _in(lab, 483, 2, 795, 10) * 2.266
    # The hematology and cholesterol flags have opposite meanings.
    d["v101"] = _in(lab, 357, 145, 617, 10).where(lab[360].eq(1))
    d["v100"] = _in(lab, 361, 37, 202, 10).where(lab[364].eq(1))
    d["v95"] = _in(lab, 421, 80, 828).where(lab[424].eq(2))
    for metric, key, low, high, first, second in [
        (103, 371, 507, 1263, 101, 102),
        (104, 375, 124, 435, 100, 102),
        (105, 378, 237, 446, 100, 101),
        (129, 387, 31, 943, 127, 128),
    ]:
        observed = d[f"v{first}"].notna() & d[f"v{second}"].notna()
        d[f"v{metric}"] = _in(lab, key, low, high, 10).where(observed)
    # The first specimen is usable without a fasting restriction. Require
    # the morning session and actual duration for fasting lipids and glucose.
    d["fast_hours"] = _in(lab, 430, 10, 16).where(lab[433].eq(1))
    d["plasma"] = _in(lab, 466, 31, 400)
    d["v966"] = _in(lab, 472, 26, 703).where(d.fast_hours.notna())
    d["fast_tg"] = _in(lab, 426, 16, 2604)
    counts = lab[list(range(491, 510, 2))]
    valid = counts.sum(axis=1).eq(100) & counts.ne(99).all(axis=1)
    for metric, key in [(994, 503), (1022, 507), (1040, 509)]:
        d[f"v{metric}"] = lab[key].where(valid)
    for metric, pct in [
        (967, lab[505]),
        (971, d.v994),
        (972, d.v1022),
        (973, d.v1040),
        (974, lab[501] + lab[499]),
    ]:
        d[f"v{metric}"] = d.v108 * pct.where(valid) / 100


def second_examination():
    body = _tape("5301", "BM", [51, 53, 184, 188, 368, 371, 384, 387, 391, 394, 412, 417, 418, 425])
    exam = _tape("5302", "PE", [408, 411, 414, 771, 774])
    lab = _tape(
        "5411",
        "LB",
        [
            294,
            300,
            328,
            334,
            357,
            360,
            361,
            364,
            365,
            368,
            371,
            375,
            378,
            381,
            384,
            387,
            390,
            393,
            396,
            399,
            409,
            421,
            424,
            426,
            430,
            433,
            434,
            438,
            466,
            472,
            475,
            479,
            483,
            487,
            *range(491, 512, 2),
            514,
        ],
    )
    d = _verified_exam(body, exam, lab, _linkage())
    elapsed = 12 * (body[188] - body[53]) + body[184] - body[51]
    if not (elapsed - 12 * d.age).between(0, 12).all():
        raise ValueError("NHANES II examination months disagree with completed ages")
    d["exam_age"] = elapsed / 12
    d["wave"] = "II-1976"
    # Blank imputation fields identify observed anthropometry.
    for name, key, flag, low, high, divisor in [
        ("kg", 412, 417, 533, 17588, 100),
        ("cm", 418, 425, 766, 2000, 10),
        ("v28", 368, 371, 1, 576, 10),
        ("v474", 384, 387, 5, 650, 10),
        ("v438", 391, 394, 5, 650, 10),
    ]:
        d[name] = _in(body, key, low, high, divisor).where(body[flag].isna())
    d["v9"] = _in(exam, 408, 30, 250)
    # Only seated readings. The intervening recumbent reading is ineligible.
    d["v528"] = _in(exam, 411, 70, 300)
    d["v529"] = _in(exam, 771, 70, 300)
    d["v7"] = (d.v528 + d.v529) / 2
    d["v8"] = (_in(exam, 414, 1, 240) + _in(exam, 774, 1, 240)) / 2
    _laboratory(d, lab)
    fields = ["ECPRATE", "ECPQRS", "ECPQT", "ECPPR", "ECPAXIS1", "ECPAXIS2", "ECPP2"]
    ecg = fixed("nh2ecg", "HSAGEIR HSSEX " + " ".join(fields))
    check = d.reindex(ecg.index)
    if not (check.sex.eq(ecg.HSSEX) & (check.age - ecg.HSAGEIR).between(0, 1)).all():
        raise ValueError("NHANES II ECG and examination records disagree")
    d = d.join(ecg[fields], validate="1:1")
    return d.loc[d.age.between(20, 79) & d.weight.gt(0)].copy()
