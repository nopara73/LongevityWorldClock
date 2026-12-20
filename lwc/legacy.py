"""The early health examinations use different linkages and field layouts."""

import re

import numpy as np
import pandas as pd

from .source import RAW, fixed


def nhefs():
    text = (RAW / "vitl.inputs.labels.txt").read_text(encoding="ascii", errors="ignore")
    spec = {
        n: (int(a) - 1, int(a) - 1 + int(width))
        for a, n, width in re.findall(r"@(\d+)\s+(\w+)\s+\$CHAR(\d+)\.", text.split(";")[1])
    }
    keys = "SEQNUM CVITALST DTLKAMO DTLKAYR NEXAMMO NEXAMYR NEXAMAGE SEXSUBJ SWSP2 SWDP4 RVSTRTA2 REVPSU2 DTDTHMO DTDTHYR".split()
    d = pd.read_fwf(RAW / "n92vitl.txt", colspecs=[spec[k] for k in keys], names=keys).set_index(
        "SEQNUM"
    )
    if not d.index.is_unique:
        raise ValueError("NHEFS participant appears twice")
    ok = d.CVITALST.isin([1, 3, 5, 6]) & d.DTLKAMO.between(1, 12) & d.DTLKAYR.between(71, 95)
    death = d[ok & d.CVITALST.eq(3)]
    if not (death.DTLKAYR.eq(death.DTDTHYR) & death.DTLKAMO.eq(death.DTDTHMO)).all():
        raise ValueError("Inconsistent follow-up dates")
    d["dead"] = d.CVITALST.eq(3).astype(int).where(ok)
    d["months"] = ((d.DTLKAYR - d.NEXAMYR) * 12 + d.DTLKAMO - d.NEXAMMO).where(ok)
    d["age"] = d.NEXAMAGE
    d["sex"] = d.SEXSUBJ
    d["weight"] = d.SWSP2.where(d.SWSP2.gt(0), d.SWDP4)
    d["stratum"] = d.RVSTRTA2
    d["psu"] = d.REVPSU2
    d["wave"] = "I-1971"
    return d[d.age.between(20, 79) & d.weight.gt(0)].copy()


def historical():
    early = nhefs()
    lab = fixed("DU4800", "N1LB0144 N1LB0104 N1LB0242 N1LB0246 N1LB0280")
    med = fixed("DU4233", "N1ME0144 N1ME0104 N1ME0362")
    ecg = fixed("nh1ecg", "HSAGEIR HSSEX ECPRATE")

    def align(d, age, sex):
        z = d.reindex(early.index)
        ok = (z[age] - early.age).abs().le(1) & z[sex].eq(early.sex)
        return z.where(ok, axis=0)

    lab = align(lab, "N1LB0144", "N1LB0104")
    med = align(med, "N1ME0144", "N1ME0104")
    ecg = align(ecg, "HSAGEIR", "HSSEX")
    early["temp"] = ((med.N1ME0362 / 10 - 32) * 5 / 9).where(
        med.N1ME0362.between(860, 1100) & early.SWSP2.gt(0)
    )
    early["magnesium"] = lab.N1LB0242.where(lab.N1LB0246.eq(0) & lab.N1LB0242.lt(8000)) / 200
    early["esr"] = lab.N1LB0280.where(lab.N1LB0280.between(1, 72))
    early["rate"] = ecg.ECPRATE.where(ecg.ECPRATE.between(20, 250))
    # NHANES II is used only for the young portion of the ECG reference.
    second = fixed("nh2ecg", "HSAGEIR HSSEX SDPPSU SDPSTRA WTPFEX ECPRATE ECPQRS ECPQT")
    second = second.rename(
        columns=dict(HSAGEIR="age", HSSEX="sex", SDPPSU="psu", SDPSTRA="stratum", WTPFEX="weight")
    )
    second = second[second.age.between(20, 79) & second.weight.gt(0)].copy()
    second["wave"] = "II-1976"
    second["dead"] = second["months"] = np.nan
    return early, second
