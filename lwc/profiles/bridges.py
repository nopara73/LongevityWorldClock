"""Source-scale operations for the next study. No fits and no outcome arguments."""

from dataclasses import dataclass

import numpy as np
import pandas as pd

from research.resolution import RULES

from ..measure import DIRECT, III_FIELDS

# These are the backward Deming coefficients in BIOPRO_J. Moving just J onto
# the earlier scale avoids applying another calibration to standardized creatinine.
# LBXSCK¹ carries footnote 1. LBXSBU is in native mg/dL (check the SI field).
BACKWARD = {
    "LBXSAL": (1.044, 0.01128),
    "LBXSASSI": (1.018, 3.762),
    "LBXSATSI": (1.013, 2.688),
    "LBXSBU": (1.001, 0.4488),
    "LBXSCH": (1.046, -2.203),
    "LBXSCK": (0.9360, 1.059),
    "LBXSCR": (1.051, -0.06945),
    "LBXSGTSI": (0.8042, 2.363),
    "LBXSIR": (0.9776, -4.494),
    "LBXSLDSI": (0.8568, 2.062),
    "LBXSTR": (0.9655, -7.020),
    "LBXSUA": (0.9323, 0.2326),
}

# Value and flag must come from the same file, even when a second file
# contains a similarly named field. Many exposure flags are absent from the
# old wide join. Read them from the original source.
FLAGS = {
    "URXUMA": "URDUMALC",
    "URXUCR": "URDUCRLC",
    "LBXIGE": "LBDIGELC",
    "LBXSATSI": "LBDSATLC",
    "LBXSGTSI": "LBDSGTLC",
    "LBXSTB": "LBDSTBLC",
    "LBXCOT": "LBDCOTLC",
    "LBXHSCRP": "LBDHRPLC",
    "LBXIN": "LBDINLC",
    "LBDTIB": "LBDUIBLC",
    "LBXUIB": "LBDUIBLC",
    "LBXMMASI": "LBDMMALC",
    "SSCYST": "SSCYSTL",
    "SSTAMH": "SSTAMHLC",
    "SSTEST": "SSTESTLC",
    "SSTFSH": "SSTFSHLC",
    "SSTLUH": "SSTLUHLC",
    "SSTPG4": "SSTPG4LC",
    "SSTSHBG": "SSTSHGLC",
    "LBXTST": "LBDTSTLC",
    "LBXEST": "LBDESTLC",
    "LBXSHBG": "LBDSHGLC",
    "LBXBSE": "LBDBSELC",
    "LBXBPB": "LBDBPBLC",
    "LBXBCD": "LBDBCDLC",
    "LBXTHG": "LBDTHGLC",
    "URXCOTT": "URDCOTLC",
    "URXUCD": "URDUCDLC",
    "URDUCD": "URDUCDLC",
    "URXUPB": "URDUPBLC",
    "URXUAS": "URDUASLC",
    "URXUHG": "URDUHGLC",
    "URXUIO": "URDUIOLC",
    "LBXVIC": "LBDVICLC",
    "LBXVIA": "LBDVIALC",
    "LBXVIE": "LBDVIELC",
    "LBXVIDMS": "LBDVIDLC",
    "LBDVIDMS": "LBDVIDLC",
}

# Additional unflagged reporting floors. Uncertain fills are isolated too,
# without calling them known censoring or replacing them with half a limit.
POSSIBLE = {
    "LBXP2": ("BCDEF", 0.04),
    "LBXPS4": ("EF", 0.04),
    "LBXCRP": ("EF", 0.01),
    "URXUMA": ("GH", 0.21),
    "LBXIN": ("G", 0.14),
    "LBXFER": ("EF", 2),
    "LBXSGTSI": ("G", 4),
    "LBXCOT": ("A", 0.035),
}
UNFLAGGED = {
    "III": {"PBP": [0.7], "LHPSI": [0.1], "UIP": [0.1], "FOPSI": [0.2], "COP": [0.035]},
    "C": {
        "LBXCOT": [0.011],
        "LBXBCD": [0.1],
        "LBXTHG": [0.1, 0.14],
        "LBXBPB": [0.2],
        "LBXMMA": [0.035],
        "LBXVIC": [0.01],
    },
    "D": {"LBXCOT": [0.011], "LBXBCD": [0.14]},
    "E": {"LBXBCD": [0.14]},
}
THRESHOLDS = {
    "LBXSATSI": ("HI", 5),
    "LBXSASSI": ("HI", 5),
    "LBXSIR": ("HI", 5),
    "LBXSGTSI": ("HI", 5),
    "LBXSTB": ("HI", 0.1),
    "LBXIN": ("H", 1),
    "URXUCR": ("H", 5),
}

# Reported sums can include substituted minor components even when their own
# total is above detection. Keep those sums available in the source layer.
COMPONENTS = {
    "LBDFOTSI": [f"LBDSF{i}LC" for i in range(1, 6)],
    "LBXVIDMS": ["LBDVD2LC", "LBDVD3LC"],
}


def uri(stem):
    year = 1999 + (2 * (ord(stem[-1]) - 65) if stem[-2] == "_" else 0)
    return f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{stem}.htm"


def legacy_limits(wave):
    """Move the registered limits upstream, in original field units."""
    continuous = {**DIRECT, 951: "LBXIN", 847: "LBXCPSI", 1125: "LBXCRP"}
    historical = {**III_FIELDS, 951: "I1P", 847: "C1PSI", 1125: "CRP", "urine creatinine": "URP"}
    for k, rules in RULES.items():
        for scope, code, note in rules:
            if scope != wave:
                continue
            field = (historical if wave == "III" else continuous)[k]
            yield field.split(), code / 10 if k == 1125 else code, note


def urine_creatinine(x):
    """ALB_CR_E, mg/dL, evaluated on the unrounded, unadjusted concentration."""
    root = np.sqrt(x.where(x.gt(0)))
    y = (1.02 * root - 0.36).where(x.lt(75), 1.05 * root - 0.74)
    return y.where(x.lt(250), 1.01 * root - 0.10) ** 2


def conversions(wave, field):
    """Apply only bridges named for this field in CDC's analysis notes, in order."""
    if wave not in tuple("ABCDEFGHIJ"):
        return
    if wave == "J":
        if field in BACKWARD:
            a, b = BACKWARD[field]
            yield "BIOPRO_J", lambda x: a * x + b
        if field == "LBXSAPSI":
            yield "BIOPRO_J", lambda x: 10 ** (1.001 * np.log10(x) - 0.04294)
    if field == "LBXHSCRP" and wave == "I":
        # Values above the bridge are retained only in the original file layer.
        yield "HSCRP_J", lambda x: (0.8695 * x + 0.2954).where(x.le(23))
    if field in ("LBXGLU", "LBXGLT"):
        # D lacks individual OGTT timing. Its converted values stay separate.
        prefix = "GLU" if field == "LBXGLU" else "OGTT"
        if field == "LBXGLU" and wave in "ABC":
            yield "GLU_D", lambda x: 0.9815 * x + 3.5707
        if wave in "ABCD":
            yield prefix + "_E", lambda x: x + 1.148
        if wave in "ABCDEFGH":
            yield prefix + "_I", lambda x: 1.023 * x - 0.5108
    if field == "LBXIN":
        if wave in "AB":
            yield "L10AM_C", lambda x: 1.0027 * x - 2.2934
        if wave in "ABC":
            yield "GLU_D", lambda x: 0.9501 * x + 1.4890
        if wave in "ABCDEF":
            yield "GLU_G", lambda x: 0.8868 * x + 0.0011 * x**2 - 0.0744
        if wave in "ABCDEFG":
            yield "INS_H", lambda x: 10 ** (1.024 * np.log10(x) - 0.0802)
    if field in ("LBXFER", "LBDFER"):
        # A/B Bio-Rad has only a percentile bridge. C already contains it.
        if wave in "CDE":
            yield "FERTIN_F", lambda x: 10 ** (0.989 * np.log10(x) + 0.049)
        if wave in "CDEF":
            yield "FERTIN_I", lambda x: 0.2243 + 1.079 * x
    if field == "LBXPS4" and wave == "E":
        yield "PSA_F", lambda x: 1.047 * x
    if field == "LBXAPB":
        if wave == "D":
            yield "APOB_E", lambda x: 0.923 * x
        if wave in "DEFGH":
            yield "APOB_I", lambda x: 1.001 * x + 2.883
    if field == "URXUCR" and wave in "ABCD":
        yield "ALB_CR_E", urine_creatinine
    if field == "LBXHCY" and wave == "A":
        yield "LAB06", lambda x: 10 ** (0.983 * np.log10(x) + 0.0418)
    if field == "LBXB12" and wave in "ABCD":
        # Original Bio-Rad range of the paired specimens in VITB12_G.
        yield "VITB12_G", lambda x: (10 ** (0.97 * np.log10(x) + 0.14)).where(x.between(81, 1688))


@dataclass
class Changes:
    source: pd.DataFrame
    values: pd.DataFrame
    events: dict
    caution: dict | None = None

    def exclude(self, field, bad, reason):
        x = self.values[field]
        if not bad.index.equals(x.index):
            raise ValueError(f"Unaligned flag for {field}")
        self.events.setdefault(field, {})[reason] = int((x.notna() & bad).sum())
        if self.caution is not None:
            self.caution[field + " " + reason] = x.notna() & bad
        self.values[field] = x.mask(bad)


def vitamin_c(x):
    # L06VIT_C is in µmol/L, not the native mg/dL (factor 56.78).
    return (1.0566 * (56.78 * x) - 1.9345) / 56.78


def clean(wave, raw, flags):
    """One pass on source data, before the existing assay and formula readers."""
    if raw.attrs.get("processed") or not raw.wave.eq(wave).all():
        raise ValueError("Expected one unprocessed survey wave")
    d = raw.copy()
    d.attrs["processed"] = True
    change = Changes(raw, d, {}, {})
    for field, checks in flags.items():
        for label, mask in checks.items():
            # Published totals have their own reporting policy. A censored
            # minor form does not censor the whole sum. Retain uncertainty
            # and allow an exact-component sensitivity without selecting on it.
            if label.split(".")[-1] in COMPONENTS.get(field, ()):
                change.caution[field + " " + label] = mask & d[field].notna()
                change.events.setdefault(field, {})[label + " in reported sum"] = int(
                    (mask & d[field].notna()).sum()
                )
                continue
            change.exclude(field, mask, label)
    for field, codes in UNFLAGGED.get(wave, {}).items():
        if field in d and field not in flags:
            for code in codes:
                change.exclude(field, d[field].sub(code).abs().lt(1e-8), f"below detection {code}")
    for choices, value, doc in legacy_limits(wave):
        for field in choices:
            if field in d and field not in flags:
                change.exclude(field, d[field].sub(value).abs().lt(1e-8), f"code {value:g} {doc}")
    if wave == "III":
        # Recomputed folate and phase-specific chemistry still run in legacy_iii.
        if "VCP" in d:
            x = d.VCP.where(d.VCP.lt(8888))
            y = vitamin_c(x)
            change.exclude("VCP", y.le(0), "outside vitamin C calibration")
            d["VCP"] = y.where(y.gt(0))
            change.events.setdefault("VCP", {})["L06VIT_C"] = int(d.VCP.count())
        return change
    if wave not in tuple("ABCDEFGHIJ"):
        raise ValueError("Unexpected survey")
    for limits, op in [(POSSIBLE, "possible code"), (THRESHOLDS, "below")]:
        for field, (waves, limit) in limits.items():
            if wave in waves and field in d and field not in flags:
                bad = d[field].lt(limit) if op == "below" else d[field].sub(limit).abs().lt(1e-8)
                change.exclude(field, bad, f"{op} {limit}")
    if "LBDP3" in d:
        # CDC reports the rounded percentage. A numeric fill in either
        # ingredient can still produce a plausible percentage.
        percent = 100 * raw.LBXP2 / raw.LBXP1
        match = raw.LBDP3.sub(percent).abs().le(0.50000001)
        if (raw.LBDP3.notna() & ~match).any():
            raise ValueError("Inconsistent free to total PSA ratio")
        change.exclude("LBDP3", d.LBXP2.isna() | d.LBXP1.isna(), "unquantified PSA component")
    if "SSTNT" in d:
        change.exclude("SSTNT", d.SSTNT.le(6), "at or below clinical reporting floor")
    if wave == "J" and "LBXHSCRP" in d:
        change.exclude("LBXHSCRP", d.LBXHSCRP.gt(20), "outside paired HSCRP_J range")
    # Already adjusted result, pg/mL. Never apply the Bio-Rad equation here.
    if wave == "H" and "LBDB12" in d:
        if "LBXB12" in d:
            raise ValueError("Ambiguous B12 source")
        d["LBXB12"] = d.LBDB12
        change.events["LBDB12"] = {"VITB12_H published adjustment": int(d.LBDB12.count())}
    if wave == "J" and "LBDSBUSI" in d:
        both = d[["LBXSBU", "LBDSBUSI"]].dropna()
        if not np.allclose(both.LBXSBU * 0.357, both.LBDSBUSI, atol=0.051, rtol=0):
            raise ValueError("Recheck BUN units")
    if wave == "J" and "LBDTIB" in d:
        actual = d.LBDTIB.dropna()
        if not actual.eq((d.LBXIRN + d.LBXUIB).reindex(actual.index)).all():
            raise ValueError("TIBC is not from the frozen specimen")
    for field in list(d):
        for source, fn in conversions(wave, field):
            key = change.events.setdefault(field, {})
            if source in key:
                raise ValueError("Repeated calibration")
            x = d[field]
            y = fn(x.where(x.gt(0)))
            y = y.where(y.gt(0) & np.isfinite(y))
            key[source] = int(y.count())
            key[source + " outside domain"] = int(x.count() - y.count())
            change.caution[field + " " + source + " outside domain"] = x.notna() & y.isna()
            d[field] = y
    # Serum folate forms also enter the released erythrocyte result.
    if wave in "GHIJ" and "LBDFOTSI" in flags:
        for field in ("LBDRFOSI", "LBXRBFSI", "LBDRBFSI"):
            if field in d:
                change.exclude(field, d.LBDFOTSI.isna(), "serum component unavailable")
    return change
