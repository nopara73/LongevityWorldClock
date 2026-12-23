"""Admission samples and a separate transplant-censored sensitivity check.

Patients discharged alive are censored at discharge. This assumption can
be informative. We keep hospital comparisons within their own hospital study.
The older liver series remains separate because it censors at transplant
and overlap with the later regional cohort cannot be ruled out.
"""

import pandas as pd

from .rank import compare
from .source import RAW


def admitted():
    from .clinical import records

    for name, age, sex, event, days, values in hospital_sources():
        if days.lt(0).any() or days.isna().sum() != (3 if name == "Wuhan" else 0):
            raise ValueError("Invalid length of hospital stay")
        d = records(age.index, name, sex, age, event.where(days.notna()), days * (12 / 365.25))
        for k, column in values.items():
            d[f"v{k}"] = column
        yield d


def hospital_sources():
    swiss = pd.read_excel(RAW / "Swiss-CAP.xlsx", engine="calamine")
    if (
        len(swiss) != 580
        or swiss.Sexe.eq(0).sum() != 333
        or swiss.DChosp_cat.sum() != 15
        or not swiss.loc[swiss.DChosp_cat == 1, "DCDJ30"].eq(1).all()
    ):
        raise ValueError("Swiss study disagrees with the published tables")
    yield (
        "Swiss-CAP",
        swiss.Age,
        swiss.Sexe + 1,
        swiss.DChosp_cat,
        swiss.LOS,
        {
            101: swiss.InitHte,
            108: swiss.InitLeuc,
            111: swiss.InitNa,
            11: swiss.InitFR,
        },
    )
    china = pd.read_excel(RAW / "Wuhan.xlsx", engine="calamine")
    china.columns = [s.strip() for s in china]
    if len(china) != 138 or china["Male gender"].sum() != 71 or china.Mortality.sum() != 25:
        raise ValueError("Wuhan study fields changed")
    yield (
        "Wuhan",
        china.Age,
        2 - china["Male gender"],
        china.Mortality,
        china["Length of stay, days"],
        {
            11: china["Respiratory rate, bpm"],
            12: china["Pulse oxygen saturation"],
            108: china["White blood cell, ×109/L"],
            972: china["Lymphocyte, ×109/L"],
            974: china["Neutrophil, ×109/L"],
            100: china["Hemoglobin, g/dL"],
            107: china["Platelet, ×109/L"],
            119: china["ALT, U/L"],
            120: china["AST, U/L"],
            123: china["Albumin, g/L"] / 10,
            109: china["Creatinine, μmol/L"] / 88.4,
            110: china["Blood urea nitrogen, mmol/L"] * 2.801,
            965: china["Lactate dehydrogenase, U/L"],
        },
    )


def external():
    liver = pd.read_csv(RAW / "rd.pbc.csv")
    if (
        len(liver) != 418
        or liver.status.eq(2).sum() != 161
        or liver.status.eq(1).sum() != 25
        or not liver.id.is_unique
    ):
        raise ValueError("Unexpected clinical trial data")
    yield (
        "Mayo-PBC",
        liver.age,
        liver.sex.map({"m": 1, "f": 2}),
        liver.status.eq(2).astype(int),
        liver.time,
        {
            122: liver.bili,
            123: liver.albumin,
            95: liver.chol,
            1235: liver.trig,
        },
    )


def transfer(tests):
    from .screen import score

    result = {}
    for name, age, sex, event, days, values in external():
        f = pd.DataFrame(
            dict(
                age=age // 1,
                sex=sex,
                dead=event,
                months=days * (12 / 365.25),
                wave=name,
                psu=age.index,
                weight=1,
                stratum=1,
            )
        )
        if not f.sex.isin([1, 2]).all() or not f.dead.isin([0, 1]).all():
            raise ValueError("Check study coding")
        f = f[f.age.between(20, 79) & f.months.gt(0)]
        checks = []
        for row in tests:
            k = row["metric"]
            if k not in values or not row["predicts"]:
                continue
            y = values[k]
            use = f[f.sex.eq(row["sex"]) & y.loc[f.index].notna()]
            raw = y.loc[use.index].to_numpy(float)
            fixed = score(raw, row)
            checks.append(dict(metric=k, sex=row["sex"], **compare(use, f, {"fixed": fixed})))
        result[name] = dict(n=len(f), deaths=int(f.dead.sum()), checks=checks)
    return result
