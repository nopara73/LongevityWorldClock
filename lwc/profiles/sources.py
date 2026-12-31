"""Reconcile survey readings and flags against the pinned original files."""

import re
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat

from ..assays import collection_totals
from ..clinical import ADMISSION, BOSTON
from ..cohorts import PRE, _stata
from ..files import check
from ..measure import DIRECT, III_FIELDS, III_MISSING, survey_height
from ..second import _tape
from ..source import (
    EXPOSURE_FIELDS,
    EXPOSURE_PANELS,
    MANIFEST,
    RAW,
    STUDY_FIELDS,
    indexed,
    suffix,
    xpt,
)
from .bridges import COMPONENTS, FLAGS, Changes, clean
from .protocols import CBC, CONTINUOUS, leaves

VID = {
    "url": "https://wwwn.cdc.gov/Nchs/Data/Nhanes3/2A/VID_NH3.xpt",
    "sha256": "d35dedbddd32ca10e905940686add96f0010b884aa29f2ae2a92289f15138ad1",
}

# Ordered alternatives, or a tuple of required fields. The outcome reader's
# secondary protocols never get promoted to replace a missing primary field.
SURVEY = {
    **DIRECT,
    7: ("BPXSY1", "BPXSY2", "BPXSY3", "BPXDI1", "BPXDI2", "BPXDI3"),
    19: "BMXWT",
    26: "BMXHT",
    53: tuple(f"MGXH{h}T{t}{end}" for h in [1, 2] for t in [1, 2, 3] for end in ["", "E"]),
    81: ("SPXNFEV1", "SPXNQFV1"),
    82: ("SPXNFVC", "SPXNQFVC"),
    84: ("SPXNPEF", "SPXNQFV1", "SPXNQFVC"),
    109: "LBXSCR LBDSCR",
    131: "LBXB12 LBDB12",
    132: "LBDFOTSI LBDFOLSI LBXFOLSI",
    156: "AUXU1K1R",
    235: ("BIDTBW", "BIAEXSTS", "BIDFIT"),
    504: "LBXPS4",
    507: "LBXP2",
    556: ("BPXODI1", "BPXODI2", "BPXODI3"),
    570: ("SSTNT", "SSTNTLC"),
    687: ("BPXOPLS1", "BPXOPLS2", "BPXOPLS3"),
    742: ("BPXOSY1", "BPXOSY2", "BPXOSY3"),
    847: ("LBXCPSI", "PHAFSTHR", "PHAFSTMN"),
    867: ("CFDCST1", "CFDCST2", "CFDCST3", "CFDCCS", "CFDCSR"),
    868: ("CFDCST1", "CFDCST2", "CFDCST3"),
    953: "LBXGLU",
    961: "LBXIN",
    966: "LBXGLT",
    987: "LBDBAP LBXBAP",
    999: "LBXFB",
    1125: "LBXCRP LBXHSCRP",
    1253: "URXUCR",
    1277: "URXUCR2",
    1588: ("URXVOL1", "URXVOL2", "URXVOL3"),
    1594: ("SPXNF257", "SPXNQFV1", "SPXNQFVC"),
    1599: ("SPXNFEV6", "SPXNQFVC"),
    1694: "OHXMAXIN",
    1770: "VIDRVA",
    1794: tuple("CSXCHOOD CSXSBOD CSXSMKOD CSXLEAOD CSXSOAOD CSXGRAOD CSXONOD CSXNGSOD".split()),
    1830: "AUXU500R",
    1827: "AUXU2KR",
    1829: "AUXU4KR",
    2235: "LBXMMA LBXMMASI",
    "fast_hours": ("PHAFSTHR", "PHAFSTMN"),
    "timed_uc": "URXUCR",
    "panel_tg": "LBXTR",
    "timed_min": ("URDTIME1", "URDTIME2", "URDTIME3", "URXVOL1", "URXVOL2", "URXVOL3"),
    "rbc_folate_source": "LBDRFOSI LBXRBFSI LBDRBFSI",
    "uibc": "LBXUIB",
    "resistance": ("BIXS050K", "BIAEXSTS", "BIDFIT"),
    "reactance": ("BIXC050K", "BIAEXSTS", "BIDFIT"),
    "icf": ("BIDICF", "BIAEXSTS", "BIDFIT"),
    "ecf": ("BIDECF", "BIAEXSTS", "BIDFIT"),
    "basophils_pct": "LBXBAPCT",
    "neutrophils_pct": "LBXNEPCT",
    "refrigerated_iron": "LBXSIR",
    "refrigerated_cholesterol": "LBXSCH",
}
SURVEY.update({8: SURVEY[7], 7191: SURVEY[53], "timed_ml": SURVEY["timed_min"]})

THIRD = {
    **III_FIELDS,
    7: tuple(f"PEP6{t}{k}" for t in "GHI" for k in "13"),
    19: ("BMPWT", "BMPWTFLG"),
    26: ("BMPHT", "BMPHTFLG"),
    98: "ABP",
    109: "CEP",
    125: "GGPSI",
    132: "FOPSI",
    165: ("CNPMENRT", *(f"CNPRT{i}" for i in range(11, 51))),
    558: "ECPRATE",
    678: "ECPAXIS1",
    679: "ECPP2",
    682: "ECPPR",
    690: "ECPQRS",
    691: "ECPQT",
    692: "ECPAXIS2",
    815: "IGP_I",
    847: ("C1PSI", "PHPFAST"),
    892: tuple(f"CNPCORR{i}" for i in range(1, 5)),
    953: "G1P",
    960: "HOPSI",
    961: "I1P",
    964: ("I2P", "G1PTIM1", "G1PCODE", "PHPFAST"),
    966: ("G2P", "G1PTIM1", "G1PCODE", "PHPFAST"),
    999: "FBP",
    1125: "CRP",
    1222: "AAP",
    1235: "TRP",
    1253: "URP",
    1534: "UIP",
    "panel_tg": "TGP",
    "fast_hours": "PHPFAST",
    "rbc_folate_source": "RBPSI",
    "resistance": "PEP12A1",
    "reactance": "PEP12B1",
    **{
        k: ("SPP" + t, "SPPRELIA")
        for k, t in [(81, "FEV1"), (82, "FVC"), (84, "PEAK"), (1594, "MMEF"), (1599, "FEV6")]
    },
}
THIRD.update({8: THIRD[7], 7479: ("CNPSDRT", *THIRD[165][1:])})


def selected(d, wave):
    fields = {}
    for k, spec in (THIRD if wave == "III" else SURVEY).items():
        if isinstance(spec, str):
            fields[k] = [f for f in spec.split() if f in d][:1]
        elif all(f in d for f in spec):
            fields[k] = list(spec)
    if wave in tuple("EFGHI"):
        fields[966] += ["GTDDR2MN", "GTXDRANK"]
    return {k: v for k, v in fields.items() if v}


def survey_flags(wave, d, fields):
    """Rejoin by SEQN, validate exact numerical values and collect paired flags."""
    wanted = {field for group in fields.values() for field in group}
    found = {}
    flags = defaultdict(dict)
    for name in MANIFEST:
        if not name.endswith(".xpt") or name == "ssigf.xpt":
            continue
        stem = Path(name).stem
        if not (wave in "ABC" if stem in ("SSCARD_A", "SSTROP_A") else suffix(stem) == wave):
            continue
        table = xpt(stem)
        base = re.sub(r"_[A-J]$", "", stem)
        for field in sorted(wanted.intersection(table)):
            if base in STUDY_FIELDS and field not in STUDY_FIELDS[base].split():
                continue
            if base.upper() in EXPOSURE_PANELS and field not in EXPOSURE_FIELDS:
                continue
            v = table[field].reindex(d.index)
            if field in found:
                # Some files repeat fasting times or urine creatinine. Verify
                # repeated numbers on common observations, never fill across files.
                if field in ("PHAFSTHR", "PHAFSTMN", "URXUCR"):
                    common = v.notna() & d[field].notna()
                    if not v[common].eq(d.loc[common, field]).all():
                        raise ValueError(f"Conflicting {field} in {stem}")
                continue
            if not v.equals(d[field]):
                raise ValueError(f"Original field differs in {stem} {field}")
            found[field] = stem
            codes = [FLAGS.get(field), *COMPONENTS.get(field, ())]
            for code in codes:
                if code is None or code not in table:
                    continue
                flag = table[code].reindex(d.index)
                flags[field][f"{stem}.{code}"] = ~flag.eq(0)
    if wanted != found.keys():
        raise ValueError(f"Unmapped {wave} fields {wanted - found.keys()}")
    return found, flags


def nhanes(d, supplement):
    wave = d.wave.iloc[0]
    fields = selected(d, wave)
    if wave == "III":
        check(supplement, VID)
        vid = indexed(pyreadstat.read_xport(str(supplement))[0])
        old = d.VDPSI.lt(III_MISSING["VDPSI"])
        standardized = vid.LBDVIDMS.reindex(d.index)
        if (
            (standardized.notna() & ~old).any()
            or len(vid) != 20241
            or vid.LBDVIDMS.count() != 18851
        ):
            raise ValueError("Reconcile NHANES III vitamin D specimens")
        c = clean(wave, d, {})
        c.values["VDPSI"] = standardized
        c.events["VDPSI"] = {
            "VID_NH3.LBDVIDMS replaces RIA": int(standardized.count()),
            "no standardized specimen": int((old & standardized.isna()).sum()),
        }
        # Phase-specific sampling eligibility remains in design_weight.
        fields[130] = ["lab2.VDPSI", "VID_NH3.LBDVIDMS"]
        fields[6508] = ["DEPCCFLG", "DEPCS1..140"]
        return c, fields
    found, flags = survey_flags(wave, d, fields)
    c = clean(wave, d, flags)
    for field in ("PHAFSTHR", "PHAFSTMN"):
        for col in d:
            if col.endswith("_" + field):
                common = d[col].notna() & d[field].notna()
                if not d.loc[common, col].eq(d.loc[common, field]).all():
                    raise ValueError("Conflicting fast durations")
    if wave in "GH":
        for k in (71, 73, 75, 6480, 6481, 7066):
            fields[k] = ["PAXPREDM.csv.xz", "PAXFLGSM.csv.xz"]
    route = {k: [found[f] + "." + f if f in found else f for f in v] for k, v in fields.items()}
    if wave in "ABCGHIJ":
        prefix = "OHD" if wave == "B" else "OHX"
        route[6508] = [
            "OHASCST3" if wave in "ABC" else "OHDDESTS",
            prefix + "02..31 except 16/17 CTC" + (" CSC" if wave in "ABCGH" else ""),
        ]
    return c, route


def extras(d, wave):
    """Keep components even if no completed calculation survives."""
    vals = {}
    if wave in CONTINUOUS:
        for k, name in [
            (26, "BMXHT"),
            (1253, "URXUCR"),
            (1277, "URXUCR2"),
            ("panel_tg", "LBXTR"),
            ("basophils_pct", "LBXBAPCT"),
            ("neutrophils_pct", "LBXNEPCT"),
            (507, "LBXP2"),
            (504, "LBXPS4"),
            ("refrigerated_iron", "LBXSIR"),
            ("refrigerated_cholesterol", "LBXSCH"),
            ("uibc", "LBXUIB"),
        ]:
            if name in d:
                vals[k] = d[name]
        vals["fast_hours"] = (d.PHAFSTHR + d.PHAFSTMN / 60).where(
            d.PHAFSTMN.between(0, 59) & d.PHAFSTHR.between(0, 24)
        )
        if "URDTIME1" in d:
            vals["timed_ml"], vals["timed_min"] = collection_totals(d)
            vals["timed_uc"] = d.URXUCR.where(vals["timed_min"].gt(0) & vals["timed_ml"].gt(0))
        if "SPXNFEV6" in d:
            vals[1599] = d.SPXNFEV6.where(d.SPXNQFVC.isin(["A", "B"])) / 1000
        if "AUXU1K1R" in d:
            for k, name in [(1830, "AUXU500R"), (1827, "AUXU2KR"), (1829, "AUXU4KR")]:
                vals[k] = d[name].where(d[name].between(-10, 130))
        if "MGXH1T1" in d:
            trials = d.filter(regex=r"^MGXH[12]T[123]$")
            valid = trials.where(
                d[[k + "E" for k in trials]].set_axis(trials.columns, axis=1).eq(1)
            )
            vals[7191] = np.minimum(*(valid.filter(regex=f"^MGXH{i}").max(axis=1) for i in (1, 2)))
        if "BIXS050K" in d:
            for k, name in [
                ("ecf", "BIDECF"),
                ("icf", "BIDICF"),
                ("resistance", "BIXS050K"),
                ("reactance", "BIXC050K"),
            ]:
                vals[k] = d[name].where(d.BIAEXSTS.eq(1) & d.BIDFIT.isin([0, 1, 2]))
    elif wave == "III":
        vals[26] = survey_height(d)
        for k, name in [
            (1253, "URP"),
            ("panel_tg", "TGP"),
            ("fast_hours", "PHPFAST"),
            ("resistance", "PEP12A1"),
            ("reactance", "PEP12B1"),
        ]:
            vals[k] = d[name].where(d[name].lt(III_MISSING[name]))
        vals[1599] = d.SPPFEV6.where(d.SPPRELIA.eq(1) & d.SPPFEV6.lt(III_MISSING["SPPFEV6"])) / 1000
    else:
        for name, k in [("cm", 26), ("fast_hours", "fast_hours"), ("fast_tg", "panel_tg")]:
            if name in d:
                vals[k] = d[name]
        if wave == "HealthABC-EE2":
            vals[7191] = d.v7074 - d.v53
        if wave == "MUSIC-2003":
            t = pd.read_csv(RAW / "music-subject-info.csv", sep=";", encoding="latin1", decimal=",")
            t.index = t["Patient ID"].str[1:].astype(int)
            vals[558] = (60000 / t["Average RR (ms) "]).reindex(d.index).where(d.v691.notna())
    return pd.DataFrame(vals, index=d.index)


def admission_specimens(d):
    """Reproduce the first exact draw to enforce same-specimen composites."""
    adm = pd.read_csv(RAW / "admissions.csv.gz", parse_dates=["admittime"])
    ev = pd.read_csv(RAW / "labevents.csv.gz", parse_dates=["charttime"], low_memory=False)
    start = adm.sort_values(["admittime", "hadm_id"]).drop_duplicates("subject_id")
    a = ev.merge(
        start[["subject_id", "hadm_id", "admittime"]], on=["subject_id", "hadm_id"], validate="m:1"
    )
    a = a.loc[
        a.charttime.dt.normalize().eq(a.admittime.dt.normalize())
        & a.valuenum.notna()
        & ~a.value.str.contains("[<>-]", na=False)
    ].sort_values(["charttime", "labevent_id"])
    ids = {}
    for k, (item, unit) in ADMISSION.items():
        exact = a[a.itemid.eq(item) & a.valueuom.fillna("").eq(unit)]
        first = exact.drop_duplicates("subject_id").set_index("subject_id").reindex(d.index)
        if not first.valuenum.equals(d[f"v{k}"]):
            raise ValueError(f"Boston item {item} mismatch")
        ids[k] = first.specimen_id
    return pd.DataFrame(ids, index=d.index)


def glucose_challenge(t):
    def minutes(x):
        return (60 * (x // 100) + x % 100).where((x % 100).lt(60) & x.between(0, 2359))

    elapsed = minutes(t[459]) - minutes(t[448])
    return t[445].eq(t[430]) & t[457].eq(9) & t[464].eq(0) & elapsed.between(105, 135)


def external(d):
    wave = d.wave.iloc[0]
    c = Changes(d, d.copy(), {}, {})
    if wave == "II-1976":
        t = _tape("5411", "LB", [430, 437, 445, 448, 457, 459, 464]).reindex(d.index)
        c.exclude("v94", ~t[437].eq(1), "refrozen or unknown storage")
        c.exclude("v966", ~glucose_challenge(t), "partial or unverified two-hour challenge")
    if wave == PRE:
        bio = _stata(PRE, "DS9_Biomarkers").reindex(d.index)
        flagged = np.isclose(
            bio.pcrhsjd.to_numpy()[:, None], [2.98, 3.08, 3.2], rtol=0, atol=1e-8
        ).any(axis=1)
        c.exclude("v1125", pd.Series(flagged, index=d.index), "possible HSJD floor")
        # Distinguish the contributing laboratories, including the paired subset.
        c.values["crp_lab"] = np.select(
            [
                bio.pcrhsjd.notna() & bio.pcrcenahc.notna(),
                bio.pcrhsjd.notna(),
                bio.pcrcenahc.notna(),
            ],
            ["paired", "HSJD", "CENAHC"],
            default="none",
        )
    if wave.startswith("HealthABC-"):
        sites = pd.read_csv(RAW / "HealthABC.csv", usecols=["habcid", "site"]).set_index("habcid")
        c.values["site"] = sites.site.reindex(d.index).astype(int)
    return c


def enforce(wave, values, d):
    """Do not infer instrument from date order, PSU, stratum or the reading."""
    if wave == BOSTON:
        specimens = admission_specimens(d)
        specimens.index = wave + "-" + specimens.index.astype(int).astype(str)
    for k in values:
        inputs = leaves(wave, k)
        if (wave == "G" and inputs & (CBC | {"basophils_pct", "neutrophils_pct"})) or (
            wave == "H" and (101 in inputs or k == 104)
        ):
            values[k] = np.nan
        if wave == BOSTON and len(inputs) > 1:
            if not inputs.issubset(specimens.columns):
                raise ValueError(f"No common specimen check for {k}")
            ids = specimens.reindex(values.index)[sorted(inputs)]
            valid = ids.notna().all(axis=1) & ids.eq(ids.iloc[:, 0], axis=0).all(axis=1)
            values[k] = values[k].where(valid)
