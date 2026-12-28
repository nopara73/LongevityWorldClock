"""Reassemble the public NHANES III repeat examination on the original scales."""

import re

import numpy as np
import pandas as pd

from lwc.assays import harmonize_folate
from lwc.measure import III_FIELDS, III_MISSING, common, reaction_time, seated
from lwc.source import indexed, xpt
from research.results import SHARED


def read(path, name, keys):
    layout = (path / (name + ".sas")).read_text(encoding="latin1").split("INPUT")[-1].split(";")[0]
    pos = {
        key: (int(a) - 1, int(b or a))
        for key, a, b in re.findall(r"^\s*(\w+)\s+(\d+)(?:-(\d+))?\s*$", layout, re.M)
    }
    data = (path / (name + ".dat")).read_bytes().splitlines()
    if len(data) != 2596 or {len(s) for s in data} != {max(b for a, b in pos.values())}:
        raise ValueError("Unexpected Second Exam layout")

    def values(a, b):
        return pd.to_numeric(
            pd.Series([s[a:b].strip().decode("ascii") for s in data]), errors="coerce"
        )

    return indexed(pd.DataFrame({k: values(*pos[k]) for k in ["SEQN", *sorted(keys & set(pos))]}))


# NHANES III, EXAMSE, CNRMENRT and CNRSDRT. Match the first visit's
# computer test, including the discarded practice block, valid range, and
# minimum number of usable trials. The first ten trials never enter either summary.
SRTT = {f"CNRRT{i}": f"CNPRT{i}" for i in range(11, 51)}
SRTT.update(CNRMENRT="CNPMENRT", CNRSDRT="CNPSDRT")


def repeated(path, study):
    # First-exam eligibility and positive subsample weights remain encoded in the first
    # values. Do not use survey weights to analyze the nonrandom repeat sample.
    fields = {n[:2] + "R" + n[3:]: n for n in III_MISSING}
    fields.update(SRTT)
    keys = set(fields) | {"MXRRDAYS", "MXPRDAYS", "BMRHTFLG", "BMRWTFLG", "SPRRELIA"}
    lab = read(path, "labse", keys)
    exam = read(path, "examse", keys - {"MXPRDAYS"})
    extra = read(path, "lab2se", keys - {"MXPRDAYS"})
    if not (set(lab.index) == set(exam.index) == set(extra.index)):
        raise ValueError("Second exam linkage changed")
    d = lab.join(exam).join(extra).rename(columns=fields)
    d.index = "III-" + d.index.astype(int).astype(str)
    d = d.loc[d.index.intersection(study.people.index)].copy()
    d["sex"] = study.people.loc[d.index, "sex"]
    days = d.MXRRDAYS.where(d.MXRRDAYS.between(1, 52)).fillna(
        d.MXPRDAYS.where(d.MXPRDAYS.between(1, 52))
    )
    d = d.loc[days.notna()].copy()
    # Some repeat widths are one digit shorter than at the first exam.
    limits = {**III_MISSING, "LMP": 8888, "CRP": 8888, "VBP": 88888, "UBP": 88888}

    def col(name):
        return d[name].where(d[name] < limits[name])

    measures = {}
    empty = pd.Series(np.nan, index=d.index)

    def put(key, x):
        measures[key] = x.where(np.isfinite(x))

    def get(key):
        return measures.get(key, empty)

    for k, field in III_FIELDS.items():
        if field in d:
            put(k, col(field))
    seated(put, [col("PEP6" + x + "1") for x in "GHI"], [col("PEP6" + x + "3") for x in "GHI"])
    mean_rt, sd_rt = reaction_time(d)
    put(165, mean_rt)
    put(7479, sd_rt)
    put(847, col("C1PSI").where(col("PHPFAST").between(8, 24, inclusive="left")))
    put(132, harmonize_folate(col("FOPSI"), col("RBPSI"), col("HTP"))[0])
    put(1125, col("CRP") * 10)
    put(109, -0.184 + 0.96 * col("CEP"))
    for k, field in [(1222, "AAP"), (125, "GGPSI"), (960, "HOPSI"), (1235, "TRP")]:
        put(k, col(field))
    # EXAMSE reports both source flags as blank on every row (positions 274
    # and 293). Only the measured MEC fields are used, never self-reports.
    if d[["BMRHTFLG", "BMRWTFLG"]].notna().any().any():
        raise ValueError("Revisit the repeat source flags")
    ht, wt = col("BMPHT"), col("BMPWT")
    put(26, ht)
    put(1253, col("URP"))

    def spiro(key):
        return col(key).where(d.SPRRELIA.eq(1))

    put(84, 0.06 * spiro("SPPPEAK"))
    put(1594, spiro("SPPMMEF") / 1000)
    common(
        d,
        put,
        get,
        ht,
        wt,
        spiro("SPPFEV1"),
        spiro("SPPFVC"),
        spiro("SPPFEV6"),
        col("PHPFAST"),
        col("TGP"),
        col("G1P"),
        col("I1P"),
        col("URP"),
    )
    put(7235, get(115) + 0.8 * (4 - get(123)))
    # No G1PTIM1 equivalent for the timed oral challenge. No derivation from
    # total granulocytes or mononuclear cells for the neutrophil/monocyte rows.
    return pd.DataFrame(measures), days


def linked(study, second, k, sex):
    k = SHARED.get(k, k)
    if k not in second.columns or k not in study.values:
        return None
    people = study.people
    sample = people.index[people.wave.eq("III") & people.sex.eq(sex) & study.values[k].notna()]
    i = sample.intersection(second[k].dropna().index)
    if not len(i):
        return None
    return sample, i


def pairs(study, repeat, k, sex):
    second, days = repeat
    key = linked(study, second, k, sex)
    if key is None:
        return None
    sample, i = key
    k = SHARED.get(k, k)
    people = study.people
    return (
        study.values.loc[i, k].to_numpy(float),
        second.loc[i, k].to_numpy(float),
        people.loc[i, "exam_age"].to_numpy(float),
        days.loc[i].to_numpy(float),
        float(people.loc[sample, "exam_age"].median()),
        len(sample),
    )


def grip_attempts(study, c):
    """Valid first effort on each hand versus all valid efforts at one visit."""
    k, s = c.row["metric"], c.row["sex"]
    parts = []
    for wave in "GH":
        d = xpt("MGX_" + wave).copy()
        d.index = wave + "-" + d.index.astype(int).astype(str)
        people = study.people
        eligible = people.index[people.sex.eq(s) & study.values[k].notna()]
        d = d.loc[d.index.intersection(eligible)]
        t = d.filter(regex=r"^MGXH[12]T[123]$")
        valid = t.where(d[[col + "E" for col in t]].set_axis(t.columns, axis=1).eq(1))
        first = valid[["MGXH1T1", "MGXH2T1"]].dropna()
        both = valid.loc[first.index]
        if k == 7074:
            start = first.sum(axis=1)
            best = both.filter(regex="^MGXH1").max(axis=1) + both.filter(regex="^MGXH2").max(axis=1)
        else:
            start = first.max(axis=1)
            best = both.max(axis=1)
        np.testing.assert_allclose(study.values.loc[best.index, k], best)
        parts.append(pd.DataFrame(dict(a=start, b=best, age=people.loc[best.index, "exam_age"])))
    combined = pd.concat(parts)
    take = combined.age.between(c.ages.min(), c.ages.max())
    if not take.any():
        raise ValueError("No paired grip measurements")
    return combined.loc[take].to_numpy(float).T


def urine_collection(study, c):
    """Spot vs first morning, different days. Protocol sensitivity only."""
    spot, home = (118, 1276) if c.row["metric"] == 118 else (1239, 1275)
    eligible = study.people.sex.eq(c.row["sex"]) & study.people.exam_age.between(
        c.ages.min(), c.ages.max()
    )
    values = study.values.loc[eligible, [spot, home]].dropna()
    if not len(values) or not study.people.loc[values.index, "wave"].eq("F").all():
        raise ValueError("Reconcile the home collection protocol")
    return (
        values[spot].to_numpy(float),
        values[home].to_numpy(float),
        study.people.loc[values.index, "exam_age"].to_numpy(float),
    )
