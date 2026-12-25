"""The early health examinations use different linkages and field layouts."""

import re

import pandas as pd

from .second import second_examination
from .source import RAW, fixed


def nhefs():
    text = (RAW / "vitl.inputs.labels.txt").read_text(encoding="ascii", errors="ignore")
    spec = {
        n: (int(a) - 1, int(a) - 1 + int(width))
        for a, n, width in re.findall(r"@(\d+)\s+(\w+)\s+\$CHAR(\d+)\.", text.split(";")[1])
    }
    keys = "SEQNUM CVITALST DTLKAMO DTLKAYR NEXAMMO NEXAMYR NEXAMAGE NDOBMO NDOBYR SEXSUBJ SWSP1 RVSTRTA1 REVPSU1 SWSP2 SWDP4 RVSTRTA2 REVPSU2 DTDTHMO DTDTHYR".split()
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
    elapsed = 12 * (1900 + d.NEXAMYR - d.NDOBYR) + d.NEXAMMO - d.NDOBMO
    agree = (elapsed - 12 * d.age).between(0, 12) & d.NDOBMO.between(1, 12)
    d["exam_age"] = (elapsed / 12).where(agree, d.age)
    d.drop(columns=["NDOBMO", "NDOBYR"], inplace=True)
    d["sex"] = d.SEXSUBJ
    d["weight"] = d.SWSP2.where(d.SWSP2.gt(0), d.SWDP4)
    d["stratum"] = d.RVSTRTA2
    d["psu"] = d.REVPSU2
    d["wave"] = "I-1971"
    return d[d.age.between(20, 79) & d.weight.gt(0)].copy()


def historical():
    early = nhefs()
    fields = [
        144,
        104,
        227,
        231,
        232,
        236,
        237,
        241,
        242,
        246,
        247,
        251,
        252,
        255,
        256,
        260,
        261,
        265,
        266,
        270,
        271,
        274,
        277,
        280,
        463,
        466,
        469,
        472,
        475,
        503,
        526,
        529,
    ]
    lab = fixed("DU4800", " ".join(f"N1LB{n:04d}" for n in fields))
    med = fixed("DU4233", "N1ME0144 N1ME0104 N1ME0362 N1ME0228 N1ME0231 N1ME0718 N1ME0721")
    body = fixed(
        "DU4111",
        "N1BM0144 N1BM0104 N1BM0217 N1BM0220 N1BM0224 N1BM0227 "
        "N1BM0231 N1BM0234 N1BM0260 N1BM0265 N1BM0266 N1BM0273",
    )
    ecg = fixed("nh1ecg", "HSAGEIR HSSEX ECPRATE ECPPR ECPAXIS1 ECPAXIS2 ECPP2 ECPQRS ECPQT")

    def align(d, age, sex):
        z = d.reindex(early.index)
        ok = (z[age] - early.age).abs().le(1) & z[sex].eq(early.sex)
        return z.where(ok, axis=0)

    # The eye examination was conducted only at the first 35 stands.
    # Keep right-eye applanation tonometry, averaging the actual trials.
    trials = ["N1OP0268", "N1OP0272", "N1OP0276"]
    eye = align(fixed("DU4161", "N1OP0144 N1OP0104 " + " ".join(trials)), "N1OP0144", "N1OP0104")
    press = eye[trials]
    early["v154"] = press.where(press.ge(1) & press.le(71)).mean(axis=1).where(early.SWSP1.gt(0))
    lab = align(lab, "N1LB0144", "N1LB0104")
    med = align(med, "N1ME0144", "N1ME0104")
    body = align(body, "N1BM0144", "N1BM0104")
    ecg = align(ecg, "HSAGEIR", "HSSEX")
    early["v10"] = ((med.N1ME0362 / 10 - 32) * 5 / 9).where(
        med.N1ME0362.between(860, 1100) & early.SWSP2.gt(0)
    )
    # Stored as hundredths of mEq/L (divalent Mg). Convert to mg/dL.
    early["v133"] = lab.N1LB0242.where(lab.N1LB0246.eq(0) & lab.N1LB0242.lt(8000)) * 24.305 / 2000
    early["v135"] = lab.N1LB0280.where(lab.N1LB0280.between(1, 72))
    # Tape 4800 uses 4 for a missing urine pH. Only 5 to 9 were readings.
    early["v140"] = lab.N1LB0503.where(lab.N1LB0503.between(5, 9))
    early = early.join(ecg.drop(columns=["HSAGEIR", "HSSEX"]), validate="1:1")
    early["v528"] = med.N1ME0228.where(med.N1ME0228.between(70, 300))
    early["v529"] = med.N1ME0718.where(med.N1ME0718.between(70, 300))
    # The middle pressure was recumbent. Only the other two were seated.
    early["v7"] = (early.v528 + early.v529) / 2
    early["v8"] = (
        med.N1ME0231.where(med.N1ME0231.between(1, 240))
        + med.N1ME0721.where(med.N1ME0721.between(1, 240))
    ) / 2
    for k, col, flag, divisor, upper in [
        ("v28", 217, 220, 10, 672),
        ("v474", 224, 227, 10, 650),
        ("v438", 231, 234, 10, 660),
        ("kg", 260, 265, 100, 77699),
        ("cm", 266, 273, 10, 7699),
    ]:
        value = body[f"N1BM{col:04d}"]
        early[k] = value.where(body[f"N1BM{flag:04d}"].eq(0) & value.between(1, upper)) / divisor
    # Explicit decimal places and imputation flags from the 4800 data dictionary.
    for k, col, flag, divisor, upper in [
        (124, 227, 231, 10, 133),
        (123, 232, 236, 10, 61),
        (95, 237, 241, 1, 7776),
        (100, 247, 251, 10, 7776),
        (101, 252, 255, 1, 776),
        (127, 256, 260, 1, 7776),
        (128, 261, 265, 1, 7776),
        (129, 266, 270, 10, 1000),
        (111, 271, None, 1, 157),
        (112, 274, None, 10, 54),
        (864, 463, None, 10, 125),
        (115, 466, None, 10, 125),
        (850, 469, None, 10, 75),
        (110, 472, None, 10, 490),
        (109, 475, None, 10, 90),
        (102, 526, None, 100, 699),
        (108, 529, None, 10, 560),
    ]:
        value = lab[f"N1LB{col:04d}"]
        good = value.between(1, upper)
        if flag:
            good &= lab[f"N1LB{flag:04d}"].eq(0)
        early[f"v{k}"] = value.where(good) / divisor
    early["v103"] = 10 * early.v101 / early.v102
    early["v104"] = 10 * early.v100 / early.v102
    early["v105"] = 100 * early.v100 / early.v101
    return early, second_examination()
