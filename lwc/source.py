"""One row per survey participant, keyed by wave and participant number."""

import re
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat

from .files import DATA, EVIDENCE, read_json

RAW = DATA / "raw"
CACHE = DATA / "intermediate"
MANIFEST = read_json(EVIDENCE / "files.json")
WAVES = ["III", *"ABCDEFGHIJ"]


def indexed(d):
    d = d.set_index("SEQN")
    if d.index.hasnans or not d.index.is_unique:
        raise ValueError("Missing or duplicated survey identifiers")
    return d


def fixed(name, fields, patterns=()):
    """Read the CDC SAS INPUT block as column positions, without executing SAS."""
    sas = (RAW / (name + ".sas")).read_text(encoding="latin1")
    layout = sas.split("INPUT")[-1].split(";")[0]
    pos = {
        k: (int(start) - 1, int(end or start))
        for k, start, end in re.findall(r"^\s*(\w+)\s+(\d+)(?:-(\d+))?\s*$", layout, re.M)
    }
    keys = ["SEQN", *fields.split()]
    for pattern in patterns:
        keys.extend(k for k in pos if re.fullmatch(pattern, k))
    if len(keys) != len(set(keys)):
        raise ValueError(f"Duplicated field list for {name}")
    path = RAW / (name + (".txt" if name.startswith("DU") else ".dat"))
    # The ASCII data already contain decimal points. Format widths in FORMAT are not scale factors.
    data = path.read_bytes().splitlines()

    def extract(a, b):
        return pd.to_numeric(
            pd.Series([row[a:b].strip().decode("ascii") for row in data]), errors="coerce"
        )

    d = pd.DataFrame({k: extract(*pos[k]) for k in keys})
    return indexed(d)


def mortality(wave):
    year = 1999 + 2 * (ord(wave) - 65) if wave != "III" else None
    name = "III" if year is None else f"{year}_{year + 1}"
    data = (RAW / f"NHANES_{name}_MORT_2019_PUBLIC.dat").read_text(encoding="ascii")
    rows = []
    for row in data.splitlines():
        if not 46 <= len(row) <= 48:
            raise ValueError("Unexpected mortality layout")
        rows.append((int(row[:6]), int(row[14]), row[15], row[45:48]))
    d = indexed(pd.DataFrame(rows, columns=["SEQN", "eligible", "dead", "months"]))
    d["months"] = pd.to_numeric(d.months.str.strip(), errors="coerce")
    d["dead"] = pd.to_numeric(d.dead, errors="coerce")
    valid = d.eligible.eq(1) & d.months.notna()
    if not (d.loc[valid, "months"].ge(0).all() and d.loc[valid, "dead"].isin([0, 1]).all()):
        raise ValueError("Invalid linked follow-up")
    d.loc[~valid, ["dead", "months"]] = np.nan
    return d


def raw_iii(*, include_young=False):
    lab = fixed(
        "III_lab",
        """
        HSAGEIR HSSEX SDPPHASE SDPSTRA6 SDPPSU6 SDPSTRA1 SDPPSU1 SDPSTRA2 SDPPSU2
        WTPFEX6 WTPFEX1 WTPFEX2 WTPFSD6 PHPFAST MXPAXTMR
        WCPSI LMPPCNT LMP MOP GRPDIF MOPDIF EOP BOP RCPSI HGP HTP MVPSI MCPSI MHP RWP
        PLPSI PVPSI DWP FEP TIP PXP FRP FOPSI VBP TCP TGP LCP HDP AAP ABP FBP CRP
        NAPSI SKPSI CLPSI C3PSI SCP PSP UAP SGP BUP TBP CEP TRP ASPSI ATPSI GGPSI LDPSI
        APPSI TPP AMP GHP G1P G2P G1PTIM1 G1PCODE I1P C1PSI URP UBP FHPSI LHPSI PBP UDP UIP
        RBPSI VEP VAP VCP SEP
    """,
    )
    exam = fixed(
        "III_exam",
        """
        HSAGEIR HSSEX BMPWT BMPHT BMPHTFLG BMPWTFLG BMPARMC BMPWAIST BMPBUTTO BMPTHICI
        BMPTRI BMPSUB BMPSUP BMPTHI PEP6DR PEP6G1 PEP6H1 PEP6I1 PEP6G3 PEP6H3 PEP6I3
        PEP12A1 PEP12B1 SPPPEAK SPPFEV1 SPPFEV6 SPPFVC SPPRELIA SPPMMEF CNPMENRT
        CNPCORR1 CNPCORR2 CNPCORR3 CNPCORR4
    """,
    )
    for other in (
        exam,
        # COP in III_lab is an empty placeholder. The re-release has serum cotinine.
        fixed("lab2", "HSAGEIR HSSEX HOPSI VDPSI T4P THP TMP TAP COP"),
        fixed("nh3ecg", "HSAGEIR HSSEX ECPQRS ECPQT ECPRATE ECPPR ECPAXIS1"),
    ):
        # Some children in the examination file have no laboratory record.
        keep = other.HSAGEIR.ge(20)
        if include_young:
            keep |= other.HSAGEIR.between(18, 19) & other.index.isin(lab.index)
        other = other.loc[keep]
        cols = ["HSAGEIR", "HSSEX"]
        if not other.index.isin(lab.index).all() or not np.array_equal(
            lab.loc[other.index, cols].values, other[cols].values, equal_nan=True
        ):
            raise ValueError("Inconsistent NHANES III participant linkage")
        lab = lab.join(other.drop(columns=cols), validate="1:1")
    igf = xpt("ssigf")[["IGP_I"]]
    if not igf.index.isin(lab.index).all():
        raise ValueError("IGF subsample outside the NHANES III laboratory file")
    return lab.join(igf, validate="1:1")


@lru_cache(maxsize=2)
def xpt(stem):
    value, _ = pyreadstat.read_xport(str(RAW / (stem + ".xpt")), encoding="latin1")
    value.columns = value.columns.str.upper()
    if not value.SEQN.mod(1).eq(0).all():
        raise ValueError(f"Non-integer SEQN in {stem}")
    value["SEQN"] = value.SEQN.astype(int)
    return indexed(value)


def suffix(stem):
    # A later wave must never be interpreted as the unsuffixed 1999 examination.
    match = re.search(r"_([A-Z])$", stem)
    return match[1] if match else "A"


# Restrict the added environmental panels to the intended analytes and weights.
# Other columns can collide with existing measures, e.g. LBXHCT in both the
# hydroxycotinine file and the blood count, or duplicate urine creatinine.
EXPOSURE_PANELS = {
    "LAB06HM",
    "L06HM",
    "L06BMT",
    "L06COT",
    "L06UIO",
    "L06UAS",
    "L06UHG",
    "PBCD",
    "COT",
    "COTNAL",
    "UAS",
    "UTAS",
    "UHG",
    "UHM",
    "UM",
    "UIO",
    "UCOT",
}
EXPOSURE_FIELDS = {
    "LBXBSE",
    "LBXBPB",
    "LBXBCD",
    "LBXTHG",
    "LBXCOT",
    "URDUCD",
    "URXUCD",
    "URXUPB",
    "URXUIO",
    "URXUAS",
    "URXUHG",
    "URXCOTT",
}


# Only read the added fields from these releases. In particular OGTT and
# FASTQX repeat fasting fields, and BIX also supplies a second body mass index.
STUDY_FIELDS = {
    "BIX": "BIAEXSTS BIDFIT BIXS050K BIXC050K BIDTBW BIDECF BIDICF",
    "CUSEZN": "WTSA2YR LBXSCU LBXSSE LBXSZN",
    "L06VIT": "LBXVIA LBXVIE LBXVIC",
    "L39EPP": "LBXSEL",
    "L45VIT": "LBXATC LBXVIA",
    "MMA": "LBXMMASI",
    "OGTT": "WTSOG2YR LBXGLT GTDDR2MN GTXDRANK",
    "SSAMH": "SSINHBIN",
    "SSTROP": "WTSSCB2Y WTSSCB4Y SSTNT SSTNTLC",
    "UCOSMO": "URXOAV",
    "VIC": "LBXVIC",
    "VITAEC": "LBXVIA LBXVIE",
    "VIT_B6": "LBXPLP",
}


def continuous(wave):
    """Align each file within its wave, keeping conflicting item names separate."""
    demo = xpt("DEMO" + ("" if wave == "A" else "_" + wave))
    tables = [
        demo[
            [
                k
                for k in demo
                if k
                in (
                    "RIAGENDR",
                    "RIDAGEYR",
                    "SDMVPSU",
                    "SDMVSTRA",
                    "WTMEC2YR",
                    "WTMEC4YR",
                    "RIDAGEEX",
                )
            ]
        ]
    ]
    seen = set(tables[0].columns)
    # Both surplus cardiac files span three cycles despite their A suffix.
    for name in MANIFEST:
        if not name.endswith(".xpt") or name.startswith("DEMO") or name == "ssigf.xpt":
            continue
        stem = Path(name).stem
        extended = stem in {"SSCARD_A", "SSTROP_A"}
        if not (wave in "ABC" if extended else suffix(stem) == wave):
            continue
        t = xpt(stem)
        if not extended and not t.index.isin(demo.index).all():
            raise ValueError(f"Participant outside {wave} in {name}")
        t = t.reindex(demo.index)
        base = re.sub(r"_[A-J]$", "", stem)
        keep = []
        rename = {}
        for col in t:
            if base in STUDY_FIELDS and col not in STUDY_FIELDS[base].split():
                continue
            if (
                base.upper() in EXPOSURE_PANELS
                and col not in EXPOSURE_FIELDS
                and not col.startswith("WT")
            ):
                continue
            if (
                col.startswith("WT")
                and len(col) > 2
                and col[-2:].isdigit()
                and not col.endswith(("YR", "2Y", "4Y"))
            ):
                continue
            if not pd.api.types.is_numeric_dtype(t[col]) and col not in ("SPXNQFV1", "SPXNQFVC"):
                continue
            # Give each subsample weight a source, e.g. THYROD_WTSA2YR.
            if col.startswith("WT") or col in seen:
                rename[col] = base + "_" + col
            seen.add(rename.get(col, col))
            keep.append(col)
        tables.append(t[keep].rename(columns=rename))
    return pd.concat(tables, axis=1, verify_integrity=True)


def linked_wave(wave, minimum, maximum):
    """Read an interview-age window without writing to the model's 20–79 cache."""
    frame = raw_iii(include_young=minimum < 20) if wave == "III" else continuous(wave)
    end = mortality(wave)
    if not frame.index.isin(end.index).all() or (wave != "III" and len(frame) != len(end)):
        raise ValueError(f"Mortality and survey denominators differ in {wave}")
    frame = frame.join(end, validate="1:1")
    if wave == "III":
        keys = "HSAGEIR HSSEX SDPSTRA6 SDPPSU6 WTPFEX6".split()
    else:
        keys = [
            "RIDAGEYR",
            "RIAGENDR",
            "SDMVSTRA",
            "SDMVPSU",
            "WTMEC4YR" if wave in "AB" else "WTMEC2YR",
        ]
    frame[["age", "sex", "stratum", "psu", "weight"]] = frame[keys]
    frame["wave"] = wave
    frame = frame.loc[frame.age.between(minimum, maximum) & frame.weight.gt(0)].copy()
    if frame[["stratum", "psu", "age", "sex"]].isna().any().any():
        raise ValueError(f"Incomplete design fields in {wave}")
    return frame


def harmonized_raw(wave, refresh=False):
    path = CACHE / (wave + ".parquet")
    if path.exists() and not refresh:
        return pd.read_parquet(path)
    frame = linked_wave(wave, 20, 79)
    CACHE.mkdir(parents=True, exist_ok=True)
    frame.to_parquet(path)
    return frame


if __name__ == "__main__":
    for w in WAVES:
        d = harmonized_raw(w, True)
        print(w, len(d), d.shape[1], d.dead.count(), int(d.dead.sum()), flush=True)
