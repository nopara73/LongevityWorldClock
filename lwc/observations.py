"""Trace the reported inputs to survey measurements. Used only in research audits."""

import numpy as np
import pandas as pd

from .assays import collection_totals
from .inputs import DIRECT, bill, compute
from .measure import III_MISSING, survey_height
from .score import evaluate
from .source import RAW, WAVES, fixed, harmonized_raw


def ecg_heart_rate(wave, frame, qt):
    """Read the ECG rate from the recording that supplied QT, never the exam pulse."""
    if wave == "MUSIC-2003":
        data = pd.read_csv(RAW / "music-subject-info.csv", encoding="latin1", sep=";", decimal=",")
        data.index = data["Patient ID"].str.slice(1).astype(int)
        rate = 60_000 / data["Average RR (ms) "]
        observed = data["QT interval (ms)"]
    else:
        name = {"I-1971": "nh1ecg", "II-1976": "nh2ecg"}[wave]
        data = fixed(name, "ECPRATE ECPQT")
        rate = data.ECPRATE
        observed = data.ECPQT
    keys = wave + "-" + data.index.astype(int).astype(str)
    expected = qt.loc[frame.index].dropna()
    if not observed.set_axis(keys).reindex(expected.index).eq(expected).all():
        raise ValueError("QT and heart rate must come from the same ECG")
    return rate.set_axis(keys).reindex(frame.index).where(qt.loc[frame.index].notna())


def readings(frame, x):
    """A matrix of measurement fields. Never estimate a missing raw value."""
    fields = {}
    for k, name in DIRECT.items():
        if k in x:
            fields[name] = x[k]
    for k, name in [
        (19, "mass"),
        (21, "hip"),
        (28, "arm"),
        (29, "thigh"),
        (474, "triceps"),
        (1239, "urine_albumin"),
        (951, "insulin"),
        (94, "hdl"),
    ]:
        if k in x:
            fields[name] = x[k]
    raw = []
    for wave, f in frame.groupby("wave"):
        if wave not in WAVES:
            extra = pd.DataFrame(index=f.index)
            if wave in ("I-1971", "II-1976", "MUSIC-2003") and 691 in x:
                extra["ecg_rate"] = ecg_heart_rate(wave, f, x[691])
            if "measured_height_cm" in f:
                extra["height"] = f.measured_height_cm
            if 7074 in x and 53 in x:
                # In Health ABC the bilateral sum and higher maximum come
                # from the same four recorded trials, with both hands present.
                extra["other_grip"] = x.loc[f.index, 7074] - x.loc[f.index, 53]
            raw.append(extra)
            continue
        d = harmonized_raw(wave)
        d.index = wave + "-" + d.index.astype(int).astype(str)
        d = d.loc[f.index]
        extra = pd.DataFrame(index=d.index)
        extra["height"] = survey_height(d)
        if wave == "III":
            extra["ecg_rate"] = d.ECPRATE.where(d.ECPRATE.between(20, 250))
            extra["urine_creatinine"] = d.URP.where(d.URP < III_MISSING["URP"])
            extra["fev6"] = (
                d.SPPFEV6.where(d.SPPRELIA.eq(1) & (d.SPPFEV6 < III_MISSING["SPPFEV6"])) / 1000
            )
        else:
            extra["urine_creatinine"] = d.URXUCR
            if 6705 in x and "URDTIME1" in d:
                extra["timed_ml"], extra["timed_min"] = collection_totals(d)
                extra["timed_uc"] = d.URXUCR
            if "URXUMA2" in d:
                if "morning_albumin" not in fields:
                    extra["morning_albumin"] = d.URXUMA2
                extra["morning_creatinine"] = d.URXUCR2
            if "MGXH1T1" in d:
                trials = d.filter(regex=r"^MGXH[12]T[123]$")
                valid = trials.where(
                    d[[k + "E" for k in trials]].set_axis(trials.columns, axis=1).eq(1)
                )
                extra["other_grip"] = np.minimum(
                    valid.filter(regex="^MGXH1").max(axis=1),
                    valid.filter(regex="^MGXH2").max(axis=1),
                )
            if "SPXNFEV6" in d:
                extra["fev6"] = d.SPXNFEV6.where(d.SPXNQFVC.isin(["A", "B"])) / 1000
            for v in [500, 2000, 4000]:
                key = {500: "AUXU500R", 2000: "AUXU2KR", 4000: "AUXU4KR"}[v]
                if key in d:
                    extra["hear" + str(v)] = d[key].where(d[key].between(-10, 130))
        raw.append(extra)
    return pd.DataFrame(fields, index=frame.index).join(pd.concat(raw), validate="1:1")


def agreement(model, x, raw, score):
    """Recompute every supplied term and the exact public equation without any auxiliaries."""
    keys = [t["metric"] for t in model["terms"]]
    s = model["sex"]
    if not x.index.equals(raw.index):
        raise ValueError("Misaligned participant keys")
    actual = x[keys].notna().all(axis=1).to_numpy()
    table = raw[model["fields"]]
    if table[actual].isna().any().any():
        raise ValueError("Can't identify all raw inputs for observed formula terms")
    valid = actual.copy()
    errors = []
    for k in keys:
        t = next(term for term in model["terms"] if term["metric"] == k)
        lo, hi = t["support"]
        valid &= x[k].between(lo, hi).to_numpy()
        have = x[k].notna()
        if not have.any():
            continue
        data = raw.loc[have, bill([k])]
        if data.isna().any().any():
            raise ValueError(f"Derived from missing measurement, {k}")
        values = np.array([compute(k, i, s) for i in data.to_dict(orient="records")])
        # MUSIC archived whole-millisecond Bazett QTc. Check the source
        # rounding separately and still check every complete score below.
        rounded = (k == 545) & data.index.str.startswith("MUSIC-2003-")
        if not np.allclose(
            values, x.loc[have, k], rtol=1.0e-10, atol=np.where(rounded, 0.51, 1.0e-10)
        ):
            raise ValueError(f"Term mismatch for {k}")
    # Support is a descriptive flag. Every complete participant gets the
    # same calculation in the public implementation and the research audit.
    for loc, row in zip(
        np.flatnonzero(actual), table[actual].to_dict(orient="records"), strict=True
    ):
        result = evaluate(model, row)
        if bool(result["extrapolated"]) == valid[loc]:
            raise ArithmeticError("Public extrapolation flag differs from study support")
        errors.append(abs(score[loc] - result["score"]))
    if errors and max(errors) > 1.0e-9:
        raise ArithmeticError(f"Public formula diverges by up to {max(errors):g}")
    return dict(
        complete=int(actual.sum()),
        verified=int(valid.sum()),
        checked_outside=int((actual & ~valid).sum()),
        max_abs_error=float(max(errors)) if errors else None,
    )
