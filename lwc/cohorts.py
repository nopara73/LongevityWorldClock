"""Additional examination cohorts. Keep measurement and survival records separate until ID checks pass."""

from io import BytesIO
from zipfile import ZipFile

import numpy as np
import pandas as pd

from .clinical import (
    birmingham,
    boston,
    goiania,
    health_abc,
    houston,
    kitano,
    olmsted,
    shinshu,
    utano,
)
from .inpatient import admitted
from .music import music
from .source import RAW, indexed

PRE, RC = "CRELES-2005", "CRELES-2010"
NOMURA = "Nomura-2014"
HIDAKA = "Hidaka-1993"
FLANDERS = "Flanders-HD"
CR_ARCHIVES = {PRE: "11002822", RC: "11002816", "survival": "11002819"}


def _stata(source, prefix):
    with ZipFile(RAW / ("CRELES-" + CR_ARCHIVES[source] + ".zip")) as z:
        names = [
            s
            for s in z.namelist()
            if not s.startswith("__MACOSX")
            and s.rsplit("/", 1)[-1].startswith(prefix)
            and s.endswith(".dta")
        ]
        if len(names) != 1:
            raise ValueError(f"{source} has no unambiguous {prefix} file")
        data = pd.read_stata(
            BytesIO(z.read(names[0])), convert_categoricals=False, convert_dates=False
        )
    return indexed(data.rename(columns={"idsujeto": "SEQN"}))


def creles_followup(link, core, sex, age):
    """Registry months since 1960. Never count time after the released death file ends."""
    if (
        not core.index.is_unique
        or not link.index.is_unique
        or core.index.hasnans
        or not core.index.difference(link.index).empty
    ):
        raise ValueError("Ambiguous CRELES link")
    m = link.loc[core.index]
    if not m.sex.eq(sex).all() or not m.moentry.eq(m.mointerv1).all():
        raise ValueError("Sex mismatch or entry outside wave 1")
    if not (
        m.dead.isin([0, 1]) & m.dead.eq(m.modeath.notna()) & m.dead.eq(m.mocensor.isna())
    ).all():
        raise ValueError("CRELES endpoint and date disagree")
    # Use sex and the corrected age at interview. A month-only birth date may change
    # completed age by one year. Set aside larger disagreements, without estimating ages.
    agree = ((m.moentry - m.mobirth) // 12 - age).abs().le(1)
    d = pd.DataFrame(index=core.index)
    d["age"] = age.where(agree)
    elapsed = m.moentry - m.mobirth
    d["exam_age"] = (elapsed / 12).where((elapsed - 12 * age).between(0, 12), d.age)
    d["sex"] = m.sex
    d["dead"] = m.dead
    if (m.modeath > m.moexit).any():
        raise ValueError("Death beyond registry observation")
    # Some alive rows have a later electoral check. moexit is the last month
    # covered by death ascertainment. An earlier loss is censored when lost.
    last = m.modeath.fillna(np.minimum(m.mocensor, m.moexit))
    d["months"] = last.astype(float) - m.moentry
    if not (d.months.ge(0) & d.months.notna()).all():
        raise ValueError("Missing or negative registry follow-up")
    return d


def _attach(core, extra, columns):
    sub = extra.reindex(core.index)
    for k in columns:
        if (sub[k].notna() & core[k].ne(sub[k])).any():
            raise ValueError(f"CRELES {k} mismatch at merge")
    return sub


def best_chair(d):
    """Seconds to five rises. Do not give failed attempts a time of 30 seconds."""
    # Forms record hundredths. Some Stata labels incorrectly call them tenths.
    seconds = d.l3b + d.l3c / 100
    return seconds.where(
        d.l3a.eq(1)
        & d.l3c.between(0, 99)
        & d.l3b.gt(0)
        & seconds.le(30)
        & (d.l3e.isna() | d.l3e.eq(5))
    )


def _pressure(d, main):
    for suffix, k in [("a", 7), ("b", 8)]:
        first = main["c138" + suffix].astype(float)
        second = main["h28" + suffix].astype(float)
        maximum = 350 if k == 7 else 240
        a = first.where(first.between(1, maximum))
        b = second.where(second.between(1, maximum))
        d[f"v{k}"] = (a + b) / 2
        if k == 7:
            d["v528"], d["v529"] = a, b


def _body(d, a, retired):
    def reading(i):
        base = "k" + str(i)
        if retired:
            return a[base].astype(float)
        return a[base + "b"] + a[base + "c"].where(a[base + "c"].between(0, 9)) / 10

    # Measured values only. The public recoded BMI imputes some heights and weights.
    d["kg"] = reading(3).where(reading(3).between(25, 900)) * 0.45359237
    d["cm"] = reading(4).where(reading(4).between(90, 250))
    for v, source in [(20, 6), (21, 7), (30, 8), (28, 9)]:
        x = reading(source)
        d[f"v{v}"] = x.where(x.between(10 if source > 7 else 35, 250))
    d["v474"] = a.k10.where(a.k10.between(1, 100))
    d["v438"] = a.k11.where(a.k11.between(1, 100))
    # Two efforts on the dominant hand, not two hands. Never compute their sum.
    trials = pd.concat([reading(i) for i in [13, 14]], axis=1)
    d["v53"] = trials.where(trials.gt(0) & trials.lt(150)).max(axis=1)
    d["v911"] = best_chair(a)
    if not retired:
        attempts = a[["k16a", "k16b", "k16c"]]
        d["v84"] = attempts.where(attempts.gt(0) & attempts.lt(990)).max(axis=1)


def creles():
    register = _stata("survival", "DS All-CRELES")
    if len(register) != 6976 or register.dead.sum() != 2231:
        raise ValueError("Reconcile the CRELES file with the follow-up publication")
    for wave in (PRE, RC):
        retired = wave == RC
        # One target per sampled household in the retirement cohort. Spouses have
        # a different sampling frame and no comparable physical examination.
        link = register.loc[register.cohort_rc.eq(int(retired)) & register.participant.eq(1)]
        if retired:
            core = _stata(wave, "DS1 Main form")
            recode = _stata(wave, "DS9 Recoded variables").loc[core.index]
            exam = core
            bio = _attach(core, _stata(wave, "DS8 Biomarkers"), ["key1", "psu", "hhid"])
            pressures = core
        else:
            core = recode = _stata(wave, "DS10_Recoded")
            exam = _attach(core, _stata(wave, "DS2_Anthropometry"), ["key1"])
            bio = _attach(core, _stata(wave, "DS9_Biomarkers"), ["key1"])
            pressures = _attach(core, _stata(wave, "DS1_Main"), ["key1"])
        if set(core.index) != set(link.index):
            raise ValueError("CRELES target frame incomplete")
        d = creles_followup(link, core, recode.sex, recode.age)
        d["wave"] = wave
        d["weight"] = core.factor_princ if retired else core.ponderador
        d["psu"] = core.psu if retired else core.cod_asal
        d["stratum"] = 1
        _pressure(d, pressures)
        _body(d, exam, retired)
        d["v95"] = bio.colesttot
        if retired:
            d["v94"] = bio.hdl
            d["v87"] = bio.hba1c.astype(float).round(4)
            # Whole mg/L only. A reported zero cannot be placed on the
            # positive log scale without inventing a sub-resolution value.
            d["v1125"] = bio.crp.where(bio.crp.gt(0))
            d["crp_zero"] = bio.crp.eq(0)
        else:
            # Study laboratory cross-calibrations. No substitution for a missing specimen.
            d["v94"] = bio.hdlaju.where(bio.hdl.notna())
            d["v87"] = bio.hbsaju.where(bio.hbac1.notna())
            d["v1125"] = bio.pcraju.where(bio.pcrhsjd.notna() | bio.pcrcenahc.notna())
            d["v109"] = bio.crs
            d["v1097"] = bio.dheas
            d["fast_tg"] = bio.tgsaju.where(bio.tgs.notna())
            # The study used serum, not the fasting plasma protocol used for 85.
            d["v958"] = bio.glucaju.where(bio.glucosa.notna())
            d["v1235"] = d.fast_tg
        yield d


def nomura():
    # No joins across workbooks. Two twice-used subject IDs disagree on many
    # measurements. Quarantine both records of each ID before splitting.
    x = pd.read_excel(RAW / "Nomura-2014.xlsx", engine="calamine")
    if len(x) != 1704 or x.groupby("Gender").Outcom2022.sum().to_dict() != {1: 92, 2: 66}:
        raise ValueError("Nomura sex or event coding differs from Table 1")
    keep = ~x.ID.duplicated(keep=False) & x.ID.notna()
    if (~keep).sum() != 4:
        raise ValueError("Review ambiguous Nomura identifiers")
    x = indexed(x.loc[keep].rename(columns={"ID": "SEQN"}))
    d = pd.DataFrame(index=x.index)
    d["wave"] = NOMURA
    d["age"] = x.Age
    d["sex"] = x.Gender
    d["months"] = x.Survival2022 * (12 / 365.25)
    d["dead"] = x.Outcom2022
    d["weight"] = d["stratum"] = 1
    d["psu"] = x.index
    d["kg"] = x.Waight
    d["cm"] = x.Bodyhigh
    if ((d.kg / (d.cm / 100) ** 2 - x["ＢＭＩ"]).abs() > 0.051).any():
        raise ValueError("Nomura height/weight units disagree with BMI")
    # Nomura measured thigh directly below the gluteal fold. This is NOT
    # mid-thigh. It cannot supply metric 29 or the denominator of 7048.
    d["v20"] = x.Waist
    d["v21"] = x.Hip
    d["v7"] = x.SsystolicBP
    d["v8"] = x.DiastolicBP
    d["v94"] = x["ＨＤＬＣ"]
    d["v1224"] = x["ＬＤＬ"]
    d["v864"] = x.SUA
    # Natural logs in the supplementary workbook. Check inversion in native units.
    d["v87"] = np.exp(x.LnHbA1c).round(4)
    # An overnight fast was requested but no duration was supplied.
    d["v1235"] = np.exp(x.LnTG).round(4)
    if not np.isclose(d.v87.median(), 5.7) or not np.isclose(d.v1235.median(), 88):
        raise ValueError("Nomura log scale mismatch")
    return d


def hidaka():
    """A row is one baseline examination. The two endpoints must not be combined."""
    x = pd.read_excel(RAW / "Hidaka-1993.xlsx", engine="calamine")
    if (
        len(x) != 1182
        or x.duplicated().any()
        or x["End point"].value_counts().to_dict() != {0: 830, 1: 122, 2: 230}
    ):
        raise ValueError("Hidaka endpoints differ from Table 1")
    # Check both sex codes against the paper, including the outcome strata.
    fractions = x.Gender.eq(0).groupby(x["End point"]).mean().sort_index()
    if not np.allclose(100 * fractions, [59.6, 70.5, 47.4], atol=0.05):
        raise ValueError("Hidaka sex coding mismatch")
    d = pd.DataFrame(index=x.index)
    d["wave"] = HIDAKA
    d["sex"] = x.Gender.map({1: 1, 0: 2})
    d["age"] = np.floor(x.age)
    d["exam_age"] = x.age
    d["months"] = 12 * x["Observational time"]
    d["dead"] = x["End point"].eq(2).astype(int)
    d["weight"] = d["stratum"] = 1
    d["psu"] = x.index
    d["body_index"] = x.BMI
    # Predominantly nonfasting. No blood pressure replicate count in the file.
    for k, field in {87: "HbA1c", 94: "HDLC", 95: "TC", 109: "Cr", 110: "BUN", 1235: "TG"}.items():
        d[f"v{k}"] = x[field]
    if not np.allclose(x.TC - x.HDLC, x.nonHDLC, atol=0.01):
        raise ValueError("Hidaka units disagree with the non-HDL column")
    return d


def flanders():
    """Flemish haemodialysis cohort, open supplement to doi:10.1371/journal.pone.0268115."""
    x = pd.read_excel(RAW / "Flanders.xlsx", engine="calamine").set_index("Number")
    if (
        not x.index.is_unique
        or not x.Sex.isin([0, 1]).all()
        or not x.Mortality.isin([0, 1]).all()
        or not x.Survival_Days.gt(0).all()
    ):
        raise ValueError("Invalid Flanders cohort linkage")
    d = pd.DataFrame(index=x.index)
    d["wave"] = FLANDERS
    d["sex"] = x.Sex.map({1: 1, 0: 2})
    d["age"] = np.floor(x.Age)
    d["exam_age"] = x.Age
    d["months"] = x.Survival_Days * (12 / 365.25)
    d["dead"] = x.Mortality.astype(int)
    d["weight"] = d["stratum"] = 1
    d["psu"] = x.index
    d["cm"] = x.Length.replace(999000, np.nan)
    d["kg"] = x.Weight.replace(999000, np.nan)
    bmi = d.kg / (d.cm / 100) ** 2
    if not np.allclose(bmi.dropna(), x.BMI[bmi.notna()], atol=0.05):
        raise ValueError("Flanders height and weight disagree with BMI")
    # A zero was assigned to participants unable to complete the walk.
    # The chair-test file also substitutes a penalty for failure.
    d["v6472"] = x.MWT6_m.where(x.MWT6_m.between(1, 9999))
    d["v53"] = x.HGF_kg.where(x.HGF_kg.between(1, 250))
    return d


def independent_exams():
    yield from creles()
    yield nomura()
    yield hidaka()
    yield flanders()
    yield birmingham()
    yield kitano()
    yield boston()
    yield from olmsted()
    yield from health_abc()
    yield houston()
    yield utano()
    yield from admitted()
    yield shinshu()
    yield goiania()
    yield music()
