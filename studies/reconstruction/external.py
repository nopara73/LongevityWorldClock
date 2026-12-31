"""Protocol-specific additions for the grip overlap check. No outcome linkage."""

import io
from hashlib import sha256

import numpy as np
import pandas as pd

from lwc.splits import folds, partition

EXTERNAL = {"KOMPAS", "Rink", "EDOC", "Surgery"}
HASHES = {
    "cz.tsv": "a0ae0df04a29aa6057a04406d5a35f8f9031b3024d4e99211250eb823116f93b",
    "0274894.s001": "8611304ade8786860e7eff00f448d8c50f2d7dbacc0a1b6ba105fc47b4f06403",
    "DataSet.sav": "9ebf59b41cc859df56dea44c4b3e6b6ebb1b68003b9b450c2e91d3e9d3aeb521",
    "0220334.s001": "8298f57b2265dcd84b0b8b2d6ecae90c6e8446e9d5ca72112daf156820e24c16",
}


def group_frame(p):
    units = p.wave.isin(EXTERNAL)
    if not units.any():
        return p
    if p.index.has_duplicates or p.loc[units, "cluster"].isna().any():
        raise ValueError("Unknown external cluster or repeated participant")
    group = pd.Series(p.index, index=p.index)
    group.loc[units] = p.loc[units, "cluster"]
    return p.set_axis(group)


def groups(p):
    g = group_frame(p)
    return partition(g[~g.index.duplicated()]).reindex(g.index).set_axis(p.index)


def additions(folder):
    import pyreadstat

    for filename, expected in HASHES.items():
        if sha256((folder / filename).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Changed cohort {filename}")

    def assemble(name, uid, cluster, age, sex, values):
        if not uid.is_unique or cluster.isna().any() or not sex.isin([1, 2]).all():
            raise ValueError("Unidentified participant, group or sex")
        q = pd.DataFrame(
            dict(
                sex=sex,
                exam_age=age,
                age=np.floor(age).astype(int),
                wave=name,
                source=name,
                cluster=name + "-" + cluster.astype(str),
            )
        )
        y = pd.DataFrame(values)
        if not q.index.equals(y.index):
            raise ValueError("Unpaired external data")
        q.index = y.index = name + "-person-" + uid.astype(str)
        q["partition"] = groups(q)
        q["fold"] = folds(group_frame(q))
        if "transferrin" in y:
            y[128] = np.round(y.transferrin * 25.2) * 5.5845
            y[129] = 100 * y[127] / y[128]
        if 7191 in y:
            y[7074] = y[53] + y[7191]
        if 28 in y:
            y[6628] = y[28] - np.pi * y[474] / 10
        y.columns = pd.MultiIndex.from_tuples([(k, name) for k in y], names=["metric", "protocol"])
        ok = q.age.between(20, 79)
        return q[ok], y[ok]

    def grip(a, b):
        return {53: np.maximum(a, b), 7191: np.minimum(a, b)}

    z = pd.read_csv(folder / "cz.tsv", sep=" ")
    np.testing.assert_array_equal(z.aVKFE, np.round(25.2 * z.aTRF))
    np.testing.assert_allclose(z.aSATTRF, 100 * z.aFE / z.aVKFE, rtol=0, atol=0.5)
    yield assemble(
        "KOMPAS",
        z.ID,
        z.FAM,
        z.aAGE,
        z.SEX.map({"M": 1, "F": 2}),
        {53: z.aHG, 126: z.aFERR, 127: z.aFE * 5.5845, "transferrin": z.aTRF, 960: z.aHCY},
    )
    z = pd.read_excel(io.BytesIO((folder / "0274894.s001").read_bytes()), engine="calamine")
    if z.duplicated().any():
        raise ValueError("Duplicated athlete")
    yield assemble(
        "Rink",
        z.index,
        z.CLUB.str.encode("utf8").map(bytes.hex),
        z.CHRONOLOGICAL_AGE,
        pd.Series(1, index=z.index),
        {**grip(z.HANDGRIP_RIGTH, z.HANDGRIP_LEFT), 29: z.RMT_C, 474: z.SKINF_TRIC},
    )
    z, _ = pyreadstat.read_sav(str(folder / "DataSet.sav"))
    z = z[z.PROBMS.eq(0) & z[["FPM_SAUD_DIR", "FPM_SAUD_ESQ", "CIRCQUA_MED"]].gt(0).all(axis=1)]
    # No published person identifier. Keep at most one exact duplicate row.
    z = z.drop_duplicates()
    yield assemble(
        "EDOC",
        z.index,
        z.COD_UPA,
        z.IDADE,
        z.SEXOCOD.map({2: 1, 1: 2}),
        {**grip(z.FPM_SAUD_DIR, z.FPM_SAUD_ESQ), 21: z.CIRCQUA_MED},
    )
    z, _ = pyreadstat.read_sav(str(folder / "0220334.s001"))
    yield assemble(
        "Surgery",
        z.id,
        z.id,
        z.Age,
        z.Sex.map({2: 1, 1: 2}),
        {**grip(z.HSGD, z.ndHSG), 28: z.AC, 474: z.TSFmm},
    )


def append(people, measurements, folder):
    p, x = zip(*additions(folder), strict=True)
    return (
        pd.concat([people, *p], verify_integrity=True),
        pd.concat([measurements, *x], verify_integrity=True),
    )
