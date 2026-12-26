"""Optional independent check of the raw hazard contrasts using statsmodels PHReg."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from lwc import measure
from research.cohort import Study
from research.fit import limits, marker, spline
from research.results import SHARED

from .curves import survivors


def compare(study, row, coef):
    from statsmodels.duration.hazard_regression import PHReg

    k = row["metric"]
    f = study.frame(SHARED.get(k, k), row["sex"])
    spec = row["model"]
    end = row["winning"]["month"]
    ix = limits(f)[1] >= end
    t = f.time[ix]
    age = spline(f.age[ix], spec["age_knots"])
    expected = spec["age_marker"][0] + age @ spec["age_marker"][1:]
    terms = marker(f.value[ix] - expected, spec["knots"])
    z = np.column_stack([age, terms])
    # Use separate column scales and bounded Newton steps, independent of the
    # QR parametrization and BFGS in the analysis.
    s = z.std(axis=0)
    model = PHReg(
        np.minimum(t, end),
        (z - z.mean(axis=0)) / s,
        status=(f.died[ix] & (t <= end + 1e-10)).astype(int),
        strata=f.wave[ix],
        ties="breslow",
    )
    result = minimize(
        lambda b: -model.loglike(b),
        np.zeros(len(s)),
        method="trust-exact",
        jac=lambda b: -model.score(b),
        hess=lambda b: -model.hessian(b),
        options={"gtol": 1e-7},
    )
    if not np.isfinite(result.fun) or np.max(np.abs(result.jac)) > 1e-6 * model.status.sum():
        raise ArithmeticError(f"Recheck the reference fit for {k}")
    return float(np.max(np.abs(terms @ (result.x[-2:] / s[-2:] - np.array(coef)))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Unrounded JSON analysis output")
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    if args.cache:
        measure.CACHE = args.cache
    study = Study()
    rows = json.loads(args.input.read_text(encoding="utf8"))["rows"]
    estimates = {(r["metric"], r["sex"]): r["coefficients"] for r in rows}
    errors = []
    for row in survivors():
        key = row["metric"], row["sex"]
        coef = estimates[key]
        if coef is not None:
            error = compare(study, row, coef)
            if not np.isfinite(error):
                raise ArithmeticError(key)
            errors.append((error, key))
            if len(errors) % 20 == 0:
                print(len(errors), max(errors), flush=True)
    print(len(errors), "fits, maximum absolute log hazard difference", max(errors))
    if max(errors)[0] > 1e-4:
        raise AssertionError("Check numerical convergence")


if __name__ == "__main__":
    main()
