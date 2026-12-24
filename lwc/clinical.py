"""Supplemental cohorts and admission-day observations. No record from a later visit fills a gap."""

import numpy as np
import pandas as pd

from .changes import BMI_CHANGE, WEIGHT_CHANGE, clinic_changes
from .source import RAW

HEALTH_ABC = "HealthABC-EE"
KITANO = "Kitano-2013"
SHINSHU = "Shinshu-IMPACT"
HOUSTON = "Houston-ADMDC"
BIRMINGHAM = "Birmingham-CKD"
BOSTON = "Boston-MIMIC"
UTANO = "Utano-PD"
# (source item, laboratory reporting unit). 51237 is a dimensionless ratio.
ADMISSION = {
    87: (50852, "%"),
    94: (50904, "mg/dL"),
    95: (50907, "mg/dL"),
    100: (51222, "g/dL"),
    101: (51221, "%"),
    102: (51279, "m/uL"),
    106: (51277, "%"),
    107: (51265, "K/uL"),
    108: (51301, "K/uL"),
    109: (50912, "mg/dL"),
    110: (51006, "mg/dL"),
    111: (50983, "mEq/L"),
    112: (50971, "mEq/L"),
    113: (50902, "mEq/L"),
    114: (50882, "mEq/L"),
    115: (50893, "mg/dL"),
    119: (50861, "IU/L"),
    120: (50878, "IU/L"),
    121: (50863, "IU/L"),
    122: (50885, "mg/dL"),
    123: (50862, "g/dL"),
    124: (50976, "g/dL"),
    125: (50927, "IU/L"),
    126: (50924, "ng/mL"),
    127: (50952, "ug/dL"),
    128: (50953, "ug/dL"),
    133: (50960, "mg/dL"),
    136: (50993, "uIU/mL"),
    792: (50910, "IU/L"),
    850: (50970, "mg/dL"),
    864: (51007, "mg/dL"),
    965: (50954, "IU/L"),
    967: (52069, "K/uL"),
    971: (52073, "K/uL"),
    972: (51133, "K/uL"),
    973: (52074, "K/uL"),
    974: (52075, "K/uL"),
    975: (51275, "sec"),
    994: (51200, "%"),
    1022: (51244, "%"),
    1040: (51254, "%"),
    1064: (51274, "sec"),
    1091: (51516, "#/hpf"),
    1096: (50909, "ug/dL"),
    1101: (50973, "ng/mL"),
    1561: (51099, "mg/mg"),
    1125: (50889, "mg/L"),
    1235: (51000, "mg/dL"),
    1254: (50883, "mg/dL"),
    1454: (50998, "mg/dL"),
    7234: (51237, ""),
}


def records(idx, name, sex, age, died, months):
    if not idx.is_unique or idx.hasnans:
        raise ValueError("Participant linkage is not one to one")
    d = pd.DataFrame(index=idx)
    d["wave"] = name
    d["sex"] = sex
    d["age"] = np.floor(age)
    d["dead"] = died
    d["months"] = months
    d["weight"] = d["stratum"] = 1
    d["psu"] = idx
    if (
        not d.sex.isin([1, 2]).all()
        or d.age.isna().any()
        or not d.dead.dropna().isin([0, 1]).all()
        or d.dead.notna().ne(d.months.notna()).any()
        or d.months.lt(0).any()
    ):
        raise ValueError(f"Invalid examination or follow-up in {name}")
    return d


def olmsted():
    """Same-draw creatinine in the county free light chain sample.

    Compare within sample year. The source is a public half-sample without
    sampling weights. Do not append the county MGUS or NAFLD files as
    additional people because their overlap cannot be identified.
    """
    x = pd.read_csv(RAW / "rd.flchain.csv").set_index("rownames")
    if len(x) != 7874 or x.creatinine.count() != 6524:
        raise ValueError("Check the Olmsted sample")
    for year, g in x.groupby("sample.yr"):
        d = records(
            g.index,
            f"Olmsted-{int(year)}",
            g.sex.map({"M": 1, "F": 2}),
            g.age,
            g.death,
            g.futime * (12 / 365.25),
        )
        d["v109"] = g.creatinine
        yield d


def health_abc():
    """Health ABC activity substudy. Align the second vital-status update with its times.

    Date arithmetic stays local. The release never contains individual dates.
    The public file carries several generations of status, but later updates
    (including vitalnew) do not give corresponding durations.
    """
    x = pd.read_csv(RAW / "HealthABC.csv", low_memory=False, encoding_errors="replace").set_index(
        "habcid"
    )
    age = x.dob_eedate
    end = x.dtlastct2
    days = (365.2 * x.pyears).round()
    calendar = (end - x.dob - age * 365.25).round()
    status = x.vstatus2.map({"1": 0, "2": 1})
    valid = calendar.eq(days) & status.notna()
    # The release stores pyears in units of 365.2 days. Cross-check with
    # dated follow-up, vital code sequence and dated deaths in the earlier file.
    if (
        len(x) != 302
        or x.gender.str.strip().eq("Men").sum() != 150
        or (365.2 * x.pyears - days).abs().max() > 0.001
        or calendar.eq(days).sum() != 298
        or valid.sum() != 296
        or not status[x.ds2dth.notna()].eq(1).all()
        or not x.loc[status.eq(1), "vitalnew"].eq(2).all()
        or not (x.dod_ee * 365.25 - x.dod_eedate).dropna().abs().lt(0.01).all()
    ):
        raise ValueError("Health ABC follow-up fields do not reconcile")
    # Refer all physical measures to their clinic visit, not the later
    # energy-expenditure assessment. Source dates are in whole days.
    if (
        not x.days2ee.eq(x.delaicv1eedate).all()
        or not x.ee_cvdate.eq(x.date_cv).all()
        or not (days + x.ee_cvdate).gt(0).all()
    ):
        raise ValueError("Health ABC visit timing mismatch")
    exam_age = ((age * 365.25).round() - x.ee_cvdate) / 365.25
    follow = (days + x.ee_cvdate).where(valid)
    d = records(
        x.index,
        HEALTH_ABC,
        x.gender.str.strip().map({"Men": 1, "Women": 2}),
        exam_age,
        status.where(valid),
        follow * (12 / 365.25),
    )

    # Check the source visit instead of taking forward-filled or averaged
    # values from a derived field. Only the rapid instruction tests maximal pace.
    def visit(field):
        return pd.to_numeric(x[field], errors="coerce")

    rapid = visit("y2r20msd").where(x.eeyear.eq(2), visit("y3r20msd"))
    if rapid.count() != 300 or not np.allclose(rapid, visit("yeer20msd"), equal_nan=True):
        raise ValueError("Health ABC rapid walk disagrees with the clinic visit")
    # One time of 1.68 s for 20 m implies 42.86 km/h walking. All other
    # recorded rapid speeds are below 2.41 m/s. Do not repair it by guessing.
    impossible = np.isclose(rapid, 20 / 1.68)
    if impossible.sum() != 1 or not rapid[~impossible].dropna().between(0, 2.41).all():
        raise ValueError("Review the rapid walking protocol before adding records")
    d["v6860"] = rapid.where(rapid.gt(0) & ~impossible)
    mass = visit("y2wtk").where(x.eeyear.eq(2), visit("y3wtk"))
    d["kg"] = mass.where(mass.gt(0) & np.isclose(mass, x.eewtk))
    d["body_index"] = x.bmi23ee.where(d.kg.notna())
    # For visits in year 3 we know weight at the preceding annual visit.
    # The file dates only the index clinic visit. Do not invent an elapsed
    # number of weeks from a visit label. Use one recorded height for BMI.
    previous = visit("y2wtk").where(x.eeyear.eq(3))
    height = visit("height_y1")
    d[f"v{WEIGHT_CHANGE}"] = d.kg - previous.where(previous.gt(0))
    d[f"v{BMI_CHANGE}"] = d[f"v{WEIGHT_CHANGE}"] / height.where(height.gt(0)) ** 2
    # The two hand trials correspond to years 2 and 4. No year 3 trial.
    right = pd.concat([visit("b3rtr1"), visit("b3rtr2")], axis=1).max(axis=1)
    left = pd.concat([visit("b3ltr1"), visit("b3ltr2")], axis=1).max(axis=1)
    best = pd.concat([right, left], axis=1).max(axis=1)
    if not best.dropna().eq(visit("maxgrprl_y2").loc[best.dropna().index]).all():
        raise ValueError("Health ABC grip trial mismatch")
    d["v53"] = best.where(x.eeyear.eq(2))  # one visit per person
    d["v7074"] = (right + left).where(x.eeyear.eq(2))
    # Annual change is evaluated at the second test, thus no immortal
    # time between visits enters the outcome.
    elapsed = (x.days2ee - x.ee_cvdate).where(x.eeyear.eq(2))
    d["v6915"] = (visit("maxgrprl_y1") - d.v53) * 365.25 / elapsed.where(elapsed.gt(0))
    # Some year-one measurements predate inclusion in the substudy.
    # One person, one contribution. Use the early visit in place of an
    # out-of-domain visit and retain the visit dates for grip strength.
    d["entry_months"] = x.ee_cvdate.clip(lower=0) * (12 / 365.25)
    d["first_age"] = np.floor(((age * 365.25).round() - x.days2ee) / 365.25)
    d["first_time"] = (days + x.days2ee).where(valid) * (12 / 365.25)
    d["first_entry"] = x.days2ee * (12 / 365.25)
    d["first_grip"] = visit("maxgrprl_y1")
    early = d.age.ge(80)
    if not (d.first_entry <= d.first_time).where(valid, True).all():
        raise ValueError("Entry date is later than end of observation")
    d.loc[early, ["age", "months", "entry_months"]] = d.loc[
        early, ["first_age", "first_time", "first_entry"]
    ].to_numpy()
    later_only = [
        "v6860",
        "kg",
        "body_index",
        "v7074",
        "v6915",
        f"v{WEIGHT_CHANGE}",
        f"v{BMI_CHANGE}",
    ]
    d.loc[early, later_only] = np.nan
    d.loc[early, "v53"] = d.first_grip
    for yr in (1, 2, 3):
        part = d.loc[x.eeyear.mask(early, 1).eq(yr)].copy()
        part["wave"] = HEALTH_ABC + str(yr)
        yield part


def goiania():
    """An anonymous numeric projection. Use the order in the pinned release."""
    x = pd.read_csv(RAW / "Goiania.csv")
    if (
        len(x) != 418
        or x.sexo08.eq(1).sum() != 276
        or x.status.eq(0).sum() != 219
        or x.status.eq(1).sum() != 145
        or x.tempo_dias.notna().sum() != 361
        or not x.tempo_dias.equals(x.tempo_diasobito.fillna(x.tempo_diasvivo))
        or not x.status[x.tempo_dias.notna()].isin([0, 1]).all()
        or not x.loc[x.tempo_diasobito.notna(), "status"].eq(1).all()
        or not x.loc[x.tempo_diasvivo.notna(), "status"].eq(0).all()
        or not x.loc[x.tempo_dias.notna(), "tempo_dias"].gt(0).all()
    ):
        raise ValueError("Incomplete or inconsistent Goiânia follow-up")
    d = records(
        x.index,
        "Goiania-2008",
        x.sexo08.map({1: 2, 2: 1}),
        x.idade08,
        x.status.where(x.tempo_dias.notna()),
        x.tempo_dias * (12 / 365.25),
    )
    if not (x.pesmed08 / x.alturame08**2 - x.imcmed08).abs().lt(0.01).all():
        raise ValueError("Goiânia height and weight disagree with BMI")
    d["kg"] = x.pesmed08
    d["cm"] = 100 * x.alturame08
    # Two pairs in the file. The methods paper describes three trials.
    # Do not infer which came first or second from the two stored pairs.
    sys = x[["pas108", "pas208"]].replace(999, np.nan)
    dia = x[["pad108", "pad208"]].replace(999, np.nan)
    ok = ((sys.to_numpy() > dia.to_numpy()) & (dia.to_numpy() > 0)).all(axis=1)
    d["v7"] = sys.mean(axis=1, skipna=False).where(ok)
    d["v8"] = dia.mean(axis=1, skipna=False).where(ok)
    d["v742"] = d.v7
    d["v556"] = d.v8
    return d


def houston():
    """Alzheimer's clinic. This measures severity among patients with a diagnosis."""
    x = pd.read_excel(RAW / "Houston.xlsx", engine="calamine").set_index("ID")
    if (
        len(x) != 1029
        or x.Sex.eq(0).sum() != 708
        or x.VitalStatus.sum() != 477
        or not x.MMSE1.between(0, 30).all()
    ):
        raise ValueError("Houston sample differs from Table 1")
    d = records(x.index, HOUSTON, x.Sex.map({0: 2, 1: 1}), x.Agebs, x.VitalStatus, 12 * x.SurvivalT)
    d["v884"] = x.MMSE1
    return d


def utano():
    """One record per person. Verify the sequence using all shared fields.

    S1 has the numeric MMSE and baseline CRP. Table 1 includes the time
    and all-cause outcome. Reject a misaligned or ambiguous clinical row.
    """
    raw = RAW / "Dryad-33873.xlsx"
    clinical = pd.read_excel(raw, sheet_name="S1 table", engine="calamine")
    follow = pd.read_excel(raw, sheet_name="Table 1", engine="calamine")
    figure = pd.read_excel(raw, sheet_name="Fig 2", engine="calamine")
    if not (len(clinical) == len(follow) == len(figure) == 313):
        raise ValueError("Unexpected Utano sample size")

    a = clinical.replace(9999, np.nan)
    b = follow.replace(9999, np.nan)
    check = pd.DataFrame(
        {
            "event": a.Outcome,
            "age": a.Age,
            "sex": a.Sex,
            "duration": a["PD duration"],
            "severity": a["H-Y"].map({"HY 4-5": "4-5", "HY 1-2.5": "1-3", "HY 3": "1-3"}),
            "category": pd.Series(np.where(a.MMSE.gt(24), ">24", "<=24")).where(a.MMSE.notna()),
            "log2": np.log2(a["CRP mg/L"]).round(2),
            "albumin": a["Albumin mg/dl"],
        }
    )
    same = pd.DataFrame(
        {
            "event": b["outcome (all death)"],
            "age": 10 * b["Age (per 10Y)"],
            "sex": b.Sex,
            "duration": 5 * b["PD duration (per 5Y)"],
            "severity": b["H-Y"].replace("9999", np.nan),
            "category": b.MMSE,
            "log2": b.log2CRP.round(2),
            "albumin": b.Albumin,
        }
    )
    if check.duplicated().any() or same.duplicated().any():
        raise ValueError("Utano cross-sheet match is ambiguous")
    pd.testing.assert_frame_equal(check, same, check_dtype=False, atol=1e-8, rtol=0)
    time = b["liffe period (days)"]
    dead = a.Outcome.map({"Alive": 0, "Dead": 1})
    if (
        not time.eq(figure["Life period"]).all()
        or not a.Outcome.eq(figure.Outcome).all()
        or dead.isna().any()
        or dead.sum() != 56
        or not time.gt(0).all()
        or a.Sex.eq("Female").sum() != 180
        or a.MMSE.count() != 264
        or not a.MMSE.dropna().between(0, 30).all()
        or b.Albumin.count() != 278
        or not b.Albumin.dropna().between(2, 6).all()
    ):
        raise ValueError("Unexpected Parkinson’s study values")
    f = records(
        a.index, UTANO, a.Sex.map({"Male": 1, "Female": 2}), a.Age, dead, time * (12 / 365.25)
    )
    f["v884"] = a.MMSE
    f["v1125"] = a["CRP mg/L"]
    # Values on the g/dL scale, including the authors’ cut at 4.0.
    # The label mg/dL conflicts with their values. Disclose this assumption.
    f["v123"] = b.Albumin
    return f


def shinshu():
    """Hospital cardiology cohort. Use all-cause follow-up rather than MACE."""
    x = pd.read_excel(RAW / "Shinshu.xlsx", engine="calamine")
    duration = x["death FU"]
    if (
        x.duplicated().any()
        or len(x) != 3056
        or x.female.sum() != 858
        or x.death.sum() != 481
        or round(duration.mean() / 365.25, 1) != 4.8
    ):
        raise ValueError("Shinshu population or duration changed")
    d = records(
        x.index, SHINSHU, x.female.map({1: 2, 0: 1}), x.Age, x.death, duration * (12 / 365.25)
    )
    h = pd.to_numeric(x["HIght(m)"], errors="coerce")
    wt = pd.to_numeric(x["Weight(kg)"], errors="coerce")
    bmi = pd.to_numeric(x.BMI, errors="coerce")
    # No decimal-place repair. One height is recorded as 165 metres.
    ok = h.between(1, 2.5) & wt.between(20, 350) & (wt / h**2 - bmi).abs().le(0.15)
    d["cm"] = 100 * h.where(ok)
    d["kg"] = wt.where(ok)
    hb = x["Hb (g/dl)"]
    # Three entries between 41.5 and 135 in a g/dL column. Leave blank.
    # 'Cre' and 'UA' have no specified units. Do not infer those units.
    d["v100"] = hb.where(hb.between(1, 30))
    return d


def kitano():
    # First sheet, one row per examination. Follow period is in years.
    x = pd.read_excel(RAW / "Kitano.xlsx", engine="calamine")
    if x.duplicated().any() or not x.death.add(x.censoring).eq(1).all():
        raise ValueError("Kitano censoring fields disagree")
    # Check the coding against the published sex distribution in Table 1.
    t = x[x[["OMI", "AR", "MR", "MS", "AS"]].sum(axis=1) == 0]
    if len(t) != 3654 or round(t.sex.mean() * 100, 1) != 52.5:
        raise ValueError("Kitano sex key cannot be verified")
    # Use the examination series, including patients excluded only from
    # the paper's analysis of ventricular geometry. Do not infer a BSA
    # algorithm from a BSA column with no calculation specified.
    times = x["follow period"] * 12
    d = records(
        x.index, KITANO, x.sex.map({1: 1, 0: 2}), x.Age, x.death.where(times.notna()), times
    )
    # The file has 15 entries below 4 and two above 160 kg/m², including
    # 204,081.6. No height or weight is supplied to repair them.
    d["body_index"] = x.BMI.where(x.BMI.between(8, 120))
    return d


def birmingham():
    # Match the serum analysis in Table 1. Two adjacent blocks share IDs.
    x = pd.read_excel(RAW / "Birmingham.xlsx", engine="calamine")
    x = x[x.sLG1M_tertiles.notna()].set_index("StudyNumber")
    dead = x["Died_Updated_2017JUNE_DGR"]
    if (
        not np.array_equal(x.index, x["StudyNumber.1"])
        or len(x) != 492
        or x.Gender.sum() != 301
        or dead.sum() != 71
    ):
        raise ValueError("Birmingham sample differs from the report")
    if not x.index.is_unique or x.index.hasnans:
        raise ValueError("Duplicate Birmingham participant")
    # Assign the published row order after verifying the private keys.
    x = x.reset_index(drop=True)
    dead = dead.reset_index(drop=True)
    d = records(
        x.index,
        BIRMINGHAM,
        x.Gender.map({1: 1, 0: 2}),
        x.Age,
        dead,
        x["TIME_TO_DEATH_OR_CENSOR_Updated_2017JUNE_DGR"] * (12 / 365.25),
    )
    # Kidney filtration and ACR drove eligibility. Do not reuse them.
    # Skip CRP values reported as upper limits. Pressure repeats are unspecified.
    d["v1125"] = pd.to_numeric(x.CRP, errors="coerce")
    d["body_index"] = x.BMI.where(x.BMI.gt(0))
    return d


def boston(*, landmarks=False):
    """Open MIMIC-IV demo 2.2. One baseline per person, never one per admission."""
    pat = pd.read_csv(RAW / "patients.csv.gz", parse_dates=["dod"]).set_index("subject_id")
    adm = pd.read_csv(RAW / "admissions.csv.gz", parse_dates=["admittime", "dischtime"])
    items = pd.read_csv(RAW / "d_labitems.csv.gz").set_index("itemid")
    ev = pd.read_csv(RAW / "labevents.csv.gz", parse_dates=["charttime"], low_memory=False)
    if not adm.hadm_id.is_unique or set(pat.index) != set(adm.subject_id):
        raise ValueError("Inconsistent admission linkage")
    # The hospital may have many admissions. Ascertainment runs to one year
    # after the LAST discharge, including out-of-hospital deaths.
    start = (
        adm.sort_values(["admittime", "hadm_id"])
        .drop_duplicates("subject_id")
        .set_index("subject_id")
    )
    day = start.admittime.dt.normalize().reindex(pat.index)
    end = adm.groupby("subject_id").dischtime.max().dt.normalize() + pd.Timedelta(days=365)
    observed = pat.dod.fillna(end)
    if observed.gt(end.reindex(pat.index)).any():
        raise ValueError("MIMIC death outside ascertainment")
    age = pat.anchor_age + (day.dt.year - pat.anchor_year)
    d = records(
        pat.index,
        BOSTON,
        pat.gender.map({"M": 1, "F": 2}),
        age,
        pat.dod.notna().astype(int),
        (observed - day).dt.days * (12 / 365.25),
    )
    # Collection times, rather than specimen processing times. Keep the first
    # exact result on the admission date linked to this admission and person.
    v = ev.merge(
        start.reset_index()[["subject_id", "hadm_id"]], on=["subject_id", "hadm_id"], validate="m:1"
    )
    v = v[
        v.charttime.dt.normalize().eq(v.subject_id.map(day))
        & v.valuenum.notna()
        & ~v.value.str.contains("[<>-]", na=False)
    ].sort_values(["charttime", "labevent_id"])
    if landmarks:
        chart = pd.read_csv(RAW / "omr.csv.gz", parse_dates=["chartdate"])
        return pd.concat(
            [
                first_assays(ev, pat, day, observed),
                clinic_changes(BOSTON, chart, pat, day, observed),
            ],
            ignore_index=True,
        )
    specimens = {}
    for metric, (item, unit) in ADMISSION.items():
        if items.loc[item, "fluid"] != ("Urine" if metric in (1091, 1561) else "Blood"):
            raise ValueError(f"Unexpected specimen for item {item}")
        a = v.loc[v.itemid.eq(item) & v.valueuom.fillna("").eq(unit)]
        first = a.drop_duplicates("subject_id").set_index("subject_id")
        d[f"v{metric}"] = first.valuenum
        specimens[metric] = first.specimen_id.reindex(d.index)
    for k, left, right in (
        (103, 101, 102),
        (104, 100, 102),
        (105, 100, 101),
        (129, 127, 128),
        (7235, 115, 123),
    ):
        d[f"specimen_{k}"] = specimens[left].eq(specimens[right])
    # Initial ED assessment on the same date. The ED stay must actually
    # link to this admission. Do not substitute a resuscitation/ICU reading.
    stays = pd.read_csv(RAW / "edstays.csv.gz", parse_dates=["intime"])
    triage = pd.read_csv(RAW / "triage.csv.gz")
    same = stays.merge(
        start.reset_index()[["subject_id", "hadm_id"]], on=["subject_id", "hadm_id"], validate="m:1"
    )
    same = same[same.intime.dt.normalize().eq(same.subject_id.map(day))]
    assigned = same.merge(triage, on=["subject_id", "stay_id"], validate="1:1").set_index(
        "subject_id"
    )
    if not assigned.index.is_unique or not assigned.gender.eq(pat.gender.loc[assigned.index]).all():
        raise ValueError("ED–hospital linkage mismatch")
    d["v11"] = assigned.resprate.where(assigned.resprate.gt(0))
    d["v12"] = assigned.o2sat.where(assigned.o2sat.between(1, 100))
    return d


def first_assays(ev, pat, day, observed):
    """Only for individual survival comparisons. Follow-up restarts at the draw.

    The panel analysis requires one common examination. It never combines
    one person's profile from admission with a specimen from a later day.
    """
    eligible = ev.charttime.dt.normalize().between(
        ev.subject_id.map(day), ev.subject_id.map(observed)
    )
    # Some quantitative UPCR results have only 'Ratio' in the unit column.
    # Verify the units independently in each matching urine specimen.
    three = ev[ev.itemid.isin([51099, 51102, 51082])]
    comp = three.pivot_table(index="specimen_id", columns="itemid", values="valuenum")
    if (
        not three.loc[three.itemid.isin([51102, 51082]) & three.valuenum.notna(), "valueuom"]
        .eq("mg/dL")
        .all()
    ):
        raise ValueError("Uncertain urine protein units")
    check = comp[51099].sub(comp[51102] / comp[51082]).abs().le(0.051)
    in_units = ev.valueuom.fillna("").eq(ev.itemid.map(dict(ADMISSION.values())))
    in_units |= ev.itemid.eq(51099) & ev.specimen_id.isin(check.index[check])
    x = ev.loc[
        eligible & in_units & ev.valuenum.notna() & ~ev.value.str.contains(r"[<>-]", na=False)
    ].copy()
    x = x.sort_values(["charttime", "labevent_id"]).drop_duplicates(["subject_id", "itemid"])
    x["age"] = x.subject_id.map(pat.anchor_age - pat.anchor_year) + x.charttime.dt.year
    x["months"] = (x.subject_id.map(observed) - x.charttime.dt.normalize()).dt.days * (12 / 365.25)
    x["metric"] = x.itemid.map({v[0]: k for k, v in ADMISSION.items()})
    x["uid"] = BOSTON + "-" + x.subject_id.astype(str)
    return x.loc[x.age.between(20, 79), ["uid", "metric", "age", "months", "valuenum"]]


def single_exam(frame, x, w, k, extra):
    """Use the first eligible measurement date, retaining one row per person."""
    if k == 53 and "first_grip" in frame:
        field = "first_grip"
        early = frame[field].notna() & frame.first_age.between(20, 79) & x[k].isna()
        f = frame.copy()
        f.loc[early, ["age", "months", "entry_months"]] = frame.loc[
            early, ["first_age", "first_time", "first_entry"]
        ].to_numpy()
        f.loc[early, "wave"] = HEALTH_ABC + "1"
        values = x.reindex(columns=[k]).copy()
        weights = w.reindex(columns=[k]).copy()
        values.loc[early, k] = frame.loc[early, field]
        weights.loc[early, k] = frame.loc[early, "weight"]
        return f, values, weights
    if extra is None or not extra.metric.eq(k).any():
        return frame, x, w
    first = extra[extra.metric.eq(k)].set_index("uid")
    if not first.index.is_unique:
        raise ValueError("Multiple time origins for the same test")
    ids = frame.index.intersection(first.index)
    if not len(ids):
        return frame, x.reindex(columns=[k]), w.reindex(columns=[k])
    f = frame.copy()
    f.loc[ids, ["age", "months"]] = first.loc[ids, ["age", "months"]].to_numpy()
    values = x.reindex(columns=[k]).copy()
    weights = w.reindex(columns=[k]).copy()
    values.loc[ids, k] = first.loc[ids, "valuenum"]
    weights.loc[ids, k] = f.loc[ids, "weight"]
    return f, values, weights
