"""Trace the reported inputs to survey measurements. Used only in research audits."""

import numpy as np
import pandas as pd

from .inputs import DIRECT, bill, compute
from .measure import III_MISSING, survey_height
from .score import evaluate
from .source import WAVES, harmonized_raw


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
            extra["urine_creatinine"] = d.URP.where(d.URP < III_MISSING["URP"])
            extra["fev6"] = (
                d.SPPFEV6.where(d.SPPRELIA.eq(1) & (d.SPPFEV6 < III_MISSING["SPPFEV6"])) / 1000
            )
        else:
            extra["urine_creatinine"] = d.URXUCR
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
        if not np.allclose(values, x.loc[have, k], rtol=1.0e-10, atol=1.0e-10):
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
