"""Harmonize the examination measures in clinical units before looking at deaths.

Numbers are the stable dictionary identifiers in evidence/quantification.jsonl.
Source files use three distinct eras of field naming and missing-value coding.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.special import expit

from .assays import angle, bone_phosphatase, harmonize_folate, martin_ldl, urine_clearance
from .catalogue import replay
from .clinical import BOSTON, boston
from .cohorts import NOMURA, PRE, RC, independent_exams
from .files import RESULTS, clinical_exclusions, write_json
from .inputs import FI_BOUNDS, conut, lorentz, report_troponin
from .legacy import historical
from .methods import COLUMNS, compare_methods
from .second import DIFFERENTIAL
from .sleep import sleep
from .source import CACHE, WAVES, harmonized_raw

DESIGN = ["wave", "age", "sex", "stratum", "psu", "weight", "months", "dead"]


def frailty(read):
    terms = []
    for k, (lower, upper) in FI_BOUNDS.items():
        v = read(k)
        terms.append((~v.between(lower, upper)).astype(float).where(v.notna()))
    return pd.concat(terms, axis=1).mean(axis=1, skipna=False)


def fat_free_mass(kg, cm, resistance, male):
    """NHANES III Valhalla signal at 50 kHz, transformed to the RJL scale."""
    r = (2.5 + 0.98 * resistance).where(male, 9.6 + 0.96 * resistance)
    lean = (-10.678 + 0.262 * kg + 0.652 * cm**2 / r + 0.015 * r).where(
        male, -9.529 + 0.168 * kg + 0.696 * cm**2 / r + 0.016 * r
    )
    return lean.where((lean > 0) & (lean < kg))


def average_bp(a, b, c):
    d = pd.concat([a, b, c], axis=1)
    # Drop zero diastolics in mixed sets. Require two actual positive readings.
    valid = d.where(d.gt(0))
    return valid.mean(axis=1).where(valid.count(axis=1) >= 2)


def seated(put, systolic, diastolic):
    """Prefer paired trials, keeping valid single-pressure means if needed."""
    valid = [(s > d) & (d > 0) for s, d in zip(systolic, diastolic, strict=True)]
    paired = []
    for k, group in [(7, systolic), (8, diastolic)]:
        value = average_bp(*(v.where(m) for v, m in zip(group, valid, strict=True)))
        paired.append(value)
        put(k, value.fillna(average_bp(*group)))
    put(7414, paired[0] - paired[1])


def cuff_readings(d, put, *, primary=False):
    """Keep the automatic protocol distinct when both techniques were used."""
    for prefix, k in [("BPXOSY", 742), ("BPXODI", 556), ("BPXOPLS", 687)]:
        trials = [d[prefix + str(j)] for j in (1, 2, 3)]
        value = average_bp(*trials)
        put(k, value)
        if primary and k in (742, 556):
            put(7 if k == 742 else 8, value)
        if primary and k == 742:
            for reading, field in zip(trials[:2], (528, 529), strict=True):
                put(field, reading.where(reading.gt(0)))


def ecg(put, rate, qrs, qt):
    put(545, qt / np.sqrt(60 / rate))
    put(558, rate)
    put(690, qrs)
    put(691, qt)


def inflammation(put, get):
    """Calculate indices before filtering out their constituent assays.

    Cell counts in 10³/µL = 10⁹/L. Serum proteins in g/dL except CRP (mg/L).
    Series share one examination index. A missing term propagates to the result.
    """
    lymph, mono, neut = get(972), get(973), get(974)
    denominator = lymph.where(lymph > 0)
    put(6669, neut / denominator)
    put(6670, get(107) / denominator)
    put(6671, get(107) * neut / denominator)
    put(7149, mono / denominator)
    put(7222, lymph / mono.where(mono > 0))
    put(7150, neut * mono / denominator)
    albumin = get(123).where(get(123) > 0)
    globulin = get(124) - albumin
    put(7152, 10 * albumin + 5 * lymph)
    put(7153, get(1125) / (10 * albumin))
    put(7154, albumin / globulin.where(globulin > 0))


def common(d, put, get, ht, wt, fvc1, fvc, fev6, fast_hours, tg, glucose, insulin, urine_creat):
    """Functions shared by III and the continuous surveys. No age parameter."""
    height_m = ht / 100
    waist, hip = get(20), get(21)
    male = d.sex.eq(1)
    bmi = d["body_index"] if "body_index" in d else wt / height_m**2
    put(19, wt)
    put(27, bmi)
    put(31, waist / ht)
    put(32, waist / hip)
    put(526, 0.20247 * wt**0.425 * height_m**0.725)
    put(6628, get(28) - np.pi * get(474) / 10)
    rfm = 64 - 20 * ht / waist + 12 * (1 - male.astype(float))
    put(6636, rfm)
    # Generic FFMI and Cunningham require an age-free route to fat-free kg
    # available to a reader. Keep the survey's impedance estimates separate.
    kg = wt * (1 - rfm.where(rfm.between(0, 100, inclusive="neither")) / 100)
    put(36, kg / height_m**2)
    put(7221, kg)
    put(6702, 500 + 22 * kg)
    put(6637, 364.2 - 365.5 * np.sqrt(1 - (waist / (np.pi * ht)) ** 2))
    put(6638, (waist / 100) / (bmi ** (2 / 3) * np.sqrt(height_m)))
    put(6639, (waist / 100) / (0.109 * np.sqrt(wt / height_m)))
    put(6641, get(53) / wt)
    put(7048, waist / get(29))
    put(7052, waist / np.sqrt(wt))
    put(81, fvc1 / 1e3)
    put(82, fvc / 1e3)
    put(83, (fvc1 / fvc).where((fvc1 <= fvc) & (fvc1 > 0)))
    put(6629, (fvc1 / fev6).where((fvc1 <= fev6) & (fvc1 > 0)))
    put(118, 100 * get(1239) / urine_creat)
    inflammation(put, get)
    alb, lymph, total = get(123), get(972), get(95)
    ref = lorentz(ht, d.sex)
    put(7482, 14.89 * alb + 41.7 * (wt / ref.where(ref.gt(0))).clip(upper=1))
    # Both GNRI protocols require actual height and mass at the albumin visit.
    # A reported BMI alone cannot recover either input.
    ref22 = 22 * height_m**2
    put(7569, 14.89 * alb + 41.7 * (wt / ref22.where(ht.gt(0))).clip(upper=1))
    score = conut(alb, lymph, total)
    put(7483, score.where(alb.gt(0) & lymph.ge(0) & total.gt(0)))
    # Use the public formula on the same reported quantities in every era.
    # Analyzer indices can differ from ratios of rounded published fields.
    for k, numerator, denominator, scale in (
        (103, 101, 102, 10),
        (104, 100, 102, 10),
        (105, 100, 101, 100),
        (129, 127, 128, 100),
    ):
        value = scale * get(numerator) / get(denominator).where(get(denominator) > 0)
        pair = f"specimen_{k}"
        if pair in d:
            value = value.where(d[pair])
        put(k, value)
    put(1055, get(107) * get(1033) / 10000)
    put(6610, 100 * (get(120) / 40) / get(107))
    put(6615, frailty(get))
    put(953, glucose)
    put(961, insulin)
    fasting = fast_hours.between(8.5, 24, inclusive="left")
    if "fast_tg" in d and "fast_hours" not in d:
        # CRELES sampled after a 14-hour fast by protocol. No per-person
        # fasting duration is recorded, and these are serum specimens.
        fasting = fasting | d.fast_tg.notna()
    glucose, insulin, tg = [x.where(fasting) for x in (glucose, insulin, tg)]
    put(85, glucose)
    put(951, insulin)
    put(6603, glucose * insulin / 405)
    # HOMA1-β is undefined at 3.5 mmol/L and unphysical below it.
    delta = glucose / 18 - 3.5
    put(6644, 20 * insulin.where(insulin.gt(0)) / delta.where(delta.gt(0)))
    put(6645, 1 / (np.log10(glucose) + np.log10(insulin)))
    put(97, tg)
    put(6626, np.log(tg * glucose / 2))
    tc, hdl = get(95), get(94)
    non_hdl = tc - hdl
    put(96, non_hdl)
    put(1229, martin_ldl(non_hdl, tg))
    put(1226, tc / hdl)
    # Friedewald remnant and estimated VLDL are the same calculation on this domain.
    vldl = (tg / 5).where(tg.lt(400))
    put(93, (non_hdl - vldl).where(non_hdl > vldl))
    put(2719, vldl)
    sampson = tc / 0.948 - hdl / 0.971 - (tg / 8.56 + tg * non_hdl / 2140 - tg**2 / 16100) - 9.44
    put(1230, sampson.where(tg.lt(800) & sampson.gt(0)))
    base = (waist / (39.68 + 1.88 * bmi) * 1.31 / 1.03).where(
        male, waist / (36.58 + 1.89 * bmi) * 1.52 / 0.81
    )
    put(6640, base * (0.01129 * tg) / (0.02586 * hdl))
    # These composite measures all require measurements from the same examination.
    put(7075, get(120) / get(119).where(get(119) > 0))
    put(7076, 100 * get(109) / get(117).where(get(117) > 0))
    # Phase-2 GGT in III already selects those observations. Use that
    # phase's fasting subsample weight and design, including for this index.
    z = (
        0.953 * np.log(tg.where(tg > 0))
        + 0.139 * bmi
        + 0.718 * np.log(get(125).where(get(125) > 0))
        + 0.053 * waist
        - 15.745
    )
    put(7077, 100 * expit(z))
    # Kahn reassigns only a nonpositive difference. Preserve 0.1 through 0.9 cm.
    excess = waist - np.where(male, 65, 58)
    put(7079, excess.mask(excess <= 0, 1.0) * (0.01129 * tg))
    ratio = tg / hdl.where(hdl > 0)
    put(7080, ratio)
    put(7081, np.log10(ratio.where(ratio > 0) * (0.01129 / 0.02586)))
    put(7082, bmi * np.log(2 * glucose + tg) / np.log(hdl.where(hdl > 1)))
    put(7083, get(6626) * bmi)
    put(7084, get(6626) * waist)
    put(7085, get(6626) * waist / ht)
    put(7086, non_hdl / hdl.where(hdl > 0))
    put(7087, (1000 / 288.42) * get(138) / get(1104).where(get(1104) > 0))
    put(7088, hip / height_m**1.5 - 18)


def reaction_time(d):
    """Rebuild the two SRTT summaries under the NHANES III protocol (exam, p. 804)."""
    trials = d[[f"CNPRT{i}" for i in range(11, 51)]]
    valid = trials.where(trials.gt(50) & trials.lt(750))
    enough = valid.count(axis=1).ge(20)
    output = []
    for code, summary in (("CNPMENRT", valid.mean(axis=1)), ("CNPSDRT", valid.std(axis=1, ddof=1))):
        # Both fields use 88888888 for absent tests. The published precision is four decimals.
        reported = d[code].where(d[code].between(0, 750))
        if not np.allclose(summary[enough], reported[enough], rtol=0, atol=0.000051):
            raise ValueError(f"NHANES III {code} disagrees with the recorded trials")
        output.append(reported.where(enough))
    return tuple(output)


def survey_height(d):
    """Standing height in cm, including the examination flags in NHANES III."""
    if d.wave.iloc[0] == "III":
        return d.BMPHT.where(d.BMPHTFLG.isin([0, 2]) & d.BMPHT.lt(III_MISSING["BMPHT"]))
    return d.BMXHT


def legacy_iii(d, put, get):
    def col(k):
        s = d[k]
        # SAS blank-but-applicable codes use the full input field width.
        return s.where(s < III_MISSING[k])

    for i, name in III_FIELDS.items():
        put(i, col(name))
    seated(put, [col("PEP6" + t + "1") for t in "GHI"], [col("PEP6" + t + "3") for t in "GHI"])
    put(847, col("C1PSI").where(col("PHPFAST").between(8, 24, inclusive="left")))
    serum, red = harmonize_folate(col("FOPSI"), col("RBPSI"), col("HTP"))
    put(132, serum)
    put(1426, red)
    put(815, d.IGP_I * 0.131)
    put(221, angle(col("PEP12A1"), col("PEP12B1")))
    # G2P covers the second venipuncture in both morning and afternoon.
    # Only the morning sample has the overnight-fast design weight used here.
    protocol = (
        d.G1PTIM1.between(105, 135)
        & d.G1PCODE.isna()
        & col("PHPFAST").between(8.5, 24, inclusive="left")
    )
    put(966, col("G2P").where(protocol))
    put(964, col("I2P").where(protocol))
    put(1125, col("CRP") * 10)
    put(1534, col("UIP") * 10)  # Iodine, µg/dL to µg/L
    put(999, col("FBP") / 100)
    put(109, -0.184 + 0.96 * col("CEP"))
    for idx, field, phase in [
        (98, "ABP", 1),
        (1222, "AAP", 1),
        (125, "GGPSI", 2),
        (1235, "TRP", 2),
        (960, "HOPSI", 2),
    ]:
        put(idx, col(field).where(d.SDPPHASE.eq(phase)))
    put(2489, get(98) / get(1222))
    rt, rt_sd = reaction_time(d)
    put(165, rt)
    put(7479, rt_sd)
    trial = d[[f"CNPCORR{i}" for i in range(1, 5)]]
    put(892, trial.where(trial.ge(0) & trial.le(8)).sum(axis=1, min_count=4))
    ecg(put, col("ECPRATE"), col("ECPQRS"), col("ECPQT"))
    ht = survey_height(d)
    wt = col("BMPWT").where(d.BMPWTFLG.eq(0))
    lean = fat_free_mass(wt, ht, d.PEP12A1.where(d.PEP12A1.between(100, 2000)), d.sex.eq(1))
    fat = wt - lean
    for idx, v in {
        231: lean,
        232: fat,
        234: 100 * fat / wt,
        7219: lean / (ht / 100) ** 2,
        7194: fat / (ht / 100) ** 2,
        7195: fat / lean,
    }.items():
        put(idx, v)

    def spiro(k):
        return col(k).where(d.SPPRELIA.eq(1))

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


III_FIELDS = {
    9: "PEP6DR",
    20: "BMPWAIST",
    21: "BMPBUTTO",
    28: "BMPARMC",
    29: "BMPTHICI",
    87: "GHP",
    94: "HDP",
    95: "TCP",
    100: "HGP",
    101: "HTP",
    102: "RCPSI",
    106: "RWP",
    107: "PLPSI",
    108: "WCPSI",
    110: "BUP",
    111: "NAPSI",
    112: "SKPSI",
    113: "CLPSI",
    114: "C3PSI",
    115: "SCP",
    119: "ATPSI",
    120: "ASPSI",
    121: "APPSI",
    122: "TBP",
    123: "AMP",
    124: "TPP",
    126: "FRP",
    127: "FEP",
    128: "TIP",
    130: "VDPSI",
    131: "VBP",
    1326: "VEP",
    1430: "VAP",
    1434: "SEP",
    1435: "VCP",
    136: "THP",
    438: "BMPSUB",
    447: "BMPSUP",
    474: "BMPTRI",
    528: "PEP6G1",
    529: "PEP6H1",
    848: "FHPSI",
    850: "PSP",
    864: "UAP",
    958: "SGP",
    965: "LDPSI",
    972: "LMP",
    # Exclude EOP and MOPDIF here. NHANES III selected its manual smears
    # for abnormal cell counts plus a random tenth, without matching weights.
    1022: "LMPPCNT",
    1033: "PVPSI",
    1056: "DWP",
    1098: "LHPSI",
    1111: "T4P",
    1239: "UBP",
    1512: "PBP",
    1517: "COP",
    2475: "UDP",
}
III_MISSING = {
    n: code
    for code, names in {
        88: "C3PSI",
        888: "VAP FEP TCP HDP AAP ABP SGP BUP ASPSI ATPSI AMP PEP6DR ECPRATE ECPQT ECPQRS PEP6G1 PEP6H1 PEP6I1 PEP6G3 PEP6H3 PEP6I3",
        5555: "BMPTRI BMPSUB BMPSUP",  # Too thick for the caliper
        8888: "VCP SEP PEP12A1 PEP12B1 PBP RCPSI MOP TIP PXP FRP TGP FBP SKPSI SCP PSP UAP TBP CEP TRP GGPSI LDPSI APPSI TPP GHP LHPSI BMPARMC SPPFEV1 HOPSI VDPSI T4P",
        88888: "G2P VEP COP UDP PHPFAST WCPSI LMPPCNT LMP HGP HTP MVPSI MCPSI MHP RWP PLPSI PVPSI DWP FOPSI CRP NAPSI CLPSI G1P C1PSI URP FHPSI BMPHT BMPWAIST BMPBUTTO BMPTHICI SPPPEAK SPPFEV6 SPPFVC SPPMMEF",
        888888: "RBPSI VBP I1P I2P UBP BMPWT THP",
        8888888: "UIP",
    }.items()
    for n in names.split()
}


# First available named field per cycle. Different units are harmonized below.
DIRECT = {
    1208: "LBXIGE",
    7204: "ARDDINEX",
    7205: "ARXO2WD",
    7206: "ARDLFTL",
    9: "BPXPLS",
    20: "BMXWAIST",
    21: "BMXHIP",
    28: "BMXARMC",
    29: "BMXTHICR",
    30: "BMXCALF",
    87: "LBXGH",
    94: "LBDHDD LBXHDD LBDHDL",
    95: "LBXTC",
    98: "LBXAPB",
    100: "LBXHGB",
    101: "LBXHCT",
    102: "LBXRBCSI",
    106: "LBXRDW",
    107: "LBXPLTSI",
    108: "LBXWBCSI",
    110: "LBXSBU",
    111: "LBXSNASI",
    112: "LBXSKSI",
    113: "LBXSCLSI",
    114: "LBXSC3SI",
    115: "LBXSCA",
    117: "SSCYST",
    119: "LBXSATSI",
    120: "LBXSASSI",
    121: "LBXSAPSI LBDSAPSI",
    122: "LBXSTB LBDSTB",
    123: "LBXSAL",
    124: "LBXSTP",
    125: "LBXSGTSI",
    126: "LBXFER LBDFER",
    127: "LBXIRN LBXSIR",
    128: "LBXTIB LBDTIB",
    130: "LBXVIDMS LBDVIDMS",
    131: "LBXB12",
    816: "SSINHBIN",
    1326: "LBXVIE LBXATC",
    1425: "LBXPLP",
    1430: "LBXVIA",
    1432: "LBXSCU",
    1434: "LBXSSE LBXSEL",
    1435: "LBXVIC",
    1461: "LBXSZN",
    1586: "URXOAV",
    2154: "LBXBSE",
    136: "LBXTSH1 LBXTSH",
    137: "LBXT4F",
    138: "LBXTST",
    139: "LBXEST SSTEST",
    142: "SSUSG",
    438: "BMXSUB",
    474: "BMXTRI",
    506: "LBXP1",
    508: "LBDP3",
    528: "BPXSY1",
    529: "BPXSY2",
    792: "LBXSCK",
    866: "CFDAST",
    848: "SSTFSH LBXFSH",
    850: "LBXSPH LBDSPH",
    864: "LBXSUA",
    958: "LBXSGL",
    960: "LBXHCY LBDHCY",
    965: "LBXSLDSI LBDSLDSI",
    967: "LBDBANO",
    971: "LBDEONO",
    972: "LBDLYMNO",
    973: "LBDMONO",
    974: "LBDNENO",
    994: "LBXEOPCT",
    1022: "LBXLYPCT",
    1033: "LBXMPSI",
    1040: "LBXMOPCT",
    1049: "LBXNRBC",
    1093: "SSTAMH",
    1098: "SSTLUH LBXLH",
    1099: "LBXPT21",
    1100: "SSTPG4",
    1104: "LBXSHBG SSTSHBG",
    1111: "LBXTT4 LBXT4",
    1112: "LBXTT3",
    1113: "LBXT3F",
    1215: "LBXATG",
    1216: "LBXTPO",
    1235: "LBXSTR LBDSTR",
    1239: "URXUMA",
    1275: "URXUMA2",
    1512: "LBXBPB",
    1517: "LBXCOT",
    1534: "URXUIO",
    1539: "URXUPB",
    1587: "URXVOL1",
    2097: "URXUAS",
    2125: "LBXBCD",
    2145: "LBXTHG",
    2168: "URXCOTT",
    2231: "URXUHG",
    2475: "URDUCD URXUCD",  # ng/mL and µg/L are numerically equal
}


def word_recall(d):
    """Keep the three learning trials separate from the delayed CERAD test."""
    trial_scores = d[["CFDCST1", "CFDCST2", "CFDCST3"]]
    trial_scores = trial_scores.where(trial_scores.ge(0) & trial_scores.le(10))
    learning = trial_scores.sum(axis=1, min_count=3)
    valid = d.CFDCCS.eq(1) & learning.notna() & d.CFDCSR.between(0, 10)
    return learning, d.CFDCSR.where(valid)


def continuous(d, put, get):
    wave = d.wave.iloc[0]
    empty = pd.Series(np.nan, index=d.index)

    def field(options):
        return next((d[k] for k in options.split() if k in d), empty)

    for i, fields in DIRECT.items():
        put(i, field(fields))
    if wave in ("G", "H"):
        learned, recalled = word_recall(d)
        put(868, learned)
        put(867, recalled)
    # Facial exam hard edits permit 0–65 mm. Code 99 means the opening could not be assessed.
    if "OHXMAXIN" in d:
        put(1694, d.OHXMAXIN.where(d.OHXMAXIN.between(0, 65)))
    serum = field("LBDFOTSI LBDFOLSI LBXFOLSI")
    red = field("LBDRFOSI LBXRBFSI LBDRBFSI")
    if wave in "ABCD":
        serum, red = harmonize_folate(serum, red, field("LBXHCT"))
    put(132, serum)
    put(1426, red)
    if "BIXS050K" in d:
        # CDC supplies compartment estimates for Cole fit codes 0–2 only.
        keep = d.BIAEXSTS.eq(1) & d.BIDFIT.isin([0, 1, 2])
        put(221, angle(d.BIXS050K, d.BIXC050K).where(keep))
        put(235, d.BIDTBW.where(keep))
        put(236, (d.BIDECF / d.BIDICF).where(keep & d.BIDICF.gt(0)))
    if "SSTNT" in d:
        # Use only original or unblinded readings. The public Gen 5 assay
        # cannot separate research values below its 6 ng/L reporting limit.
        observed = d.SSTNT.where(d.SSTNTLC.isin([0, 1]) & d.SSTNT.ge(0))
        put(570, observed.map(report_troponin, na_action="ignore"))
    if "LBXGLT" in d:
        value = d.LBXGLT
        # The first cycle released the test result without individual times.
        if wave != "D":
            value = value.where(d.GTDDR2MN.between(105, 135) & d.GTXDRANK.eq(1))
        put(966, value)
    bap = field("LBDBAP LBXBAP")
    put(987, bone_phosphatase(bap) if wave == "A" else bap)
    put(2235, 1000 * d.LBXMMA if "LBXMMA" in d else field("LBXMMASI"))
    seated(put, [field(f"BPXSY{k}") for k in (1, 2, 3)], [field(f"BPXDI{k}") for k in (1, 2, 3)])
    if "BPXOPLS1" in d:
        cuff_readings(d, put)
    # US creatinine assays changed calibration in several cycles.
    v = field("LBXSCR LBDSCR")
    if wave == "A":
        v = 1.013 * v + 0.147
    if wave == "D":
        v = 0.978 * v - 0.016
    put(109, v)
    if "URDTIME1" in d:
        put(6705, urine_clearance(d, v))
    put(1125, 10 * d.LBXCRP if "LBXCRP" in d else field("LBXHSCRP"))
    put(999, field("LBXFB") / 100)
    put(
        1588,
        pd.concat([field("URXVOL" + str(k)) for k in [1, 2, 3]], axis=1).sum(axis=1, min_count=1),
    )
    put(1276, 100 * get(1275) / field("URXUCR2"))
    if "MGXH1T1" in d:
        trials = d.filter(regex=r"^MGXH[12]T[123]$")
        flags = d[[k + "E" for k in trials]].set_axis(trials.columns, axis=1)
        valid = trials.where(flags.eq(1))
        put(53, valid.max(axis=1))
        # Addition keeps the sum missing if either hand has no valid effort.
        put(
            7074,
            valid.filter(regex="^MGXH1").max(axis=1) + valid.filter(regex="^MGXH2").max(axis=1),
        )
    if wave in "GH":
        for k, v in sleep().reindex(d.index).items():
            put(k, v)
    # BHD050 asks about usual frequency. It is not an event diary.
    if "AUXU1K1R" in d:
        cols = [
            field(name).where(field(name).between(-10, 130))
            for name in ["AUXU1K1R", "AUXU500R", "AUXU2KR", "AUXU4KR"]
        ]
        put(156, cols[0])
        put(6623, pd.concat(cols, axis=1).mean(axis=1, skipna=False))
    if "VIDRVA" in d:
        initial = d.VIDRVA.where(d.VIDRVA.between(20, 200))
        put(1770, np.log10(initial / 20))
    if "CSXCHOOD" in d:
        keys = "CSXCHOOD CSXSBOD CSXSMKOD CSXLEAOD CSXSOAOD CSXGRAOD CSXONOD CSXNGSOD".split()
        obs = d[keys]
        put(
            1794,
            obs.eq([2, 1, 3, 3, 1, 2, 3, 4], axis=1)
            .astype(float)
            .where(obs.notna())
            .sum(axis=1, min_count=8),
        )
    t = get(138) * 1e-8 / 288.42
    shbg = get(1104) * 1e-9
    n = 1 + 36000 * get(123) * 10 / 66500
    b = n + 1e9 * (shbg - t)
    put(6888, 2e12 * t / (b + np.sqrt(b * b + 4 * n * 1e9 * t)))
    a = field("SPXNQFV1").isin(["A", "B"])
    b = field("SPXNQFVC").isin(["A", "B"])
    put(84, 0.06 * field("SPXNPEF").where(a & b))
    put(1594, 0.001 * field("SPXNF257").where(a & b))
    minutes = field("PHAFSTMN")
    hours = field("PHAFSTHR").where(minutes.between(0, 59)) + minutes / 60
    put(847, field("LBXCPSI").where(hours.between(8, 24, inclusive="left")))
    common(
        d,
        put,
        get,
        survey_height(d),
        d.BMXWT,
        field("SPXNFEV1").where(a),
        field("SPXNFVC").where(b),
        field("SPXNFEV6").where(b),
        hours,
        field("LBXTR"),
        field("LBXGLU"),
        field("LBXIN"),
        field("URXUCR"),
    )


FAST = {85, 847, 951, 953, 961, 6603, 6644, 6645}
TRIG = {93, 97, 1229, 1230, 2719, 6626, 6640, 7077, 7079, 7080, 7081, 7082, 7083, 7084, 7085}
THYROID = {136, 137, 1111, 1112, 1113, 1215, 1216}
SEX_STEROIDS = {139, 848, 1093, 1098, 1100, 1104, 7087}


def design_weight(d, wave, k):
    if wave == "III":
        if k == 7077:
            return d.WTPFSD2
        if k in (165, 7479, 892):
            return d.WTPFCNS6
        if k in (FAST | TRIG) - {953, 961}:
            return d.WTPFSD6
        if k in (815, 964, 966):
            return d.WTPFSD6
        if k in (98, 1222, 2489):
            return d.WTPFEX1
        if k in (125, 1235, 960):
            return d.WTPFEX2
    if wave == "II-1976":
        if k == 1512:
            return d.lead_weight
        if k in FAST | TRIG | {966}:
            return d.fast_weight
        if k == 126:
            return d.ferritin_weight
        if k in DIFFERENTIAL:
            return d.special_weight
        return d.weight
    if wave == "I-1971":
        if k == 154:
            return d.SWSP1
        if k in (
            7,
            8,
            7235,
            7414,
            109,
            110,
            111,
            112,
            115,
            529,
            545,
            558,
            678,
            679,
            682,
            690,
            691,
            692,
            718,
            850,
            864,
        ):
            return d.SWDP4
        if k in (10, 123, 124, 127, 128, 129, 133, 135, 7154, 7482, 7569):
            return d.SWSP2
        return d.weight
    if wave not in "ABCDEFGHIJ" or len(wave) != 1:
        return d.weight
    period = "4YR" if wave in "AB" else "2YR"
    # Blood and urine had distinct subsamples even inside a survey cycle.
    if k == 570:
        return d["SSTROP_WTSSCB4Y" if wave in "AB" else "SSTROP_WTSSCB2Y"]
    if k == 966:
        return d.OGTT_WTSOG2YR
    if k in {1432, 1434, 1461} and wave in "GHI":
        return d.CUSEZN_WTSA2YR
    if k in {1512, 2125, 2145, 2154} and wave in "HI":
        return d.PBCD_WTSH2YR
    if k in {1539, 2475}:
        if wave in "AB":
            return d["LAB06HM_WTSHM4YR" if wave == "A" else "L06HM_WTSHM4YR"]
        source = "L06HM" if wave == "C" else "UHM" if wave in "DEFG" else "UM"
        return d[source + "_WTSA2YR"]
    if k == 1534:
        if wave == "B":
            return d.L06UIO_WTUIO2YR
        if wave in "CD":
            return d["L06UIO_WTSC2YR" if wave == "C" else "UIO_WTSC2YR"]
        if wave in "FGHIJ":
            return d.UIO_WTSA2YR
    if k == 2097:
        source = "L06UAS" if wave == "C" else "UAS" if wave in "DEFG" else "UTAS"
        return d[source + "_WTSA2YR"]
    if k == 2231 and wave not in "AB":
        return d["L06UHG_WTSA2YR" if wave == "C" else "UHG_WTSA2YR"]
    if k == 2168:
        return d.UCOT_WTSA2YR
    if k in FAST | TRIG or k == 98:
        suffix = "10AM" if k in FAST else "13AM"
        name = (
            "LAB" + suffix
            if wave == "A"
            else "L" + suffix
            if wave in "BC"
            else "GLU"
            if k in FAST
            else "TRIGLY"
        )
        return d[name + "_WTSAF" + period]
    if k in (156, 6623) and wave in "ABC":
        return d[("AUX1" if wave == "A" else "AUX") + "_WTSAU" + period]
    if k in THYROID | {6615}:
        if wave in "AB":
            return d[("LAB18T4" if wave == "A" else "L40T4") + "_WTSTH" + period]
        if "THYROD_WTSA2YR" in d:
            return d.THYROD_WTSA2YR
    if k in (117, 7076):
        return d["SSCARD_WTSSCB4Y" if wave in "AB" else "SSCARD_WTSSCB2Y"]
    if k == 142:
        return d.SSUSG_WTSSUG2Y
    if k in SEX_STEROIDS and wave == "J":
        return d.SSTST_WTSSTS2Y
    if k == 1426 and wave == "J":
        return d.FOLATE_WTFOL2YR
    if k == 132 and wave == "J":
        return d.FOLFMS_WTFOL2YR
    return d.weight


def measure(d, eligible, *, ages=(20, 79)):
    wave = d.wave.iloc[0]
    data = {}
    empty = pd.Series(np.nan, index=d.index)

    def put(k, x):
        if not x.index.equals(d.index):
            raise ValueError(f"Misaligned metric {k} in {wave}")
        if k in data:
            raise ValueError(f"Metric {k} created twice")
        value = x.astype(float)
        data[k] = value.where(np.isfinite(value))

    def get(k):
        return data.get(k, empty)

    if wave == "III":
        legacy_iii(d, put, get)
    elif wave in WAVES:
        continuous(d, put, get)
    else:
        if wave in ("I-1971", "II-1976"):
            ecg(
                put,
                d.ECPRATE.where(d.ECPRATE.between(20, 250)),
                d.ECPQRS.where(d.ECPQRS.between(20, 300)),
                d.ECPQT.where(d.ECPQT.between(100, 790)),
            )
        # All other cohort readers expose observed fields in the same units.
        # Common expressions use measurements from this person and exam only.
        for key in d:
            if (
                key.startswith("v")
                and key[1:].isdigit()
                and int(key[1:]) not in (103, 104, 105, 129)
            ):
                put(int(key[1:]), d[key])
        put(7414, (get(7) - get(8)).where(get(7) > get(8)))
        common(
            d,
            put,
            get,
            d.get("cm", empty),
            d.get("kg", empty),
            empty,
            empty,
            empty,
            # CRELES fasted by protocol (14h). No other adapter infers hours
            # from a high or low laboratory result.
            d.get("fast_hours", empty),
            d.get("fast_tg", empty),
            d.get("plasma", empty),
            empty,
            empty,
        )
    if wave in (PRE, RC, NOMURA):
        # Two seated, automated upper-arm readings also supply the general mean.
        put(742, get(7))
        put(556, get(8))
    if wave in ("I-1971", "II-1976", "III"):
        # Keep true signed angles. The unavailable codes are 8888 and 888.
        put(678, d.ECPAXIS1.where(d.ECPAXIS1.between(-180, 180)))
        put(692, d.ECPAXIS2.where(d.ECPAXIS2.between(-180, 180)))
        # Duration in lead II. Zero means no measurable P wave.
        put(679, d.ECPP2.where(d.ECPP2.between(1, 887)))
        put(682, d.ECPPR.where(d.ECPPR.between(1, 887)))
    if "decayed_teeth" in d:
        put(6508, d.decayed_teeth)
    if 115 in data:
        # Two historical records (0.2, 1.2 mg/dL) are isolated below
        # the next-lowest result (5.4). A negative adjusted concentration
        # would be impossible. Do not guess a decimal place or substitute.
        data[115] = get(115).where(get(115) >= 2)
    adjusted = get(115) + 0.8 * (4 - get(123))
    put(7235, adjusted.where(d.specimen_7235) if "specimen_7235" in d else adjusted)
    put(779, get(111) - get(113) - get(114))
    finite = {k: x for k, x in data.items() if k in eligible and x.notna().any()}
    wts = {k: design_weight(d, wave, k) for k in finite}
    wt = pd.DataFrame(wts, index=d.index)
    x = pd.DataFrame(finite, index=d.index).where(wt.gt(0))
    w = wt.where(x.notna())
    frame = d[DESIGN].copy()
    for key in (
        "first_age",
        "first_exam_age",
        "first_time",
        "first_entry",
        "first_grip",
        "entry_months",
    ):
        if key in d:
            frame[key] = d[key]
    if "hdl_stratum" in d:
        frame["hdl_stratum"] = d.hdl_stratum
    if "crp_zero" in d:
        frame["crp_zero"] = d.crp_zero.astype(float)
    if "body_index" in d:
        frame["reported_bmi_only"] = d.body_index.notna()
    if "cm" in d:
        frame["measured_height_cm"] = d.cm
    if wave == "I-1971":
        for col in ("RVSTRTA1", "REVPSU1", "SWSP1"):
            frame[col] = d[col]
    # Completed years set study eligibility and reference-year groups only.
    # Preserve the finest usable time scale for continuous research adjustment.
    # RIDAGEYR alone is the public adult age field in 2011 and later.
    frame["interview_age"] = d.age
    frame["exam_age"] = d.get("exam_age", d.age).astype(float)
    for key in ("MXPAXTMR", "RIDAGEEX"):
        if key in d:
            frame["age"] = (d[key] // 12).where(d[key].between(12 * 18, 1100), d.age)
            frame["exam_age"] = (d[key] / 12).where(d[key].between(12 * 18, 1100), d.age)
    frame["group"] = wave + "-" + frame.stratum.astype(int).astype(str)
    frame["uid"] = wave + "-" + frame.index.astype(int).astype(str)
    if wave == "III":
        for ph in (1, 2):
            frame[f"design{ph}"] = d["SDPSTRA" + str(ph)]
            frame[f"unit{ph}"] = d["SDPPSU" + str(ph)]
    for f in (x, w, frame):
        f.index = pd.Index(frame.uid.values, name="record")
    audit = {}
    if wave == "III":
        audit["beyond_caliper"] = {
            name: int(d[name].eq(5555).sum()) for name in ("BMPTRI", "BMPSUB", "BMPSUP")
        }
    audit["age_corrected"] = int(frame.age.ne(frame.interview_age).sum())
    if wave in ("G", "H"):
        all_grip = d.filter(regex=r"^MGXH[12]T[123]$").max(axis=1)
        audit["grip_available"] = int(all_grip.count())
        audit["grip_removed"] = int((all_grip.notna() & get(53).isna()).sum())
        audit["grip_changed"] = int((all_grip > get(53)).sum())
    if wave in ("E", "F", "G", "III"):
        any1 = (d.SPPFEV1 < 8888) if wave == "III" else d.SPXNFEV1.notna()
        audit["fev1_available"] = int(any1.sum())
        audit["fev1_removed"] = int((any1 & get(81).isna()).sum())
    adult = frame.age.between(*ages)
    return frame[adult], x[adult], w[adult], audit


def load():
    people = pd.read_parquet(CACHE / "people.parquet")
    X = pd.read_parquet(CACHE / "values.parquet")
    W = pd.read_parquet(CACHE / "weights.parquet")
    for t in (X, W):
        if not t.index.equals(people.index):
            raise ValueError("Index mismatch")
        t.columns = t.columns.astype(int)
    if not X.notna().equals(W.gt(0)) or people.index.has_duplicates:
        raise ValueError("Measured values and weights do not pair")
    return people, X, W


def landmarks():
    """A later visit can supply an individual test, never an earlier panel."""
    return pd.read_parquet(CACHE / "landmarks.parquet")


def prepare(refresh=True):
    _, stages, _ = replay()
    evidence_fields = stages[-1] | COLUMNS
    frames = []
    for wave in WAVES:
        frames.append(measure(harmonized_raw(wave, refresh), evidence_fields))
        print("Measured", wave, len(frames[-1][1].columns), flush=True)
    first, second = historical()
    frames.extend(measure(d, evidence_fields) for d in (first, second))
    omit = clinical_exclusions()
    if BOSTON in omit:
        origins = pd.DataFrame(columns=["uid", "metric", "age", "months", "valuenum"])
    else:
        origins = boston(landmarks=True)
        origins = origins.loc[origins.metric.isin(stages[-1])].copy()
    if origins.duplicated(["uid", "metric"]).any():
        raise ValueError("A person has multiple individual readings for a test")
    origins.to_parquet(CACHE / "landmarks.parquet", index=False)
    frames.extend(
        measure(d, evidence_fields) for d in independent_exams() if d.wave.iloc[0] not in omit
    )
    compare_methods(frames)
    for i, name in enumerate(("people", "values", "weights")):
        out = pd.concat([t[i] for t in frames], axis=0)
        if i:
            out = out.reindex(sorted(stages[-1] & set(out.columns)), axis=1).dropna(
                axis=1, how="all"
            )
            out.columns = out.columns.astype(str)
        out.to_parquet(CACHE / f"{name}.parquet")
    people, X, _ = load()
    if (people.months.dropna() < 0).any() or not np.isfinite(X.fillna(0)).all().all():
        raise ValueError("Invalid follow-up or biomarker")
    counts = []
    for wave, g in people.groupby("wave", sort=False):
        for sex, z in g.groupby("sex"):
            counts.append(
                dict(
                    wave=wave,
                    sex=int(sex),
                    examined=len(z),
                    linked=int(z.dead.count()),
                    deaths=int(z.dead.sum()),
                )
            )
    write_json(
        RESULTS / "coverage.json",
        dict(waves=counts, quality={t[0].wave.iloc[0]: t[3] for t in frames if t[3]}),
    )
    print(len(people), "examined,", X.shape[1], "metrics with readings")


if __name__ == "__main__":
    from .files import fetch

    fetch(offline=True)
    prepare()
